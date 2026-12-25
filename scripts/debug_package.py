"""Build the one reviewed M3 standalone in a disposable location."""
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


def imports(root, pristine=None):
    lock = json.loads(read(root, "upstream.lock"))
    require(lock["repository"] == "https://github.com/obra/superpowers" and
            lock["revision"] == "522986dabe61efd8bee711a6ffe30df679cf6195", "unexpected pin")
    records = lock["imports"]
    require([r["id"] for r in records] == ["diagnosis", "mit"], "unexpected imports")
    for rec, path in zip(records, [f"skills/{NAME}/SKILL.md", "LICENSE"]):
        require(rec["consumer"] == NAME and rec["path"] == path and rec["mode"] == "100644",
                "incorrect source identity")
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
    return {r["id"]: r for r in records}


def package(root=ROOT):
    locked = imports(root)
    catalog = json.loads(read(root, "catalog.json"))
    require(catalog["collection"] == "product-engineering", "wrong collection")
    rows = resolve(catalog["resources"], debugging=True)[NAME]
    paths = {r["id"]: r["destination"] for r in rows}
    expected = {NAME: "SKILL.md", "diagnosis": "references/diagnosis.md", "mit": NOTICE}
    expected.update({k: f"references/shared/{k}.md" for k in RULES})
    require(paths == expected and len(catalog["resources"]) == len(paths), "wrong resource set")
    declared = {r["destination"]: {paths[k] for k in r["requires"]} for r in rows}
    with TemporaryDirectory() as tmp:
        folder = Path(tmp)
        for r in rows:
            key = r["id"]
            if key in locked:
                ref = locked[key]
                source = NOTICE if key == "mit" else f"skills/{NAME}/references/diagnosis.md"
                require(ref["destination"] == source and ref["ownership"] == r["ownership"]
                        == ("adopt" if key == "mit" else "adapt"), "ownership drift")
            else:
                source = f"shared/{key}.md" if key in RULES else f"skills/{NAME}/SKILL.md"
                require(r["ownership"] == "local", "local rule drift")
            if key in (NAME, "diagnosis"):
                require(r.get("notices") == ["mit"], "missing MIT notice")
            require(source == r["source"], "unexpected source")
            data = read(root, source)
            require(data.strip(), "empty resource")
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
            for name in sorted(manifest):
                info = tarfile.TarInfo(name)
                info.mode = 0o644
                data = (folder / name).read_bytes()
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
