"""Impact and recovery on actual maintained sources copied into isolated directories."""
import json
from pathlib import Path
import shutil
import tempfile
import unittest

from scripts.assemble import inventory
from scripts.collection import build_collection
from scripts.debug_package import DOMAIN, DOMAIN_NOTICE, NAME, NOTICE, ROOT, RULES, digest

ROUTER = "product-engineering"
TDD = "test-driven-development"
REVIEW = "code-review-and-quality"
VERIFY = "verification-before-completion"
ALL = {NAME, ROUTER, TDD, REVIEW, VERIFY, DOMAIN}


class Collection(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name) / "source"
        self.root.mkdir()
        self.out = self.root / "dist"
        for folder in ("skills", "shared", "licenses", "patches"):
            shutil.copytree(ROOT / folder, self.root / folder)
        for name in ("catalog.json", "upstream.lock"):
            shutil.copy(ROOT / name, self.root / name)
        self.base = build_collection(self.root, self.out)

    def test_reproducible_and_exact(self):
        self.assertEqual(self.base, build_collection(ROOT))
        self.assertEqual(set(self.base["entries"]), ALL)
        self.assertEqual(self.base["archives"][NAME],
                         "803f8490f432aad83084d013310a741610c3c75a49f7d2004264b70274978764")
        for name in ALL:
            files = {"SKILL.md"} | {"references/shared/" + k + ".md" for k in RULES[:4]}
            if name in (NAME, TDD, ROUTER, REVIEW):
                files.add("references/shared/review.md")
            if name in (NAME, TDD, ROUTER):
                files.add("references/shared/test-first.md")
            if name == NAME:
                files.update([NOTICE, "references/diagnosis.md"])
            if name == DOMAIN:
                files.update([DOMAIN_NOTICE, "references/terminology.md", "references/glossary-format.md"])
            manifest = self.base["entries"][name]
            self.assertEqual(set(manifest), files)
            for base in ("collection/skills", "standalone"):
                self.assertEqual(inventory(self.out / base / name), manifest)

    def test_shared_impact(self):
        lock = (self.root / "upstream.lock").read_bytes()
        for rule, consumers in [("handoff", ALL), ("review", {TDD, NAME, ROUTER, REVIEW}),
                                ("test-first", {TDD, NAME, ROUTER})]:
            path = self.root / "shared" / (rule + ".md")
            original = path.read_bytes()
            path.write_bytes(original + b"Test-only variation.\n")
            self.check_impact(consumers)
            path.write_bytes(original)
            self.assertEqual((self.root / "upstream.lock").read_bytes(), lock)

    def check_impact(self, consumers):
        changed = build_collection(self.root, self.out)
        self.assertEqual({k for k in ALL if changed["archives"][k] != self.base["archives"][k]},
                         consumers)

    def test_private_impact(self):
        # Vary a reviewed local adaptation in a disposable copy only. Keep the source pin fixed.
        lock = self.root / "upstream.lock"
        data = json.loads(lock.read_text())
        record = data["sources"][0]["imports"][0]
        change = record["patches"][0]
        for rec, key in [(record, "destination"), (change, "path")]:
            path = self.root / rec[key]
            original = path.read_bytes()
            updated = original.replace(b"Diagnose the first divergence", b"Locate the first divergence")
            self.assertNotEqual(original, updated)
            path.write_bytes(updated)
            rec["sha256"] = digest(updated)
        lock.write_text(json.dumps(data))
        self.check_impact({NAME})

    def test_removal_and_recovery(self):
        good = inventory(self.out)
        for relative in [DOMAIN_NOTICE, "shared/handoff.md", "skills/domain-modeling/references/glossary-format.md"]:
            path = self.root / relative
            data = path.read_bytes()
            path.unlink()
            with self.assertRaises(ValueError):
                build_collection(self.root, self.out)
            self.assertEqual(inventory(self.out), good)
            path.write_bytes(data)
            path.chmod(0o644)
        # A stale copy from an earlier generation cannot survive a full rebuild.
        for base in ("standalone", "collection/skills"):
            (self.out / base / DOMAIN / "obsolete.md").write_text("stale")
        build_collection(self.root, self.out)
        self.assertEqual(inventory(self.out), good)

    def test_no_undeclared_reference(self):
        catalog = self.root / "catalog.json"
        data = json.loads(catalog.read_text())
        next(r for r in data["resources"] if r["id"] == "terminology")["requires"] = []
        catalog.write_text(json.dumps(data))
        with self.assertRaisesRegex(ValueError, "undeclared read"):
            build_collection(self.root)
