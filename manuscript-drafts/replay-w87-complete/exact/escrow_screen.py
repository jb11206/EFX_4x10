"""Original-price source narrowing after the base finite screen.

Licences: Pro122 PROOF-DRAFT §§3,4 (count-free), as independently audited for
Pro087. No retained support is asserted to have genuine prices or sources.
Run after source_placements.py; standard library only.
"""
import json
from collections import Counter
from pathlib import Path
from itertools import combinations

HERE=Path(__file__).parent
base=json.loads((HERE/'base-source-placements.json').read_text())
assert len(base)==649
def read(book):
    return frozenset(frozenset(e) for e in book.split(','))
def match(A,B,sector):
    return any(e<=sector and f<=sector and not(e&f) for e in A for f in B)
def cold(book,packet):
    return not any(e<=packet for e in book)
def veto_residues(A,B,s,v,t):
    union=A|B
    if not cold(union,s) or not cold(union,t):
        return []
    if match(A,B,v|s):
        return []
    out=[]
    for x in sorted(s):
        if any(frozenset((x,y)) in union for y in t):
            continue
        if match(A,B,v|t|{x}):
            continue
        out.append(x)
    return out

rejections=Counter()
widths=Counter()
banks=Counter()
out=[]
for book in base:
    a,b=read(book['activeA']),read(book['activeB'])
    orientations=[]
    for orientation in book['orientations']:
        A,B=(a,b) if orientation['nominee']=='A' else (b,a)
        kept=[]
        for word in orientation['placements']:
            s,v,t=map(frozenset,(word['S'],word['V'],word['T']))
            if (len(s),len(v),len(t))==(3,2,4):
                rejections['two-agent-retaining-completion']+=1
                continue
            extra={}
            if word['bank']=='shared':
                xs=veto_residues(A,B,s,v,t)
                if not xs:
                    rejections['shared-bank-sector-escrow']+=1
                    continue
                extra['voucher_complement_choices']=xs
            kept.append(dict(word,**extra))
        orientations.append({'nominee':orientation['nominee'],'placements':kept})
    if all(o['placements'] for o in orientations):
        out.append(dict(book,orientations=orientations))
        for o in orientations:
            for w in o['placements']:
                widths[(len(w['S']),len(w['V']),len(w['T']))]+=1
                banks[w['bank']]+=1
summary={'input_supports':len(base),'remaining_supports':len(out),
         'source_rejections':dict(sorted(rejections.items())),
         'retained_placement_widths':[(list(k),v)for k,v in sorted(widths.items())],
         'retained_bank_status':dict(sorted(banks.items()))}
(HERE/'escrow-source-placements.json').write_text(json.dumps(out,sort_keys=True,indent=2)+'\n')
(HERE/'escrow-source-summary.json').write_text(json.dumps(summary,sort_keys=True,indent=2)+'\n')
print(json.dumps(summary,sort_keys=True,indent=2))
