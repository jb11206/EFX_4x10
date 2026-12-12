#!/usr/bin/env python3
"""Build the standalone replay candidate from already verified frozen input files."""

import hashlib
import json
import shutil
import sys
from pathlib import Path, PurePosixPath

MANIFEST_SHA256 = "7f918cf0269188d0844049319c919cfd33048fb80fddaa47e07ce3f8cfdcfa83"


def main():
    if len(sys.argv) != 4:
        raise SystemExit("Usage: python3 -I -S -B assemble-w71.py EXTRACTED_PRO071-COMPLETE FROZEN_INPUT_TREE NEW_BUNDLE")
    source, frozen, out = (Path(arg).resolve() for arg in sys.argv[1:])
    if out.exists() or out.is_relative_to(source) or out.is_relative_to(frozen):
        raise SystemExit("Bundle output must not exist or be inside an input.")
    scripts = Path(__file__).resolve().parent
    manifest = (source / "proof" / "prior-archives.json").read_bytes()
    if hashlib.sha256(manifest).hexdigest() != MANIFEST_SHA256:
        raise ValueError("The original input manifest has changed.")
    parts = {}
    for archive in json.loads(manifest)["archives"]:
        for item in archive["parts"]:
            rel = PurePosixPath(item["path"])
            if rel.is_absolute() or ".." in rel.parts or "\\" in item["path"]:
                raise ValueError("Unsafe input name.")
            path = frozen.joinpath(*rel.parts).resolve()
            if not path.is_relative_to(frozen):
                raise ValueError("Input leaves the frozen tree.")
            blob = path.read_bytes()
            sha = item["sha256"]
            if len(blob) != item["bytes"] or hashlib.sha256(blob).hexdigest() != sha:
                raise ValueError("Incorrect immutable input: " + sha)
            parts[sha] = blob
    if len(parts) != 48:
        raise ValueError("Expected 48 distinct immutable inputs.")
    (out / "case-proof").mkdir(parents=True, exist_ok=False)
    (out / "replay-data").mkdir()
    for directory in ("proof", "pro71-inputs"):
        shutil.copytree(source / directory, out / "case-proof" / directory)
    for sha, blob in sorted(parts.items()):
        (out / "replay-data" / sha).write_bytes(blob)
    shutil.copy2(scripts / "REPLAY-W71.py", out / "replay.py")
    shutil.copy2(scripts / "README-W71.md", out / "README.md")


if __name__ == "__main__":
    main()
