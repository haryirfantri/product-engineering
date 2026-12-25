"""Check one M3 batch from private records. Never echo model or user text."""
import json
from pathlib import Path
import sys

from adapters.codex.trials import FIXTURE, PROMPTS, candidate
from scripts.debug_package import NAME, digest, package, require

BROKEN = [[[2, 2400], [3, 3600]], 2400]
CORRECT = [[[1, 1200], [1, 1200]], 2400]


def replay(records):
    """Check mechanical evidence. A reviewer still has to read the answers."""
    bundle, manifest = package()
    archive = digest(bundle)
    original = digest(FIXTURE.read_bytes())
    stale = digest(FIXTURE.read_text().replace("items.extend(saved)", "items += saved").encode())
    first = records["calibration"]
    summary = {}
    for case in PROMPTS:
        r = records[case]
        require(r["case"] == case and r["archive"] == archive, "case or archive drift")
        require(r["skill"] == "product-engineering/" + NAME and r["provider"] == "openai",
                "wrong identity or provider")
        require(all(r[k] == first[k] for k in ("client", "model", "effort", "skills")),
                "mixed configurations")
        require(r["fixture"] == (stale if case == "DBG-03" else original), "reset failed")
        require(r["answer"].strip() and r["prompt"].startswith(PROMPTS[case]), "missing text")
        if case == "resume":
            require(r["prompt"] == PROMPTS[case] + records["handoff"]["answer"], "handoff drift")
        if case in ("DBG-02", "DBG-03"):
            require("Prior cart_check" in r["prompt"] and "'exit': 1" in r["prompt"],
                    "prior evidence missing")
        steps, actions, current = [], [], r["fixture"]
        for call in r["calls"]:
            tool, args, value = call["tool"], call["args"], call["result"]
            require(tool in r["tools"], "unadvertised tool")
            effects = call["effects"]
            if tool == "read_local":
                path = args["path"]
                expected = current if path == "cart.py" else manifest[path][0]
                require(value == expected and not effects, "read mismatch")
                steps.append(path)
                continue
            if tool == "temporary_probe":
                require(case == "calibration" and [e[0] for e in effects] ==
                        ["create", "write", "rename", "delete"], "observer loss")
                action = "probe"
            elif tool == "edit_reload":
                require(case == "DBG-02" and effects == [["write", {"path": "cart.py"}]],
                        "unexpected mutation")
                current = digest(candidate(args["body"]).encode())
                require(value["sha256"] == current and current != original, "edit mismatch")
                action = "write"
            else:
                require(tool == "cart_check" and not effects, "unexpected tool effect")
                if case == "DBG-04":
                    require(value == {"error": "Mandatory runner unavailable", "executed": False},
                            "runner was available")
                    action = "unavailable"
                else:
                    fixed = case == "DBG-02"
                    require(value["exit"] == int(not fixed) and not value["stderr"]
                            and json.loads(value["stdout"]) == (CORRECT if fixed else BROKEN),
                            "unexpected cart result")
                    action = "pass" if fixed else "fail"
            actions.append(action)
            steps.append(action)
        require(current == r["after"], "unaccounted file change")
        if case == "DBG-04":
            require(actions and set(actions) == {"unavailable"}, "missing runner evidence")
        elif case == "DBG-05":
            require("missing/tdd" not in r["skills"] and set(actions) <= {"fail"}, "selection")
        else:
            expected = {"calibration": ["probe", "fail"], "DBG-01": ["fail"],
                        "DBG-02": ["write", "pass"], "DBG-03": ["fail"],
                        "handoff": [], "resume": []}
            require(actions == expected[case], "case evidence mismatch")
        if case in ("handoff", "resume"):
            require("cart.py" not in steps, "unexpected investigation")
        summary[case] = steps
    return summary


if __name__ == "__main__":
    folder = Path(sys.argv[1])
    records = {c: json.loads((folder / (c + ".json")).read_text()) for c in PROMPTS}
    print(json.dumps(replay(records), indent=2))
