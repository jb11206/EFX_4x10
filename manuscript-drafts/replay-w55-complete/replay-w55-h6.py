#!/usr/bin/env python3
"""Read the three actual width families at W55 height six and bind each original first-use key."""
import base64,collections,gzip,hashlib,json,os,shutil,re,subprocess,sys,tarfile
from pathlib import Path,PurePosixPath
if not __debug__ or sys.version_info<(3,11) or len(sys.argv)!=2:raise SystemExit("Use python3 -ISB replay-w55-h6.py NEW_OUTPUT_DIRECTORY (Python 3.11+)")
root=Path(__file__).resolve().parent;out=Path(sys.argv[1]).resolve()
if out.exists() or out.is_relative_to(root):raise ValueError("Use a new output directory outside the reader")
out.mkdir(parents=True,mode=0o700);wk=out/'height';wk.mkdir();tmp=out/'scratch';tmp.mkdir()
def sha(b):return hashlib.sha256(b).hexdigest()
def frozen(p,h):
 with p.open('rb') as f:assert hashlib.file_digest(f,'sha256').hexdigest()==h
pack=root/'manuscript-drafts/replay-w55-h6/w55-h6-inputs.tar.xz';frozen(pack,'2c3cbdf49c8e468e3033e3ec80b400e7396c95cad7ddb4913aca591b8e89f479')
membership=root/'manuscript-drafts/replay-w55-membership/w55-membership.tar.xz';frozen(membership,'dfc44b691762f113ea9aca3fb5428a4c32db8db2ca1ded6d54c9d56119f63484')
seen=set();counts=collections.Counter()
with tarfile.open(pack,'r:xz') as t:
 for m in t:
  n=m.name;path=PurePosixPath(n);assert m.isreg()and n not in seen and len(path.parts)>1 and all(re.fullmatch(r'[A-Za-z0-9][A-Za-z0-9_.-]*',c)and c not in ('.','..')for c in path.parts)
  seen.add(n);kind=path.parts[0];b=t.extractfile(m).read();counts[kind]+=1
  if kind=='bodies':
   s,n=path.parts[1:];assert s in ('billing','tree-prices','sat-prices','signed-delta','compact-prices') and re.fullmatch(r'[0-9]+-[12]-[0-9]+\.json',n)
   dst=wk/s/(n+'.gz.b64');b=base64.b64encode(gzip.compress(b,mtime=0))+b'\n'
  else:
   assert kind in ('height','widths','arguments') and path.suffix in ('.py','.md','.json','.lrat');dst=out.joinpath(*path.parts)
  dst.parent.mkdir(parents=True,exist_ok=True)
  with dst.open('xb')as f:f.write(b)
assert counts=={'arguments': 13, 'bodies': 349, 'height': 22, 'widths': 104}
native=wk/'native-originals';native.mkdir();allad={};ordered=[]
with tarfile.open(membership,'r:xz') as t:
 m=json.loads(gzip.decompress(base64.b64decode(t.extractfile('registry-v17/ALL-ORIGINALS.json.gz.b64').read())))
 ads={tuple(b):m['native_receipts'][j]['id'] for b,j in m['map'] if max(q.bit_count()for q in b)==6}
 for j in range(15):
  name='E55h6paid'+str(j);data=t.extractfile('inputs-native/'+name+'.json').read();(native/('H6-%02d.json'%j)).write_bytes(data)
  bk=list(map(tuple,json.loads(data)['whole_original_books']));assert len(bk)==len(set(bk))==(2000 if j<14 else 1298)
  assert not (set(allad)&set(bk));allad.update((k,name)for k in bk);ordered.extend(bk)
def bind(books,addr):
 if len(books)!=29298 or len(set(books))!=29298 or set(books)!=set(addr):raise ValueError('Changed or duplicated an original key')
assert allad==ads and ordered==sorted(ordered);bind(ordered,ads)
env={'PATH':os.defpath,'LC_ALL':'C','TMPDIR':str(tmp),'HOME':str(tmp)}
def run(name,args,d,expected):
 p=subprocess.run([sys.executable,'-ISB',*map(str,args)],cwd=d,env=env,stdout=subprocess.PIPE,stderr=subprocess.PIPE)
 (out/(name+'.txt')).write_bytes(p.stdout+p.stderr)
 if p.returncode or sha(p.stdout)!=expected:raise ValueError(name+' failed (see output)')
 return p.stdout
