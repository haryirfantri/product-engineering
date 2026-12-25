"""Shared package validation and the M2 synthetic fixture builder."""
from hashlib import sha256
from pathlib import Path
from tempfile import TemporaryDirectory
import ctypes
import os
import tarfile
import re
import shutil
import stat


def require(condition, message):
    if not condition:
        raise ValueError(message)


def relative(value):
    parts = value.split("/")
    require(all(re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._-]*", p) for p in parts),
            f"unsafe path: {value}")
    return value


def inventory(root):
    files = {}
    for path in sorted(root.rglob("*")):
        require(not path.is_symlink(), f"symlink: {path}")
        if path.is_file():
            files[path.relative_to(root).as_posix()] = (
                sha256(path.read_bytes()).hexdigest(), f"{stat.S_IMODE(path.stat().st_mode):04o}")
    return files


def resolve(rows, *, reviewed=False):
    index = {}
    for row in rows:
        key = relative(row["id"])
        require("/" not in key and key.casefold() not in index, f"duplicate or invalid ID: {key}")
        require(key == key.casefold(), "IDs must be lower case")
        owners = {"local", "adapt", "adopt"} if reviewed else {"synthetic"}
        require(row["ownership"] in owners, "invalid ownership")
        require(row["kind"] in {"resource", "entry", "notice"}, "invalid kind")
        index[key] = row

    def closure(entry):
        visiting = set()
        seen = set()
        destinations = {}

        def visit(key):
            require(key in index, f"unknown resource: {key}")
            require(key not in visiting, f"cycle: {key}")
            if key in seen:
                return
            visiting.add(key)
            row = index[key]
            dest = relative(row["destination"])
            kind = row["kind"]
            if kind == "entry":
                require(key == entry and dest == "SKILL.md", "unexpected entry")
                if not reviewed:
                    require(row.get("notices"), "missing notice declaration")
            elif kind == "notice":
                valid = (dest in {"licenses/obra-superpowers/LICENSE", "licenses/mattpocock-skills/LICENSE"} if reviewed
                         else dest.startswith("licenses/") and dest.endswith(".txt"))
                require(valid, "invalid notice")
            else:
                require(dest.startswith("references/") and dest.endswith((".md", ".txt"))
                        and Path(dest).name.lower() != "skill.md", "invalid runtime resource")
            folded = dest.casefold()
            require(not any(old == folded or old.startswith(folded + "/")
                            or folded.startswith(old + "/") for old in destinations),
                    f"collision: {dest}")
            destinations[folded] = row
            for dep in row["requires"]:
                visit(dep)
            for dep in row.get("notices", []):
                require(index.get(dep, {}).get("kind") == "notice", "missing notice")
                visit(dep)
            visiting.remove(key)
            seen.add(key)

        visit(entry)
        return list(destinations.values())

    plans = {key: closure(key) for key, row in index.items() if row["kind"] == "entry"}
    expected = {
        "product-engineering", "domain-modeling", "test-driven-development",
        "systematic-debugging", "code-review-and-quality", "verification-before-completion"}
    require(set(plans) == expected, "unexpected pilot entries")
    return plans


def validate_reads(root, declared=None):
    # Fixture grammar only. Markdown links and READ operands are package-root relative.
    files = inventory(root)
    require([p for p in files if Path(p).name.lower() == "skill.md"] == ["SKILL.md"],
            "unexpected discovery set")
    for name in files:
        text = (root / name).read_text()
        targets = re.findall(r"\]\(([^)]*)\)", text) + re.findall(r"^READ (.*)$", text, re.M)
        for target in targets:
            if name.endswith(".md"):
                target = (Path(name).parent / relative(target)).as_posix()
            require(relative(target) in files, f"unresolved read: {name} -> {target}")
            if declared is not None:
                require(target in declared[name], f"undeclared read: {name} -> {target}")
            (root / target).read_bytes()


def verify(stage, expected):
    wanted = {f"{base}/{name}/{path}": meta
              for base in ("collection/skills", "standalone")
              for name, manifest in expected.items()
              for path, meta in manifest.items()}
    require(inventory(stage) == wanted, "extra, missing or stale file")
    for base in ("collection/skills", "standalone"):
        require({p.name for p in (stage / base).iterdir()} == set(expected), "entry mismatch")
        for name, manifest in expected.items():
            package = stage / base / name
            require(inventory(package) == manifest, f"stale: {name}")
            with TemporaryDirectory() as tmp:
                archive = Path(tmp) / "fixture.tar"
                isolated = Path(tmp) / "entry"
                with tarfile.open(archive, "w") as bundle:
                    for filename in sorted(manifest):
                        bundle.add(package / filename, arcname=filename, recursive=False)
                with tarfile.open(archive) as bundle:
                    bundle.extractall(isolated, filter="data")
                validate_reads(isolated)
                require(inventory(isolated) == manifest, "extraction changed contents")


def promote(stage, output):
    # Both paths share a filesystem. Never move the old tree out of place first.
    if not output.exists():
        stage.rename(output)
        return
    require(output.is_dir() and {p.name for p in output.iterdir()} ==
            {"standalone", "collection"}, "expected dedicated fixture output")
    exchange = ctypes.CDLL(None, use_errno=True).renameat2
    exchange.argtypes = [ctypes.c_int, ctypes.c_char_p, ctypes.c_int, ctypes.c_char_p,
                         ctypes.c_uint]
    # Linux AT_FDCWD and RENAME_EXCHANGE. The old tree now belongs to the temp root.
    if exchange(-100, os.fsencode(stage), -100, os.fsencode(output), 2):
        code = ctypes.get_errno()
        raise OSError(code, os.strerror(code))


def build(src, rows, output):
    """One writer, dedicated disposable output. Validate everything before promotion."""
    require(not output.is_symlink() and not src.is_symlink(), "symlink root")
    require(not src.resolve().is_relative_to(output.resolve())
            and not output.resolve().is_relative_to(src.resolve()), "overlapping roots")
    require(output.name == "dist", "dedicated output required")
    plans = resolve(rows)
    expected = {}
    with TemporaryDirectory(dir=output.parent, prefix=".stage-") as tmp:
        work = Path(tmp)
        stage = work / "new"
        for name, resources in plans.items():
            # Only exact fixture names are allowed, even if an extra source is present.
            folder = work / "assembled" / name
            for row in resources:
                filename = relative(row["source"])
                require(filename == row["id"] + ".txt", "fixture files only")
                source = src / filename
                require(source.is_file() and not source.is_symlink(), f"missing input: {filename}")
                dest = folder / row["destination"]
                dest.parent.mkdir(parents=True, exist_ok=True)
                data = source.read_bytes()
                if row["kind"] == "notice":
                    require(data.decode("utf-8-sig").strip(), f"empty notice: {filename}")
                dest.write_bytes(data)
                dest.chmod(0o644)
            paths = {r["id"]: r["destination"] for r in resources}
            declared = {r["destination"]: {paths[d] for d in r["requires"]} for r in resources}
            validate_reads(folder, declared)
            expected[name] = inventory(folder)
            for base in ("collection/skills", "standalone"):
                shutil.copytree(folder, stage / base / name)
        verify(stage, expected)
        promote(stage, output)
    return expected
