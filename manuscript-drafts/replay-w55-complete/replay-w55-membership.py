#!/usr/bin/env python3
"""Replay W55's original domain and key-to-receipt binding from local files."""
import hashlib
import json
from pathlib import Path, PurePosixPath
import re
import shutil
import subprocess
import sys
import tarfile

if sys.version_info < (3, 12) or not __debug__ or len(sys.argv) != 2:
    raise SystemExit("Use Python 3.12+ without -O: python3 -I -S -B replay-w55-membership.py NEW_OUTPUT_DIRECTORY")
root = Path(__file__).resolve().parent
archive = root / "manuscript-drafts/replay-w55-membership/w55-membership.tar.xz"
out = Path(sys.argv[1]).resolve()
if out.is_relative_to(root) or out.exists():
    raise SystemExit("Output must be an unused directory outside the bundle")
with archive.open("rb") as f:
    if hashlib.file_digest(f, "sha256").hexdigest() != "dfc44b691762f113ea9aca3fb5428a4c32db8db2ca1ded6d54c9d56119f63484":
        raise SystemExit("Wrong W55 membership archive SHA-256")
out.mkdir(mode=0o700)
seen = set()
with tarfile.open(archive, "r:xz") as t:
    for m in t:
        p = PurePosixPath(m.name)
        if p.is_absolute() or ".." in p.parts or "\\" in m.name:
            raise ValueError("Unsafe member path")
        if m.isdir() and str(p) in {"registry-v17", "inputs-native"}:
            (out / p).mkdir(exist_ok=True)
            continue
        if not m.isfile() or str(p) in seen or not re.fullmatch(
            r"(check-W55-real-six-heights\.py|registry-v17/(?:INPUTS\.json|STATUS\.json|ALL-ORIGINALS\.json\.gz\.b64)|inputs-native/[A-Za-z0-9_.-]+\.json)", str(p)
        ):
            raise ValueError("Unexpected or duplicate archive member")
        seen.add(str(p))
        (out / p).parent.mkdir(exist_ok=True)
        with t.extractfile(m) as f, (out / p).open("xb") as g:
            shutil.copyfileobj(f, g)
inputs = json.loads((out / "registry-v17/INPUTS.json").read_bytes())
expected = {"check-W55-real-six-heights.py", "registry-v17/INPUTS.json",
            "registry-v17/STATUS.json", "registry-v17/ALL-ORIGINALS.json.gz.b64"}
expected.update(x["local"] for x in inputs)
if len(inputs) != 109 or len(expected) != 113 or seen != expected:
    raise ValueError("W55 input membership differs from the frozen registry")
command = [sys.executable, "-I", "-S", "-B", str(out / "check-W55-real-six-heights.py"),
           "--registry", str(out / "registry-v17"), "--native-root", str(out),
           "--registry-commit", "472ed932edb108c7680006d8e64c1214e63b01c7",
           "--map-sha256", "f065a834f11b05cf32064e3a5814ca67d6a67b790ce163f5106eaf27ae8578be",
           "--require-zero"]
with (out / "membership-result.json").open("xb") as report:
    subprocess.run(command, cwd=out, env={"PATH":"/usr/bin:/bin","LC_ALL":"C","HOME":str(out)}, stdout=report, check=True)
result = json.loads((out / "membership-result.json").read_text())
if (result["native_whole_key_union"], result["distinct_addressed_authorities"], result["null_originals"]) != (84920, 109, 0):
    raise ValueError("Unexpected W55 result")
print("PASS: W55 matched 84,920 original keys to 109 pinned receipts; zero unbound keys.")
print("This checks domain and receipt membership, not each underlying price argument or the unrestricted theorem.")
