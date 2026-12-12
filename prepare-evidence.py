#!/usr/bin/env python3
"""Verify and restore the packed EFX replay inputs. Does not run any proof."""
import argparse
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import re
import stat
import tempfile

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "evidence-data"
INDEX = DATA / "index.json"
PART = "replay-data-{0:03d}.part"
HEX = re.compile(r"[0-9a-f]{64}\Z")
BLOCK = 1024 * 1024


def need(predicate, message):
    if not predicate:
        raise ValueError(message)


def regular(path):
    s = path.lstat()
    need(stat.S_ISREG(s.st_mode), f"not a regular file: {path}")
    return s.st_size


def hash_file(path):
    h = hashlib.sha256()
    regular(path)
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(BLOCK), b""):
            h.update(chunk)
    return h.hexdigest()


def target(name):
    p = PurePosixPath(name)
    need(type(name) is str and p.as_posix() == name and not p.is_absolute()
         and all(part not in ("", ".", "..", ".git") for part in p.parts)
         and all(x not in name for x in ("\\", "\x00"))
         and p.parts[0] in ("manuscript-drafts", "worksheets", "01-funded-receipts-extension"),
         f"invalid evidence path: {name!r}")
    here = ROOT
    for component in p.parts[:-1]:
        here /= component
        if here.is_symlink() or here.exists():
            need(stat.S_ISDIR(here.lstat().st_mode), f"unsafe evidence directory: {here}")
    dst = ROOT.joinpath(*p.parts)
    if dst.is_symlink() or dst.exists():
        regular(dst)
    return dst


def restore(index, check_only):
    need(DATA.is_dir() and not DATA.is_symlink(), "invalid evidence directory")
    need(index["version"] == 1, "unsupported evidence format")
    part_size = index["part_size"]
    need(type(part_size) is int and 1 <= part_size <= 12_000_000, "invalid part size")
    parts, rows = index["parts"], index["objects"]
    need(bool(parts) and bool(rows), "empty evidence")
    expect = {"README.md", "index.json"}
    for i, p in enumerate(parts):
        name = PART.format(i + 1)
        size = p["size"]
        need(p["file"] == name and HEX.fullmatch(p["sha256"]) and
             (size == part_size if i != len(parts)-1 else 0 < size <= part_size), "invalid part metadata")
        expect.add(name)
        f = DATA / name
        need(regular(f) == size and hash_file(f) == p["sha256"], f"corrupt evidence part: {name}")
    need({p.name for p in DATA.iterdir()} == expect, "unexpected or missing directory entries")
    length = sum(x["size"] for x in parts)

    def sections(offset, size):
        while size:
            i, within = divmod(offset, part_size)
            n = min(size, parts[i]["size"] - within, BLOCK)
            need(n > 0, "bad evidence extent")
            with (DATA / parts[i]["file"]).open("rb") as f:
                f.seek(within)
                b = f.read(n)
            need(len(b) == n, "short evidence part")
            yield b
            offset += n
            size -= n

    seen = set()
    offset = 0
    prepared = []
    for row in rows:
        size, digest, paths = row["size"], row["sha256"], row["paths"]
        need(row["offset"] == offset and type(size) is int and size >= 0
             and offset + size <= length and HEX.fullmatch(digest) and paths, "invalid evidence object")
        h = hashlib.sha256()
        for b in sections(offset, size):
            h.update(b)
        need(h.hexdigest() == digest, f"packed object does not match: {paths[0][0]}")
        for name, mode in paths:
            need(name not in seen and mode in ("100644", "100755"), f"duplicate or invalid file: {name}")
            seen.add(name)
            f = target(name)
            if f.exists():
                need(regular(f) == size and hash_file(f) == digest
                     and f.stat().st_mode & 0o111 == (0o111 if mode == "100755" else 0),
                     f"existing file differs; not overwritten: {name}")
            else:
                prepared.append((row, name, mode))
        offset += size
    need(offset == length, "unused packed data")
    if check_only:
        print(f"Verified {len(parts)} parts and {len(seen)} listed inputs; no files written.")
        return

    for row, name, mode in prepared:
        f = target(name)
        f.parent.mkdir(parents=True, exist_ok=True)
        need(target(name) == f, f"destination changed: {name}")
        with tempfile.NamedTemporaryFile(prefix=".efx-input-", dir=f.parent, delete=False) as t:
            tmp = Path(t.name)
            try:
                h = hashlib.sha256()
                for b in sections(row["offset"], row["size"]):
                    h.update(b)
                    t.write(b)
                t.flush()
                need(h.hexdigest() == row["sha256"], f"evidence changed during restoration: {name}")
                os.chmod(tmp, 0o755 if mode == "100755" else 0o644)
                os.link(tmp, f)  # Atomic no-overwrite publication; the temp link is then removed.
            finally:
                tmp.unlink(missing_ok=True)
    print(f"Verified {len(parts)} parts and {len(seen)} inputs; restored {len(prepared)} files. No proof was run.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check-only", action="store_true", help="verify the parts and existing files without writing")
    a = parser.parse_args()
    regular(INDEX)
    restore(json.loads(INDEX.read_bytes()), a.check_only)


if __name__ == "__main__":
    main()
