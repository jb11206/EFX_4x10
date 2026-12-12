from pathlib import Path
import base64,hashlib,json,sys
d=Path(__file__).resolve().parent
m=json.loads((d/'PARTS.json').read_bytes())
assert len(sys.argv)==2 and m['sha256']=='df3b76b2f573fe4256912a82283093887281abfe36efbae84da8e39b1d625ab1'
f=Path(sys.argv[1]);h=hashlib.sha256();n=0
with f.open('xb') as o:
  for e in m['parts']:
    b=base64.b64decode((d/'parts'/e['n']).read_bytes(),validate=True)
    assert len(b)==e['count'] and hashlib.sha256(b).hexdigest()==e['h']
    n+=len(b);h.update(b);o.write(b)
assert n==8966532 and h.hexdigest()=='df3b76b2f573fe4256912a82283093887281abfe36efbae84da8e39b1d625ab1'
print('Verified exact archive SHA-256:',h.hexdigest())
