"""Read one physical residual book: python3 -IB read_residual.py CATALOGUE_INDEX."""
import gzip
import json
from pathlib import Path
import sys
HERE=Path(__file__).parent
C=json.loads((HERE/'support-catalogue.json').read_text())
R=json.loads(gzip.decompress((HERE/'remaining-sources.json.gz').read_bytes()))
def room(mask):return ''.join(str(i)for i in range(9)if mask>>i&1)
def book(mask):return ','.join(''.join(map(str,e))for j,e in enumerate(C['edge_order'])if mask>>j&1)
if len(sys.argv)!=2:
    print('Remaining catalogue indices:',','.join(str(r[0])for r in R['records']))
    raise SystemExit(0)
index=int(sys.argv[1])
record=next((r for r in R['records']if r[0]==index),None)
if record is None:raise SystemExit('Not a remaining support index')
print('catalogue index:',index)
print('A paid pairs:',book(C['books'][index][0]))
print('B paid pairs:',book(C['books'][index][1]))
for nominee,rows in zip(('A','B'),record[1:]):
    print(nominee,'nominee:',len(rows),'necessary source-spare candidates')
    for u,v,t,g,xs,kxs in rows:
        print(' U='+room(u),'V='+room(v),'T='+room(t),'g='+str(g),
              'shared-voucher-x='+room(xs),'forced-K-veto-x='+room(kxs))
