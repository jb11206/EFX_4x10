"""Finite two-author retained-source atlas after the already independently checked five-source-ledger.py screen."""
import json,sys,itertools as it,functools,collections
from pathlib import Path
import hashlib
prior=Path(__file__).with_name('prior-five-source-ledger.py').read_bytes()
assert hashlib.sha256(prior).hexdigest()=='382ad9d0e1c80e3c88f0e5eac67a625b0c6c8c191f34bc7ad9fbafc04275b4bf'
src=prior.decode().split('raw= open')[0]
src=src.replace('return len(result)','return result');loc={};exec(compile(src,'retained-base','exec'),loc)
search=loc['search'];E=((0,1),(0,2),(0,3),(1,2),(1,3))
G=set(range(9));pn=lambda m:{frozenset(map(str,E[j]))for j in range(5)if m>>j&1}
empty0=lambda q:sum(1<<int(i)for i in q);E0=[sum(1<<i for i in e)for e in E]
f0=lambda x:tuple(i for i in range(9)if x>>i&1)
def aut(a,b):
 out=[]
 for p in it.permutations(range(4)):
  cp=lambda m:{tuple(sorted((p[i],p[j])))for h,(i,j)in enumerate(E)if m>>h&1}
  if cp(a)=={E[h]for h in range(5)if a>>h&1}and cp(b)=={E[h]for h in range(5)if b>>h&1}:out.append(p)
 return out
def one(a,b):
 raw=search(frozenset(pn(a)),frozenset(pn(b)));ps=aut(a,b); cs=set()
 for s,t,v in raw:
  so,to,vo=map(empty0,(s,t,v))
  for g in f0(so):
   P=(so^(1<<g),vo,to,512)
   z0=[]
   for pi in ps:
    used=4; qq=[]
    for z in P:
     n=(z&496).bit_count(); qq.append((z&512)|sum(1<<pi[j]for j in f0(z&15))|(((1<<n)-1)<<used));used+=n
    z0.append(tuple(qq))
   cs.add(min(z0))
 out=collections.Counter();details=[]
 for w,p,t,h in sorted(cs):
  S=511^p^t; cls='w3'
  if S.bit_count()==4:
   e=E0.index(p);op=15^p
   if p==3:
    cls='central-shared'if a>>e&1 else'central-unique'
   elif (a>>(E0.index(op)))&1:cls='mixed-shared-opposite'if a>>e&1 else'mixed-unique-opposite'
   else:cls='mixed-shared-noop'if a>>e&1 else'mixed-unique-noop'
  out[cls]+=1;details.append([w,p,t,cls])
 return len(raw),out,details
def books():
 def ok(m):
  es={E[j]for j in range(5)if m>>j&1}
  for n in range(2,5):
   for H in it.combinations(range(4),n):
    if not any(all(tuple(sorted((i,k)))in es for k in H if i!=k)or
               all(tuple(sorted((i,k)))not in es for k in H if i!=k)for i in H):return False
  return True
 masks=[m for m in range(1,32)if ok(m)];per=aut(31,31)
 t=lambda m,p:sum(1<<E.index(tuple(sorted((p[x],p[y]))))for j,(x,y)in enumerate(E)if m>>j&1)
 canon=lambda a,b:min(tuple(sorted((t(a,p),t(b,p))))for p in per)
 all0={canon(a,b)for a in masks for b in masks if a|b==31}
 matched={canon(a,b)for a in masks for b in masks if a|b==31 and any(not(E0[i]&E0[j])for i in range(5)for j in range(5)if (a>>i)&(b>>j)&1)}
 assert len(all0)==22 and len(matched)==21 and all0-matched=={(1,31)}
 return sorted(matched)
def check(path):
 actual=[]
 for m,n in books():
  for a,b in ([(m,n)]if m==n else [(m,n),(n,m)]):
   k,o,d=one(a,b);actual.append([a,b,k,d])
 assert actual==json.loads(Path(path).read_text());print('PASS independent 22-book census; all 21 matched books, both chosen-able source orientations, geometry identical to frozen ledger')
 return actual
if __name__=='__main__':check(sys.argv[1])
