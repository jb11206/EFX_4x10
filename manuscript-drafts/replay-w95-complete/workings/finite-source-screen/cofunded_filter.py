"""Apply the proved original Pro95 cofunded-width-(3,2,3) exclusion.

This consumes the independently verified 503-record necessary residual.
It removes only a source slot whose actual other-active old pair is
also paid in the designated book, and keeps independent source choices.
No prices, solver, external package, Lean, or network operation is used.
"""
from pathlib import Path
from itertools import combinations
from collections import Counter
import base64, gzip, hashlib, json

HERE=Path(__file__).resolve().parent
PAIRS=tuple(combinations(range(9),2))
PAIR_INDEX={e:i for i,e in enumerate(PAIRS)}

def input_rows():
    raw=gzip.decompress(base64.b64decode((HERE/'source_check_survivors.json.gz.b64').read_bytes()))
    rows=json.loads(raw)
    assert len(rows)==503
    return rows

def filter_sets(rows):
    result=[]
    for row in rows:
        rec=dict(row)
        for own,key in (('A','sourceA'),('B','sourceB')):
            paid={frozenset(e) for e in row[own].split()}
            rec[key]=[slot for slot in row[key]
                      if not (len(slot[0])==4 and frozenset(slot[2]) in paid)]
        if rec['sourceA'] and rec['sourceB']:result.append(rec)
    return result

def independent_mask_lists(rows):
    result={}
    for row in rows:
        surviving=[]
        for mask_key,source_key in (('A_mask','sourceA'),('B_mask','sourceB')):
            kept=set()
            for slot in row[source_key]:
                sizes=tuple(map(len,slot))
                assert sizes in ((3,3,3),(4,3,2))
                masks=tuple(sum(1<<int(g) for g in part) for part in slot)
                assert not (masks[0]&masks[1] or masks[0]&masks[2] or masks[1]&masks[2])
                assert masks[0]|masks[1]|masks[2]==511
                if sizes==(4,3,2):
                    bank=tuple(sorted(map(int,slot[2])))
                    if row[mask_key] >> PAIR_INDEX[bank] & 1:continue
                kept.add(masks)
            surviving.append(kept)
        if all(surviving):result[(row['A_mask'],row['B_mask'])]=surviving
    return result

def main():
    rows=input_rows()
    out=filter_sets(rows)
    expected=independent_mask_lists(rows)
    actual={(row['A_mask'],row['B_mask']):
        [{tuple(sum(1<<int(g) for g in part) for part in slot) for slot in row[key]}
         for key in ('sourceA','sourceB')] for row in out}
    assert actual==expected
    assert len(out)==230
    assert all(max(len(row['A'].split()),len(row['B'].split()))<=10 for row in out)
    for row in out:
        assert all(any(len(s[0])==4 for s in row[key]) for key in ('sourceA','sourceB'))
    raw=(json.dumps(out,separators=(',',':'))+'\n').encode()
    (HERE/'after-cofunded-survivors.json').write_bytes(raw)
    (HERE/'after-cofunded-survivors.json.gz.b64').write_bytes(base64.encodebytes(gzip.compress(raw,mtime=0)))
    print('PASS: both independent physical-pair filters agree on every source slot.')
    print('Input support residual: 503; refined support residual: 230.')
    print('All remaining personal book sizes are at most ten; cap ten was not imported.')
    for key in ('sourceA','sourceB'):
        sizes=Counter(tuple(map(len,slot)) for row in out for slot in row[key])
        print(key,dict(sorted(sizes.items())))
    print('Compact refined residual SHA256:',hashlib.sha256(raw).hexdigest())

if __name__=='__main__':main()
