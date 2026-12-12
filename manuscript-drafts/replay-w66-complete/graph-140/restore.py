"""Restore the exact G140 replay archive before extraction."""
from pathlib import Path
import base64,hashlib,json,sys
P=Path(__file__).resolve().parent
def sha(b):return hashlib.sha256(b).hexdigest()
def require(ok,label):
    if not ok:raise ValueError(label)
j=json.loads((P/'PARTS.json').read_text())
require(j['filename']=='G140-reader.tar.xz','name')
path=Path(sys.argv[1])
total=b''
for i,r in enumerate(j['parts']):
    name=f'{i:03}.b64'
    require(r['i']==i and r['name']==name,'part order')
    f=P/'parts'/name
    require(f.is_file() and not f.is_symlink(),'unsafe part')
    encoded=f.read_bytes()
    b=base64.b64decode(encoded,validate=True)
    require(base64.b64encode(b)==encoded and len(b)==r['bytes'] and sha(b)==r['sha256'],name)
    total+=b
require(len(total)==17648924 and sha(total)=='22420b02ed935e866d86facd0f3a582cf1b26218d3d9290d811aa4a4b075a9a8','original G140 archive')
with path.open('xb') as fd:fd.write(total)
print('Restored exact original G140 replay archive.')
