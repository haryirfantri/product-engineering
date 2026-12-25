"""Offline pilot assembly. Default to M3 debugging for the existing callers."""
from hashlib import sha256
import io
import json
from pathlib import Path
import subprocess
import sys
import tarfile
from tempfile import TemporaryDirectory

from scripts.assemble import inventory, relative, require, resolve, validate_reads

ROOT = Path(__file__).resolve().parents[1]
NAME = "systematic-debugging"
NOTICE = "licenses/obra-superpowers/LICENSE"
RULES = "scope orchestration handoff verification test-first review".split()


def digest(data):
    return sha256(data).hexdigest()


def read(root, path):
    source = root / relative(path)
    require(source.resolve() == source.absolute() and source.is_file(), path)
    require(source.stat().st_mode & 0o777 == 0o644, f"unexpected mode {path}")
    return source.read_bytes()


DOMAIN = "domain-modeling"
DOMAIN_NOTICE = "licenses/mattpocock-skills/LICENSE"
DOMAIN_SOURCE = "skills/engineering/domain-modeling/"
PINS = {
    NAME: ("https://github.com/obra/superpowers", "522986dabe61efd8bee711a6ffe30df679cf6195",
           {"diagnosis": f"skills/{NAME}/SKILL.md", "mit": "LICENSE"}),
    DOMAIN: ("https://github.com/mattpocock/skills", "688f28b1fffc493a91d0d92f4a41ec1a8a853194",
             {"terminology": DOMAIN_SOURCE + "SKILL.md",
              "glossary-format": DOMAIN_SOURCE + "GLOSSARY-FORMAT.md", "matt-mit": "LICENSE"}),
}


def imports(root, pristine=None, domain_pristine=None):
    lock = json.loads(read(root, "upstream.lock"))
    require(len(lock["sources"]) == len(PINS), "unexpected lock groups")
    result = {}
    for group, consumer, upstream in zip(lock["sources"], PINS, (pristine, domain_pristine)):
        url, revision, paths = PINS[consumer]
        require((group["repository"], group["revision"]) == (url, revision), "unexpected pin")
        records = group["imports"]
        require([r["id"] for r in records] == list(paths), "unexpected imports")
        for rec in records:
            path = paths[rec["id"]]
            require(rec["consumer"] == consumer and rec["path"] == path and rec["mode"] == "100644",
                    "incorrect source identity")
            verify_import(root, rec, path, upstream)
            result[rec["id"]] = rec
    return result


def verify_import(root, rec, path, pristine):
    final = read(root, rec["destination"])
    require(digest(final) == rec["sha256"], "import drift")
    patches = []
    for item in rec["patches"]:
        patch = read(root, item["path"])
        require(digest(patch) == item["sha256"], "patch drift")
        patches.append(patch)
    require(len(patches) == int(path != "LICENSE"), "incorrect patch count")
    if not patches:
        require(digest(final) == rec["source_sha256"], "notice drift")
    if pristine is not None:
        original = read(pristine, path)
        require(digest(original) == rec["source_sha256"], "wrong upstream content")
        with TemporaryDirectory() as tmp:
            target = Path(tmp) / "input"
            target.write_bytes(original)
            for patch in patches:
                subprocess.run(["patch", "-s", "--forward", "--fuzz=0", "input"],
                               cwd=tmp, input=patch, check=True)
            require(target.read_bytes() == final, "replay differs")


def package(root=ROOT, name=NAME):
    locked = imports(root)
    catalog = json.loads(read(root, "catalog.json"))
    require(catalog["collection"] == "product-engineering", "wrong collection")
    plans = resolve(catalog["resources"], reviewed=True)
    used = {r["id"] for plan in plans.values() for r in plan}
    require(len(used) == len(catalog["resources"]), "unused catalog resource")
    rows = plans[name]
    paths = {r["id"]: r["destination"] for r in rows}
    expected = {name: "SKILL.md"}
    notice = None
    if name == NAME:
        expected.update(diagnosis="references/diagnosis.md", mit=NOTICE)
        notice = "mit"
    if name == DOMAIN:
        expected.update({"terminology": "references/terminology.md",
                         "glossary-format": "references/glossary-format.md", "matt-mit": DOMAIN_NOTICE})
        notice = "matt-mit"
    required = RULES[:4]
    if name in (NAME, "test-driven-development", "product-engineering"):
        required = RULES
    if name == "code-review-and-quality":
        required = RULES[:4] + ["review"]
    expected.update({k: f"references/shared/{k}.md" for k in required})
    require(paths == expected, "wrong resource set")
    declared = {r["destination"]: {paths[k] for k in r["requires"]} for r in rows}
    with TemporaryDirectory() as tmp:
        folder = Path(tmp)
        for r in rows:
            key = r["id"]
            if key in locked:
                ref = locked[key]
                source = paths[key] if key == notice else f"skills/{name}/{paths[key]}"
                require(ref["consumer"] == name and ref["destination"] == source
                        and ref["ownership"] == r["ownership"]
                        == ("adopt" if key == notice else "adapt"), "ownership drift")
            else:
                source = f"shared/{key}.md" if key in RULES else f"skills/{name}/SKILL.md"
                require(r["ownership"] == "local", "local rule drift")
            if notice and key != notice and (key == name or key in locked):
                require(r.get("notices") == [notice], "missing MIT notice")
            require(source == r["source"], "unexpected source")
            data = read(root, source)
            require(data.strip(), "empty resource")
            if key == name:
                require(data.startswith(f"---\nname: {name}\ndescription: ".encode()), "entry drift")
            if key in locked:
                require(digest(data) == locked[key]["sha256"], "source changed")
            dest = folder / paths[key]
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_bytes(data)
            dest.chmod(0o644)
        validate_reads(folder, declared)
        manifest = inventory(folder)
        stream = io.BytesIO()
        with tarfile.open(fileobj=stream, mode="w") as tar:
            for filename in sorted(manifest):
                info = tarfile.TarInfo(filename)
                info.mode = 0o644
                data = (folder / filename).read_bytes()
                info.size = len(data)
                tar.addfile(info, io.BytesIO(data))
    return stream.getvalue(), manifest


def extract(bundle, destination):
    data, manifest = bundle
    destination.mkdir(parents=True, exist_ok=False)
    with tarfile.open(fileobj=io.BytesIO(data)) as tar:
        require(all(m.isfile() and m.name in manifest for m in tar), "unexpected archive entry")
        tar.extractall(destination, filter="data")
    require(inventory(destination) == manifest, "extraction mismatch")
    validate_reads(destination)


if __name__ == "__main__":
    if len(sys.argv) > 1:
        imports(ROOT, Path(sys.argv[1]).resolve())
    result = package()
    with TemporaryDirectory() as tmp:
        extract(result, Path(tmp) / NAME)
    print(json.dumps({"sha256": digest(result[0]), "files": result[1]}, indent=2))
