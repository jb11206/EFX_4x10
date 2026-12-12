#!/usr/bin/env python3
"""Cold replay of the two frozen numerical authorities in the actual cap-ten proof."""
import hashlib
import io
import json
from pathlib import Path, PurePosixPath
import re
import subprocess
import sys
import tarfile
import tempfile

CAP = ("046736e7ff63c36765ebcdba3ca36e07e7d79f3ed8442ef84ee1aa2cecd5e79b",3596956)
FIRST = ("76c8c7f34ad7d7bf9a6b0165de7bb8fc4af23f25b965ea5d319b2d98269600d1",410672)
ROOT = "efx-root-cap-ten-package"
EXPECTED = {
    "rooted11-tight-exact.tar.xz": (382,66104,115191),
    "rooted12-13-centred-tight-exact.tar.xz": (87,28600,48193),
    "rooted12-lower-split-tight-exact.tar.xz": (24,921,3236),
    "rooted12-mixed-qpool-exact.tar.xz": (1,910,1211),
    "rooted12-three-lower-split-all-exact.tar.xz": (11,5402,7362),
    "rooted13-two-hole-qpool-exact.tar.xz": (1,645,824),
    "rooted13-whole-miss-tight-exact.tar.xz": (8,6373,8873),
    "rooted14-15-tight-exact.tar.xz": (11,16537,22959),
}

def need(ok, message):
    if not ok:
        raise ValueError(message)

def sha(data):
    return hashlib.sha256(data).hexdigest()

def frozen(path, authority):
    data = Path(path).read_bytes()
    need((sha(data),len(data)) == authority, "wrong frozen archive")
    return data

def safe_archive(data, mode, ceiling):
    tar = tarfile.open(fileobj=io.BytesIO(data), mode=mode)
    entries = tar.getmembers()
    labels = []
    for m in entries:
        p = PurePosixPath(m.name)
        need(not p.is_absolute() and ".." not in p.parts and
             (m.isfile() or m.isdir()), "unexpected member: "+m.name)
        labels.append(p)
    need(len(set(labels)) == len(labels), "duplicate archive member")
    need(sum(m.size for m in entries) <= ceiling, "archive extent above bound")
    return tar

def run(argv, cwd, dest, scratch, timeout):
    r = subprocess.run(argv, cwd=cwd, env={"PATH":"/usr/bin:/bin",
        "LC_ALL":"C", "TMPDIR":str(scratch)}, stdin=subprocess.DEVNULL,
        stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=timeout)
    dest.write_bytes(r.stdout)
    need(r.returncode == 0, "checker failed: "+dest.name)
    return r.stdout

def sum_rows(rows):
    return (len(rows), sum(x[0] for x in rows), sum(x[1] for x in rows))

def main():
    need(len(sys.argv)==4 and not sys.flags.optimize,
         "usage: python3 -I -B -S replay-release.py <cap-ten.tgz> <first-clique.xz> <new-output-dir>")
    cap=frozen(sys.argv[1],CAP)
    first=frozen(sys.argv[2],FIRST)
    out=Path(sys.argv[3]).resolve()
    out.mkdir()
    with tempfile.TemporaryDirectory(dir=out, prefix="isolated-") as d:
        scratch=Path(d)
        with safe_archive(cap,"r:gz",8*1024*1024) as t:
            t.extractall(scratch,filter="data")
        root=scratch/ROOT
        nested={f.name:f for f in (root/"evidence").iterdir()}
        need(nested.keys()==EXPECTED.keys(),"wrong tape roster")
        for a in nested.values():
            with safe_archive(a.read_bytes(),"r:xz",96*1024*1024):
                pass
        caplog=run(["bash","replay.sh"],root,out/"cap-ten.log",scratch,300)
        shiftdir=scratch/"first"
        shiftdir.mkdir()
        with safe_archive(first,"r:xz",8*1024*1024) as t:
            need(sum(m.isfile() for m in t.getmembers())==18,"wrong first-clique file roster")
            t.extractall(shiftdir,filter="data")
        firstlog=run([sys.executable,"-I","-B","-S","replay_all.py"],shiftdir,
                     out/"shifted-first-clique.log",scratch,90)
    regex=re.compile(r"\bFarkas (\d+) RUP (\d+)\b")
    tape=None
    fragment=None
    tapes={}
    retired=[]
    for line in caplog.decode().splitlines():
        if line in EXPECTED:
            tape=line
            need(tape not in tapes,"duplicate outer tape")
            tapes[tape]=[]
            fragment=None
            continue
        if line in {"qpool","splitw2"}:
            fragment=line
        m=regex.search(line)
        if m:
            need(tape in EXPECTED,"unexpected evidence row")
            row=tuple(map(int,m.groups()))
            tapes[tape].append(row)
            if tape=="rooted12-three-lower-split-all-exact.tar.xz" and fragment=="splitw2":
                retired.append(row)
    totals={name:sum_rows(rows) for name,rows in tapes.items()}
    need(totals==EXPECTED,"incorrect rooted tape coverage totals")
    allrows=sum(tapes.values(),[])
    need(sum_rows(allrows)==(525,125492,207849) and
         sum_rows(retired)==(4,14,277),"wrong necessary/superseded split")
    shift_rows=[tuple(map(int,m.groups())) for m in regex.finditer(firstlog.decode())]
    need(sum_rows(shift_rows)==(5,9962,15413),"incorrect shifted first-clique coverage")
    r=dict(scope="Numerical replay only; mathematical source licences and theorem joins are separate.",
           complete_rooted_replay=dict(charts=525,cancellations=125492,rup=207849),
           necessary_rooted=dict(charts=521,cancellations=125478,rup=207572),
           superseded_splitw2=dict(charts=4,cancellations=14,rup=277),
           shifted_first_clique=dict(charts=5,cancellations=9962,rup=15413),
           archive_sha256=[CAP[0],FIRST[0]],log_sha256=[sha(caplog),sha(firstlog)],
           rooted_tapes=totals)
    (out/"summary.json").write_text(json.dumps(r,indent=2,sort_keys=True)+"\n")
    print("PASS: 521 necessary rooted charts plus 5 shifted first-clique charts")

if __name__=="__main__":
    main()
