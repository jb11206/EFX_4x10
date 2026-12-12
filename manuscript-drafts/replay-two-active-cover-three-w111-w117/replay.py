import hashlib,pathlib,subprocess,sys,tarfile,tempfile
p=pathlib.Path(__file__).resolve().parent/'W111-W117-original-reader.tar.xz'
if hashlib.sha256(p.read_bytes()).hexdigest()!='df096449387e70be5312f881d9ead4d2c1425426bcd2312e8ed2e30f88d9859d':raise ValueError('original combined archive hash mismatch')
with tempfile.TemporaryDirectory(prefix='original-w111-w117-') as d:
 with tarfile.open(p,'r:xz') as t:
  for m in t:
   n=pathlib.Path(m.name)
   if n.is_absolute() or '..' in n.parts or not(m.isdir() or m.isfile()):raise ValueError(m.name)
  t.extractall(d,filter='data')
 subprocess.run([sys.executable,'-I','-B','-S','replay.py',*sys.argv[1:]],cwd=d,check=True)
