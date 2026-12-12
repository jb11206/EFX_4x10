"""All physical four-edge graphs, actual row threshold orbits, and original W7 branch rosters."""
from itertools import combinations, combinations_with_replacement, permutations
from collections import Counter,defaultdict
from functools import reduce
from operator import or_
from pathlib import Path
import hashlib,json,sys
p=Path(sys.argv[1]).resolve();q=Path(sys.argv[2]).resolve()
assert __debug__
src=p/'nonstar'
one=lambda prefix:next((src/prefix).iterdir())
stage=one('exact-four-frontier-stage1')
led=json.loads((stage/'support.ledger.json').read_text())
def fingerprint(es):
    ns=defaultdict(set)
    for x,y in es:ns[x].add(y);ns[y].add(x)
    remaining=set(ns);pieces=[]
    while remaining:
        z=remaining.pop();done=set();todo={z}
        while todo:
            z=todo.pop();done.add(z);todo|=ns[z]-done
        remaining-=done;pieces.append(tuple(sorted(len(ns[z]) for z in done)))
    return tuple(sorted(pieces))
sig={fingerprint(d['edges']):k for k,d in led.items()}
assert len(led)==len(sig)==11
physical=Counter(sig[fingerprint(es)] for es in combinations(combinations(range(9),2),4))
assert sum(physical.values())==58905
print('58905 physical four-edge labelled graphs:',dict(sorted(physical.items())))
def masks(es):
    # A row is a strict pair-threshold graph; on nine vertices a representable
    # support can only have an isolated or universal vertex at every peel step:
    # compare the least and greatest prices; their sum is below or above threshold.
    def admissible(m):
        paid={frozenset(e) for j,e in enumerate(es) if m>>j&1}
        left=set(range(9))
        while left:
            t=next((x for x in left if sum(frozenset((x,y)) in paid for y in left-{x}) in {0,len(left)-1}),None)
            if t is None:return False
            left.remove(t)
        return True
    ms=tuple(m for m in range(16) if admissible(m))
    # Enumerate edge permutations from actual vertex incident-column multiset;
    # equivalent to an honest permutation of the physical vertex labels.
    col=lambda ee:sorted(sum(1<<i for i,e in enumerate(ee) if v in e) for v in range(9))
    cols=col(es)
    edgeperms=[pp for pp in permutations(range(4)) if col([es[i] for i in pp])==cols]
    maps=[{m:sum(1<<j for j,i in enumerate(pp) if m>>i&1) for m in ms} for pp in edgeperms]
    return {min(tuple(sorted(mm[r] for r in b)) for mm in maps) for b in combinations_with_replacement(ms,4) if reduce(or_,b)==15}
def word(rows):return ''.join('%X'%m for m in rows)
def getlist(data,col):return {row[col] for row in data}
oriented={'tree-fork':('tree-fork',1),'path5':('path5',1),'cycle4':('cycle4',0),'triangle+edge':('triangle-edge',1),'star3+edge':('star-edge',1)}
total=0
for shape,d in sorted(led.items()):
    es=d['edges'];sch=masks(es);assert sch==set(map(tuple,d['raw'])),shape
    words=set(map(word,sch));lic={}
    def register(k,v):
        assert k in words and k not in lic,(shape,k);lic[k]=v
    if shape in oriented:
        s,i=oriented[shape];r=one(s);records=json.loads((r/'orientation.json').read_text())
        assert getlist(records,i)==words and len(records)==len(words)
        for row in records:
            k=row[i];register(k,('hand' if not row[-1] else 'physical-atlas')+'-'+s)
            assert (r/k/'check.py').is_file(),(s,k)
        if s=='tree-fork':assert (r/'0069'/'replay.audit').is_file() and not (r/'two-active-transport').exists()
    elif shape=='two-path3':
        for k in '033C 123C 133C 333C'.split():register(k,'covered-bank-hand')
        for k in sorted(f.name+'C' for f in one('exact-four-one-sided-complete').iterdir() if f.is_dir()):
            register(k,'one-sided-exact')
        for k in sorted(f.name for f in one('exact-four-two-sided-complete').iterdir() if f.is_dir()):
            register(k,'two-sided-exact')
    elif shape=='star4':
        census=(q/'source'/'FOUR-STAR-BOOKS.txt').read_text().splitlines()
        blocks={tuple(map(int,s[:2])):set(s[3:]) for x in census[4:] if (s:=x.split())}
        for row in sch:
            k=word(row);thin=sum(1<<j for j in range(4) if sum(m>>j&1 for m in row)<=2)
            if 15 in row:register(k,'full-author')
            elif any(m&thin==thin for m in row):register(k,'thin-author')
            else:
                active=sum(map(bool,row));height=max(m.bit_count() for m in row)
                assert k in blocks[active,height];register(k,'nonthin-%d-h%d'%(active,height))
        assert Counter(lic.values())=={'full-author':87,'thin-author':29,'nonthin-2-h2':1,'nonthin-2-h3':3,'nonthin-3-h2':6,'nonthin-3-h3':19,'nonthin-4-h1':1,'nonthin-4-h2':23,'nonthin-4-h3':61}
    elif shape=='paw':
        # Edge positions 2 and 3 are the two disjoint banks ad (physical mask 9)
        # and bc (physical mask 6). Give ties between sole banks to bc for this register only.
        assert tuple(tuple(z) for z in es)==((0,1),(0,2),(0,3),(1,2))
        for row in sch:
            k=word(row); a,b=({j for j,m in enumerate(row) if m>>i&1} for i in (2,3))
            assert bool(a&b)==(15 in row)
            if a&b:register(k,'omnifunder')
            elif sum(map(bool,row))==2:register(k,'two-active-original')
            elif min(len(a),len(b))>=2:register(k,'two-by-two-original')
            elif len(b)==1:register(k,'sole-bc-selected')
            else:
                assert len(a)==1;register(k,'sole-ad-selected')
        assert {k for k,v in lic.items() if v=='two-active-original'}==set('004B 005A 005B 0078 0079 007B'.split())
    else:
        assert shape in {'path4+edge','path3+two-edges','matching4'}
        for row in sch:
            paid=[{j for j,m in enumerate(row) if m>>i&1} for i in range(4)]
            assert any(len(set(sum((list(es[i]) for i in t),[])))==6 and sum(len(paid[i]) for i in t)==len(set.union(*(paid[i] for i in t))) for t in combinations(range(4),3))
            register(word(row),'three-disjoint-sponsors')
    assert set(lic)==words
    for k,v in sorted(lic.items()):print(shape,k,v)
    print('PASS',shape,len(lic),dict(sorted(Counter(lic.values()).items())))
    total+=len(lic)
assert total==1166
print('PASS all 11 topologies; 1166 distinct topology-tagged signed keys at the pre-filter intake')
