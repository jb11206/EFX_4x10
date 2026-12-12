import hashlib,os,pathlib,subprocess,sys,tarfile,tempfile
p=pathlib.Path(__file__).resolve().parent/'W86-original-reader.tar.xz'
if hashlib.sha256(p.read_bytes()).hexdigest()!='edb96aa43a5f230c55a6dcb68602b050d3ae7c71d338e493d4cd2e83b1addb2f':raise ValueError('original W86 archive hash mismatch')
with tempfile.TemporaryDirectory(prefix='verified-w86-')as tmp:
 with tarfile.open(p,'r:xz')as t:
  for m in t:
   n=pathlib.Path(m.name)
   if n.is_absolute()or '..'in n.parts or not(m.isdir()or m.isfile()):raise ValueError(m.name)
  t.extractall(tmp,filter='data')
 subprocess.run([sys.executable,'-I','-B','-S','replay.py'],cwd=tmp,check=True)
