#!/usr/bin/env python3
"""Reassemble the frozen W71 original archive and check every file before use."""
import hashlib
import json
from pathlib import Path, PurePosixPath
import sys
import tarfile

MANIFEST_SHA = "60d8052970cae110812fbcda25e86d51cd8e77f55972a6fde6b25c35af96cb7e"
ARCHIVE_SHA = "1880846c797ff887acef5db7f5ce30340720c2561e8796a6ed51d348c95ac615"
PRIOR_SHA = "7f918cf0269188d0844049319c919cfd33048fb80fddaa47e07ce3f8cfdcfa83"

def require(value, message):
    if not value:
        raise ValueError(message)

def sha(raw):
    return hashlib.sha256(raw).hexdigest()

def safe(name):
    p = PurePosixPath(name)
    require(not p.is_absolute() and ".." not in p.parts and "\\" not in name and p.parts and p.parts[0] == "pro071-complete", "unsafe archive path: " + name)
    return p

def main():
    if len(sys.argv) != 3:
        raise SystemExit("Usage: python3 -I -B -S prepare-w71.py ORIGINAL_DIRECTORY NEW_OUTPUT_DIRECTORY")
    require(sys.version_info >= (3, 12), "Python >= 3.12 required")
    src, out = (Path(a).resolve() for a in sys.argv[1:])
    require(not out.exists() and not out.is_relative_to(src), "output must be new and outside inputs")
    raw = (src / "ARCHIVE.json").read_bytes()
    require(sha(raw) == MANIFEST_SHA, "original manifest digest")
    m = json.loads(raw)
    require(m["worksheet"] == 71 and len(m["parts"]) == 37 and len(m["contents"]) == 660, "original manifest size")
    out.mkdir(parents=True)
    archive = out / "PRO71-ORIGINAL-COMPLETE.tgz"
    with archive.open("xb") as f:
        for i, p in enumerate(m["parts"], 1):
            require(p["name"] == f"PRO71-ORIGINAL-COMPLETE.tgz.part-{i:03d}", "wrong part name/order")
            raw = (src / p["name"]).read_bytes()
            require(len(raw) == p["bytes"] and sha(raw) == p["sha256"], "wrong archive part " + p["name"])
            f.write(raw)
    require(archive.stat().st_size == m["archive"]["bytes"] == 9637548, "archive size")
    with archive.open("rb") as f:
        require(hashlib.file_digest(f, "sha256").hexdigest() == m["archive"]["sha256"] == ARCHIVE_SHA, "archive digest")
    expected = {str(safe(p["path"])): p for p in m["contents"]}
    require(len(expected) == 660, "duplicate manifest path")
    seen = set()
    with tarfile.open(archive, "r:gz") as t:
        for member in t:
            path = safe(member.name)
            target = out.joinpath(*path.parts)
            if member.isdir():
                target.mkdir(parents=True, exist_ok=True)
                continue
            key = str(path)
            require(member.isfile() and key in expected and key not in seen, "unexpected archive member " + key)
            e = expected[key]
            require(member.size == e["bytes"], "member size " + key)
            with t.extractfile(member) as f:
                raw = f.read()
            require(len(raw) == e["bytes"] and sha(raw) == e["sha256"], "member digest " + key)
            target.parent.mkdir(parents=True, exist_ok=True)
            with target.open("xb") as f:
                f.write(raw)
            seen.add(key)
    require(seen == set(expected), "incomplete extracted manifest")
    prior = (out / "pro071-complete" / "proof" / "prior-archives.json").read_bytes()
    require(sha(prior) == PRIOR_SHA, "prior input manifest digest")
    parts = {}
    for archive in json.loads(prior)["archives"]:
        for item in archive["parts"]:
            path = item["path"]
            q = PurePosixPath(path)
            require(not q.is_absolute() and ".." not in q.parts and "\\" not in path, "unsafe prior path")
            require(path not in parts or parts[path] == item, "conflicting prior path")
            parts[path] = item
    require(len(parts) == 48, "expected 48 distinct prior parts")
    (out / "prior-inputs.json").write_text(json.dumps(list(parts.values()), sort_keys=True, indent=2) + "\n")
    print("PASS: all 37 W71 parts, archive digest, all 660 extracted file digests and original 48-part prior manifest.")
    print("W71_PRIOR_INPUTS_START")
    for name, item in sorted(parts.items()):
        print("W71_PRIOR_INPUT " + json.dumps(item, sort_keys=True, separators=(",", ":")))
    print("W71_PRIOR_INPUTS_END")
    print("INPUT INSPECTION ONLY — no mathematical replay result claimed.")

if __name__ == "__main__":
    main()
