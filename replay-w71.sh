#!/usr/bin/env bash
# W71 full original finite leaf at its stated mathematical interfaces only.
set -euo pipefail
if [ "$#" -ne 1 ]; then echo "Usage: bash replay-w71.sh NEW_OUTPUT_DIRECTORY" >&2; exit 2; fi
root="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd -P)"
out="$(realpath -m -- "$1")"
case "$out/" in "$root/"*) echo "Output must be outside the bundle" >&2; exit 2;; esac
if [ -e "$out" ]; then echo "Output must not exist" >&2; exit 2; fi
py="$(command -v python3)"
"$py" -I -B -S -c 'import sys; assert sys.version_info >= (3,12)'
mkdir -- "$out"
"$py" --version > "$out/python-version.txt"
src="$root/manuscript-drafts/replay-pilot-w71"
env -i PATH=/usr/bin:/bin LC_ALL=C "$py" -I -B -S "$src/prepare-w71.py" "$root/01-funded-receipts-extension/pro-prompts/pro-prompt-071" "$out/original" > "$out/prepare.log"
env -i PATH=/usr/bin:/bin LC_ALL=C "$py" -I -B -S - "$src" "$out" <<'PY'
import hashlib
import json
from pathlib import Path, PurePosixPath
import sys

src, out = map(Path, sys.argv[1:])
parts = json.loads((out / "original" / "prior-inputs.json").read_text())
if len(parts) != 48 or len({p["sha256"] for p in parts}) != 48:
    raise ValueError("wrong prior input set")
for part in parts:
    path = PurePosixPath(part["path"])
    if path.is_absolute() or ".." in path.parts or "\\" in str(path):
        raise ValueError("unsafe projected path")
    raw = (src / "replay-data" / part["sha256"]).read_bytes()
    if len(raw) != part["bytes"] or hashlib.sha256(raw).hexdigest() != part["sha256"]:
        raise ValueError("wrong frozen prior input " + str(path))
    if hashlib.sha1(b"blob " + str(len(raw)).encode() + b"\0" + raw).hexdigest() != part["git_blob_sha"]:
        raise ValueError("wrong original Git blob " + str(path))
    target = out / "frozen" / path
    target.parent.mkdir(parents=True, exist_ok=True)
    with target.open("xb") as f:
        f.write(raw)
print("PASS: all 48 immutable prior files match length, SHA-256 and Git blob identity.")
PY
env -i PATH=/usr/bin:/bin LC_ALL=C "$py" -I -B -S "$src/ASSEMBLE-W71.py" "$out/original/pro071-complete" "$out/frozen" "$out/reader"
env -i PATH=/usr/bin:/bin LC_ALL=C "$py" -I -B -S - "$src/W71-BUNDLE.SHA256SUMS" "$out/reader" <<'PY'
import hashlib
from pathlib import Path, PurePosixPath
import sys
manifest, root = map(Path, sys.argv[1:])
raw = manifest.read_bytes()
if hashlib.sha256(raw).hexdigest() != "49b05b41a51db63fc0b5648cab26a52969588cc06c36a6a9aecc5b1769995dfc":
    raise ValueError("wrong frozen reader manifest")
expected = {}
for line in raw.decode("utf-8").splitlines():
    digest, name = line.split("  ", 1)
    path = PurePosixPath(name)
    if path.is_absolute() or ".." in path.parts or "\\" in name or str(path) in expected:
        raise ValueError("unsafe or repeated manifest path")
    expected[str(path)] = digest
if len(expected) != 697:
    raise ValueError("wrong original reader manifest size")
actual = {str(p.relative_to(root)): p for p in root.rglob("*") if p.is_file()}
if set(actual) != set(expected):
    raise ValueError("reader bundle path set mismatch")
for name, p in actual.items():
    if p.is_symlink() or hashlib.sha256(p.read_bytes()).hexdigest() != expected[name]:
        raise ValueError("reader bundle digest mismatch " + name)
print("PASS: all 697 assembled reader files equal the original frozen bundle.")
PY
env -i PATH=/usr/bin:/bin LC_ALL=C HOME="$out" TMPDIR=/tmp "$py" -I -B -S "$out/reader/replay.py" "$out/results" | tee "$out/replay.stdout.log"
cmp -- "$src/W71-CLEAN-SUMMARY.json" "$out/results/replay-logs/complete-summary.json"
echo "PASS: W71 complete original 138-book numerical leaf, at its stated source interfaces only. Unrestricted theorem gate remains open."
