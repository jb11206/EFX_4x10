#!/usr/bin/env python3
"""Independent set-based certificate for Worksheet 9, q=18, two active rows.

This uses physical frozensets throughout the graph and source logic.
It performs no bit-mask operation and no graph-isomorphism quotient.
It enumerates every labelled B threshold book against eleven canonical A books.
All exclusions are one-way consequences of literal actual-price source recuts.
Python standard library only; no Lean, SAT, LP, network, or Actions.
"""
from __future__ import annotations
from collections import Counter
from functools import lru_cache
from hashlib import sha256
from itertools import combinations, permutations
from pathlib import Path
import json
import time
if not __debug__:
    raise RuntimeError("Run this exact checker with assertions enabled, without -O.")

GOODS = frozenset(range(9))
SUBSETS = {k: tuple(frozenset(x) for x in combinations(range(9), k))
           for k in range(10)}
PAIRS = SUBSETS[2]
PAIR_INSIDE = {x: frozenset(p for p in PAIRS if p <= x)
               for k in range(10) for x in SUBSETS[k]}
TYPES = tuple((r, s) for r in range(8) for s in range(r + 1)
              if 8 <= 1 + r + s <= 10)
HERE = Path(__file__).resolve().parent

def paid(book, packet):
    return not book.isdisjoint(PAIR_INSIDE[packet])

def code_of(book):
    return ".".join("".join(str(g) for g in sorted(p)) for p in sorted(
        book, key=lambda p: tuple(sorted(p))))

def make_book(top, second, larger, smaller):
    return frozenset([frozenset((top, second))]
        + [frozenset((top, g)) for g in larger]
        + [frozenset((second, g)) for g in smaller])

def all_labelled_books():
    result = set()
    # The first native has the larger (possibly equal) nested outside bank.
    for top, second in permutations(range(9), 2):
        outside = tuple(g for g in range(9) if g not in (top, second))
        for r, s in TYPES:
            for large in combinations(outside, r):
                for small in combinations(large, s):
                    result.add(make_book(top, second, large, small))
    return tuple(sorted(result, key=code_of))

def canonical_book(r, s):
    return make_book(0, 1, range(2, r + 2), range(2, s + 2))

@lru_cache(maxsize=None)
def source_templates(first):
    """Necessary A-independent physical partitions, without B prices.

    A width-three S must admit a potential veto pair E leaving no A
    paid reserve outside E,T. Whether B really pays E is checked later.
    """
    out = []
    for size_s, size_t in ((3, 3), (3, 4), (4, 3)):
        for s in SUBSETS[size_s]:
            if paid(first, s):
                continue
            rest = GOODS - s
            for t_items in combinations(sorted(rest), size_t):
                t = frozenset(t_items)
                if paid(first, t):
                    continue
                v = rest - t
                if len(v) == 3 and paid(first, v):
                    continue
                if size_s == 3:
                    candidates = tuple(e for e in PAIR_INSIDE[s]
                        if not paid(first, GOODS - e - t))
                    if not candidates:
                        continue
                else:
                    candidates = ()
                out.append((s, t, v, candidates))
    return tuple(out)

def has_surviving_source(first, other):
    """True means conservatively unexcluded, never price realizable."""
    books = (first, other)
    degrees = tuple({g: sum(g in e for e in book) for g in GOODS}
                    for book in books)

    def degree_injection(row, large, small):
        # Explicit matching, independently of a sorted degree-vector test.
        targets = tuple(sorted(small, key=lambda g: degrees[row][g], reverse=True))
        def match(pos, available):
            if pos == len(targets):
                return True
            target = targets[pos]
            for g in available:
                if degrees[row][g] > degrees[row][target]:
                    if match(pos + 1, available - frozenset((g,))):
                        return True
            return False
        return match(0, large)

    @lru_cache(maxsize=None)
    def buys(row, x, y):
        """Sufficient actual-price lower comparison v_row(x) >= v_row(y)."""
        common = x & y
        x, y = x - common, y - common
        if len(x) < len(y):
            return False
        if not y:
            return True
        if degree_injection(row, x, y):
            return True
        if paid(books[row], x):
            if len(y) == 1:
                return True
            if len(y) == 2 and not paid(books[row], y):
                return True
        if len(x) == 3 and len(y) == 2:
            for g in x:
                if paid(books[row], x - frozenset((g,))):
                    if any(degrees[row][g] > degrees[row][h] for h in y):
                        return True
        return False

    @lru_cache(maxsize=None)
    def two_paid_reserves(z):
        # Z is a truly funded pairless tripod with A-cold pair heads.
        for first_pair in first:
            if not first_pair.isdisjoint(z):
                continue
            for other_pair in other:
                if not other_pair.isdisjoint(z | first_pair):
                    continue
                if all(not paid(other, z - frozenset((g,)))
                       or buys(1, other_pair, z - frozenset((g,)))
                       for g in z):
                    return True
        return False

    @lru_cache(maxsize=None)
    def complete_two_triples(t, actual_basis):
        # K retains T; B's actual funded basis pays every T head.
        available = GOODS - t
        for x_items in combinations(sorted(available), 3):
            x = frozenset(x_items)
            y = available - x
            if not paid(first, x):
                continue
            if not buys(1, y, actual_basis):
                continue
            if any(paid(first, y - frozenset((g,)))
                   and not buys(0, x, y - frozenset((g,))) for g in y):
                continue
            if any(paid(other, x - frozenset((g,)))
                   and not buys(1, y, x - frozenset((g,))) for g in x):
                continue
            return True
        return False

    for s, t, v, potential in source_templates(first):
        if len(v) == 2 and v not in other:
            continue
        if len(s) == 3:
            actual_veto_candidates = tuple(e for e in potential if e in other)
            if not actual_veto_candidates:
                continue
        if len(t) == 3 and two_paid_reserves(t):
            continue
        if len(s) == 3:
            if len(t) == 3:
                if complete_two_triples(t, v):
                    continue
                if all(complete_two_triples(t, e)
                       for e in actual_veto_candidates):
                    continue
            return True

        # Here |S|=4, |V|=2, |T|=3.
        if complete_two_triples(t, v):
            continue
        heads = tuple(s - frozenset((g,)) for g in s)

        # Any real B veto must escape both of the following exits.
        b_can_escape = False
        for x in heads:
            if paid(first, GOODS - x - t):
                continue
            if complete_two_triples(t, x):
                continue
            b_can_escape = True
            break

        # With no B veto, D cannot veto either. A real K veto must
        # escape both the two-reserve stock and the old-bank stock.
        k_can_escape = False
        for x in heads:
            if two_paid_reserves(x):
                continue
            if paid(first, GOODS - v - x):
                continue
            k_can_escape = True
            break

        if b_can_escape or k_can_escape:
            return True
    return False

