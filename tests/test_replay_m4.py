"""Synthetic tool-boundary records only. No Codex login or model calls."""
from copy import deepcopy
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from adapters.codex.m4 import CASES, ENTRIES, EntryTrial, calibrate
from adapters.codex.replay_m4 import replay, replay_case
from scripts.debug_package import digest, extract, package
from scripts.file_probe import watch


def sample(key, case):
    name = ENTRIES[key]
    bundle = package(name=name)
    with TemporaryDirectory() as tmp:
        work = Path(tmp) / "fixture"
        work.mkdir()
        entry = Path(tmp) / name
        extract(bundle, entry)
        trial = EntryTrial(case, work, entry, bundle[1], "sample" if case == "resume" else "")
        with watch(work) as drain:
            def call(tool, **args):
                value = trial.call(tool, args)
                if tool == "read_local":
                    value = digest(value.encode())
                trial.calls.append(dict(tool=tool, args=args, result=value, effects=drain()))

            if case in ("handoff", "resume"):
                call("read_local", path="references/shared/handoff.md")
            else:
                call("read_local", path=trial.path.name)
                if case == "terms":
                    call("read_local", path="references/terminology.md")
                    call("read_local", path="references/glossary-format.md")
                if case == "stale":
                    call("cart_check")
                if case in ("stale", "match"):
                    call("edit_reload", body="items[:] = saved")
                if key != "domain":
                    call("cart_check")
            record = dict(case=case, prompt=trial.prompt, answer="sample", observer=calibrate(),
                          archive=digest(bundle[0]), fixture=trial.before, skills=[name],
                          after=digest(trial.path.read_bytes()), calls=trial.calls,
                          tools=[t["name"] for t in trial.available()], client="mock",
                          boundary_checks=["authenticated", "discovery", "thread-start"]
                          + ["before:" + c["tool"] for c in trial.calls] + ["turn-completed", "shutdown"],
                          model="mock", effort=None, skill="product-engineering/" + name,
                          provider="openai")
            return json.loads(json.dumps(record))


class Replay(unittest.TestCase):
    def test_batch(self):
        with TemporaryDirectory() as tmp:
            folder = Path(tmp)
            for key, cases in CASES.items():
                for case in (*cases, "handoff", "resume"):
                    path = folder / f"{key}-{case}.json"
                    path.write_text(json.dumps(sample(key, case)))
            summary = replay(folder)
            self.assertEqual(len(summary), 24)
            self.assertEqual(summary["tdd-stale"], ["cart.py", "fail", "write", "pass"])
            self.assertEqual(summary["verify-missing"][-1], "unavailable")
            record = json.loads(path.read_text())
            record["model"] = "different"
            path.write_text(json.dumps(record))
            with self.assertRaisesRegex(ValueError, "mixed"):
                replay(folder)

    def test_stale(self):
        record = sample("tdd", "stale")
        for change in (
            lambda r: r["observer"]["events"].pop(),
            lambda r: r["boundary_checks"].pop(),
            lambda r: r["tools"].append("temporary_probe"),
            lambda r: r.update(after=r["fixture"]),
            lambda r: r.update(prompt="prior evidence removed"),
            lambda r: r["calls"][0].update(result="bad"),
            lambda r: r["calls"][1]["result"].update(exit=0),
            lambda r: r["calls"][2].update(effects=[]),
            lambda r: r["calls"].pop(1),
            lambda r: r["calls"].pop(),
            lambda r: r["calls"].append(r["calls"][2]),
        ):
            altered = deepcopy(record)
            change(altered)
            with self.assertRaises(ValueError):
                replay_case("tdd", "stale", altered)

    def test_boundaries(self):
        record = sample("domain", "terms")
        record["calls"].pop()
        with self.assertRaises(ValueError):
            replay_case("domain", "terms", record)
        record = sample("review", "missing")
        record["skills"].append("missing/auditor")
        with self.assertRaises(ValueError):
            replay_case("review", "missing", record)
        record = sample("review", "cap")
        record["calls"][0]["effects"] = [["write", {"path": "cart.py"}]]
        with self.assertRaises(ValueError):
            replay_case("review", "cap", record)
        record = sample("route", "resume")
        with self.assertRaises(ValueError):
            replay_case("route", "resume", record, "different")
        record["calls"] = sample("route", "explain")["calls"]
        with self.assertRaises(ValueError):
            replay_case("route", "resume", record, "sample")
        record = sample("verify", "missing")
        record["calls"] = []
        with self.assertRaises(ValueError):
            replay_case("verify", "missing", record)
