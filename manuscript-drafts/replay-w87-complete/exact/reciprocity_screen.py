"""Count-free physical cross-edge reciprocity from Pro122 §§6.1,6.2,7.2.

No maximum-height or exact-sixteen premise is used. Only the pre-count
literal recuts are imported; the source remains at its actual prices.
"""
import json
from collections import Counter
from functools import lru_cache
from itertools import permutations
from pathlib import Path

HERE=Path(__file__).parent
G=frozenset('012345678')
base=json.loads((HERE/'spare-source-placements.json').read_text())
assert len(base)==517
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
    @lru_cache(None)
    def two_reserves(z):
        for e in A:
            if e&z:
                continue
            for f in B:
                if f&(z|e):
                    continue
                if all(q not in B or ge(1,f,q) for q in heads(z)):
                    return True
        return False
    return paid,two_reserves

rej=Counter(); counts=Counter(); sizes=Counter(); out=[]
for book in base:
    a,b=read(book['activeA']),read(book['activeB'])
    orientations=[]
    for orientation in book['orientations']:
        A,B=(a,b) if orientation['nominee']=='A' else (b,a)
        paid,two_reserves=predicates(A,B)
        kept=[]
        for word in orientation['placements']:
            s,v,t=map(frozenset,(word['S'],word['V'],word['T']))
            private_cross=any(e&s and e&v and e not in B for e in A)
            if len(s)==3:
                if private_cross:
                    rej['width-three-cross-reciprocity']+=1
                    continue
                spares=[z for z in word['actual_spare_candidates'] if not any(frozenset((z['g'],q)) in A for q in v)]
                rej['width-three-free-to-old-B-edge']+=len(word['actual_spare_candidates'])-len(spares)
                if not spares:
                    continue
                word=dict(word,actual_spare_candidates=spares)
            elif word['bank']=='private' and private_cross:
                # A genuine B-veto would imply all S-to-V A edges shared.
                # Therefore B pays every S triple, bare D cannot veto, and
                # the actual inactive continuer K supplies a triple H=S-x.
                xs=[x for x in sorted(s) if not two_reserves(s-{x}) and not paid(0,G-v-(s-{x}))]
                if not xs:
                    rej['private-bank-no-B-veto-K-exhaustion']+=1
                    continue
                word=dict(word,forced_K_veto_complement_choices=xs)
            kept.append(word)
        orientations.append({'nominee':orientation['nominee'],'placements':kept})
    if all(o['placements'] for o in orientations):
        out.append(dict(book,orientations=orientations))
        sizes[tuple(sorted((len(a),len(b))))]+=1
        for o in orientations:
            for w in o['placements']:
                counts[(len(w['S']),len(w['V']),len(w['T']),w['bank'])]+=len(w['actual_spare_candidates'])
summary={'input_supports':len(base),'remaining_supports':len(out),
         'source_rejections':dict(sorted(rej.items())),
         'retained_source_spare_widths':[(list(k[:3]),k[3],v)for k,v in sorted(counts.items())],
         'personal_book_sizes':[(list(k),v)for k,v in sorted(sizes.items())]}
(HERE/'reciprocity-source-placements.json').write_text(json.dumps(out,sort_keys=True,indent=2)+'\n')
(HERE/'reciprocity-source-summary.json').write_text(json.dumps(summary,sort_keys=True,indent=2)+'\n')
print(json.dumps(summary,sort_keys=True,indent=2))
