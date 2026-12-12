"""Restore the original W54 archive exactly and without running the proof."""
from pathlib import Path
import base64,hashlib,json,sys,tempfile
P=Path(__file__).resolve().parent
a=json.loads((P/'PARTS.json').read_text())
def H(data):return hashlib.sha256(data).hexdigest()
def req(b,s):
 if not b:raise ValueError(s)
req(a['file']=="W54-h5-F-rotated-reader.tar.xz" and a['bytes']==8368568 and a['sha256']=="63d21f240e3838cff764a8a0d24458b27ef7daea188fd4fbbac0669e363479a4",'archive identity')
req(set(f.name for f in (P/'parts').iterdir())=={x['name']for x in a['parts']},'part list')
target=Path(sys.argv[1])
req(not target.exists() and not target.is_symlink() and target.parent.is_dir(),'new archive path required')
with tempfile.TemporaryFile() as s:
 for i,x in enumerate(a['parts']):
  name=f'{i:03}.b64';req(x['i']==i and x['name']==name,'part order')
  p=P/'parts'/name;req(p.is_file()and not p.is_symlink(),'not a regular part')
  enc=p.read_bytes();b=base64.b64decode(enc,validate=True)
  req(base64.b64encode(b)==enc and len(b)==x['bytes']and H(b)==x['sha256'],'bad exact part '+name)
  s.write(b)
 req(s.tell()==8368568,'wrong archive length');s.seek(0)
 req(hashlib.file_digest(s,'sha256').hexdigest()=="63d21f240e3838cff764a8a0d24458b27ef7daea188fd4fbbac0669e363479a4",'changed archive')
 s.seek(0)
 with target.open('xb')as f:
  for b in iter(lambda:s.read(1024**2),b''):f.write(b)
print('Restored the 264-original source archive.')
