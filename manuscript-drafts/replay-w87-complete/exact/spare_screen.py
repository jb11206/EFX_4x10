"""Necessary actual-spare/old-head tests at the unchanged positive source.

Each structural ge comparison used below is strict for different physical
sets (positive atoms, strict degree replacement or paid/cold comparison).
No numerical solver, new source or change of physical owners is used.
"""
import json
from collections import Counter
from functools import lru_cache
from itertools import permutations
from pathlib import Path

HERE=Path(__file__).parent
G=frozenset('012345678')
base=json.loads((HERE/'escrow-source-placements.json').read_text())
assert len(base)==523
def read(book):
    return frozenset(frozenset(e) for e in book.split(','))
def heads(packet):
    return tuple(packet-{g} for g in sorted(packet))
def predicates(A,B):
    books=(A,B)
    degree=[{g:sum(g in e for e in book) for g in G}for book in books]
    @lru_cache(None)
    def paid(r,s):
        return any(e<=s for e in books[r])
    @lru_cache(None)
    def ge(r,x,y):
        if x&y:
            return ge(r,x-y,y-x)
        if len(x)<len(y):
            return False
        if not y:
            return True
        if any(all(degree[r][g]>degree[r][h] for g,h in zip(q,sorted(y))) for q in permutations(x,len(y))):
            return True
        if len(y)==1 and paid(r,x):
            return True
        if len(y)==2 and not paid(r,y) and paid(r,x):
            return True
        return len(x)==3 and len(y)==2 and any(x-{g} in books[r] and any(degree[r][g]>degree[r][h] for h in y) for g in x)
    def gt(r,x,y):
        return x!=y and ge(r,x,y)
    return degree,gt

rej=Counter()
counts=Counter()
sizes=Counter()
out=[]
for book in base:
    a,b=read(book['activeA']),read(book['activeB'])
    orientations=[]
    for orientation in book['orientations']:
        A,B=(a,b) if orientation['nominee']=='A' else (b,a)
        degree,gt=predicates(A,B)
        kept=[]
        for word in orientation['placements']:
            s,v,t=map(frozenset,(word['S'],word['V'],word['T']))
            spares=[]
            for g in sorted(s):
                u=s-{g}
                # With old A width two, swapping a dearer actual spare
                # into that pair exposes only singleton heads to peers.
                if len(s)==3 and any(degree[0][g]>degree[0][h] for h in u):
                    rej['width-three-actual-spare-rank']+=1
                    continue
                # The actual nominee receipt beats all ordinary singletons
                # and pays every literal head of the actual old V and T.
                if any(gt(0,frozenset((h,)),u) for h in G) or any(gt(0,h,u) for target in (v,t) for h in heads(target)):
                    rej['A-old-atom-or-literal-head']+=1
                    continue
                # The actual old B receipt pays every old literal U/T head.
                if any(gt(1,h,v) for target in (u,t) for h in heads(target)):
                    rej['B-old-literal-head']+=1
                    continue
                extra={}
                if word['bank']=='shared':
                    # Source-specific whole T escrow bounds, not a generic
                    # assertion that an arbitrary funded pair pays T whole.
                    if gt(0,t,u) or gt(1,t,v):
                        rej['shared-bank-whole-T-escrow']+=1
                        continue
                    # In this shared-bank source S is globally pair-cold;
                    # replacing a cheaper old A atom by g would improve eta.
                    if any(degree[0][g]>degree[0][h] for h in u):
                        rej['shared-bank-actual-spare-rank']+=1
                        continue
                    # The true K voucher S-x differs from old U=S-g.
                    # A(g)<=A(x) and globally cold x-T force A-cold g-T.
                    xs=[x for x in word['voucher_complement_choices'] if x!=g]
                    if any(frozenset((g,y)) in A for y in t):
                        xs=[]
                    if not xs:
                        rej['shared-bank-voucher-spare']+=1
                        continue
                    # Reverse-head source lemma: the same eta_A buys all
                    # literal heads of T plus the actual free good g.
                    if any(gt(0,h,u) for h in heads(t|{g})):
                        rej['shared-bank-reverse-head-budget']+=1
                        continue
                    extra['voucher_complement_choices']=xs
                spares.append({'g':g,'U':''.join(sorted(u)),**extra})
            if spares:
                kept.append(dict(word,actual_spare_candidates=spares))
        orientations.append({'nominee':orientation['nominee'],'placements':kept})
    if all(o['placements'] for o in orientations):
        out.append(dict(book,orientations=orientations))
        sizes[tuple(sorted((len(a),len(b))))]+=1
        for o in orientations:
            for w in o['placements']:
                counts[(len(w['S']),len(w['V']),len(w['T']),w['bank'])]+=len(w['actual_spare_candidates'])
summary={'input_supports':len(base),'remaining_supports':len(out),
         'source_spare_rejections':dict(sorted(rej.items())),
         'retained_source_spare_widths':[(list(k[:3]),k[3],v)for k,v in sorted(counts.items())],
         'personal_book_sizes':[(list(k),v)for k,v in sorted(sizes.items())]}
(HERE/'spare-source-placements.json').write_text(json.dumps(out,sort_keys=True,indent=2)+'\n')
(HERE/'spare-source-summary.json').write_text(json.dumps(summary,sort_keys=True,indent=2)+'\n')
print(json.dumps(summary,sort_keys=True,indent=2))
