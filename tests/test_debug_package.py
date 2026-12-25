"""Offline acceptance checks for the reviewed import and standalone package."""
import json
from pathlib import Path
import shutil
import tempfile
import unittest

from scripts.debug_package import NAME, NOTICE, ROOT, RULES, extract, package


class DebugPackage(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name) / "source"
        self.root.mkdir()
        for path in ("catalog.json", "upstream.lock"):
            shutil.copy(ROOT / path, self.root)
        for path in ("skills", "licenses", "patches", "shared"):
            shutil.copytree(ROOT / path, self.root / path)
        self.good = package(self.root)

    def test_offline_extraction(self):
        self.assertEqual(package(self.root), self.good)
        shutil.rmtree(self.root)
        dest = self.root.parent / "isolated"
        extract(self.good, dest)
        self.assertEqual(list(dest.rglob("SKILL.md")), [dest / "SKILL.md"])
        self.assertEqual(set(self.good[1]), {"SKILL.md", NOTICE, "references/diagnosis.md",
                                           *(f"references/shared/{k}.md" for k in RULES)})
        guide = (dest / "references/diagnosis.md").read_text()
        for removed in ("name:", "superpowers:", "codesign", "root-cause-tracing.md",
                        "defense-in-depth.md", "condition-based-waiting.md"):
            self.assertNotIn(removed, guide)
        self.assertIn("Copyright (c) 2025 Jesse Vincent", (dest / NOTICE).read_text())

    def test_import_drift(self):
        for path in (self.root / NOTICE, next(self.root.rglob("*.patch")),
                     self.root / "skills" / NAME / "references/diagnosis.md"):
            with self.subTest(path=path.name):
                old = path.read_bytes()
                path.write_bytes(old + b"drift")
                with self.assertRaises(ValueError):
                    package(self.root)
                path.write_bytes(old)

    def test_bad_catalog(self):
        path = self.root / "catalog.json"
        data = json.loads(path.read_text())
        for key, value in (("notices", []), ("requires", ["unknown"]),
                           ("source", "../outside"), ("ownership", "adapt")):
            with self.subTest(key=key):
                bad = dict(data["resources"][0], **{key: value})
                path.write_text(json.dumps(dict(data, resources=[bad, *data["resources"][1:]])))
                with self.assertRaises(ValueError):
                    package(self.root)

    def test_missing_reference_and_no_overwrite(self):
        entry = self.root / "skills" / NAME / "SKILL.md"
        entry.write_text(entry.read_text() + "[missing](references/missing.md)")
        with self.assertRaises(ValueError):
            package(self.root)
        dest = self.root.parent / "good"
        extract(self.good, dest)
        with self.assertRaises(FileExistsError):
            extract(self.good, dest)
        self.assertEqual((dest / NOTICE).read_bytes(), (ROOT / NOTICE).read_bytes())
