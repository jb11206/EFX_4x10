"""Physical independent check at real original mask 107, all ≥3 active H5 sources. No historical W3 hand input."""
from pathlib import Path
import itertools,sys,importlib,json,hashlib,collections
D=Path(sys.argv[1]).resolve();sys.path.insert(0,str(D));import shortest55 as F
assert F.mask==107
U=importlib.import_module('replay-unit');S=importlib.import_module('replay-menu')
edges={(0,5),(1,5),(2,4),(2,5),(3,4),(3,5),(4,5)};es=tuple(sorted(edges));assert es==((0,5),(1,5),(2,4),(2,5),(3,4),(3,5),(4,5));pair=lambda i,j:tuple(sorted((i,j)));pkts=[(1<<i)|(1<<j)for i,j in es];actual={q for j,q in enumerate(pkts)if F.mask>>j&1};P6=[p for p in itertools.permutations(range(6))if {pair(p[x],p[y])for x,y in es}==edges];assert len(P6)==4
def pricemap(m,p):return sum(1<<es.index(pair(p[x],p[y]))for j,(x,y)in enumerate(es)if m>>j&1)
def oldlayouts():
 G=[]
 for q in P6:
  if pricemap(F.mask,q)!=F.mask:continue
  for pp in itertools.permutations((6,7,8)):
   p=q+pp;G.append([sum(1<<p[g]for g in range(9)if X>>g&1)for X in range(512)])
 keys=set();total=0
 for own in itertools.product(range(4),repeat=9):
  ws=[0]*4
  for k,o in enumerate(own):ws[o]|=1<<k
  u,p,t,z=ws
  if z.bit_count()!=1 or u.bit_count()not in (2,3,4)or not 2<=p.bit_count()<=t.bit_count()<=4:continue
  if any(w.bit_count()==2 and w not in pkts for w in(p,t)):continue
  X=u|z
  if any(q&X==q for q in actual)or any(w.bit_count()>2 and any(q&w==q for q in actual)for w in(p,t)):continue
  if p in actual and t in actual or u.bit_count()==2 and not any(q&X==q for q in pkts):continue
  total+=1;variants=[]
  for g in G:
   a,b=g[p],g[t]
   if p.bit_count()==t.bit_count():a,b=sorted((a,b))
   variants.append((F.mask,a,b,g[u],g[z]))
  keys.add(min(variants))
 ss=sorted(keys,key=lambda x:(x[3].bit_count(),x));assert list(map(list,ss))==F.sources();menu=set()
 for j,(_,p,t,u,z)in enumerate(ss):
  X=u|z;gg=[g for g in G if all(g[q]==q for q in(p,t,u,z))]
  for c,v in ((1,p),(2,t)):
   if v in actual:continue
   for k in range(2,X.bit_count()):
    for aa in itertools.combinations((g for g in range(9)if X>>g&1),k):
     y=sum(1<<g for g in aa)
     if k>2 or y in pkts:menu.add((j,c,min(g[y]for g in gg)))
 assert menu==set(F.stocks());return ss,menu,total
