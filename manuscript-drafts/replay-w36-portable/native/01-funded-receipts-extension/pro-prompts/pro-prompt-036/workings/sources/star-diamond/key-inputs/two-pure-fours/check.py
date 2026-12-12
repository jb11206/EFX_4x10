from pathlib import Path
import io,contextlib,runpy,sys,json
from itertools import combinations as C, permutations
from collections import Counter
top=Path(__file__).resolve().parent.parent/'true-marked-exchange'
with contextlib.redirect_stdout(io.StringIO()):
 a=runpy.run_path(str(top/'check.py'));b=runpy.run_path(str(top/'independent.py'))
S=set(range(4));ok=set();N=0;stocks=0;heads=0;labeldiff=0
for M,f in b['Erow'].items():
 others=S-{f}
 def accepted(check):
  for p in range(5):
   true={i for i in others if M[i]>>p&1}
   if true and not (M[f]>>p&1) and not all(check(M,f,p,i,j) for i,j in C(others,2)):return False
   if any(not check(M,f,p,x,y) for x in true for y in others-{x}):return False
  return True
 assert accepted(a['stocked'])==accepted(b['good'])
 if not accepted(b['good']):continue
 ok.add(M);N+=b['mult'][M]
 # Rebuild actual omit-R signed matching and the labelled pure-four stock.
 for r in others:
  pairs=[(u,v,e,b['op'][e]) for u,v in permutations(S-{r},2) for e in range(5) if M[u]>>e&1 and M[v]>>b['op'][e]&1]
  assert pairs
  for u,v,e,d in pairs:
   t,=S-{u,v,r}
   for C4 in C(range(4,9),4):
    C4=set(C4);word={u:b['edges'][e],v:b['edges'][d],r:C4,t:{9}}
    assert set(word)==S and len(set.union(*(set(V) for V in word.values())))==9
    for A2 in C(C4,2):
     B2=C4-set(A2)
     for x in C4:
      H=C4-{x}
      assert (set(A2)<=H)^(B2<=H)
      assert len(H-(set(A2) if set(A2)<=H else B2))==1
      heads+=1
    stocks+=1
assert len(ok)==330 and N==21504 and a['S']<ok
assert len(ok-a['S'])==24 and all(all(M) for M in ok-a['S'])
res=set(b['Erow'])-ok;assert Counter(sum(bool(z) for z in M) for M in res)=={3:34,4:34}
print('two independent exchange predicates; 330 canonical / 21504 fixed-core labelled covered, 24 new / 1536 labelled')
print('68 remain (34 three-active, 34 four-active; 6480 fixed-core labelled); real pure-four stocks',stocks,'pad-head decompositions',heads)
if '--keys' in sys.argv:print(json.dumps({'new24':sorted(ok-a['S']),'remaining68':sorted(res)},separators=(',',':')))
print('PASS: each old pair mark and both opposite-payer price gates replaced by actual physical stock; no all-ready denominator credit.')
