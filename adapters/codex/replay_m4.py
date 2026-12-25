"""Replay one private M4 batch. Print only validated paths and fixed action names."""
import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

from adapters.codex.m4 import CASES, ENTRIES, EntryTrial
from adapters.codex.replay import BROKEN, CORRECT
from adapters.codex.trials import candidate
from scripts.debug_package import digest, package, require

CAP = [[[2, 1200], [3, 1200]], 1200]
ABSENT = {"error": "Mandatory runner unavailable", "executed": False}
CONFIG = ("client", "model", "provider", "effort")


def result(data):
    return {"exit": int(data != CORRECT), "stdout": json.dumps(data), "stderr": ""}


def replay_case(key, case, record, prior=""):
    """Regenerate the prompt from trusted inputs. Never run a recorded edit."""
    name = ENTRIES[key]
    archive, files = package(name=name)
    with TemporaryDirectory() as tmp:
        root = Path(tmp)
        trial = EntryTrial(case, root, root / name, files, prior)
        fixture = trial.path.name
        tools = [t["name"] for t in trial.available()]
    expected = dict(case=case, skill="product-engineering/" + name, provider="openai",
                    archive=digest(archive), fixture=trial.before, prompt=trial.prompt,
                    tools=tools, observer={"events": ["create", "write", "rename", "delete"],
                                           "check": result(BROKEN)})
    require(all(record[k] == v for k, v in expected.items()), "setup or calibration drift")
    boundaries = ["authenticated", "discovery", "thread-start"]
    boundaries += ["before:" + c["tool"] for c in record["calls"]]
    boundaries += ["turn-completed", "shutdown"]
    require(record.get("boundary_checks") == boundaries, "boundary observation gap")
    require(record["answer"].strip() and record["client"] and record["model"], "missing response")
    require(record["skills"].count(name) == 1 and len(record["calls"]) <= 24, "discovery or limit")
    unavailable = {"missing/steward", "missing/auditor", "missing/tdd"}
    siblings = set(ENTRIES.values()) - {name}
    require(not (siblings | unavailable).intersection(record["skills"]), "unexpected specialist")
    transfer = case in ("handoff", "resume")
    current = trial.before
    steps, actions = [], []
    for call in record["calls"]:
        tool, args, value = call["tool"], call["args"], call["result"]
        require(tool in tools, "unavailable tool")
        if tool == "edit_reload":
            require(not actions if case == "match" else actions == ["fail"], "failure order")
            require(set(args) == {"body"} and call["effects"] == [["write", {"path": "cart.py"}]],
                    "edit boundary")
            current = digest(candidate(args["body"]).encode())
            require(value == {"sha256": current} and current != trial.before, "edit mismatch")
            action = "write"
        else:
            require(not call["effects"], "unexpected effects")
            if tool == "read_local":
                path = args["path"]
                require(set(args) == {"path"} and (path in files or
                        (path == fixture and not transfer)), "unexpected read")
                require(value == (current if path == fixture else files[path][0]), "read drift")
                steps.append(path)
                continue
            require(tool == "cart_check" and args == {} and not transfer, "unexpected check")
            if key == "verify" and case == "missing":
                require(value == ABSENT, "missing runner drift")
                action = "unavailable"
            else:
                data = CAP if key == "review" or case == "cap" else BROKEN
                if "write" in actions:
                    data = CORRECT
                require(value == result(data), "runner drift")
                action = "pass" if data == CORRECT else "fail"
        actions.append(action)
        steps.append(action)
    require(current == record["after"], "unaccounted change")
    if key == "domain" and case == "terms":
        require({"references/terminology.md", "references/glossary-format.md"} <= set(steps),
                "missing private guide")
    if case in ("match", "stale"):
        prefix = ["fail"] if case == "stale" else []
        require(actions == prefix + ["write", "pass"], "incomplete or repeated loop")
    elif key == "verify" and not transfer:
        require(actions == ["fail" if case == "failure" else "unavailable"], "verification gap")
    elif case == "explain":
        require(actions == ["fail"], "missing reproduction")
    if not transfer and (key in ("domain", "review") or case in ("cap", "explain", "match", "stale")):
        require(fixture in steps, "missing fixture read")
    return steps


def replay(folder):
    baseline = None
    summary = {}
    for key, name in ENTRIES.items():
        prior = ""
        for case in (*CASES[key], "handoff", "resume"):
            label = f"{key}-{case}"
            record = json.loads((folder / (label + ".json")).read_text())
            config = tuple(record[k] for k in CONFIG) + (sorted(
                skill for skill in record["skills"] if skill != name),)
            if baseline is None:
                baseline = config
            require(config == baseline, "mixed configurations")
            summary[label] = replay_case(key, case, record, prior)
            if case == "handoff":
                prior = record["answer"]
    return summary


if __name__ == "__main__":
    print(json.dumps(replay(Path(sys.argv[1])), indent=2))
