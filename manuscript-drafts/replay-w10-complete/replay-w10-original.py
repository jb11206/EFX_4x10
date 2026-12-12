#!/usr/bin/env python3
"""Offline original nineteen-edge reader."""
from pathlib import Path,PurePosixPath
import io,hashlib,tarfile,sys,subprocess
D=Path(__file__).resolve().parent;P=D/'mathematics/exact-nineteen/source.tar.xz'
if len(sys.argv)!=2 or not __debug__:raise SystemExit('Pass one new directory outside the reader bundle; leave assertions enabled.')
out=Path(sys.argv[1]).resolve()
if out.exists() or out.is_relative_to(D):raise ValueError('output must be fresh, outside the reader')
b=P.read_bytes()
if hashlib.sha256(b).hexdigest()!='2428403b753ac503a2a80844fe0ec3296c5971b7f72d10339c88b14af9b73af5':raise ValueError('changed archive')
out.mkdir(parents=True);seen=set()
with tarfile.open(fileobj=io.BytesIO(b),mode='r:xz') as f:
 for m in f:
  p=PurePosixPath(m.name)
  if not m.isfile() or p.is_absolute() or '..' in p.parts or str(p)!=m.name or p in seen or '\\' in m.name:raise ValueError('invalid member')
  seen.add(p);dst=out/p;dst.parent.mkdir(parents=True,exist_ok=True);dst.write_bytes(f.extractfile(m).read())
if len(seen)!=33:raise ValueError('incomplete reader')
subprocess.run([sys.executable,'-I','-S','-B',str(out/'replay-w10-exact-nineteen.py')],check=True,cwd=out)
