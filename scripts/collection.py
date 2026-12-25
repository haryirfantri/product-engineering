"""Stage both forms from the same reviewed bytes. No installation or release."""
import argparse
import json
from pathlib import Path
from tempfile import TemporaryDirectory

from scripts.assemble import promote, require, verify
from scripts.debug_package import ROOT, digest, extract, imports, package, read


def build_collection(root=ROOT, output=None):
    rows = json.loads(read(root, "catalog.json"))["resources"]
    names = sorted(row["id"] for row in rows if row["kind"] == "entry")
    require(len(names) == 6, "expected six reviewed entries")
    if output is not None:
        require(output.name == "dist" and not output.is_symlink(), "use dedicated dist")
        require(not root.resolve().is_relative_to(output.resolve()), "source under output")
    manifests, archives = {}, {}
    with TemporaryDirectory(dir=output.parent if output else None, prefix=".stage-") as tmp:
        stage = Path(tmp) / "new"
        for name in names:
            bundle = package(root, name)
            archives[name] = digest(bundle[0])
            manifests[name] = bundle[1]
            for base in ("collection/skills", "standalone"):
                extract(bundle, stage / base / name)
        verify(stage, manifests)
        if output is not None:
            promote(stage, output)
    return {"archives": archives, "entries": manifests}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--superpowers", type=Path)
    parser.add_argument("--domain", type=Path)
    parser.add_argument("--stage", action="store_true", help="replace dedicated generated dist/")
    args = parser.parse_args()
    imports(ROOT, args.superpowers.resolve() if args.superpowers else None,
            args.domain.resolve() if args.domain else None)
    print(json.dumps(build_collection(output=ROOT / "dist" if args.stage else None),
                     sort_keys=True, indent=2))
