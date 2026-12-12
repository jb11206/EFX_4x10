"""Rebuild a signed archive from printable base64 Git blobs. No existing output is overwritten."""
from pathlib import Path
import hashlib,json,base64,sys,tempfile,os
D=Path(__file__).resolve().parent;H=lambda b:hashlib.sha256(b).hexdigest();m=json.loads((D/'PARTS.json').read_bytes());new=Path(sys.argv[1])if len(sys.argv)>1 else Path(m['archive']);assert not new.exists()
with tempfile.NamedTemporaryFile(dir=new.resolve().parent,delete=False)as w:
 tmp=Path(w.name);hasher=hashlib.sha256();total=0
 try:
  for i,q in enumerate(m['parts']):
   assert q['i']==i and q['name']==f'{i:03}.b64';p=D/'parts'/q['name'];t=p.read_bytes();assert t.endswith(b'\n')and hashlib.sha1(b'blob '+str(len(t)).encode()+b'\0'+t).hexdigest()==q['git_blob']
   raw=base64.b64decode(t[:-1],validate=True);assert base64.b64encode(raw)+b'\n'==t and len(raw)==q['bytes'] and H(raw)==q['sha256'];w.write(raw);hasher.update(raw);total+=len(raw)
  assert total==m['archive_bytes'] and hasher.hexdigest()==m['sha256']
 except BaseException:
  w.close();tmp.unlink(missing_ok=True);raise
try:os.link(tmp,new)
finally:tmp.unlink(missing_ok=True)
print('Verified',new,total,hasher.hexdigest())