def licence(s,c,y):
 _,p,t,u,z=s;X=u|z;rooms=(u,p,t,512);sg=set();cl=[]
 def sign(i,l,r):
  if l!=r:sg.add((i,l&~r,r&~l))
 for i,own in enumerate(rooms):
  for k in range(10):sign(i,1<<k,0)
  for k in range(9):sign(i,512,1<<k);sign(0,u,1<<k)
  for a,b in itertools.combinations(range(9),2):
   e=(1<<a)|(1<<b)
   if e not in pkts or i==0 and e not in actual:sign(i,512,e)
   elif i==0:sign(i,e,512)
  for j,opp in enumerate(rooms):
   if i!=j:
    for a in range(10):
     if opp>>a&1:sign(i,own,opp^(1<<a))
 sign(0,512,u);sign(1,p,512);sign(2,t,512)
 for q in range(1,512):
  if q&~X==0 and(q.bit_count()==2 or q.bit_count()==3 and not any(q&e==e for e in pkts)):sign(0,u,q)
 for j,k in ((1,2),(2,1)):
  if rooms[j]in actual:sign(k,X,rooms[k]);sign(0,u,rooms[k]);sign(3,512,rooms[k])
 cl.append([(1,X,p),(2,X,t)])
 cl.extend([[(i,e,512)for i in (1,2,3)]for e in pkts if e not in actual]);cl.extend([[(i,e,512)for i in rows for e in pkts]for rows in itertools.combinations((1,2,3),2)]);cl.extend([[(i,512,e)for e in a]for i in (1,2,3)for a in itertools.combinations(pkts,6)])
 sign(c,y,rooms[c]);sign(0,u,rooms[c]);sign(3,512,rooms[c])
 for v in range(1,512):
  if v&~X:continue
  if v.bit_count()<y.bit_count():
   for i,o in enumerate(rooms):sign(i,o,v)
  if v.bit_count()==y.bit_count():
   for i in (0,3):sign(i,rooms[i],v)
   for i in (1,2):
    if rooms[i]in actual or(c==1 and i==2):sign(i,rooms[i],v)
   sign(c,y,v)
 for a in range(9):
  for b in range(9):
   if y>>a&1 and (X^y)>>b&1:sign(c,1<<a,1<<b)
 r0,c0=F.forced(s,c,y);normal=lambda cc:{frozenset(map(tuple,e))for e in cc};assert len(cl)==27 and set(r0)==sg and normal(c0)==normal(cl)
def check():
 ss,offers,physical=oldlayouts();assert len(ss)==111 and len(offers)==380;unseen=set(offers);stats=collections.Counter();n=0
 def tree(target,node,branch):
  if isinstance(node,dict):
   assert tuple(node['scope'])==target;stats['tree_leaves']+=1;stats['literal_tests_in_tree']+=U.verify(node,branch);return
  assert type(node)is list and len(node)==3;i,a,b=node[0]
  assert type(i)is int and 0<=i<4 and type(a)is int and type(b)is int and 0<=a<1024 and 0<=b<1024 and a!=b and not(a&b)
  tree(target,node[1],branch+[(i,a,b)]);tree(target,node[2],branch+[(i,b,a)])
 for typ in ('direct','signed','split'):
  for p in sorted((D/typ).glob('*.json')):
   z=json.loads(p.read_bytes());key=tuple(map(int,p.name.split('.')[0].split('-')));assert key in unseen;unseen.remove(key);j,c,y=key;licence(ss[j],c,y);stats[typ+'_offers']+=1
   if typ=='direct':assert tuple(z['scope'])==key;stats['literal_tests_direct']+=U.verify(z,[])
   elif typ=='split':tree(key,z,[])
   else:
    assert tuple(z['prefix']['scope'])==key;a,b,f,r=S.verify(z);stats['signed_prefix_literal_tests']+=a;stats['signed_word_literal_tests']+=b;stats['signed_integer_fees']+=f;stats['signed_RUP_applications']+=r
 assert not unseen and (stats['direct_offers'],stats['split_offers'],stats['signed_offers'])==(371,1,8)
 # A genuine price body must fail on a changed physical source, independent of archive hashes.
 dst=next((D/'direct').glob('*.json'));v=json.loads(dst.read_bytes());v['original'][0]=0
 try:U.verify(v,[])
 except AssertionError:pass
 else:raise ValueError('Mutated original source was not rejected')
 return {'canonical_old_layouts':len(ss),'ordered_labelled_old_assignments':physical,'complete_shortest_offers':len(offers),'actual_offer_count_by_W_width':dict(collections.Counter(ss[j][3].bit_count()for j,c,y in offers)),'proof_counts':dict(stats),'frozen_input_mutations_rejected':1}
if __name__=='__main__':print(json.dumps(check(),sort_keys=True))
