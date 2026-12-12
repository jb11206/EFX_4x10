#!/usr/bin/env python3
"""Whole W55 height four from six original author kernels. No rank assumption."""
import base64,collections,gzip,hashlib,itertools,json,os,re,runpy,subprocess,sys,tarfile
from pathlib import Path,PurePosixPath
if not __debug__ or sys.version_info<(3,11)or len(sys.argv)!=2:raise SystemExit('Use python3 -ISB replay-w55-h4.py NEW-OUTPUT; requires C++17')
d=Path(__file__).resolve().parent;out=Path(sys.argv[1]).resolve()
if out.exists()or out.is_relative_to(d):raise ValueError('New output outside the reader needed')
out.mkdir(mode=0o700,parents=True);H=lambda b:hashlib.sha256(b).hexdigest();J=lambda p:json.loads(p.read_bytes())
arc=d/'manuscript-drafts/replay-w55-h4/w55-final-two-inputs.tar.xz';old=d/'replay-w55-four-authors.py';bridge=d/'manuscript-drafts/replay-w55-four-authors/check-transport.py';assert H(arc.read_bytes())=='aa5f4e197cfc421f950336073be2d11849f6b259e3df381698af4a6919b9f8ae'and H(old.read_bytes())=='e91dbf96ce177e2b2227d360e1bf76436c9d01312c0e912abe24b93fb043c21d'and H(bridge.read_bytes())=='f711dc893d358af2ec9dc607fd0a8b7319e08d7cffab0f8d9a728c1de2211891'
env={'LC_ALL':'C','PATH':os.environ.get('PATH',os.defpath),'HOME':str(out),'TMPDIR':str(out)}
def run(label,argv,cwd):
 p=subprocess.run([sys.executable,'-ISB',*map(str,argv)],cwd=cwd,env=env,capture_output=True);(out/(label+'.txt')).write_bytes(p.stdout+p.stderr)
 if p.returncode:raise ValueError(label+' failed. Inspect its log.')
 return p.stdout
z=out/'four';run('first-four',[old,z],d)
seen=set()
with tarfile.open(arc,'r:xz')as t:
 for m in t:
  p=PurePosixPath(m.name);assert m.isreg()and m.name not in seen and all(re.fullmatch(r'[A-Za-z0-9][a-zA-Z0-9_.-]*',n)for n in p.parts)and(p.parts[0]in('43','75')or m.name=='original-witness-argument.md');seen.add(m.name);b=t.extractfile(m).read();dest=out.joinpath(*p.parts);dest.parent.mkdir(parents=True,exist_ok=True)
  if len(p.parts)==3:
   assert p.parts[1]in('compact-prices','unit-prices') and re.fullmatch(r'[0-9]+-[12]-[0-9]+\.json',p.name);dest=Path(str(dest)+'.gz.b64');b=base64.b64encode(gzip.compress(b,mtime=0))+b'\n'
  with dest.open('xb')as f:f.write(b)
assert len(seen)==1412
k=runpy.run_path(str(bridge));guards=k['guards'];P=k['P'];K=set(k['independent_h5']());enc=k['enc'];four=J(z/'transports.json')
cover={}
for m,rr in four.items():
 for B,w,p,t in rr:cover.setdefault(tuple(B),[int(m),w,p,t])
before=set(cover);assert len(before)==11781
tall={}
for m,sha,noma in [(43,'bc7b27be31d9a27de207c318da4708d02e6f12aa7190cc7dc51b67ccdb7fabf9','70043c2525440a94ffaac9003cc41fbec94f6543b043d1cef7e24413284b52c7'),(75,'946cb5accf2677506dc750e8a90d0c9f248de778bff10227b94c18a54e2949db','00deba124d330b9c2dde23bd6048a84aa3f1b0a3da84dc84f8c05004bea627bb')]:
 f=out/str(m);run('last-'+str(m),[f/'verify-batch.py'],f);assert H((f/'WHOLE-ORIGINALS.json').read_bytes())==sha and H((f/'PHYSICAL-NOMINEES.json').read_bytes())==noma
 F=runpy.run_path(str(f/'shortest55.py'));hot={e for j,e in enumerate(k['G'])if m>>j&1};cl=k['normal'](k['clauses'](m));assert hot==F['PAYER']and len(cl)==69
 offers=0
 for s in F['sources']():
  _,a,b,u,sp=s
  for c,y in F['offers'](s):
   r,ll=F['forced'](s,c,y);assert k['normal'](ll)==cl|{frozenset([(1,u|sp,a),(2,u|sp,b)])};assert all((0,e,512)in r for e in hot)and all((0,512,e)in r for e in set(k['G'])-hot);offers+=1
 rec=J(f/'WHOLE-ORIGINALS.json');assert offers==rec['distinct_authentic_escrow_offers']
 n=0;added=0
 for B in sorted(K):
  cand=next(((w,p,t)for w,x in enumerate(B)for p,t in P if t[x]==m),None)
  if cand is None:continue
  w,p,t=cand
  for perm in itertools.permutations([a for a in range(4)if a!=w]):guards(tuple(t[B[a]]for a in(w,*perm)),m)
  n+=1
  if B not in cover:cover[B]=[m,w,p,[t[i]for i in B]];added+=1
 assert n==rec['complete_author_orbit_domain'];tall[m]={'all_actual_keys':n,'increment_beyond_previous_authors':added,'original_layouts':len(F['sources']()),'offers':offers}
 mut="import base64,gzip,json,importlib,sys,pathlib;d=pathlib.Path(sys.argv[1]);sys.path.insert(0,str(d));q=json.loads(gzip.decompress(base64.b64decode(next((d/'unit-prices').glob('*.b64')).read_bytes())));q['original'][0]=0;importlib.import_module('replay-unit').verify(q,[])"
 bad=subprocess.run([sys.executable,'-ISB','-c',mut,str(f)],cwd=f,env=env,capture_output=True)
 assert bad.returncode and b'AssertionError'in bad.stderr and b"data['original']==s"in bad.stderr
rem={tuple(x)for x in J(z/'missing-h4.json')};assert len(rem)==1346 and rem<=set(cover)-before and K==set(cover)and len(K)==13369
assert len({row[0]for row in cover.values()})==6
pay=enc([[k,*v]for k,v in sorted(cover.items())]);(out/'checked-h4-originals.json').write_bytes(pay);ans={'H4_native_originals':len(cover),'height4_whole':True,'remaining':0,'previous_rank_plus_four_cut':12023,'added_beyond_previous_cut':len(rem),'all_six_without_rank':len(cover),'last_two':tall,'source_binding_negative_controls':2,'labelled_witness_sha256':H(pay),'whole_W55':False,'unrestricted_EFX':False};(out/'summary.json').write_text(json.dumps(ans,indent=2)+'\n');print(json.dumps(ans,sort_keys=True))
