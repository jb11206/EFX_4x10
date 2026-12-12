"""Restore one declared transport to fresh working storage, verifying the complete archive before extracting it."""
from pathlib import Path
import argparse,hashlib,os,subprocess,sys,tarfile
p=argparse.ArgumentParser();p.add_argument('kind',choices=['xzparts','native','envelope']);p.add_argument('bundle',type=Path);p.add_argument('file',type=Path);p.add_argument('sha256');p.add_argument('--directory',type=Path);p.add_argument('--transport-sha');a=p.parse_args();H=lambda b:hashlib.sha256(b).hexdigest();B=a.bundle.resolve();f=a.file.resolve();assert not f.exists()
def unpack(src,d):
 d=d.resolve();d.mkdir(exist_ok=False,parents=True);seen=set()
 with tarfile.open(src)as t:
  for m in t:
   n=m.name.removeprefix('./').rstrip('/')
   if n in ('','.'):assert m.isdir();continue
   q=Path(n);assert not q.is_absolute() and str(q)==n and '..'not in q.parts and n not in seen;seen.add(n);z=d/q
   if m.isdir():z.mkdir(parents=True,exist_ok=True)
   else:assert m.isfile() and not z.exists();z.parent.mkdir(parents=True,exist_ok=True);z.write_bytes(t.extractfile(m).read())
if a.kind=='native':
 subprocess.run([sys.executable,'-ISB',str(B/'restore.py'),str(f)],cwd=f.parent,check=True)
else:
 out=f if a.kind=='xzparts'else f.with_suffix('.envelope');assert not out.exists();ps=sorted(B.glob('source-*.xzpart'));assert ps;digits=len(ps[0].stem.split('-')[1]);assert digits in (2,3) and ps==[B/f'source-{i:0{digits}d}.xzpart'for i in range(len(ps))]
 with out.open('xb')as w:
  for q in ps:w.write(q.read_bytes())
 if a.kind=='envelope':
  assert a.transport_sha and H(out.read_bytes())==a.transport_sha;d=f.with_suffix('.envelope-files');unpack(out,d);s=d/'mathematics/portable-reader-envelope/restore.py';subprocess.run([sys.executable,'-ISB',s,str(f)],cwd=d,check=True)
assert H(f.read_bytes())==a.sha256
if a.directory:unpack(f,a.directory)
