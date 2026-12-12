#!/usr/bin/env python3
"""Prepare a writable standalone W36 geometry directory from the committed geometry bank."""
import json,hashlib,sys,tarfile,shutil
from pathlib import Path
def must(b,m):
 if not b:raise ValueError(m)
def h(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def gh(p):
 b=p.read_bytes();return hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
r=Path(__file__).resolve().parent;must(len(sys.argv)==2 and not sys.flags.optimize,'usage: python3 -IBS restore-private-geometry.py NEW_OUTPUT');o=Path(sys.argv[1]).resolve();must(not o.exists() and not o.is_relative_to(r),'fresh directory outside inputs');o.mkdir();ev=o/'evidence';ev.mkdir()
f=r/'geometry-detached-manifest.json';must(h(f)=='e6a4465a8caa9ce4d6ee0a5fe38a237488ad659cbb36bb8d9d257c3350399559','frozen manifest changed');d=json.loads(f.read_bytes());prog=d['program'];p=r/prog['path'];must(h(p)==prog['sha256'] and gh(p)==prog['sha'],'wrong program')
with tarfile.open(p) as t:
 for v in t.getmembers():must((v.isfile() or v.isdir()) and not Path(v.name).is_absolute() and '..' not in Path(v.name).parts,'unsafe program path')
 t.extractall(o,filter='data')
for a in d['archives']:
 nm=a['archive'];must(Path(nm).name==nm,'bad filename');p=ev/nm
 with p.open('xb')as f:
  for m in a['material']:
   q=r/m['path'];must(q.resolve().is_relative_to(r) and q.is_file() and q.stat().st_size==m['size'] and gh(q)==m['sha'],'wrong physical pieces for '+nm)
   with q.open('rb') as src:shutil.copyfileobj(src,f)
 must(p.stat().st_size==a['size'] and h(p)==a['sha256'] and gh(p)==a['git_blob'],'aggregate failed '+nm)
must(len(d['archives'])==38 and sum(a['size'] for a in d['archives'])==97682308,'wrong bank')
print('Restored the 38 selected geometry archives, including five further owner-header derivatives, and the W36 reader.')
