import json
from itertools import product,permutations,combinations,combinations_with_replacement
from collections import Counter,defaultdict
E=((0,1),(0,2),(0,3),(1,2),(1,3),(2,3))
matchings=[(0,5),(1,4),(2,3)]
def feasible(m):
 return not (any(all(m>>k&1 for k in P) for P in matchings) and any(not any(m>>k&1 for k in P) for P in matchings))
ms=[m for m in range(32) if feasible(m)]
samples={}
for r in product(range(-5,6),repeat=4):
 s=[r[a]+r[b] for a,b in E]
 if s[-1]<0 and 0 not in s:samples[sum(1<<j for j in range(5) if s[j]>0)]=r
assert set(ms)==set(samples)
AUT=[(0,1,2,3),(1,0,2,3),(0,1,3,2),(1,0,3,2)]
def perm(m,a):return sum(1<<E.index(tuple(sorted((a[u],a[v])))) for i,(u,v) in enumerate(E[:5]) if m>>i&1)
action=[{m:perm(m,a) for m in ms} for a in AUT]
def canonical(B):return min(tuple(sorted(f[m] for m in B)) for f in action)
K=list(combinations(range(4),2));P=[(1,4),(4,1),(2,3),(3,2)]
def status(B):
 H=[{i,j} for i,j in K if any((B[i]>>u&1) and (B[j]>>v&1) for u,v in P)]
 return len(set.intersection(*H)) if H else -1
old1=[(3,9,10,20),(2,9,10,20),(2,3,9,20),(3,9,11,20),(3,10,11,20),(2,2,9,20),(2,9,11,20)]
from pathlib import Path
ledger=json.loads((Path(__file__).parent/'audited-ledger-754.json').read_text())
keys0={tuple(a) for a in ledger['remaining_conservative']}; assert len(keys0)==754
allorbits=Counter();label=Counter();nact=Counter();sol=defaultdict(list)
live=Counter(); liveL=Counter()
for B in combinations_with_replacement(ms,4):
 n=sum(x>0 for x in B)
 if n<3 or (B[0]|B[1]|B[2]|B[3])!=31 or B!=canonical(B):continue
 f=B.count(31);k=status(B)
 # labelled rows and four fixed named core vertices, physical h and five isolates fixed
 L={R for a in action for R in permutations(tuple(a[m] for m in B))}
 allorbits[n,k,f]+=1;label[n,k,f]+=len(L);nact[n]+=1
 if k==-1:sol['unmatched'].append(B)
 if B in keys0 or (f==0 and k==1 and B not in old1):
  assert (f,k)==(0,0) if B in keys0 else (f,k)==(0,1)
  sol['residual'+str(k)].append(B);live[n,k]+=1; liveL[n,k]+=len(L)
assert len(sol['residual1'])==398
assert all(canonical(b)==b and status(b)==1 for b in old1)
print('canonical all',nact,'literal',sum(label.values()),'fixed core')
print('counts by active; matched/unmatched',[(n,k,sum(c for (m,j,f),c in allorbits.items() if m==n and (j<0)==(k<0)),sum(c for (m,j,f),c in label.items() if m==n and (j<0)==(k<0))) for n in (3,4) for k in (0,-1)])
print('conservative survivors orbits',sorted(live.items()),'literal masks',sorted(liveL.items()))
print('unmatched',sol['unmatched'])
assert [len(sol[a]) for a in ['residual0','residual1','unmatched']]==[754,398,2]
assert set(sol['residual0'])==keys0 and set(sol['unmatched'])=={(0,1,1,31),(1,1,1,31)}
assert dict(live)=={(3,0):62,(3,1):85,(4,0):692,(4,1):313}
assert dict(liveL)=={(3,0):5136,(3,1):6960,(4,0):55522,(4,1):21024}
# Realise each row also on the full physical inventory. Core prices lie in [11,21],
# isolates have base 1, common h base 32; nonzero signed margins are preserved.
for m,r in samples.items():
 p=[2048*(16+x)+(1<<j) for j,x in enumerate(r)]+[2048+(1<<j) for j in range(4,9)]+[2048*32+(1<<9)]
 assert max(p)==p[-1] and min(p)>0
 assert len({sum(p[j] for j in U) for k in range(11) for U in combinations(range(10),k)})==1024
 paid={tuple(e) for e in combinations(range(9),2) if sum(p[j] for j in e)>p[-1]}
 assert paid=={E[j] for j in range(5) if m>>j&1}
assert len(samples)==23
import sys
if '--keys' in sys.argv:print(json.dumps(sol,sort_keys=True,separators=(',',':')))
print('PASS: 23 genuine single-row realisations, 2411 canonical and 180371 fixed-core labelled supports; 754/398 separate, two mutually exclusive unmatched keys.')
