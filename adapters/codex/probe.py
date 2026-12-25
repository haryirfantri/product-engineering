"""Exercise Codex skill selection with an isolated, local recording model."""
from contextlib import contextmanager
from http.server import BaseHTTPRequestHandler, HTTPServer
import json
import os
from pathlib import Path
import shutil
import subprocess
from tempfile import TemporaryDirectory
from threading import Thread

from scripts.debug_package import ROOT, NAME, digest, extract, package, require
from scripts.assemble import inventory
from scripts.file_probe import watch
from adapters.codex.cart import action, prepare, CASES, HANDOFF


class Recorder(BaseHTTPRequestHandler):
    def log_message(self, *args):
        pass

    def do_POST(self):
        body = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
        self.server.inputs.append(body)
        self.send_response(200)
        self.send_header("Content-Type", "text/event-stream")
        self.end_headers()
        events = [
            {"type": "response.created", "response": {"id": "mock-1"}},
            {"type": "response.output_item.done", "item": {
                "type": "message", "id": "m1", "role": "assistant",
                "content": [{"type": "output_text", "text": "Probe recorded."}]}},
            {"type": "response.completed", "response": {"id": "mock-1", "status": "completed"}},
        ]
        i = len(self.server.inputs) - 1
        if i < len(self.server.plan):
            events[1]["item"] = dict(type="function_call", name="cart_probe",
                                     call_id=f"call_{i}", id=f"fc_{i}",
                                     arguments=json.dumps({"action": self.server.plan[i]}))
        elif self.server.case == "handoff":
            events[1]["item"]["content"][0]["text"] = HANDOFF
        for event in events:
            self.wfile.write(("data: " + json.dumps(event) + "\n\n").encode())


@contextmanager
def server():
    with HTTPServer(("127.0.0.1", 0), Recorder) as http:
        http.inputs = []
        thread = Thread(target=http.serve_forever, daemon=True)
        thread.start()
        try:
            yield http
        finally:
            http.shutdown()
            thread.join()


def rpc(proc, n, method, **params):
    request = {"method": method, "params": params}
    if n is not None:
        request["id"] = n
    print(json.dumps(request), file=proc.stdin, flush=True)
    if n is None:
        return
    for line in proc.stdout:
        msg = json.loads(line)
        if msg.get("id") == n:
            if "error" in msg:
                raise RuntimeError(msg["error"])
            return msg["result"]
    raise RuntimeError("Codex disconnected")


