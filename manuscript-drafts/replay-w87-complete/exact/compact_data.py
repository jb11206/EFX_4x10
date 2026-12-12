"""Encode the exact physical residual without saving large intermediate JSONs."""
import gzip
import hashlib
import io
import json
from collections import Counter
from itertools import combinations
from pathlib import Path

HERE=Path(__file__).parent
PAIRS=list(combinations(range(9),2))
PAIR_INDEX={''.join(map(str,e)):i for i,e in enumerate(PAIRS)}
def graph_mask(text):
    return sum(1<<PAIR_INDEX[e] for e in text.split(','))
def room_mask(text):
    return sum(1<<int(g) for g in text)
def raw_json(obj):
    return (json.dumps(obj,sort_keys=True,separators=(',',':'))+'\n').encode()

catalogue=json.loads((HERE/'catalogue.json').read_text())
final=json.loads((HERE/'reciprocity-source-placements.json').read_text())
assert len(catalogue)==3119 and len(final)==513
books=[[graph_mask(r['activeA']),graph_mask(r['activeB'])]for r in catalogue]
catalogue_object={'schema':'pro087-supports-v1','goods':list(range(9)),
                  'edge_order':[list(p)for p in PAIRS],
                  'books':books}
records=[]
counts=Counter()
for book in final:
    i=book['catalogue_index']
    assert books[i]==[graph_mask(book['activeA']),graph_mask(book['activeB'])]
    sources=[]
    for ori in book['orientations']:
        rows=[]
        for word in ori['placements']:
            for spare in word['actual_spare_candidates']:
                g=int(spare['g'])
                u,v,t=map(room_mask,(spare['U'],word['V'],word['T']))
                xs=room_mask(''.join(spare.get('voucher_complement_choices',[])))
                kxs=room_mask(''.join(word.get('forced_K_veto_complement_choices',[])))
                assert not(u&v or u&t or v&t or (u|v|t)&(1<<g))
                assert u|v|t|(1<<g)==511
                rows.append([u,v,t,g,xs,kxs])
                counts[(u.bit_count()+1,v.bit_count(),t.bit_count(),word['bank'])]+=1
        rows.sort()
        assert rows and len(rows)==len(set(map(tuple,rows)))
        sources.append(rows)
    assert len(sources)==2
    records.append([i,*sources])
assert sum(counts.values())==39431
residual_object={'schema':'pro087-sources-v1',
                 'source_columns':['U','V','T','g','shared_bank_voucher_x_mask','forced_K_veto_x_mask'],
                 'record_columns':['catalogue_index','A_nominee_sources','B_nominee_sources'],
                 'records':records}
cbytes=raw_json(catalogue_object)
rbytes=raw_json(residual_object)
(HERE/'support-catalogue.json').write_bytes(cbytes)
out=io.BytesIO()
with gzip.GzipFile(fileobj=out,filename='',mode='wb',mtime=0,compresslevel=9) as f:
    f.write(rbytes)
(HERE/'remaining-sources.json.gz').write_bytes(out.getvalue())
summary={'schema':'pro087-summary-v1','support_stages':[3119,649,523,517,513],
         'whole_subcase':'At least one personal paid-pair graph is pairwise intersecting: all 543 supports excluded.',
         'remaining_supports':513,'remaining_actual_source_spares':39431,
         'source_spares_by_width_and_bank':[(list(k[:3]),k[3],v)for k,v in sorted(counts.items())],
         'support_catalogue_sha256':hashlib.sha256(cbytes).hexdigest(),
         'remaining_sources_uncompressed_sha256':hashlib.sha256(rbytes).hexdigest(),
         'remaining_sources_gzip_sha256':hashlib.sha256(out.getvalue()).hexdigest(),
         'base_screen_ledger_semantic_sha256':hashlib.sha256(json.dumps(json.loads((HERE/'source-screen-ledger.json').read_text()),separators=(',',':')).encode()).hexdigest(),
         'scope':'Necessary original-price supports and physical source placements only; no surviving book is asserted feasible, and no whole-leaf closure is claimed.'}
(HERE/'SUMMARY.json').write_text(json.dumps(summary,sort_keys=True,indent=2)+'\n')
print(json.dumps(summary,sort_keys=True,indent=2))
