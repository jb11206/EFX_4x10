"""Standalone solver-free actual physical word, integer cancellation and RUP replay."""
import diamond_board as board,json,zlib,sys
from pathlib import Path
H=Path(__file__).parent
def verify(d):
 words=json.loads((H/f'final-words-{d}.json').read_text());K,CL=board.board(d,words)
 # Every variable is a (40-dimensional integer price coefficient vector, affine lower threshold).
 pack=json.loads(zlib.decompress((H/f'final-bills-{d}.z').read_bytes()))
 F=[tuple(((a>>j&1)-(b>>j&1))if row==r else 0 for row in range(4)for j in range(10))+(delta,)for r,a,b,delta in K]
 for x in pack['extra']:assert len(x)==41 and all(type(v)==int for v in x);F.append(tuple(x))
 assert len(set(F))==len(F)
 for b in pack['bills']:
  c=[];tot=[0]*41;strict=False
  for s,w in b:
   assert type(s)==int and s and abs(s)<=len(F) and type(w)==int and w>0
   c.append(s);sg=1 if s<0 else -1
   strict |= s>0
   for j,x in enumerate(F[abs(s)-1]):tot[j]+=sg*w*x
  assert len(c)>0 and len(c)==len(set(c)) and not any(tot[:40])
  assert tot[40]>0 or tot[40]==0 and strict
  CL.append(c)
 proof=zlib.decompress((H/f'final-rup-{d}.z').read_bytes()).decode();db={j+1:c for j,c in enumerate(CL)}
 last=len(CL);n=0;finish=False
 for line in proof.splitlines():
  p=line.split()
  if not p or p[0]=='c':continue
  if p[1]=='d':
   assert p[-1]=='0'
   for j in map(int,p[2:-1]):db.pop(j,None)
   continue
  assert not finish
  q=list(map(int,p));j=q[0];sep=q.index(0);c=q[1:sep];hints=q[sep+1:-1]
  assert j>last and q[-1]==0 and hints and all(h>0 and h in db for h in hints)
  assert all(0<abs(s)<=len(F)for s in c)
  state={-s for s in c};hit=False
  for h in hints:
   assert not hit and not any(s in state for s in db[h]);u={s for s in db[h]if -s not in state}
   if u:assert len(u)==1;state.update(u)
   else:hit=True
  assert hit;db[j]=c;last=j;n+=1;finish=not c
 assert finish and n
 print('PASS original diamond split mark',d,'physical',len(words),'complete',sum(not b for w,b in words),'stock',sum(b for w,b in words),'variables',len(F),'integer bills',len(pack['bills']),'positive-hint RUP',n,flush=True)
if __name__=='__main__':
 for d in(map(int,sys.argv[1:])if len(sys.argv)>1 else(range(1,8))):verify(d)
