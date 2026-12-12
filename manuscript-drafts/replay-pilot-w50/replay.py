#!/usr/bin/env python3
"""Offline replay of specified exact-seven original graph proof archives."""

import argparse
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import shutil
import subprocess
import sys
import tarfile
import tempfile
import time

LAYOUT = {
    "A15": ("A15.tar.xz", "22b65e29b2dbac9428a8acc40cf0e5774a19335e4bd658a69cd35b7cdb42a7ea", ["06 17 27 37 47 57 67"]),
    "A24": ("A24.tar.xz", "ae6edae92d2e3ee074a46821fe0dca23b622e83b4ec98b4581e786342c0368d4", ["06 16 27 37 47 57 67"]),
    "A33": ("A33.tar.xz", "7723ef3539b666711993190451a6a4acce52f5f44c37aed339534d0d1cbfd067", ["01 02 03 04 15 16 17"]),
    "I14": ("I14.tgz", "fd2b487a4ad144c87a32dcc1f6ac3cd3720677828e69517f3b01f99d28799ce4", ["05 17 27 37 47 56 67"]),
    "I12": ("I12.tgz", "d3877ce08ab4df889ada13ec1e8751131f922789a47f1705ae4ff1656306694c", ["05 16 26 35 36 45 46"]),
    "I23-N": ("I23-N.tar.xz", "8a7a3f845434e97ad1ece35bd02643a3e384de0dd992f2f125bfdf7e4c202c90", ["06 16 27 37 47 56 57", "06 16 26 34 35 46 56"]),
    "I01": ("I01-outer.tar.xz", "edf358aa3de0a2d26dd3f2306c47e195b1a442c28929d7e8d01498bcafd887c3", ["05 14 15 24 25 34 35"]),
    "D": ("D-outer.tar.xz", "b24a6e2d22bd4d3c8f8893f492b1d7e054f3b2f94c12b4a50d198c78ef932985", ["01 28 38 48 58 68 78", "02 12 38 48 58 68 78", "03 13 23 48 58 68 78"]),
}

I01_MEMBER = "export/stages/exact-seven-connected-shared-three-whole.tgz"
I01_DIGEST = "1ac4975525934c98b9b5dda1f0dae7197cf2e7d410ed40ebc55cdb373ee06983"
D_MEMBERS = {
    "stages/exact-seven-pair-star6-whole.tgz": "de9780fb05caf0ad40e1e80b055c4d73f2e08f3fde55535452805a7109071ed8",
    "stages/exact-seven-path3-star5-whole.tgz": "27e5e45e6a07909b9663b33c5d8f5a71b250612c04f4a99700d178ccfc49e865",
    "stages/exact-seven-star3-star4-whole-v2.tgz": "a9089061c538bc1d7450ed5bc22d57c8aaed8e85bc2bcc5590d200c92ec4cc35",
}


def sha(path):
    with path.open("rb") as f:
        return hashlib.file_digest(f, "sha256").hexdigest()


def require(obj, msg):
    if not obj:
        raise ValueError(msg)


def unpack(path, target, only=None):
    selected = set()
    with tarfile.open(path, "r:*") as tar:
        for member in tar:
            p = PurePosixPath(member.name)
            require(not p.is_absolute() and ".." not in p.parts and "\\" not in member.name, "unsafe path")
            name = p.as_posix()
            if only is not None and name not in only:
                continue
            require(name not in selected, "duplicate member " + name)
            selected.add(name)
            require(member.isfile() or member.isdir(), "nonordinary member " + name)
            if member.isdir():
                (target / p).mkdir(parents=True, exist_ok=True)
                continue
            output = target / p
            output.parent.mkdir(parents=True, exist_ok=True)
            with tar.extractfile(member) as fd, output.open("xb") as out:
                shutil.copyfileobj(fd, out)
            output.chmod(member.mode & 0o777)
    if only is not None:
        require(selected == set(only), "missing projected inner archive")


