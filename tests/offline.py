"""Run fixture checks in a new Linux process with socket creation denied."""
import ctypes as c
import errno
import json
from pathlib import Path
import socket
import tempfile
import unittest


def deny_sockets():
    lib = c.CDLL("libseccomp.so.2")
    lib.seccomp_init.restype = c.c_void_p
    lib.seccomp_syscall_resolve_name.argtypes = [c.c_char_p]
    ctx = c.c_void_p(lib.seccomp_init(0x7fff0000))  # SCMP_ACT_ALLOW
    if not ctx:
        raise RuntimeError("cannot initialize seccomp")
    try:
        for syscall in (b"socket", b"connect"):
            nr = lib.seccomp_syscall_resolve_name(syscall)
            if nr < 0 or lib.seccomp_rule_add(ctx, 0x50000 | errno.EPERM, nr, 0):
                raise RuntimeError("cannot install socket rule")
        if lib.seccomp_load(ctx):
            raise RuntimeError("cannot enforce offline build")
    finally:
        lib.seccomp_release(ctx)
    try:
        socket.socket().close()
    except PermissionError:
        return
    raise RuntimeError("socket creation unexpectedly allowed")


if __name__ == "__main__":
    deny_sockets()
    from scripts.assemble import build
    from tests.fixtures.synthetic import generate

    suite = unittest.defaultTestLoader.loadTestsFromNames(["tests.test_assembly", "tests.test_debug_package", "tests.test_collection"])
    if not unittest.TextTestRunner(verbosity=2).run(suite).wasSuccessful():
        raise SystemExit(1)
    with tempfile.TemporaryDirectory() as tmp:
        src = Path(tmp) / "inputs"
        src.mkdir()
        manifest = build(src, generate(src), Path(tmp) / "dist")
        print(json.dumps(manifest, indent=2, sort_keys=True))
