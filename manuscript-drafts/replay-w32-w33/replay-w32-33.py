"""Extract the exact physical proof sources or replay with only Python's standard library."""
from pathlib import Path
import hashlib,tarfile,io,sys,tempfile,subprocess,argparse
D=Path(__file__).resolve().parent/'mathematics'/'all-ready-diamond'
PARTS=[['source-00.xzpart', 'e3ff5651428c2a1a010f28ed7378d656dbef5a3812c5b655c4f94a7addd74b19'], ['source-01.xzpart', 'd919c66dc9fd53fe3325b93f9e5cfa3e9e6bc4658f1129e40c15adaf6c544612']]
if not __debug__:raise SystemExit('do not disable assertions')
a=argparse.ArgumentParser();a.add_argument('--extract',type=Path,help='extract to a new directory, without running');o=a.parse_args()
B=bytearray()
for n,h in PARTS:
 b=(D/n).read_bytes()
 if hashlib.sha256(b).hexdigest()!=h:raise ValueError('damaged piece '+n)
 B.extend(b)
if hashlib.sha256(B).hexdigest()!='43958cbe785d74e1d2222946d60a892c2f8ed732b60d41f05155422300f65d1a':raise ValueError('wrong assembled source')
with tempfile.TemporaryDirectory() as tmp:
 target=Path(tmp) if o.extract is None else o.extract
 if o.extract is not None:target.mkdir(parents=True,exist_ok=False)
 seen=set()
 with tarfile.open(fileobj=io.BytesIO(B),mode='r:xz') as f:
  for m in f:
   p=Path(m.name)
   if not m.isfile() or p.is_absolute() or '..' in p.parts or p in seen:raise ValueError('unsafe archive member')
   seen.add(p); dest=target/p;dest.parent.mkdir(parents=True,exist_ok=True);dest.write_bytes(f.extractfile(m).read())
 if o.extract is None:subprocess.run([sys.executable,'-I','-S','-B',str(target/'replay.py')],cwd=target,check=True)
 else:print('Extracted',len(seen),'authenticated proof files:',target)