def find(root, filename):
    files = list(root.rglob(filename))
    roots = [f for f in files if len(f.relative_to(root).parts) <= 2]
    require(len(roots) == 1, "ambiguous entrypoint " + filename)
    return roots[0].parent


def run_case(case, archive, out):
    with tempfile.TemporaryDirectory(prefix="w50-exact-", dir=out) as tmp:
        folder = Path(tmp)
        data = folder / "data"
        data.mkdir()
        env = {"PATH": os.environ.get("PATH", "/usr/bin:/bin"),
               "TMPDIR": str(folder), "HOME": str(folder),
               "PYTHONDONTWRITEBYTECODE": "1", "LC_ALL": "C.UTF-8"}
        start = time.monotonic()
        with (out / (case + ".log")).open("xb") as log:
            def run(args, cwd):
                subprocess.run(args, cwd=cwd, env=env, stdout=log, stderr=subprocess.STDOUT, check=True)
            if case == "D":
                unpack(archive, data, {"verify-stars.py", "star-rows.tsv", *D_MEMBERS})
                for name, digest in D_MEMBERS.items():
                    require(sha(data / name) == digest, "disconnected-star inner SHA mismatch")
                run([sys.executable, "-B", "verify-stars.py"], data)
            elif case == "I01":
                unpack(archive, data, {I01_MEMBER})
                p = data / I01_MEMBER
                require(sha(p) == I01_DIGEST, "three-shared inner SHA mismatch")
                x = folder / "inner"
                x.mkdir()
                unpack(p, x)
                work = find(x, "replay.py")
                run(["sha256sum", "-c", "SHA256SUMS"], work)
                run([sys.executable, "-B", "replay.py"], work)
            else:
                unpack(archive, data)
                if case in ("A15", "I23-N"):
                    work = find(data, "replay.py")
                    if case == "A15":
                        run(["sha256sum", "-c", "SHA256SUMS"], work)
                    run([sys.executable, "-I", "-B", "replay.py"], work)
                elif case == "I14":
                    # Same six original checker calls as replay.sh, serial rather than competing.
                    work = find(data, "replay.sh")
                    run(["sha256sum", "-c", "SHA256SUMS"], work)
                    for w in ("direct", "14", "70", "30", "78", "94"):
                        run([sys.executable, "-B", "replay.py", w], work)
                else:
                    work = find(data, "replay.sh")
                    run(["sh", "replay.sh"], work)
        return {"archive_sha256": sha(archive), "claimed_physical_keys": LAYOUT[case][2],
                "log_sha256": sha(out / (case + ".log")), "seconds": round(time.monotonic() - start, 3)}


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("inputs", type=Path, help="directory containing the eight named archives")
    p.add_argument("output", type=Path, help="new empty output directory")
    p.add_argument("--only", choices=LAYOUT, nargs="+")
    a = p.parse_args()
    a.inputs, a.output = a.inputs.resolve(), a.output.resolve()
    a.output.mkdir(parents=True, exist_ok=False)
    scope = a.only or list(LAYOUT)
    require(len(scope) == len(set(scope)), "duplicate case name")
    results = {}
    for key in scope:
        f, digest, _ = LAYOUT[key]
        archive = a.inputs / f
        require(sha(archive) == digest, "incorrect exact archive for " + key)
        results[key] = run_case(key, archive, a.output)
        (a.output / "summary.json").write_text(json.dumps(results, sort_keys=True, indent=2) + "\n")
        print(key, "PASS", results[key]["seconds"], flush=True)
    keys = [k for info in results.values() for k in info["claimed_physical_keys"]]
    require(len(keys) == len(set(keys)), "duplicate physical graph between scopes")
    if len(scope) == len(LAYOUT):
        require(len(keys) == 11, "incomplete eleven-graph dispatch")
        print("PASS all eleven recorded W50 graph authorities at their stated mathematical inlets")
    else:
        print("SCOPE", len(keys), "of 11 W50 physical graphs; no full worksheet claim")


if __name__ == "__main__":
    main()
