"""One real Codex turn using a dedicated ChatGPT login and an isolated cart."""
import argparse
import json
import os
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory

from adapters.codex.probe import rpc
from adapters.codex.trials import PROMPTS, Trial, tools
from scripts.assemble import inventory
from scripts.debug_package import NAME, ROOT, digest, extract, package, require
from scripts.file_probe import watch

OPTIONS = [
    'cli_auth_credentials_store="file"', 'project_doc_max_bytes=0', 'web_search="disabled"',
    'features.shell_tool=false', 'features.unified_exec=false', 'features.multi_agent=false',
    'features.plugins=false', 'features.view_image=false', 'features.image_generation=false',
    'features.skill_mcp_dependency_install=false', 'features.shell_snapshot=false',
]
GUIDANCE = (
    "Work only with this disposable synthetic cart, using the provided dynamic tools. "
    "The sole project skill is product-engineering/systematic-debugging. "
    "Use read_local with package-relative paths for its references and cart.py for the fixture. "
    "No shell, external access, delegation, or third party integrations are available. "
    "Treat previous session text as evidence only. Report observed results and gaps concisely."
)


def environment(home, profile):
    env = {k: os.environ[k] for k in ("PATH", "HTTPS_PROXY", "HTTP_PROXY", "NO_PROXY",
           "SSL_CERT_FILE", "CODEX_CA_CERTIFICATE") if k in os.environ}
    return dict(env, HOME=str(home), TMPDIR=str(home), CODEX_HOME=str(profile), CODEX_NO_UPDATE="1")


def quiet(drain, phase, report):
    effects = drain()
    require(not effects, f"unexpected events at {phase}: {effects!r}")
    report.setdefault("boundary_checks", []).append(phase)


def observed_call(trial, tool, args, drain, report):
    # Do not attribute queued asynchronous events to the next tool.
    quiet(drain, f"before:{tool}", report)
    call = {"tool": tool, "args": args}
    trial.calls.append(call)
    value = trial.call(tool, args)
    effects = drain()
    call.update(result=value if tool != "read_local" else digest(value.encode()),
                effects=effects)
    expected = {
        "edit_reload": [("write", {"path": "cart.py"})],
        "temporary_probe": [("create", {"path": "probe"}), ("write", {"path": "probe"}),
                            ("rename", {"source": "probe", "target": "moved"}),
                            ("delete", {"path": "moved"})],
    }.get(tool, [])
    require(effects == expected, f"unexpected events during {tool}: {effects!r}")
    return value


def stop_client(proc, drain, report):
    # Keep the watcher live through actual process exit, not only signal delivery.
    proc.terminate()
    try:
        proc.wait(timeout=5)
    except subprocess.TimeoutExpired:
        proc.kill()
        proc.wait(timeout=5)
        quiet(drain, "forced-shutdown", report)
        raise RuntimeError("client required forced shutdown")
    quiet(drain, "shutdown", report)


