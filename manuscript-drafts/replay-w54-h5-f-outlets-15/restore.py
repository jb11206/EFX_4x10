from pathlib import Path
import base64,hashlib,json,sys
D=Path(__file__).resolve().parent
M=json.loads((D/'PARTS.json').read_bytes())
assert len(sys.argv)==2 and M['sha256']=='0229e31fb36ab574e8e4e86f14347f92ab602571d2a0b66105d949430914f2fc'
h=hashlib.sha256();n=0
with Path(sys.argv[1]).open('xb') as f:
 for p in M['parts']:
  b=base64.b64decode((D/p['n']).read_bytes(),validate=True)
  assert len(b)==p['count'] and hashlib.sha256(b).hexdigest()==p['sha256']
  h.update(b);n+=len(b);f.write(b)
assert n==2078764 and h.hexdigest()=='0229e31fb36ab574e8e4e86f14347f92ab602571d2a0b66105d949430914f2fc'
print('Verified exact archive SHA-256:',h.hexdigest())
