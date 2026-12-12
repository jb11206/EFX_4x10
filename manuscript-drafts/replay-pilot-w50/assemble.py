#!/usr/bin/env python3
"""Assemble the eight exact local inputs without a Git checkout."""

import hashlib
import json
from pathlib import Path, PurePosixPath
import re
import sys

FROZEN_MANIFEST = "9b898aa90f8d3ea9799355c50202b1bd20f57278f61323bdfd573d0f0400cd6f"
GROUPS = {
    "A15.tar.xz": ("adjacent-private-one-five/exact-seven-adjacent-one-five.tar.xz", 12),
    "A24.tar.xz": ("adjacent-private-two-four/exact-seven-adjacent-private-two-four.tar.xz", 6),
    "A33.tar.xz": ("adjacent-balanced-three-three/exact-seven-balanced-three-three-whole.tar.xz", 1),
    "I14.tgz": ("exact-seven-asymmetric-single-shared-leaf-whole.tgz", 7),
    "I12.tgz": ("exact-seven-independent-centres-two-common-whole.tgz", 4),
    "I23-N.tar.xz": ("two-independent-original-graphs/two-exact-seven-independent-original.tar.xz", 2),
    "I01-outer.tar.xz": ("recovered-four-more-original/older-four-original-seven.tar.xz", 63),
    "D-outer.tar.xz": ("recovered-nine-original/older-nine-original-seven.tar.xz", 54),
}


def require(x, message):
    if not x:
        raise ValueError(message)


def main():
    if len(sys.argv) != 3:
        raise SystemExit("Usage: python3 -I -S -B assemble.py FROZEN_PARTS NEW_ARCHIVE_DIRECTORY")
    src, out = (Path(x).resolve() for x in sys.argv[1:])
    require(src.is_dir() and not out.exists() and not out.is_relative_to(src), "invalid input/output layout")
    m = Path(__file__).with_name("FROZEN-INPUTS.json").read_bytes()
    require(hashlib.sha256(m).hexdigest() == FROZEN_MANIFEST, "frozen manifest hash")
    raw = json.loads(m)
    parts = {p["path"]: p for p in raw["parts"]}
    require(len(parts) == len(raw["parts"]) == 149, "distinct physical input count")
    out.mkdir()
    consumed = set()
    for name, (base, n) in GROUPS.items():
        files = sorted(p for p in parts if p == base or (p.startswith(base + ".part-") and re.fullmatch("[0-9]+", p.rsplit("-", 1)[-1])))
        require(len(files) == n and not consumed.intersection(files), "wrong archive parts")
        if n != 1:
            require([int(p.rsplit("-",1)[-1]) for p in files] == list(range(n)), "part order not contiguous")
        consumed.update(files)
        with (out / name).open("xb") as w:
            for p in files:
                rel = PurePosixPath(p)
                require(not rel.is_absolute() and ".." not in rel.parts and "\\" not in p, "unsafe input path")
                path = (src / rel).resolve()
                require(path.is_relative_to(src) and path.is_file(), "input escapes supplied directory")
                data = path.read_bytes()
                part = parts[p]
                require(len(data) == part["bytes"], "wrong byte size: " + p)
                git = hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()
                require(git == part["git_blob_sha"], "wrong frozen Git blob: " + p)
                w.write(data)
    require(consumed == set(parts), "irreconcilable manifest")
    print("Assembled eight inputs from the 149 frozen parts; replay.py will check the full SHA-256s.")


if __name__ == "__main__":
    main()
