"""Complete physical 4^9 cross-check independent of the forward width-233 construction."""
import itertools,collections,functools,json
R=252
def atoms(x):return [1<<j for j in range(10)if x>>j&1]
@functools.lru_cache(None)
def verify():
 tabs=collections.Counter()
 for f in itertools.product(range(4),repeat=9):
  if [f.count(k)for k in range(4)]!=[2,3,3,1]:continue
  U,J,K,z=[sum(1<<j for j,r in enumerate(f)if r==k)for k in range(4)]
  if K&3 or (J&3).bit_count()!=1 or ((U|z)&3).bit_count()!=1:continue
  # Apply the unique least simultaneous permutation of the class of six common goods.
  rooms=[J,K,U,z];out=[v&259 for v in rooms];a=atoms(252)
  for kk,v in enumerate(rooms):
   n=(v&252).bit_count();out[kk]|=sum(a[:n]);a=a[n:]
  assert not a
  tabs[(113,*out)]+=1
 return dict(tabs)
if __name__=='__main__':
 import sys;from pathlib import Path;sys.path.insert(0,str(Path(__file__).resolve().parent));from source_local import census,offers
 d=verify();assert d==census();assert(len(d),sum(d.values()))==(14,1260)
 print(json.dumps(dict(total=len(d),labelled=sum(d.values()),charts=[[list(s),d[s],offers(s)]for s in sorted(d)]),sort_keys=True,separators=(',',':')))