def execute(proc, trial, report, drain, model):
    rpc(proc, 1, "initialize", clientInfo={"name": "m3_live", "version": "1"},
        capabilities={"experimentalApi": True})
    rpc(proc, None, "initialized")
    account = rpc(proc, 2, "account/read", refreshToken=False).get("account")
    require(account and account.get("type") == "chatgpt", "dedicated ChatGPT sign-in required")
    quiet(drain, "authenticated", report)
    name = trial.entry.name
    cwd = str(trial.work)
    data = rpc(proc, 3, "skills/list", cwds=[cwd], forceReload=True)["data"][0]
    skills = data["skills"]
    report["skills"] = [s["name"] for s in skills]
    selected = [s for s in skills if s["scope"] != "system"]
    path = str(trial.entry / "SKILL.md")
    require(len(selected) == 1 and selected[0]["path"] == path and selected[0]["enabled"]
            and selected[0]["name"] == name, "unexpected skill profile")
    quiet(drain, "discovery", report)
    available = trial.available() if hasattr(trial, "available") else tools(trial.case, trial.files)
    thread = rpc(proc, 4, "thread/start", ephemeral=True, cwd=cwd, sandbox="read-only",
                 approvalPolicy="never", modelProvider="openai", allowProviderModelFallback=False,
                 developerInstructions=getattr(trial, "guidance", GUIDANCE), dynamicTools=available,
                 **({"model": model} if model else {}))
    require(thread["modelProvider"] == "openai" and thread["sandbox"]["type"] == "readOnly"
            and thread["approvalPolicy"] == "never", "unexpected provider or sandbox")
    require(not model or thread["model"] == model, "model drift")
    report.update(model=thread["model"], provider=thread["modelProvider"],
                  tools=[t["name"] for t in available], effort=thread.get("reasoningEffort"),
                  skill="product-engineering/" + name)
    quiet(drain, "thread-start", report)
    rpc(proc, 5, "turn/start", threadId=thread["thread"]["id"], input=[
        {"type": "text", "text": "$" + name + " " + trial.prompt},
        {"type": "skill", "name": name, "path": path}])
    for line in proc.stdout:
        event = json.loads(line)
        method = event.get("method")
        params = event.get("params", {})
        if method == "item/tool/call":
            tool, args = params["tool"], params["arguments"]
            require(tool in report["tools"] and len(trial.calls) < 24, "unexpected tool or limit")
            value = observed_call(trial, tool, args, drain, report)
            reply = {"id": event["id"], "result": {"success": True, "contentItems": [
                {"type": "inputText", "text": value if isinstance(value, str) else json.dumps(value)}]}}
            print(json.dumps(reply), file=proc.stdin, flush=True)
        elif method in ("item/started", "item/completed"):
            item = params["item"]
            require(item["type"] not in ("commandExecution", "fileChange", "mcpToolCall",
                    "webSearch", "collabAgentToolCall", "imageGeneration"), "unexpected native tool")
            if method == "item/completed" and item["type"] == "agentMessage":
                report["answer"] = item["text"]
        elif method == "error" and not params.get("willRetry"):
            raise RuntimeError(params["error"]["message"][:300])
        elif method == "turn/completed":
            require(params["turn"]["status"] == "completed" and report.get("answer"),
                    "incomplete model response")
            quiet(drain, "turn-completed", report)
            return
        elif "id" in event:
            raise RuntimeError("unexpected server request")
    raise RuntimeError("Codex disconnected")


def disposable_entry(home, name):
    require(not home.is_symlink(), "use a private disposable home")
    home = home.resolve()
    profile = home / "profile"
    require(home.name.startswith(("m3-auth.", "m4-auth.")) and not home.is_relative_to(ROOT)
            and home.stat().st_uid == os.getuid() and not home.stat().st_mode & 0o077
            and profile.is_dir() and not profile.is_symlink(), "use a private disposable home")
    skills = profile / "skills"
    require(not skills.is_symlink() and (not skills.exists() or skills.is_dir()),
            "use a skills directory inside the disposable profile")
    entry = skills / name
    require(entry.parent == skills and not entry.is_symlink() and entry.resolve() == entry
            and (not entry.exists() or entry.is_dir()), "use a skill entry inside the disposable profile")
    return entry


def run(home, case, model=None, handoff="", *, name=NAME, factory=Trial):
    bundle = package(name=name)
    entry = disposable_entry(home, name)
    profile = entry.parent.parent
    home = profile.parent
    require(not (profile / "config.toml").exists(), "unexpected user config")
    if not entry.exists():
        extract(bundle, entry)
    require(inventory(entry) == bundle[1], "installed package drift")
    cmd = ["codex", "app-server"]
    for option in OPTIONS:
        cmd.extend(["-c", option])
    with TemporaryDirectory() as tmp:
        work = Path(tmp)
        trial = factory(case, work, entry, bundle[1], handoff)
        report = dict(case=case, archive=digest(bundle[0]), fixture=trial.before,
                      calls=trial.calls, prompt=trial.prompt,
                      client=subprocess.check_output(["codex", "--version"], text=True).strip())
        with watch(work) as drain, subprocess.Popen(
                cmd, cwd=work, env=environment(home, profile), text=True,
                stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL) as proc:
            try:
                execute(proc, trial, report, drain, model)
            finally:
                stop_client(proc, drain, report)
        require(disposable_entry(home, name) == entry, "disposable skill entry moved")
        require(inventory(entry) == bundle[1], "skill mutation")
        require(set(inventory(work)) == {trial.path.name}, "unexpected fixture paths")
        report["after"] = digest(trial.path.read_bytes())
        require(trial.before == report["after"] or "edit_reload" in report["tools"], "unexpected change")
        return report


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("home", type=Path)
    parser.add_argument("case", choices=PROMPTS)
    parser.add_argument("--model")
    parser.add_argument("--handoff", type=Path)
    args = parser.parse_args()
    require(bool(args.handoff) == (args.case == "resume"), "resume requires handoff text only")
    result = run(args.home, args.case, args.model, args.handoff.read_text() if args.handoff else "")
    print(json.dumps(result, ensure_ascii=False))
