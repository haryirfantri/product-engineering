import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from scripts.assemble import build, inventory, verify
from tests.fixtures.synthetic import generate, NAMES, COMMON


class Assembly(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.src = self.root / "inputs"
        self.src.mkdir()
        self.out = self.root / "dist"
        self.rows = generate(self.src)
        self.by_id = {r["id"]: r for r in self.rows}
        self.first = self.run_build()

    def run_build(self):
        return build(self.src, self.rows, self.out)

    def test_clean_builds_and_isolation(self):
        other = self.root / "second" / "dist"
        other.parent.mkdir()
        self.assertEqual(self.first, build(self.root / "clone", generate_in(self.root / "clone"), other))
        self.assertEqual(inventory(self.out), inventory(other))
        self.assertEqual(set(self.first), set(NAMES))
        for i, name in enumerate(NAMES):
            files = self.first[name]
            expected = set(COMMON)
            if i in (0, 2, 3):
                expected.add("test-first")
            if i in (0, 2, 3, 4):
                expected.add("review")
            targets = {"references/shared/" + key + ".md" for key in expected}
            if i == 3:
                targets.update({"references/helper.txt", "references/debug.md"})
            self.assertEqual(set(files), targets | {"SKILL.md", "licenses/fixture.txt"})
            self.assertTrue(all(mode == "0644" for digest, mode in files.values()))

    def test_impact(self):
        for key, indexes in [("handoff", range(6)), ("review", [0, 2, 3, 4]),
                             ("test-first", [0, 2, 3]), ("private", [3])]:
            path = self.src / (key + ".txt")
            data = path.read_bytes()
            path.write_bytes(data + b"changed\n")
            new = self.run_build()
            self.assertEqual({n for n in new if new[n] != self.first[n]},
                             {NAMES[i] for i in indexes})
            path.write_bytes(data)

    def reject(self):
        before = inventory(self.out)
        with self.assertRaises(ValueError):
            self.run_build()
        self.assertEqual(before, inventory(self.out))
        self.assertFalse(list(self.root.glob(".stage-*")))

    def test_empty_notice_cannot_replace_good_output(self):
        for data in ("", "  \n\t"):
            with self.subTest(data=data):
                (self.src / "notice.txt").write_text(data)
                self.reject()

    def test_invalid(self):
        for key, field, bad in [
                ("scope", "requires", ["unknown"]), (NAMES[0], "id", "rogue"), ("review", "requires", ["test-first"]),
                ("scope", "source", "../outside"), ("scope", "destination", "/etc/foo"),
                ("scope", "destination", "references/shared/../scope.md"),
                ("scope", "destination", "references/shared/REVIEW.md"),
                ("scope", "destination", "references/shared/review.md"),
                ("scope", "destination", "x/SKILL.md"), ("private", "source", "absent"),
                ("notice", "source", "absent"), ("notice", "kind", "resource"),
                ("private", "destination", "hooks/start.sh")]:
            with self.subTest(key=key, field=field, bad=bad):
                with patch.dict(self.by_id[key], {field: bad}):
                    self.reject()
        self.rows.append(self.rows[0])
        self.reject()

    def test_actual_reads_and_removal(self):
        helper = self.src / "helper.txt"
        helper.write_text("READ references/shared/scope.md\n")
        self.reject()  # Present via the entry, undeclared by the helper.
        helper.write_text("READ ../outside\n")
        self.reject()
        helper.write_text("READ references/debug.md\n")
        self.by_id["helper"]["requires"] = []
        self.reject()
        helper.write_text("No private read\n")
        new = self.run_build()
        self.assertNotIn("references/debug.md", new[NAMES[3]])
        self.assertFalse(list(self.out.rglob("debug.md")))

    def test_unrelated_inputs(self):
        for file in ["secret.env", "SKILL.md", "trace.json", "patch.diff"]:
            (self.src / file).write_text("excluded")
        self.by_id[NAMES[0]].update(consult=["absent"], capabilities=["unavailable"])
        self.assertEqual(self.first, self.run_build())
        (self.src / "scope.txt").unlink()
        (self.src / "scope.txt").symlink_to(self.src / "review.txt")
        self.reject()

    def test_promotion_failure(self):
        before = inventory(self.out)
        (self.src / "scope.txt").write_text("new data")
        with patch("scripts.assemble.ctypes.CDLL") as lib:
            lib.return_value.renameat2.return_value = -1
            with self.assertRaises(OSError):
                self.run_build()
        self.assertEqual(inventory(self.out), before)
        self.assertFalse(list(self.root.glob(".stage-*")))

    def test_missing_entry_and_extra_file(self):
        removed = self.rows.pop()
        self.reject()
        self.rows.append(removed)

        def inject(stage, expected):
            (stage / "hooks.json").write_text("unexpected")
            verify(stage, expected)
        with patch("scripts.assemble.verify", side_effect=inject):
            self.reject()

    def test_stale_stage(self):
        def corrupt(stage, expected):
            (stage / "standalone" / NAMES[3] / "SKILL.md").write_text("stale")
            verify(stage, expected)
        with patch("scripts.assemble.verify", side_effect=corrupt):
            self.reject()


def generate_in(path):
    path.mkdir()
    return generate(path)
