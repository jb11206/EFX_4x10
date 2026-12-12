import json as config_json
from pathlib import Path as ConfigPath
N_EDGES,N_RECORDS=config_json.loads(ConfigPath(__file__).with_name('input.json').read_text())
from itertools import combinations, combinations_with_replacement
from collections import Counter, defaultdict
from pathlib import Path
import json

N = tuple(range(9))
PAIRS = tuple(combinations(N, 2))
INDEX = {p: k for k, p in enumerate(PAIRS)}
VERT = tuple((1 << a) | (1 << b) for a, b in PAIRS)
INSIDE = [sum(1 << k for k, v in enumerate(VERT) if v & s == v) for s in range(512)]
THREES = tuple(sum(1 << v for v in c) for c in combinations(N, 3))

def bits(m):
    while m:
        b = m & -m
        yield b.bit_length() - 1
        m ^= b

def edges(m):
    return [PAIRS[k] for k in bits(m)]

def degrees(m):
    d = [0] * 9
    for a, b in edges(m):
        d[a] += 1
        d[b] += 1
    return d

def relabel(m, f):
    return sum(1 << INDEX[tuple(sorted((f[a], f[b])))] for a, b in edges(m))

def canonical(a, b):
    candidates = []
    for p, q in ((a, b), (b, a)):
        d, e = degrees(p), degrees(q)
        order = sorted(N, key=lambda i: (d[i], e[i]))
        f = {x: i for i, x in enumerate(order)}
        candidates.append((relabel(p, f), relabel(q, f)))
    return min(candidates)

def threshold_patterns():
    for seq in range(1, 256):
        es = [(i, j) for j in range(1, 9) if (seq >> (j-1)) & 1 for i in range(j)]
        if len(es) <= 10:
            yield seq, sum(1 << INDEX[e] for e in es)

def split_patterns():
    """Independent clique/prefix description of every threshold row.

    The top k vertices form a largest clique. All other vertices are
    independent and have nested initial-segment neighborhoods of size < k.
    Ten edges imply k <= 5. This second census checks the creation sequences.
    """
    for k in range(2, 6):
        core = list(combinations(range(k), 2))
        for ds in combinations_with_replacement(range(k), 9-k):
            if len(core) + sum(ds) > 10:
                continue
            es = core + [(i, k+j) for j, d in enumerate(ds) for i in range(d)]
            yield sum(1 << INDEX[e] for e in es)

def labelings(m):
    bydegree = defaultdict(list)
    for i, d in enumerate(degrees(m)):
        bydegree[d].append(i)
    groups = list(bydegree.values())
    def rec(k, available, f):
        if k == len(groups):
            yield relabel(m, f)
            return
        old = groups[k]
        for labels in combinations(available, len(old)):
            rest = tuple(x for x in available if x not in labels)
            yield from rec(k+1, rest, f | dict(zip(old, labels)))
    yield from rec(0, N, {})

def cover_ge4(m):
    return all(m & INSIDE[511 ^ s] for s in THREES)

def clique_number(m):
    return max(s.bit_count() for s in range(1, 512) if INSIDE[s] & m == INSIDE[s])

def triangle_gate(a, b):
    """Any B bank outside which A is a star of at most four spokes."""
    for k in bits(b):
        r = a & INSIDE[511 ^ VERT[k]]
        if not r:
            return True
        if r.bit_count() <= 4 and max(degrees(r)) == r.bit_count():
            return True
    return False

def fmt(m):
    return ' '.join(''.join(map(str, e)) for e in edges(m))

def main():
    patterns = list(threshold_patterns())
    assert {canonical(m, m)[0] for _, m in patterns} == {canonical(m, m)[0] for m in split_patterns()}
    print('Two independent row-type censuses agree:', len(patterns), flush=True)
    rows = defaultdict(list)
    for seq, m in patterns:
        rows[m.bit_count()].extend(labelings(m))
    assert all(len(v) == len(set(v)) for v in rows.values())
    print('Labelled rows by size', {k: len(v) for k, v in sorted(rows.items())}, flush=True)
    raw = set()
    for seq, a in patterns:
        p = a.bit_count()
        if 2*p < N_EDGES:
            continue
        for q in range(1, p+1):
            for b in rows[q]:
                union = a | b
                if union.bit_count() == N_EDGES and cover_ge4(union):
                    raw.add(canonical(a, b))
    print('Raw minimum-cover-at-least-four records', len(raw), flush=True)
    covers = Counter()
    for a, b in raw:
        union = a | b
        covers[next(k for k in range(4, 9) if any(not (union & INSIDE[511 ^ sum(1 << v for v in c)]) for c in combinations(N, k)))] += 1
    print('Minimum-cover histogram', dict(sorted(covers.items())), flush=True)
    counts = Counter()
    out = []
    for a, b in sorted(raw):
        ca, cb = clique_number(a), clique_number(b)
        ga, gb = triangle_gate(a, b), triangle_gate(b, a)
        counts[(max(ca, cb), ga and gb)] += 1
        out.append(dict(A=fmt(a), B=fmt(b), A_mask=a, B_mask=b, clique_A=ca, clique_B=cb, guard_A=ga, guard_B=gb))
    print('Maximum individual clique / both gates', dict(counts), flush=True)
    Path(__file__).with_name('structure_records.json').write_text(json.dumps(out, indent=2) + '\n')
    keep = [x for x in out if x['guard_A'] and x['guard_B']]
    Path(__file__).with_name('structure_survivors.json').write_text(json.dumps(keep, indent=2) + '\n')
    print('Both source bank guards retained', len(keep), flush=True)

if __name__ == '__main__':
    main()
