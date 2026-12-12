"""Restore the exact G139 replay archive before extraction."""
from pathlib import Path
import base64,hashlib,json,sys
P=Path(__file__).resolve().parent
def sha(b):return hashlib.sha256(b).hexdigest()
def require(ok,label):
    if not ok:raise ValueError(label)
j=json.loads((P/'PARTS.json').read_text())
require(j['filename']=='G139-reader.tar.xz','name')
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
require(len(total)==9215852 and sha(total)=='10a34256860e0342c594a7fbec6fe00f4c988e345ef1366155993defb485745e','original G139 archive')
with path.open('xb') as fd:fd.write(total)
print('Restored exact original G139 replay archive.')
