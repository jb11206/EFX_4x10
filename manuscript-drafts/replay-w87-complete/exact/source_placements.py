"""Diagnostic physical placements retained by the base source screen.

This uses exactly the base screen's predicates. It does not assert numerical
feasibility or identify actual inactive owners across orientations.
"""
import json
from collections import Counter
from pathlib import Path
import sys

sys.argv = [str(Path(__file__)), str(Path(__file__).with_name('catalogue.json'))]
source = Path(__file__).with_name('source_screen.py').read_text()
definitions = source.split('kept=records')[0].replace('return len(result)', 'return result')
namespace = {}
exec(compile(definitions, 'source_screen.py:definitions', 'exec'), namespace)
search, read = namespace['search'], namespace['read']
records = namespace['records']
ledger = json.loads(Path(__file__).with_name('source-screen-ledger.json').read_text())
kept = [r for r,l in zip(records,ledger) if l[2] and l[3]]
assert len(kept)==649
size_counts = Counter()
width_counts = Counter()
bank_counts = Counter()
book_width_counts = Counter()
placements = []
for index,rec in enumerate(records):
    if rec not in kept:
        continue
    a,b = map(read, [rec['activeA'],rec['activeB']])
    size_counts[tuple(sorted((len(a),len(b))))] += 1
    orientations = []
    for label,A,B in (('A',a,b),('B',b,a)):
        layouts = search(A,B)
        shapes = Counter()
        sharing = Counter()
        words = []
        for s,t,v in sorted(layouts,key=lambda x:tuple(''.join(sorted(z)) for z in x)):
            width=(len(s),len(v),len(t))
            bank = 'shared' if len(v)==2 and v in A else ('private' if len(v)==2 else 'triple')
            width_counts[width] += 1
            bank_counts[(width,bank)] += 1
            shapes[width] += 1
            sharing[bank] += 1
            words.append({'S': ''.join(sorted(s)), 'V': ''.join(sorted(v)), 'T': ''.join(sorted(t)), 'bank':bank})
        for width in shapes:
            book_width_counts[(len(A),len(B),width)] += 1
        orientations.append({'nominee':label,'placements':words})
    placements.append({'catalogue_index':index,'activeA':rec['activeA'],'activeB':rec['activeB'],'orientations':orientations})
out=Path(__file__).with_name('base-source-placements.json')
out.write_text(json.dumps(placements,sort_keys=True,indent=2)+'\n')
summary={'residual_books':len(kept),'book_sizes':[(list(k),v)for k,v in sorted(size_counts.items())],
         'placement_widths':[(list(k),v)for k,v in sorted(width_counts.items())],
         'placement_bank_status':[(list(k[0]),k[1],v)for k,v in sorted(bank_counts.items())],
         'oriented_books_by_sizes_and_width':[(list(k[:2]),list(k[2]),v)for k,v in sorted(book_width_counts.items())],
         'source_role_note':'K is the actual inactive continuer and D the actual bare holder in each separately selected orientation; neither role is equated across orientations.',
         'spare_note':'Each S is padded; any z in S is still allowed here. The old A room is S minus z. Price/old-head feasibility has not been asserted.'}
Path(__file__).with_name('base-source-summary.json').write_text(json.dumps(summary,sort_keys=True,indent=2)+'\n')
print(json.dumps(summary,sort_keys=True,indent=2))
