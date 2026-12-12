#!/usr/bin/env python3
"""Replay the frozen original-price no-K4 numerical authority, not its hand inlets."""
import hashlib
import io
import json
import os
from pathlib import Path, PurePosixPath
import re
import subprocess
import sys
import tarfile
import tempfile

ARCHIVE_SHA = "3c1f3c29497150c2e746fd6ece7e2039be51440fef36cd8eb9ef3f892bed3fc2"
ARCHIVE_SIZE = 1904024
EXPECTED = {
    "repeated": (10, 22992, 34703),
    "single": (5, 9962, 15413),
    "common": (15, 18488, 27129),
    "distinct": (75, 2932, 6595),
}
PAIR = re.compile(r"^([0-9a-f]{64})  (.+)$")
CASE = re.compile(r"^case(\d+) .* Farkas (\d+) RUP (\d+) forms (\d+)$")

def digest(data):
    return hashlib.sha256(data).hexdigest()

def check(ok, message):
    if not ok:
        raise ValueError(message)

def safe_rel(s):
    p = PurePosixPath(s)
    check(not p.is_absolute() and ".." not in p.parts, "unsafe path in archive")
    return p

def main():
    check(len(sys.argv) == 3 and not sys.flags.optimize,
          "usage: python3 -I -S -B replay.py <pinned-archive.tar.xz> <new-output-directory>")
    data = Path(sys.argv[1]).read_bytes()
    check(len(data) == ARCHIVE_SIZE and digest(data) == ARCHIVE_SHA, "wrong frozen archive")
    out = Path(sys.argv[2]).resolve()
    out.mkdir()  # never write into an existing directory
    with tempfile.TemporaryDirectory(prefix="isolated-", dir=out) as d:
        p = Path(d)
        with tarfile.open(fileobj=io.BytesIO(data), mode="r:xz") as tar:
            members = tar.getmembers()
            check(len(members) == 331 and sum(m.size for m in members) == 10133610,
                  "wrong archive extent")
            names = [safe_rel(m.name) for m in members]
            check(len(set(names)) == len(names), "duplicate archive path")
            check(all(m.isdir() or m.isfile() for m in members), "nonregular archive member")
            tar.extractall(p, filter="data")
        covered = set()
        hash_log = []
        for line in (p / "SHA256SUMS").read_text().splitlines():
            m = PAIR.fullmatch(line)
            check(m is not None, "malformed manifest record")
            expected, name = m.groups()
            rel = safe_rel(name)
            check(rel not in covered and digest((p / rel).read_bytes()) == expected,
                  f"wrong content or duplicate manifest path: {name}")
            covered.add(rel)
            hash_log.append(f"{name}: OK")
        files = {PurePosixPath(f.relative_to(p).as_posix()) for f in p.rglob("*") if f.is_file()}
        check(len(covered) == 325 and files == covered | {PurePosixPath("SHA256SUMS")},
              "manifest does not cover exactly the frozen source and data")
        (out / "manifest-check.log").write_text("\n".join(hash_log) + "\n")
        r = subprocess.run([sys.executable, "-I", "-S", "-B", "replay_all.py"],
                           cwd=p, env={"PATH": "/usr/bin:/bin", "LC_ALL": "C"},
                           stdin=subprocess.DEVNULL, stdout=subprocess.PIPE,
                           stderr=subprocess.STDOUT, timeout=240)
        (out / "replay.log").write_bytes(r.stdout)
        check(r.returncode == 0, "checker failure; see replay.log")
    groups = {}
    group = None
    for line in r.stdout.decode("utf-8").splitlines():
        if line.startswith("mode "):
            group = line.split()[1]
            check(group in EXPECTED and group not in groups, "bad replay group")
            groups[group] = []
            continue
        m = CASE.fullmatch(line)
        check(group is not None and m is not None, "unrecognized replay record")
        groups[group].append(tuple(map(int, m.groups())))
    check(set(groups) == set(EXPECTED), "missing replay group")
    totals = {}
    for group, expected in EXPECTED.items():
        rows = groups[group]
        check([r[0] for r in rows] == list(range(expected[0])), "chart coverage mismatch")
        got = (len(rows), sum(r[1] for r in rows), sum(r[2] for r in rows))
        check(got == expected, "certificate count mismatch")
        totals[group] = dict(charts=got[0], exact_cancellations=got[1], rup_steps=got[2])
    summary = dict(archive_sha256=ARCHIVE_SHA, chart_count=105, cancellations=54374,
                   rup_steps=83840, manifest_files=325, groups=totals,
                   replay_log_sha256=digest(r.stdout),
                   scope="Numerical authority only; written mathematical licences remain external.")
    (out / "summary.json").write_text(json.dumps(summary, indent=2, sort_keys=True) + "\n")
    print("PASS: 105 exact charts, 54,374 integer cancellations, 83,840 RUP steps")

if __name__ == "__main__":
    main()
