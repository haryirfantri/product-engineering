"""Linux inotify for a controlled, flat, disposable checkout only."""
from contextlib import contextmanager
import ctypes
import os
import struct


@contextmanager
def watch(root):
    libc = ctypes.CDLL(None, use_errno=True)
    fd = libc.inotify_init1(os.O_NONBLOCK | os.O_CLOEXEC)
    if fd < 0:
        raise OSError(ctypes.get_errno(), "inotify unavailable")
    try:
        # CLOSE_WRITE, MOVED_FROM, MOVED_TO, CREATE, DELETE
        if libc.inotify_add_watch(fd, os.fsencode(root), 0x3c8) < 0:
            raise OSError(ctypes.get_errno(), "cannot watch fixture")
        yield lambda: drain(fd)
    finally:
        os.close(fd)


def drain(fd):
    events = []
    moves = {}
    while True:
        try:
            data = os.read(fd, 65536)
        except BlockingIOError:
            break
        pos = 0
        while pos < len(data):
            _, mask, cookie, length = struct.unpack_from("iIII", data, pos)
            pos += 16
            name = os.fsdecode(data[pos:pos+length].split(b"\0")[0])
            pos += length
            if mask == 0x40:
                moves[cookie] = name
            elif mask == 0x80 and cookie in moves:
                events.append(("rename", {"source": moves.pop(cookie), "target": name}))
            elif mask in (0x100, 8, 0x200):
                events.append(({0x100: "create", 8: "write", 0x200: "delete"}[mask],
                               {"path": name}))
            else:
                raise RuntimeError("unexpected event or observer loss")
    if moves:
        raise RuntimeError("unpaired move")
    return events
