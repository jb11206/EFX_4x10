"""Two original-order enumerations; no SAT solver, downloaded service or CI."""
from pathlib import Path
import runpy,io,contextlib,itertools as I,sys,json
from functools import lru_cache
from collections import Counter
top=Path(__file__).resolve().parent.parent/'true-marked-exchange'
with contextlib.redirect_stdout(io.StringIO()):
 a=runpy.run_path(str(top/'check.py'));b=runpy.run_path(str(top/'independent.py'))
V=set(range(4));keys=a['s']['keys0'];assert len(keys)==754
def obligations(M,f):
 other=V-{f};o=set()
 for p in range(5):
  B={i for i in other if M[i]>>p&1}
  if not B:continue
  if not (M[f]>>p&1):o.update((i,j,p) for i,j in I.combinations(sorted(other),2))
  o.update((*sorted((k,r)),p) for k in B for r in other-{k})
 return sorted(o)
@lru_cache(None)
def possible(M,p,i,j,l,r,pools,n):
 marks=V-set(a['E'][p]);out=V-{i,j}
 if any(M[k]>>p&1 for k in out):return True
 # Different rank-generation and witness-priority order depending on n.
 for x,y in I.permutations(marks):
  if pools and any(t!=top and not (M[z]>>a['edge'](t,top)&1) for t,z,top in ((x,i,l.index(3)),(y,j,r.index(3)))):continue
  if n==0:
   if not any(l[u]>=l[x] and r[v]>=r[y] and any(M[o]>>a['edge'](*tuple(V-{u,v}))&1 for o in out) for u,v in I.permutations(V,2)):return False
  else:
   if not any(l[u]>=l[x] and r[v]>=r[y] for k in out for e in b['edges'] if b['pay'](M[k],b['key'](e)) for u,v in I.permutations(V-e)):return False
 return True
def run(M,n):
 # Remove only obligations already proved universally even without the anchor restriction.
 oo=[[(i,j,p) for i,j,p in obligations(M,f) if not (a['stocked'](M,f,p,i,j) if n==0 else b['good'](M,f,p,i,j))] for f in range(4)]
 if any(not q for q in oo):return 0
 ranks=(a['rank'](m) if n==0 else [tuple(t[k] for k in range(4)) for t in b['allowed'](m)] for m in M)
 allbasic=True
 for r in I.product(*ranks):
  def hit(pools):
   return any(all(possible(M,p,i,j,r[i],r[j],pools,n) for i,j,p in source_ob) for source_ob in oo)
  if allbasic and hit(False):continue
  allbasic=False
  if not hit(True):return 3  # this very tuple has no admissible F, even with pool filter
 return 1 if allbasic else 2
groups={i:set() for i in range(4)}
for M in sorted(keys):
 x,y=run(M,0),run(M,1);assert x==y
 groups[x].add(M)
assert list(map(len,groups.values()))==[595,30,6,123]
# Raw ordered supports independently recanonicalised against the frozen audited list.
mult=Counter()
for M in I.product(sorted(b['row']-{31}),repeat=4):
 if M[0]|M[1]|M[2]|M[3]!=31 or M.count(0)>1:continue
 k=b['canon'](tuple(sorted(M)))
 if k in keys:mult[k]+=1
assert set(mult)==keys and sum(mult.values())==60658
out=set()
for k in range(4):
 G=groups[k];print(('fixed F','extra price-dependent F','extra native-anchor filter','remaining')[k],len(G),'labelled',sum(mult[M] for M in G),'three-active',sum(M.count(0)>0 for M in G))
 if k<3:out|=G
assert len(out)==631 and sum(mult[M] for M in out)==51034 and sum(M.count(0)>0 for M in out)==48
if '--keys' in sys.argv:print(json.dumps({'fixed':sorted(groups[0]),'dynamicExtra':sorted(groups[1]),'anchorExtra':sorted(groups[2]),'remaining':sorted(groups[3])},separators=(',',':')))
print('PASS: identical 595/625/631 nested exact sets by two order/word enumerations; 123=14+109 remain in 754 only.')
