"""Restore the exact W34/W35 reader. Fail closed instead of overwriting or following links."""
from pathlib import Path,PurePosixPath
import base64,hashlib,io,sys,tarfile
root=Path(__file__).resolve().parent
if len(sys.argv)!=2:raise SystemExit('usage: restore.py NEW-DIRECTORY')
out=Path(sys.argv[1]); src=root/'W34-W35-reader.tar.xz.b64'; b=base64.b64decode(src.read_bytes().strip(),validate=True)
if len(b)!=216976 or hashlib.sha256(b).hexdigest()!='23b6f3164305e08365095bc2ea6546e97b075d6205d79a40047acafc7b9419a5':raise ValueError('wrong distribution bytes')
seen=set()
with tarfile.open(fileobj=io.BytesIO(b),mode='r:xz')as a:
 for v in a:
  p=PurePosixPath(v.name)
  if (not v.isfile()or p.is_absolute()or '..'in p.parts or p.parts[:1]!=('W34-W35-reader',)or v.name!=str(p)or '\\'in v.name or p in seen or any(ord(c)<32 for c in v.name)):raise ValueError('unsafe member')
  seen.add(p)
 if not seen:raise ValueError('empty distribution')
 out.mkdir(exist_ok=False)
 for v in a:
  target=out/v.name;target.parent.mkdir(parents=True,exist_ok=True)
  with target.open('xb')as f:f.write(a.extractfile(v).read())
print('Restored verified W34/W35 reader.')
