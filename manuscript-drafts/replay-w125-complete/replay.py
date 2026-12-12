import pathlib,hashlib,sys,tarfile,tempfile,subprocess,shutil
P=pathlib.Path;d=P(__file__).resolve().parent
names=['W125-original-reader.tar.xz.part%02d'%k for k in range(3)]
if {p.name for p in d.glob('W125-original-reader.tar.xz.part*')}!=set(names):raise ValueError('wrong W125 part roster')
with tempfile.TemporaryDirectory(prefix='w125-reader-') as td:
 t=P(td);q=t/'W125-original-reader.tar.xz'
 with q.open('wb')as out:
  for n in names:
   with (d/n).open('rb')as s:shutil.copyfileobj(s,out)
 if hashlib.sha256(q.read_bytes()).hexdigest()!='556b4c943d6dfe177e8080c6d49e73189c2976b8e31161ea6cf0265578dec6a5':raise ValueError('wrong exact W125 tape digest')
 w=t/'fresh';w.mkdir()
 with tarfile.open(q,'r:xz') as a:
  m=a.getmembers()
  if any(P(c.name).is_absolute()or '..'in P(c.name).parts or not(c.isfile()or c.isdir())for c in m):raise ValueError('invalid physical tape')
  a.extractall(w,filter='data')
 subprocess.run([sys.executable,'-ISB',str(w/'replay.py'),*sys.argv[1:]],cwd=w,check=True)
