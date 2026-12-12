import hashlib,os,pathlib,subprocess,sys,tarfile,tempfile
p=pathlib.Path(__file__).resolve().parent/'W78-original-reader.tar.xz'
if hashlib.sha256(p.read_bytes()).hexdigest()!='245776504a3ebb72e936358a2a10c09e3e76bd8bf25b6871825ac6d4269c58ff':raise ValueError('original W78 archive hash mismatch')
with tempfile.TemporaryDirectory(prefix='verified-w78-')as tmp:
 with tarfile.open(p,'r:xz')as t:
  for m in t:
   n=pathlib.Path(m.name)
   if n.is_absolute()or '..'in n.parts or not(m.isdir()or m.isfile()):raise ValueError(m.name)
  t.extractall(tmp,filter='data')
 subprocess.run([sys.executable,'-I','-B','-S','replay.py'],cwd=tmp,check=True)
