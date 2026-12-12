#!/usr/bin/env python3
"""Exact chart-coverage replay for the four original thin residual books.

This supplements, rather than replaces, the literal-head soundness proof in
drafts/THIN-BOOKS-RESTART-2026-12-06.md. It uses no numerical prices, solver,
Lean, or external dependency. Every strict scalar comparison is justified
by a common physical mate paid on the left and cold on the right.
"""

from hashlib import sha256
from itertools import permutations
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parent
INPUT = ROOT / "dispatch_residuals.json"
EXPECTED = "0500d779eefef65ac5e84c2217399c75b07a6ad5f5a73846bfd6e775f19a7dfe"
GOODS = frozenset(["a", "b"] + ["c" + str(k) for k in range(7)])


def book(edges):
    return frozenset(frozenset(e) for e in edges)


def dearer(edges, x, y):
    if x == y:
        return False
    return any(
        frozenset((x, g)) in edges and frozenset((y, g)) not in edges
        for g in GOODS - {x, y}
    )


def dominates(edges, left, right):
    """Cancel actual common goods, then check every physical pairing."""
    common = set(left) & set(right)
    left = sorted(set(left) - common)
    right = sorted(set(right) - common)
    if not left or len(left) != len(right):
        return False
    return any(
        all(dearer(edges, x, y) for x, y in zip(pairing, right))
        for pairing in permutations(left)
    )


def pairs(packet):
    packet = sorted(packet)
    return [frozenset((x, y)) for j, x in enumerate(packet) for y in packet[j + 1 :]]


def main():
    raw = INPUT.read_bytes()
    assert sha256(raw).hexdigest() == EXPECTED, "Frozen upstream chart ledger changed"
    records = {r["id"]: r for r in json.loads(raw)["records"]}
    n_rejected = 0
    for rid in ("isolate-011", "isolate-012", "isolate-013"):
        r = records[rid]
        ea, eb = book(r["row_A_edges"]), book(r["row_B_edges"])
        ca, cb = r["all_remaining_sources_A_B"]
        checked = 0
        for sa in ca:
            for sb in cb:
                # V_B is B-cold by the real maximum-transfer lemma;
                # V_A genuinely funds B in its actual A-nominated source.
                assert dominates(eb, sb["V"], sa["V"]), (rid, sa, sb)
                checked += 1
        print(rid + ": all " + str(checked) + " independent source pairs excluded")
        n_rejected += checked

    r = records["isolate-010"]
    ea, eb = book(r["row_A_edges"]), book(r["row_B_edges"])
    ca, cb = r["all_remaining_sources_A_B"]
    rejected = terminals = 0
    for sa in ca:
        for sb in cb:
            assert set(sa["T"]) == {"a", "c0", "c6"}
            assert set(sb["T"]) == {"b", "c5", "c6"}
            x = set(sa["S"]) - {"b"}
            y = set(sa["V"]) - {"c5"}
            xp = set(sb["V"]) - {"c0"}
            assert len(x) == len(y) == len(xp) == 2
            assert not x & y and x | y == {"c1", "c2", "c3", "c4"}
            if xp != x:
                # V_A is A-cold, V_B genuinely funds A: the overlap
                # comparison contradicts this at A's unchanged prices.
                assert dominates(ea, sa["V"], sb["V"])
                rejected += 1
                continue

            new_a = {"c5"} | x
            new_b = {"b"} | y
            old_t = set(sa["T"])
            packets = [new_a, new_b, old_t]
            assert all(len(q) == 3 for q in packets)
            assert all(not packets[j] & packets[k] for j in range(3) for k in range(j))
            assert set.union(*packets) == set(GOODS)
            # A's new packet gains over the actual reverse-source
            # funded V_B; B gains over the actual retained-source V_A.
            assert dominates(ea, new_a, sb["V"])
            assert dominates(eb, new_b, sa["V"])
            assert all(p not in ea for p in pairs(new_b))
            assert all(p not in eb for p in pairs(new_a))
            # Original T is literally unchanged; the two gains preserve
            # its old source head budgets. Both inactive rows are funded
            # and pairless, so all their ordinary pair-heads are bought.
            terminals += 1
    assert (rejected, terminals) == (30, 6)
    print("isolate-010: " + str(rejected) + " incompatible source pairs excluded; " + str(terminals) + " complete terminals checked")
    print("TOTAL: " + str(n_rejected + rejected) + " source-pair contradictions and " + str(terminals) + " complete terminals")

    # Additional shorter argument, independent of all reverse-source
    # joins above: the genuine maximum forces b into A's old pair, then
    # the actual t/v exchange gives four genuinely funded EFX receipts.
    charts = exchanges = 0
    for rid in ("isolate-010", "isolate-011", "isolate-012", "isolate-013"):
        r = records[rid]
        ea, eb = book(r["row_A_edges"]), book(r["row_B_edges"])
        v = "c5" if rid in ("isolate-010", "isolate-011") else "c4"
        for sa in r["all_remaining_sources_A_B"][0]:
            s, old_v, old_t = set(sa["S"]), set(sa["V"]), set(sa["T"])
            assert s | old_v | old_t == set(GOODS)
            assert not s & old_v and not s & old_t and not old_v & old_t
            assert all(len(q) == 3 for q in (s, old_v, old_t))
            assert "b" in s and v in old_v and old_t == {"a", "c0", "c6"}
            assert frozenset(("b", v)) in ea
            assert frozenset(("b", v)) not in eb
            charts += 1
            for t in s - {"b"}:
                # If b were the spare, replacing an old good by b
                # improves the actual deficient pair. This discrete
                # scalar premise licences the hand maximum argument.
                assert dearer(ea, "b", t)
                assert frozenset(("b", t)) in eb
                assert dearer(eb, t, v)
                old_u = {"b", t}
                new_a = {"b", v}
                new_b = (old_v - {v}) | {t}
                assert dominates(ea, new_a, old_u)
                assert dominates(eb, new_b, old_v)
                assert frozenset(new_a) in ea
                assert not new_a & new_b and not new_a & old_t and not new_b & old_t
                assert new_a | new_b | old_t == set(GOODS) - (s - old_u)
                assert len(new_a) == 2 and len(new_b) == len(old_t) == 3
                assert all(p not in ea for p in pairs(new_b))
                assert new_b.isdisjoint({"a", "b"})
                # B buys the new A singleton heads from its preserved
                # funding; both active gains preserve literal old T
                # budgets. The funded inactive rows buy every pair.
                exchanges += 1
    assert (charts, exchanges) == (18, 36)
    print("Uniform one-source exchange: " + str(charts) + " charts, " + str(exchanges) + " possible actual-pair terminals checked")
    print("Input SHA-256: " + EXPECTED)


if __name__ == "__main__":
    main()
