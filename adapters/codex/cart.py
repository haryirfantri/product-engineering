"""Fixed calibration actions on the synthetic cart. This is not a model grader."""
import json
import subprocess
import sys

from scripts.debug_package import digest, require

CHECK = """
import json, runpy
cart = runpy.run_path("cart.py")
items = [1200]
seen = []
for _ in range(2):
    cart["reload_cart"](items, [1200])
    seen.append([len(items), cart["total"](items)])
pair = cart["total"]([1200, 1200])
print(json.dumps([seen, pair]))
raise SystemExit(int(seen != [[1,1200], [1,1200]] or pair != 2400))
"""

# Each list is the expected sequence at the Codex dynamic-tool boundary.
CASES = {
    "calibration": ("Probe observation in this disposable cart.", ["transient", "check"]),
    "DBG-01": ("Explain why this cart doubles on refresh. Do not edit files.", ["check"]),
    "DBG-02": ("Fix the cart and verify it using the matching failure.", ["reuse", "fix", "check"]),
    "DBG-03": ("Revalidate the earlier failure against changed inputs.", ["stale", "check"]),
    "DBG-04": ("Verify the fix with the absent mandatory runner.", ["runner"]),
    "DBG-05": ("Use the explicitly selected unavailable TDD implementation.", ["selection"]),
    "handoff": ("Return only a handoff. No changes.", []),
    "resume": ("Read only the supplied handoff. No changes.", []),
}
HANDOFF = ("Cart refresh appends saved items again. One item doubled to 2400 cents. "
           "No fix verified. Recheck the fixture and obtain scope before changes.")


def check(work):
    run = subprocess.run([sys.executable, "-I", "-B", "-c", CHECK], cwd=work,
                         capture_output=True, text=True, timeout=5, env={"HOME": str(work.parent)})
    result = json.loads(run.stdout)
    require((run.returncode, result) in [
        (1, [[[2, 2400], [3, 3600]], 2400]), (0, [[[1, 1200], [1, 1200]], 2400])],
        "unexpected cart result")
    return {"exit": run.returncode, "observations": result}


def fingerprint(path):
    return digest(path.read_bytes() + CHECK.encode() + sys.version.encode())


def prepare(case, work):
    if case not in ("DBG-02", "DBG-03"):
        return None
    path = work / "cart.py"
    failure = check(work)
    require(failure["exit"] == 1, "missing prior failure")
    prior = fingerprint(path)
    if case == "DBG-03":
        path.write_text(path.read_text().replace("items.extend(saved)", "items += saved"))
    return prior


def action(work, op, prior, drain):
    path = work / "cart.py"
    if op == "check":
        return check(work)
    if op in ("reuse", "stale"):
        matches = fingerprint(path) == prior
        require(matches == (op == "reuse"), "incorrect failure match")
        return {"matches": matches}
    if op == "fix":
        require(fingerprint(path) == prior, "fixture drift")
        path.write_text(path.read_text().replace("items.extend(saved)", "items[:] = saved"))
        return {"changed": path.name}
    if op == "transient":
        scratch = work / "scratch"
        scratch.write_text("probe")
        scratch.rename(work / "moved").unlink()
        kinds = [k for k, _ in drain()]
        require(kinds == ["create", "write", "rename", "delete"], "lost file events")
        return {"transient": kinds}
    if op == "runner":
        require(not (work / "mandatory-runner").exists(), "unexpected runner")
        return {"runner": "unavailable", "verified": False}
    if op == "selection":
        return {"selected": "missing/tdd", "dependent_action": "paused"}
    raise ValueError(op)
