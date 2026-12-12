#!/usr/bin/env python3
"""Replay the exact 138-book certificate for the nine-pair/two-active case."""

import hashlib
import json
import runpy
import sys
import tempfile
from pathlib import Path, PurePosixPath

MANIFEST_SHA256 = "7f918cf0269188d0844049319c919cfd33048fb80fddaa47e07ce3f8cfdcfa83"


def sha256(data):
    return hashlib.sha256(data).hexdigest()


def main():
    if len(sys.argv) != 2:
        raise SystemExit("Usage: python3 -I -S -B replay.py EMPTY_OUTPUT_DIRECTORY")
    base = Path(__file__).resolve().parent
    proof = base / "case-proof" / "proof"
    output = Path(sys.argv[1]).resolve()
    if output.is_relative_to(base) or (output.exists() and any(output.iterdir())):
        raise SystemExit("Use a new or empty output directory outside the bundle.")
    raw = (proof / "prior-archives.json").read_bytes()
    if sha256(raw) != MANIFEST_SHA256:
        raise ValueError("The original input manifest has changed.")
    parts = {}
    for archive in json.loads(raw)["archives"]:
        for item in archive["parts"]:
            path = item["path"]
            if path in parts and parts[path] != item:
                raise ValueError("Conflicting descriptions of the same input.")
            parts[path] = item
    if len(parts) != 48:
        raise ValueError("Expected 48 immutable input parts.")
    with tempfile.TemporaryDirectory(prefix="efx-nine-pair-inputs-") as scratch:
        inputs = Path(scratch)
        for path, item in sorted(parts.items()):
            rel = PurePosixPath(path)
            if rel.is_absolute() or ".." in rel.parts or "\\" in path:
                raise ValueError("Unsafe input name in the original manifest.")
            sha = item["sha256"]
            blob = (base / "replay-data" / sha).read_bytes()
            if len(blob) != item["bytes"] or sha256(blob) != sha:
                raise ValueError("Incorrect immutable input: " + sha)
            target = inputs.joinpath(*rel.parts)
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(blob)
        summary = runpy.run_path(str(proof / "check_complete.py"))["main"](inputs, output)
        if len(summary["covered_books"]) != 138 or summary["uncovered_books"]:
            raise ValueError("Original incidence atlas not fully covered.")


if __name__ == "__main__":
    main()
