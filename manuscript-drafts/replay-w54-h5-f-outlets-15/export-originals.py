"""Bind fresh successful reader output to the fifteen original support tuples."""
from pathlib import Path
import argparse,ast,hashlib,json,re
C=Path(__file__).resolve().parent
ap=argparse.ArgumentParser(description=__doc__)
ap.add_argument('stdout',type=Path,help='Fresh combined standard output of the native reader')
args=ap.parse_args()
h=lambda b:hashlib.sha256(b).hexdigest()
raw=(C/'ORIGINAL-OUTPUT-MAP.json').read_bytes()
manifest=json.loads(raw)
expected=manifest['native_outputs']
actual={}
for line in args.stdout.read_text().splitlines():
 a=re.fullmatch(r'(\[[^\]]+\]) ([0-9a-f]{64})',line)
 b=re.fullmatch(r'(whole-[a-z0-9-]+) (\d+) (\d+) ([0-9a-f]{64})',line)
 assert bool(a)^bool(b),line
 if a:
  keys=[ast.literal_eval(a[1])]
  key=','.join(map(str,keys[0]));sha=a[2];proof_count=None
 else:
  key=b[1];sha=b[4];proof_count=int(b[3]);keys=expected[key]['originals'];assert int(b[2])==len(keys) and proof_count>0
 assert key not in actual and key in expected and expected[key]==dict(originals=keys,native_whole_sha256=sha,price_proofs=proof_count),key
 actual[key]=keys
assert set(actual)==set(expected) and len(actual)==12
out=sorted(tuple(k) for ks in actual.values()for k in ks)
assert len(out)==len(set(out))==15 and all(len(v)==4 and max(x.bit_count()for x in v)==5 for v in out)
print(json.dumps(dict(originals=out,output_sha256=h(args.stdout.read_bytes()),output_map_sha256=h(raw)),sort_keys=True))
