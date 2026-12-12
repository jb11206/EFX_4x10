"""Original G06 physical census with bounded pure caches and disjoint physical chunks; original check formulae and final reporting unchanged."""
from pathlib import Path
import argparse,sys,hashlib,io,contextlib,json,math,functools
if not __debug__:raise SystemExit('assertions required')
p=argparse.ArgumentParser();p.add_argument('root',type=Path);p.add_argument('state',type=Path);p.add_argument('mode',choices=['prepare','prepare-independent','part','join','all']);p.add_argument('part',type=int,nargs='?');a=p.parse_args()
d=a.root.resolve();s=a.state.resolve();s.mkdir(exist_ok=True);H=lambda v:hashlib.sha256(v).hexdigest();J=lambda x:json.dumps(x,separators=(',',':')).encode()
source=d/'support-census.py';ob=source.read_bytes();assert H(ob)=='ed1350359a4cbcd538d9b8cee14a0d30aa8919a554295dd9a80fab20071c6670';orig=ob.decode()
ip=d/'independent-support.py';ib=ip.read_bytes();assert H(ib)=='c9798b45dd8fda3a9213adab2cf8281e79cf9b0bb1fe91494fbc46fd03f700ff'
# Only the retention of exact pure values changes. The physical enumeration, trybook function, classification loop and original stdout printer are immutable.
t=orig
for name in ['weak_cover','maxmark','omitted','can_donate']:
 k='@lru_cache(None)\ndef '+name+'(';assert t.count(k)==1;t=t.replace(k,'@lru_cache(8192)\ndef '+name+'(')
# The image of a mask under a fixed permutation is a pure function on the 128 masks and 12 automorphisms.
k='def aut(m,a):';assert t.count(k)==1;t=t.replace(k,'@lru_cache(None)\n'+k)
i=t.index('bs=tuple(b for ');j=t.index('\n',i);k=t.index('R={0:[]');u=t.index("print(spec,'rowMasks'")
sys.argv=[str(source),'03 04 13 14 23 24 34']
ns={'__name__':'__main__','__file__':str(source)}
def execute(v,n=ns):exec(compile(v,str(source),'exec'),n)
def idplan():
 n={};q=io.StringIO()
 with contextlib.redirect_stdout(q):exec(compile(ib,str(ip),'exec'),n)
 v=sorted(b for h in n['B'].values()for b in h);assert len(v)==len(set(v))==37450
 return v
plan=s/'plan.json';proof=s/'native-plan.sha256';N=37450;W=256;chunks=math.ceil(N/W)
def prep(check):
 v=idplan();b=J(v)
 if plan.exists():assert plan.read_bytes()==b
 else:plan.write_bytes(b)
 if check:
  n={};execute(t[:j],n);assert list(n['bs'])==v and J(n['bs'])==b
  proof.write_text(H(b)+'\n')
 return v
if a.mode in ('prepare','prepare-independent','all'):prep(a.mode!='prepare-independent')
if a.mode.startswith('prepare'):raise SystemExit
# The external segmented audit can provision its independently generated candidate universe before native enumeration finishes.
v=[tuple(b)for b in json.loads(plan.read_bytes())];assert len(v)==N and v==sorted(set(v))
if a.mode in ('all','part'):
 execute(t[:i]+t[j:k]);inds=[a.part]if a.mode=='part'else range(chunks)
 for c in inds:
  assert 0<=c<chunks;target=s/('chunk-%03d.json'%c);vs=v[c*W:(c+1)*W];ns['bs']=vs;execute(t[k:u]);r=ns['R']
  assert sorted([b for h in range(3)for b,z in r[h]]+r[3])==vs
  if target.exists():assert target.read_bytes()==J(r)
  else:
   tmp=target.with_suffix('.tmp');tmp.write_bytes(J(r));tmp.replace(target)
if a.mode in ('all','join'):
 assert proof.read_text().strip()==H(J(v));assert v==idplan()
 rr={h:[]for h in range(4)}
 for c in range(chunks):
  raw=json.loads((s/('chunk-%03d.json'%c)).read_bytes());vs=v[c*W:(c+1)*W];r={h:[(tuple(b),tuple(z))for b,z in raw[str(h)]]for h in range(3)};r[3]=[tuple(b)for b in raw['3']]
  assert sorted([b for h in range(3)for b,z in r[h]]+r[3])==vs
  for h in rr:rr[h].extend(r[h])
 assert sum(len(rr[h])for h in range(3))==2902 and len(rr[3])==34548
 heights=lambda bs:[sum(1 for b in bs if max(z.bit_count()for z in b)==h)for h in range(2,8)]
 by=heights([b for k in range(3)for b,z in rr[k]]);assert [sum(by[:3]),*by[3:]]==[677,921,1054,250],by
 execute(t[:i]+t[j:k]);ns['bs']=tuple(v);ns['R']=rr;execute(t[u:])
