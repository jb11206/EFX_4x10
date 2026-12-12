"""W54 H5: independent portable reader of the 44 D0817 original books."""
from pathlib import Path
import base64,argparse,tempfile,subprocess,sys,hashlib,json,io,tarfile
if not __debug__:raise RuntimeError('assertions required')
D=Path(__file__).resolve().parent/'data';H=lambda b:hashlib.sha256(b).hexdigest();a=argparse.ArgumentParser();a.add_argument('--extract',type=Path);a.add_argument('--only');a.add_argument('--controls',action='store_true');a.add_argument('--check-bindings',action='store_true');o=a.parse_args();assert sum([bool(o.extract),bool(o.only),o.controls,o.check_bindings])<=1
z=(D/'pack.json').read_bytes();assert H(z)=='11cf7993bd701a49a49274c405952b3cb3d19eae4c50c3146c92ce17851c87cb';m=json.loads(z);raw=bytearray()
for n,h in sorted(m['files'].items()):
 b=(D/n).read_bytes();assert n==Path(n).name and H(b)==h;raw.extend(base64.b64decode(b.strip(),validate=True))
assert H(raw)==m['sha256']
with tempfile.TemporaryDirectory()as td:
 t=o.extract or Path(td)
 if o.extract:t.mkdir(parents=True,exist_ok=False)
 seen={}
 with tarfile.open(fileobj=io.BytesIO(raw),mode='r:xz')as f:
  for e in f:
   p=Path(e.name);assert not p.is_absolute()and '..'not in p.parts and e.isfile()and e.name not in seen;b=f.extractfile(e).read();seen[e.name]=H(b);ff=t/p;ff.parent.mkdir(parents=True,exist_ok=True);ff.write_bytes(b)
 assert seen==m['inventory']
 if not o.extract:
  args=(['--only',o.only]if o.only else ['--controls']if o.controls else ['--check-bindings']if o.check_bindings else []);subprocess.run([sys.executable,'-I','-S','-B',str(t/'replay.py'),*args],cwd=t,check=True)
 else:print('Restored exactly',len(seen),'verified unmodified reader files.')
