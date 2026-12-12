"""Independent kernel: supplied source and original rows only. Boolean propagation and integer arithmetic on signed physical ten-good comparisons. No discovery, optimisation or network."""
from collections import defaultdict,deque
from functools import reduce
from math import gcd
import subprocess
def verify(ch,P,rows,cls,v,prog):
 assert v['chart']==ch;A=0
 def neg(f):g,t=f;return tuple(-x for x in g),1-t
 atoms=[];m={};strictint=lambda v:type(v)is int
 for n,(g,t)in enumerate(v['atoms'],1):
  assert len(g)==40 and all(strictint(x)for x in g)and strictint(t)and t in (0,1)and reduce(gcd,map(abs,g))==1
  f=(tuple(g),t);assert f not in m and neg(f)not in m;atoms.append(f);m[f]=n;m[neg(f)]=-n
 def form(i,a,b):
  if a==b:return False
  assert all(strictint(x)for x in (i,a,b))and 0<=i<4 and 0<=a<1024 and 0<=b<1024
  return m[((0,)*(i*10)+tuple((a>>k&1)-(b>>k&1)for k in range(10))+(0,)*(30-i*10),1)]
 def lit(C):assert len(set(C))==len(C) and all(strictint(x)and 0<abs(x)<=len(atoms)for x in C)
 F=[];occ=defaultdict(list);units=set();empty=False
 def reg(C):
  nonlocal empty
  lit(C);k=len(F);F.append(C)
  if not C:empty=True
  if len(C)==1:units.add(C[0])
  for x in C:occ[x].append(k)
 def rup(C):
  if empty:return True
  acc=units|{-x for x in C}
  if any(-x in acc for x in acc):return True
  Q=deque(acc)
  while Q:
   for idx in occ[-Q.popleft()]:
    f=F[idx]
    if any(x in acc for x in f):continue
    a=[x for x in f if -x not in acc]
    if not a:return True
    if len(a)==1:acc.add(a[0]);Q.append(a[0])
  return False
 assert len(v['base'])==len(v['base_clauses'])and len(v['words'])==len(v['word_clauses']);rs=[{(a&~b,b&~a)for a,b in yy}for yy in rows]
 def signset(fs):return sorted({q for i,x,y in fs if (q:=form(i,x,y)) is not False})
 for (i,g),c in zip(v['base'],v['base_clauses']):
  assert strictint(i)and 0<=i<4 and len(g)==10 and all(strictint(x)and x in (-1,0,1)for x in g);p=sum(1<<j for j,x in enumerate(g)if x==1);q=sum(1<<j for j,x in enumerate(g)if x==-1)
  assert (p,q)in rs[i] and signset([(i,p,q)])==c;reg(c)
 words=[];selected=set()
 for (kind,w),c in zip(v['words'],v['word_clauses']):
  if kind=='scope':
   assert len(w)==1 and strictint(w[0])and 0<=w[0]<len(cls)and signset(cls[w[0]])==c;reg(c);continue
  assert kind=='menu' and len(w)==1 and strictint(w[0])and w[0]>=0;key=str(w[0]);k,ww,ff=v['selected'][key];selected.add(key);assert strictint(k) and len(ww)==4 and all(strictint(x)for x in ww)and all(len(t)==3 and all(strictint(x)for x in t)for t in ff)
  assert signset(ff)==c;reg(c);words.extend([k,*ww,len(ff),*(x for t in ff for x in t)])
 assert selected==set(v['selected']);rr=[(i,x,y)for i,rs0 in enumerate(rs)for x,y in rs0 if x!=y];s=[A,P,len(rr),len(selected),*(x for t in rr for x in t),*words];out=subprocess.check_output([prog],input=(' '.join(map(str,s))+'\n').encode()).decode();n,heads=map(int,out.split());assert n==len(selected)
 for c,ws in v['fees']:
  lit(c);assert len(c)==len(ws)and all(strictint(x)and x>=0 for x in ws);f=[neg(atoms[a-1])if a>0 else atoms[-a-1]for a in c]
  assert any(w*t for w,(_,t)in zip(ws,f)) and all(sum(w*g[j]for w,(g,_)in zip(ws,f))==0 for j in range(40));reg(c)
 additions=[]
 for line in v['drup']:
  t=line.split();assert t[-1]=='0'
  if t[0]=='d':lit(list(map(int,t[1:-1])));continue
  C=list(map(int,t[:-1]));lit(C);additions.append(C)
 assert [] in additions
 data=f'{len(atoms)} {len(F)} {len(additions)}\n'+''.join(' '.join(map(str,row+[0]))+'\n'for row in F+additions)
 from pathlib import Path
 got=subprocess.check_output([Path(prog).parent/'rup'],input=data.encode()).decode().strip();assert got=='RUP PASS '+str(len(additions))
 return n,heads,len(v['fees'])