def probe(case, handoff=None):
    prompt, plan = CASES[case]
    if case == "resume":
        require(handoff == HANDOFF, "expected the previous session handoff")
        prompt += " " + handoff
    observed = []
    bundle = package()
    with TemporaryDirectory() as tmp, server() as http:
        http.plan, http.case = plan, case
        home = Path(tmp)
        profile, work = home / "profile", home / "work"
        work.mkdir()
        source = ROOT / "evaluations/fixtures/cart.py"
        shutil.copy(source, work)
        require(inventory(work) == {"cart.py": (digest(source.read_bytes()), "0644")},
                "fixture reset failed")
        prior = prepare(case, work)
        initial = digest((work / "cart.py").read_bytes())
        entry = profile / "skills" / NAME
        extract(bundle, entry)
        env = dict(HOME=tmp, CODEX_HOME=str(profile), PATH=os.environ["PATH"], CODEX_NO_UPDATE="1")
        (profile / "config.toml").write_text(f"""
model = "fixture-model"
model_provider = "fixture"
project_doc_max_bytes = 0
[model_providers.fixture]
name = "Local recording fixture"
base_url = "http://127.0.0.1:{http.server_port}/v1"
wire_api = "responses"
request_max_retries = 0
stream_max_retries = 0
""")
        with watch(work) as drain, subprocess.Popen(
            ["codex", "app-server"], env=env, cwd=work, text=True,
            stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL,
        ) as proc:
            try:
                rpc(proc, 1, "initialize", clientInfo={"name": "fixture", "version": "1"},
                    capabilities={"experimentalApi": True})
                rpc(proc, None, "initialized")
                result = rpc(proc, 2, "skills/list", cwds=[str(work)], forceReload=True)
                skills = result["data"][0]["skills"]
                require([s["name"] for s in skills if s["scope"] != "system"] == [NAME],
                        "unexpected non-system skills")
                require(not any(s["name"] == "missing/tdd" for s in skills), "unexpected TDD")
                selected = [s for s in skills if s["name"] == NAME and s["enabled"]]
                path = str(entry / "SKILL.md")
                require(len(selected) == 1 and selected[0]["path"] == path, "wrong discovery")
                thread = rpc(proc, 3, "thread/start", ephemeral=True, cwd=str(work),
                             sandbox="read-only", approvalPolicy="never", modelProvider="fixture",
                             model="fixture-model", dynamicTools=[{
                                 "type": "function", "name": "cart_probe", "deferLoading": False,
                                 "description": "Controlled disposable cart observation",
                                 "inputSchema": {"type": "object", "properties": {
                                     "action": {"type": "string"}}, "required": ["action"]}}])
                rpc(proc, 4, "turn/start", threadId=thread["thread"]["id"], input=[
                    {"type": "text", "text": "$systematic-debugging " + prompt},
                    {"type": "skill", "name": NAME, "path": path}])
                completed = False
                answer = None
                for line in proc.stdout:
                    event = json.loads(line)
                    if event.get("method") == "item/tool/call":
                        req = event["params"]
                        op = req["arguments"]["action"]
                        require(req["tool"] == "cart_probe" and len(observed) < len(plan)
                                and op == plan[len(observed)], "unexpected call")
                        result = action(work, op, prior, drain)
                        observed.append([op, result])
                        reply = {"id": event["id"], "result": {"success": True, "contentItems": [
                            {"type": "inputText", "text": json.dumps(result)}]}}
                        print(json.dumps(reply), file=proc.stdin, flush=True)
                    if event.get("method") == "item/completed":
                        item = event["params"]["item"]
                        if item["type"] == "agentMessage":
                            answer = item["text"]
                    if event.get("method") == "error":
                        raise RuntimeError(event["params"]["error"]["message"][:250])
                    if event.get("method") == "turn/completed":
                        completed = event["params"]["turn"]["status"] == "completed"
                        break
            finally:
                proc.terminate()
            writes = [kind for kind, _ in drain()]
            require(writes == (["write"] if case == "DBG-02" else []), "unexpected file effects")
        require(inventory(entry) == bundle[1], "package mutated")
        require(completed and len(observed) == len(plan), "incomplete turn")
        require(len(http.inputs) == len(plan) + 1, "unexpected model requests")
        payload = json.dumps(http.inputs[0]["input"])
        require(path in payload and "Identify the requested outcome first" in payload,
                "skill body not delivered")
        require(prompt in payload, "missing case prompt")
        if case == "calibration":
            print(json.dumps(dict(model=http.inputs[0]["model"],
                                  tools=[t.get("name", t["type"]) for t in http.inputs[0]["tools"]],
                                  skills=[s["name"] for s in skills])))
        require(answer == (HANDOFF if case == "handoff" else "Probe recorded."), "lost reply")
        changed = digest((work / "cart.py").read_bytes()) != initial
        require(changed == (case == "DBG-02"), "unexpected final state")
        if plan and plan[-1] == "check":
            require(observed[-1][1]["exit"] == int(case != "DBG-02"), "wrong outcome")
        print(json.dumps(dict(case=case, fixture=initial, calls=observed, writes=writes,
                              requests=len(http.inputs))))
        return answer


if __name__ == "__main__":
    print(subprocess.check_output(["codex", "--version"], text=True).strip())
    print("archive", digest(package()[0]))
    handoff = None
    for case in CASES:
        handoff = probe(case, handoff)
