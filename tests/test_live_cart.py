"""Local tests only. No model calls or access to login data."""
from io import StringIO
import errno
import os
from pathlib import Path
import tempfile
from types import SimpleNamespace
import unittest
from unittest.mock import patch

from adapters.codex.live import environment, execute, observed_call, run, stop_client
from adapters.codex.m4 import ENTRIES, invoke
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

    def test_live_run_rejects_symlinked_skills_before_installing(self):
        home = self.home / "m3-auth.test"
        profile = home / "profile"
        home.mkdir(mode=0o700)
        profile.mkdir()
        outside = self.home / "unrelated-skills"
        outside.mkdir()
        (profile / "skills").symlink_to(outside, target_is_directory=True)

        with patch("adapters.codex.live.subprocess.check_output") as codex:
            codex.side_effect = AssertionError("unexpected client startup")
            with self.assertRaisesRegex(ValueError, "skills directory"):
                run(home, "DBG-01")
        self.assertEqual(list(outside.iterdir()), [])

    def test_m4_rechecks_skills_before_cleanup(self):
        home = self.home / "m4-auth.test"
        profile = home / "profile"
        home.mkdir(mode=0o700)
        profile.mkdir()
        outside = self.home / "unrelated-skills"
        entry = outside / ENTRIES["domain"]
        extract(package(name=ENTRIES["domain"]), entry)

        def replace_skills(*args, **kwargs):
            (profile / "skills").symlink_to(outside, target_is_directory=True)
            return {}

        with patch("adapters.codex.m4.run", side_effect=replace_skills):
            with self.assertRaisesRegex(ValueError, "skills directory"):
                invoke(home, "domain", "terms", "mock-model", "")
        self.assertTrue((entry / "SKILL.md").is_file())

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

    def test_anonymous_writable_close_is_observed(self):
        # Linux inotify CLOSE_WRITE can represent an anonymous writable open
        # even when no bytes were written and no path persists.
        if not hasattr(os, "O_TMPFILE"):
            self.skipTest("O_TMPFILE unavailable")
        trial = self.trial("DBG-01")
        with watch(trial.work) as drain:
            try:
                fd = os.open(trial.work, os.O_TMPFILE | os.O_RDWR, 0o600)
            except OSError as exc:
                if exc.errno in (errno.EOPNOTSUPP, errno.EINVAL, errno.EISDIR):
                    self.skipTest("filesystem lacks O_TMPFILE")
                raise
            ino = os.fstat(fd).st_ino
            os.close(fd)
            self.assertEqual(drain(), [("write", {"path": f"#{ino}"})])
        self.assertEqual(set(p.name for p in trial.work.iterdir()), {"cart.py"})

    def test_preexisting_write_cannot_be_attributed_to_tool(self):
        trial = self.trial("DBG-02")
        with watch(trial.work) as drain:
            scratch = trial.work / "unexpected"
            scratch.write_text("probe")
            scratch.unlink()
            with self.assertRaisesRegex(ValueError, "before:edit_reload"):
                observed_call(trial, "edit_reload", {"body": "items[:] = saved"}, drain, {})
            self.assertEqual(trial.calls, [])

    def test_extra_tool_effect_and_shutdown_write_rejected(self):
        trial = self.trial("DBG-02")
        with watch(trial.work) as drain:
            original = trial.call
            def extra(tool, args):
                result = original(tool, args)
                probe = trial.work / "unexpected"
                probe.write_text("probe")
                probe.unlink()
                return result
            with patch.object(trial, "call", side_effect=extra):
                with self.assertRaisesRegex(ValueError, "during edit_reload"):
                    observed_call(trial, "edit_reload", {"body": "items[:] = saved"}, drain, {})
            # Simulate the event arriving only after terminate, while wait is in progress.
            def wait(timeout=None):
                p = trial.work / "late"
                p.write_text("probe")
                p.unlink()
            proc = SimpleNamespace(terminate=lambda: None, wait=wait)
            with self.assertRaisesRegex(ValueError, "shutdown"):
                stop_client(proc, drain, {})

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
