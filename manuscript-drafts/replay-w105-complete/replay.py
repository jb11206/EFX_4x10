"""Check the sealed original W105 artefact before fresh extraction."""
from pathlib import Path
import sys,subprocess,tempfile,tarfile,hashlib
d=Path(__file__).resolve().parent;q=d/'W105-original-reader.tar.xz'
if q.stat().st_size!=2726708 or hashlib.sha256(q.read_bytes()).hexdigest()!='88dde2117ed4b2ce2a04fa9e7955c4778efef22763274a3e5179b291d6dd268e':raise ValueError('not the sealed original W105 reader')
with tempfile.TemporaryDirectory(prefix='w105-reader-')as t:
 w=Path(t)
 with tarfile.open(q,'r:xz')as a:
  ms=a.getmembers()
  if sum(m.size for m in ms)>100000000 or any(Path(m.name).is_absolute()or '..' in Path(m.name).parts or not(m.isfile() or m.isdir())for m in ms):raise ValueError('invalid archive')
  a.extractall(w,filter='data')
 subprocess.run([sys.executable,'-ISB',str(w/'replay.py'),*sys.argv[1:]],cwd=w,check=True)
