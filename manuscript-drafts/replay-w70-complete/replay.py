import hashlib,os,pathlib,subprocess,sys,tarfile,tempfile
p=pathlib.Path(__file__).resolve().parent/'W70-original-reader.tar.xz'
if hashlib.sha256(p.read_bytes()).hexdigest()!='15c7411ebd289a44855d35442bd6703d4a8adf5509ce9cb408cbe471343cb7b0':raise ValueError('original W70 archive hash mismatch')
with tempfile.TemporaryDirectory(prefix='verified-w78-')as tmp:
 with tarfile.open(p,'r:xz')as t:
  for m in t:
   n=pathlib.Path(m.name)
   if n.is_absolute()or '..'in n.parts or not(m.isdir()or m.isfile()):raise ValueError(m.name)
  t.extractall(tmp,filter='data')
 subprocess.run([sys.executable,'-I','-B','-S','replay.py'],cwd=tmp,check=True)
