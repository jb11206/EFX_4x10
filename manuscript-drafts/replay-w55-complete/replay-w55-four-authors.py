#!/usr/bin/env python3
"""Four exact original author kernels and an independent unrestricted-in-height-four labelled transfer."""
import base64,gzip,hashlib,json,os,re,shutil,subprocess,sys,tarfile
from pathlib import Path,PurePosixPath
if not __debug__ or sys.version_info<(3,11)or len(sys.argv)!=2:raise SystemExit('Use python3 -ISB replay-w55-four-authors.py NEW_OUTPUT_DIRECTORY (Python 3.11+ and C++17)')
root=Path(__file__).resolve().parent;out=Path(sys.argv[1]).resolve()
if out.exists()or out.is_relative_to(root):raise ValueError('Output must be new and outside the reader')
out.mkdir(parents=True,mode=0o700);scratch=out/'scratch';scratch.mkdir()
d=root/'manuscript-drafts/replay-w55-four-authors';a=d/'w55-h4-fixed-author-inputs.tar.xz';mem=root/'manuscript-drafts/replay-w55-membership/w55-membership.tar.xz'
H=lambda b:hashlib.sha256(b).hexdigest()
assert H(a.read_bytes())=='9de5fb1a184ce282d74aa21b0bfcb35d032bc8414a5c851d34ecce8a270dbe99' and H(mem.read_bytes())=='dfc44b691762f113ea9aca3fb5428a4c32db8db2ca1ded6d54c9d56119f63484'
seen=set()
with tarfile.open(a,'r:xz')as t:
 for m in t:
  p=PurePosixPath(m.name);assert m.isreg()and m.name not in seen and len(p.parts)>1 and all(re.fullmatch(r'[A-Za-z0-9][A-Za-z0-9_.-]*',c)for c in p.parts) and p.parts[0]in ('92','77','108','105','arguments')
  seen.add(m.name);b=t.extractfile(m).read();dst=out.joinpath(*p.parts);dst.parent.mkdir(parents=True,exist_ok=True)
  if len(p.parts)==3 and p.parts[1]in ('unit-prices','compact-prices'):
   assert re.fullmatch(r'[0-9]+-[012]-[0-9]+\.json',p.name);dst=Path(str(dst)+'.gz.b64');b=base64.b64encode(gzip.compress(b,mtime=0))+b'\n'
  elif dst.name.endswith('.cpp.txt'):dst=dst.with_suffix('')
  with dst.open('xb')as f:f.write(b)
assert len(seen)==1500
env={'PATH':os.environ.get('PATH',os.defpath),'LC_ALL':'C','HOME':str(scratch),'TMPDIR':str(scratch)}
if not shutil.which('c++',path=env['PATH']):raise ValueError('Mask 105 requires a local C++17 compiler on PATH')
def run(label,args,cwd):
 r=subprocess.run([sys.executable,'-ISB',*map(str,args)],cwd=cwd,env=env,stdout=subprocess.PIPE,stderr=subprocess.PIPE)
 (out/(label+'.txt')).write_bytes(r.stdout+r.stderr)
 if r.returncode:raise ValueError(label+' failed, read output')
 return r.stdout
# The historical fixed-105 checker accepts a JSON split manifest. Recreate an encoding of the exact
# original uncompressed proof JSON, and check all mathematical result fields before transferring.
p=out/'105';raw=(p/'actual-price-bodies.json').read_bytes();old=json.loads((p/'price-selection.json').read_bytes())
assert H(raw)==old['raw_sha256'];z=bytearray(gzip.compress(raw,compresslevel=9,mtime=0));z[9]=3;part=[]
for j,l in enumerate(range(0,len(z),20990)):
 n='physical-part%02d.gz.b64'%j;data=base64.b64encode(z[l:l+20990])+b'\n';(p/n).write_bytes(data);part.append([n,H(data)])
plan=p/'price-selection.json'
if part!=old['parts']:
 # zlib encoders on another platform can differ. Only the derived split-manifest digest may vary.
 q=dict(old,parts=part);plan=p/'portable-selection.json';plan.write_text(json.dumps(q))
with tarfile.open(mem,'r:xz') as t:
 originals={n:t.extractfile('inputs-native/'+ref+'.json').read() for n,ref in [(92,'E55H4first'),(77,'E55H4next1297'),(108,'D55h4fixed108'),(105,'E55H4last437')]}
actual=run('native-fixed-105',[p/'cold-fixed.py',plan],p);A=json.loads(actual);E=json.loads(originals[105])
assert A.pop('manifest_sha256')==H(plan.read_bytes()) and E.pop('manifest_sha256')==H((p/'price-selection.json').read_bytes()) and A==E
for m,s in [(92,'exact92.py'),(77,'exact77.py'),(108,'exact108.py')]:
 p=out/str(m);rr=run('native-fixed-'+str(m),[p/s],p);assert rr==originals[m]
for m in (92,77,108,105):
 p=out/str(m);run('support-clauses-'+str(m),[d/'check-transport.py','roots',m,p],p)
r=run('independent-transport',[d/'check-transport.py',mem,out],out);ans=json.loads(r)
# Alter a true exact price source, avoiding an outer checksum failure. All three Python kernels must reject.
negative="import base64,gzip,importlib,json,pathlib,sys; d=pathlib.Path(sys.argv[1]); sys.path.insert(0,str(d)); q=json.loads(gzip.decompress(base64.b64decode(next((d/'unit-prices').glob('*.b64')).read_bytes()))); q['original'][0]=0; importlib.import_module('replay-unit').verify(q,[])"
for m in (92,77,108):
 p=out/str(m);k=subprocess.run([sys.executable,'-ISB','-c',negative,p],env=env,cwd=p,stdout=subprocess.PIPE,stderr=subprocess.PIPE)
 assert k.returncode and b'AssertionError' in k.stderr and b"data['original']==s" in k.stderr,(m,k.stderr.decode()[-750:])
ans['semantic_price_mutations_rejected']=['changed fixed-92 source','changed fixed-77 source','changed fixed-108 source'];ans['whole_W55']=False;ans['whole_H4']=False;ans['unrestricted_EFX']=False
(out/'summary.json').write_text(json.dumps(ans,sort_keys=True,indent=2)+'\n');print(json.dumps(ans,sort_keys=True))