def main():
    started = time.monotonic()
    assert len(TYPES) == 11
    other_books = all_labelled_books()
    assert len(other_books) == 70065
    input_digest = sha256()
    for book in other_books:
        input_digest.update((code_of(book) + "\n").encode())
    print("Canonical A types:", TYPES, flush=True)
    print("Distinct labelled B books:", len(other_books), flush=True)
    print("B book list SHA256:", input_digest.hexdigest(), flush=True)
    aggregate = sha256()
    rows = []
    survivors = []
    for r, s in TYPES:
        first = canonical_book(r, s)
        counts = Counter()
        for other in other_books:
            if len(first | other) != 18:
                continue
            counts["union18"] += 1
            if not has_surviving_source(first, other):
                counts["excluded_A"] += 1
                orientation = "A"
            elif not has_surviving_source(other, first):
                counts["excluded_B"] += 1
                orientation = "B"
            else:
                counts["survives"] += 1
                orientation = "?"
                survivors.append({"typeA": [r, s],
                    "A": code_of(first), "B": code_of(other)})
            aggregate.update(
                (f"{r},{s}|{code_of(first)}|{code_of(other)}|{orientation}\n").encode())
        row = {"typeA": [r, s], "source_templates": len(source_templates(first)),
               **dict(counts)}
        rows.append(row)
        print(json.dumps(row, sort_keys=True), flush=True)
    total = {key: sum(row.get(key, 0) for row in rows)
             for key in ("union18", "excluded_A", "excluded_B", "survives")}
    report = {"method": "frozensets, all raw labelled B books, no canonicalization",
              "types": [list(t) for t in TYPES],
              "labelled_B_books": len(other_books),
              "labelled_B_book_list_sha256": input_digest.hexdigest(),
              "aggregate_format": "r,s|sorted A edges separated by dots|sorted B edges separated by dots|first discharging orientation A or B; newline",
              "aggregate_sha256": aggregate.hexdigest(),
              "rows": rows, "total": total,
              "source_cache_records": source_templates.cache_info().currsize,
              "seconds": round(time.monotonic() - started, 3)}
    (HERE / "set_source_screen_summary.json").write_text(
        json.dumps(report, indent=2) + "\n", encoding="utf-8")
    (HERE / "set_source_screen_survivors.json").write_text(
        json.dumps(survivors, separators=(",", ":")) + "\n", encoding="utf-8")
    print("TOTAL", json.dumps(total, sort_keys=True), flush=True)
    assert total == {"union18": 82481, "excluded_A": 78529, "excluded_B": 3952, "survives": 0}
    assert input_digest.hexdigest() == "b5e10e4754e475573861a471780520905746a471c4e03994d5ed022ce7c0f29f"
    assert aggregate.hexdigest() == "8bcdff51f3ab96419e91f179b27c37b2a078d52ae324cf3590d22c7f362eb8a8"
    print("Aggregate SHA256:", aggregate.hexdigest(), flush=True)
    print("Seconds:", report["seconds"], flush=True)
    if survivors:
        raise SystemExit("FAIL: conservatively unexcluded sources remain")
    print("PASS: every raw q=18 two-active book pair is excluded in an independently designated orientation.", flush=True)

if __name__ == "__main__":
    main()

