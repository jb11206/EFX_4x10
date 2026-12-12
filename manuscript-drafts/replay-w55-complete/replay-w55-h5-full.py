#!/usr/bin/env python3
"""Complete H5 original source replay and exact labelled transport, independent of historical 107 hand dispatches."""
import hashlib,itertools,json,os,re,runpy,subprocess,sys,tarfile
from pathlib import Path,PurePosixPath
if not __debug__ or sys.version_info<(3,11)or len(sys.argv)!=2:raise SystemExit('Use python3 -ISB replay-w55-h5-full.py NEW-OUTPUT; C++17 needed for the other author classes')
d=Path(__file__).resolve().parent;out=Path(sys.argv[1]).resolve()
if out.exists()or out.is_relative_to(d):raise ValueError('New output outside the reader required')
out.mkdir(parents=True,mode=0o700);h=lambda b:hashlib.sha256(b).hexdigest();J=lambda f:json.loads(f.read_bytes())
q=d/'manuscript-drafts/replay-w55-h5-full';a=q/'w55-uniform-107-bodies.tar.xz';bridge=d/'manuscript-drafts/replay-w55-five-authors/check-transport.py';first=d/'replay-w55-five-authors.py'
assert h(a.read_bytes())=='16905d91f9aca8e52de410334a49446fee48b6dc265a04704b6cc96e7d24a0bd'and h(bridge.read_bytes())=='1d118b912dc97c5dad9b7737ca8e16ab7c7aa0fb77b4832210fc6d573027d674'and h(first.read_bytes())=='1e97b78cbff6bf1d5f02702e28081d81b213bd4aa9dcf61e63d676fed81c3daf'
env={'LC_ALL':'C','PATH':os.environ.get('PATH',os.defpath),'HOME':str(out),'TMPDIR':str(out)}
def native(label,args,cwd):
 p=subprocess.run([sys.executable,'-ISB',*map(str,args)],cwd=cwd,env=env,capture_output=True);(out/(label+'.txt')).write_bytes(p.stdout+p.stderr)
 if p.returncode:raise ValueError(label+' failed; see captured output')
 return p.stdout
old=out/'other-authors';native('three-source-kernels',[first,old],d);K=set(runpy.run_path(str(bridge))['independent_h5']());cert={};oldtr=J(old/'transports.json')
for m,books in oldtr.items():
 for b,w,p,nb in books:cert.setdefault(tuple(b),[int(m),w,p,nb])
prev=set(cert);assert len(prev)==24786
data=out/'uniform107';data.mkdir();seen=set()
with tarfile.open(a,'r:xz') as t:
 for f in t:
  p=PurePosixPath(f.name);assert f.isreg()and f.name not in seen and all(re.fullmatch(r'[A-Za-z0-9][A-Za-z0-9_.-]*',s)for s in p.parts);seen.add(f.name)
  assert len(p.parts)==1 and f.name.endswith('.py')or len(p.parts)==2 and p.parts[0]in('signed','direct','split')and p.name.endswith('.json')
  dest=data.joinpath(*p.parts);dest.parent.mkdir(exist_ok=True);dest.write_bytes(t.extractfile(f).read())
assert len(seen)==386
checked=json.loads(native('all-107-integers-and-words',[q/'check-107.py',data],data))
gre=runpy.run_path(str(bridge));guards=gre['guards'];P=gre['P'];fam=set();perms={}
for b in sorted(K):
 who=next((i for i,v in enumerate(b)if v==107),None)
 if who is None:continue
 # Each graph symmetry fixes mask 107. The identity therefore gives an original, not a relabelled-price surrogate.
 ident,t=next((p,t)for p,t in P if tuple(p)==tuple(range(6)));assert t[107]==107
 for pose in itertools.permutations([k for k in range(4)if k!=who]):guards(tuple(t[b[i]]for i in(who,*pose)),107)
 fam.add(b);cert.setdefault(b,[107,who,list(ident),list(b)])
assert len(fam)==4114 and sum(0 in b for b in fam)==164 and len(fam&prev)==1683 and set(cert)==K and len(K)==27217
pay=gre['enc']([[list(k),*v]for k,v in sorted(cert.items())]);(out/'checked-h5-originals.json').write_bytes(pay);ans={'H5_whole':True,'canonical_originals':len(K),'selected_107':len(fam),'three_active_107':164,'four_active_107':3950,'other_author_union':len(prev),'intersection':len(fam&prev),'no_rank_or_old_107_hand_premise':True,'checked_proofs':checked,'labelled_witness_sha256':h(pay),'whole_W55':False,'unrestricted_EFX':False};(out/'summary.json').write_text(json.dumps(ans,indent=2)+'\n');print(json.dumps(ans,sort_keys=True))
