"""Local tests only. No model calls or access to login data."""
from io import StringIO
from pathlib import Path
import tempfile
from types import SimpleNamespace
import unittest
from unittest.mock import patch

from adapters.codex.live import environment, execute
from adapters.codex.trials import Trial, candidate, tools
from scripts.debug_package import NAME, extract, package
from scripts.file_probe import watch


class LiveCart(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.home = Path(tmp.name)
        self.entry = self.home / NAME
        self.bundle = package()
        extract(self.bundle, self.entry)

    def trial(self, case):
        work = self.home / case
        work.mkdir()
        return Trial(case, work, self.entry, self.bundle[1])

    def test_no_auth_fallback(self):
        with patch.dict("os.environ", {"OPENAI_API_KEY": "marker", "CODEX_HOME": "/unexpected"}):
            env = environment(self.home, self.home / "profile")
            self.assertNotIn("OPENAI_API_KEY", env)
            self.assertEqual(env["CODEX_HOME"], str(self.home / "profile"))
            self.assertEqual(env["TMPDIR"], str(self.home))
        for account in (None, {"type": "apiKey"}):
            with patch("adapters.codex.live.rpc", side_effect=[{}, None, {"account": account}]) as rpc:
                with self.assertRaisesRegex(ValueError, "sign-in"):
                    execute(SimpleNamespace(stdin=StringIO()), None, {}, None, None)
                self.assertEqual(rpc.call_count, 3)

    def test_read_boundary_and_scope(self):
        trial = self.trial("DBG-01")
        self.assertIn("reload_cart", trial.call("read_local", {"path": "cart.py"}))
        with self.assertRaises(ValueError):
            trial.call("read_local", {"path": "../outside"})
        with self.assertRaises(ValueError):
            trial.call("edit_reload", {"body": "items.clear()"})
        with self.assertRaises(ValueError):
            trial.call("temporary_probe", {})
        with watch(trial.work) as drain:
            self.assertEqual(trial.call("cart_check", {})["exit"], 1)
            self.assertEqual(drain(), [])

    def test_model_supplied_body(self):
        trial = self.trial("DBG-02")
        with watch(trial.work) as drain:
            trial.call("edit_reload", {"body": "items.clear()\nitems.extend(saved)"})
            self.assertEqual(trial.call("cart_check", {})["exit"], 0)
            self.assertEqual(drain(), [("write", {"path": "cart.py"})])
        for invalid in ("import os", "open('file')", "while True: pass", "items.sort()"):
            with self.assertRaises(ValueError):
                candidate(invalid)

    def test_conditions_are_distinct(self):
        fresh = self.trial("DBG-02")
        stale = self.trial("DBG-03")
        self.assertNotEqual(fresh.before, stale.before)
        with patch("adapters.codex.trials.check") as runner:
            self.assertFalse(self.trial("DBG-04").call("cart_check", {})["executed"])
            runner.assert_not_called()
        self.assertNotIn("edit_reload", {s["name"] for s in tools("DBG-05", self.bundle[1])})
        with self.assertRaises(ValueError):
            self.trial("resume")
