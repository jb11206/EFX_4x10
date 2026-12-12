"""Independent fixed-author physical transport and histogram; no source-label or cross-agent equality is assumed."""
from pathlib import Path
import base64,collections,functools,gzip,hashlib,itertools,json,runpy,sys,tarfile
E=((0,5),(1,5),(2,4),(2,5),(3,4),(3,5),(4,5))
G=tuple((1<<i)|(1<<j) for i,j in E)
C=itertools.combinations
def enc(x):return (json.dumps(x,separators=(',',':'),sort_keys=True)+'\n').encode()
def h(x):return hashlib.sha256(x).hexdigest()
# Build exactly the primitive support disjunctions that apply once the single selected W is transported.
def clauses(m):
 hot={e for j,e in enumerate(G) if m>>j&1}
 out=[[(i,e,512) for i in (1,2,3)] for e in G if e not in hot]
 out +=[[(i,e,512) for i in who for e in G] for who in C((1,2,3),2)]
 out +=[[(i,512,e) for e in six] for i in (1,2,3) for six in C(G,5)]
 return out
def normal(L):return {frozenset(map(tuple,q))for q in L}
def root_check(m,d):
 sys.path.insert(0,str(d))
 a=runpy.run_path(str(d/('cold-geometry.py'if m==105 else 'source%d.py'%m)))
 S=a['source_set'if m==105 else 'sources']();hot={e for j,e in enumerate(G) if m>>j&1};c0=normal(clauses(m))
 assert (set(a['hot']if m==105 else a['paid']))==hot
 for s in S:
  _,P,T,U,Z=s
  rs,ll=a['signed'](s,(0,0)) if m==105 else a['roots'](s)
  assert normal(ll)==c0|{frozenset([(1,U|Z,P),(2,U|Z,T)])}
  if m in (92,77,108):rs=[{(a,b)for j,a,b in rs if j==i}for i in range(4)]
  for e in hot:assert (e,512)in rs[0]
  for e in set(G)-hot:assert (512,e)in rs[0]
 print('original support clauses (same at every source):',m,len(S),len(c0))
def maps():
 out=[]
 for p in itertools.permutations(range(6)):
  e=tuple(tuple(sorted((p[i],p[j])))for i,j in E)
  if set(e)==set(E):out.append((p,tuple(sum(1<<E.index(ev)for j,ev in enumerate(e) if b>>j&1) for b in range(128))))
 assert len(out)==4;return out
P=maps()
def independent_h5():
 faces=[]
 for a,b,c,d in C(range(9),4):faces.append([((a,b),(c,d)),((a,c),(b,d)),((a,d),(b,c))])
 masks=[]
 for m in range(128):
  stock=frozenset(e for j,e in enumerate(E)if m>>j&1)
  if any(any(a in stock and b in stock for a,b in qs)and any(a not in stock and b not in stock for a,b in qs)for qs in faces):continue
  masks.append(m)
 assert len(masks)==62
 B=[]
 for b in itertools.combinations_with_replacement([k for k in masks if k.bit_count()<=4],4):
  if b[1] and b[0]|b[1]|b[2]|b[3]==127 and max(n.bit_count()for n in b)==4 and all(b<=tuple(sorted(t[k]for k in b))for _,t in P):B.append(b)
 assert len(B)==13369;return B
def guards(t,m):
 # t is (W,J,K,H), after a single simultaneous physical symmetry of the entire original price matrix.
 if t[0]!=m or any(n.bit_count()>4 for n in t)or sum(n!=0 for n in t)<3 or functools.reduce(int.__or__,t,0)!=127:raise ValueError('Invalid price-support transport')
 for n in range(7):
  if not(m>>n&1)and not any(a>>n&1 for a in t[1:]):raise ValueError('No actual payer of omitted edge')
 if any(not (a or b)for a,b in C(t[1:],2)):raise ValueError('Missing pair of active continuers')
 if any(any((n&v)==v for v in SIX)for n in t[1:]):raise ValueError('Unlicensed bound on outside height')
SIX=[sum(1<<k for k in five)for five in C(range(7),5)]
def main(membership,dest):
 K=independent_h5()
 with tarfile.open(membership,'r:xz')as f:
  z=json.loads(gzip.decompress(base64.b64decode(f.extractfile('registry-v17/ALL-ORIGINALS.json.gz.b64').read())))
  ads={tuple(b):z['native_receipts'][i]['id'] for b,i in z['map'] if max(x.bit_count()for x in b)==4}
 assert set(K)==set(ads)
 prior={b for b in K if ads[b]=='C55rank'};assert len(prior)==2111
 ta={m:{v for v in range(128)if any(t[v]==m for p,t in P)} for m in (92,77,108,105)}
 assert ta=={92:{92,116},77:{77,78,113,114},108:{108,120},105:{105,106}}
 used=set();proofs={};stats={}
 for m in (92,77,108,105):
  walked=[];fams=set()
  for b in K:
   who=next((i for i,v in enumerate(b)if v in ta[m]),None)
   if who is None:continue
   perm,t=next((p,t)for p,t in P if t[b[who]]==m);other=[i for i in range(4)if i!=who]
   for role in itertools.permutations(other):guards(tuple(t[b[i]]for i in (who,*role)),m)
   walked.append([b,who,perm,tuple(t[n]for n in b)]);fams.add(b)
  stats[m]={'full_scope':len(fams),'selected_by_priority':len(fams-used),'additional_beyond_rank_and_preceding':len(fams-used-prior),'physical_transport_sha256':h(enc(walked))}
  proofs[m]=walked;used|=fams
 a=[stats[m]['full_scope']for m in stats];inc=[stats[m]['additional_beyond_rank_and_preceding']for m in stats]
 assert a==[5476,5106,2917,1986] and inc==[4916,3175,1201,620]
 controls=[]
 for label,v,m in [('wrong physical author',(105,77,1,2),92),('missing aggregate edge',(92,1,1,1),92),('only two actual active rows',(92,127^92,0,0),92),('five-edge outside row',(92,109,3,2),92)]:
  try:guards(v,m)
  except ValueError:controls.append(label)
  else:raise ValueError('Invalid categorical transport accepted')
 (dest/'transports.json').write_bytes(enc(proofs));(dest/'new-originals.json').write_bytes(enc(sorted(used-prior)));(dest/'missing-h4.json').write_bytes(enc(sorted(set(K)-used-prior)))
 print(json.dumps({'W55_all_H4':13369,'individual':stats,'union_four_kernel_families':len(used),'overlap_checked_H4_rank':len(used&prior),'new_beyond_rank':len(used-prior),'with_rank':len(used|prior),'remainder':len(set(K)-used-prior),'transfer_mutations_rejected':controls},sort_keys=True))
if __name__=='__main__':
 if not __debug__:raise ValueError('Assertions required')
 if sys.argv[1]=='roots':root_check(int(sys.argv[2]),Path(sys.argv[3]))
 else:main(Path(sys.argv[1]),Path(sys.argv[2]))