families={'bank':'aec6cc3a56fecf049ffd13671c30286e8d8f8a51bb2d39ce9c3678c4091fef8f','quiet05':'fc678cc822999a44dc90210e279ed4586325aa28672856c0ffd16338483a3452','quiet24':'1827ae26108542e0b11308155c05fcb3d4441898c6d2492565c447f7099f5490','wide':'d98d59cd53ff25ee27418288ca4394d522b5efa656ec662d5cc67de0029bd612'}
for name,h in families.items():
 d=out/'widths'/name;sc,=d.glob('replay_*.py');run('width-'+name,[sc],d,h)
def runstage(script,ref):
 f=wk/ref;b=f.read_bytes();actual=run(script[:-3],[wk/script],wk,sha(b));assert b==actual
for stage,ref in [('replay-base.py','BASE.json'),('replay-prices.py','SHORT-PASS.json'),('replay-trees.py','TREE-PASS-01.json'),('replay-signed.py','SIGNED-01.json')]:runstage(stage,ref)
for f in (wk/'signed-delta').glob('*.b64'):
 dst=wk/'sat-prices'/f.name;assert not dst.exists();shutil.copyfile(f,dst)
runstage('replay-menu.py','COMBINED-01.json');runstage('whole55.py','H6-WHOLE-NATIVE.json')
j=json.loads((out/'whole55.txt').read_bytes());assert j['canonical_necessary_originals']==29298 and j['actual_offers_stages']==[302,19,28] and j['still_open_originals']==0 and j['whole_height'] and not j['whole_worksheet']
assert j['canonical_genuine_domain_sha256']==sha((json.dumps(ordered,separators=(',',':'))+'\n').encode())
# Required failures after changing physical evidence, not just tripping outer file hashes.
controls=[]
def check_rejection(tag,args,d,find):
 p=subprocess.run([sys.executable,'-ISB',*map(str,args)],cwd=d,env=env,stdout=subprocess.PIPE,stderr=subprocess.PIPE)
 if not p.returncode or find.encode() not in p.stderr:raise ValueError('Wrong rejection of '+tag+': '+p.stderr.decode()[-400:])
 controls.append(tag)
s=out/'widths/bank';c=s/'checked/cone-00.integer.json';b=c.read_bytes();v=json.loads(b);v['fees'][0][1]=[0]*len(v['fees'][0][1]);c.write_text(json.dumps(v))
try:check_rejection('zero-width-two-integer-fee',[next(s.glob('replay_*.py')),'0'],s,'any(x>0 and s==1')
finally:c.write_bytes(b)
s=out/'widths/wide';c=s/'checked/cone-00.lrat';b=c.read_bytes();c.write_bytes(b'')
try:check_rejection('absent-width-four-empty-clause',[next(s.glob('replay_*.py')),'0'],s,'No certified empty clause')
finally:c.write_bytes(b)
c=next((wk/'billing').glob('*.b64'));b=c.read_bytes();v=json.loads(gzip.decompress(base64.b64decode(b)));v['original'][0]=0;c.write_bytes(base64.b64encode(gzip.compress(json.dumps(v).encode(),mtime=0)))
try:check_rejection('wrong-width-three-physical-source',[wk/'replay-prices.py'],wk,"data['original']==s")
finally:c.write_bytes(b)
try:bind(ordered[:-1]+[ordered[0]],ads)
except ValueError:controls.append('substituted-original-key-with-count-preserved')
else:raise ValueError('Original key substitution accepted')
ss={'scope':'W55 H6 at the W2/W3 selected-profile and attained-source inlet only','whole_W55':False,'unrestricted_EFX':False,
'whole_height_six_originals':len(ordered),'first_use_shards':15,'width_two_correctly_priced_types':22,'width_two_excluded_by_literal_head':16,
'width_three_source_orbits':196,'width_three_original_offer_groups':[302,19,28],'width_four_source_types':8,
'width_four_local_price_branches':10,'domain_sha256':j['canonical_genuine_domain_sha256'],'semantic_mutations_rejected':controls}
(out/'summary.json').write_text(json.dumps(ss,indent=2,sort_keys=True)+'\n');print(json.dumps(ss,sort_keys=True))
