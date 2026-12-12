# Exactly five paid pairs: minimum physical cover three

This whole tier at **minimum cover three** is excluded at the genuine unchanged-price five-pair inlet. No expanded deficient receipt is assumed to fund at its actual marker. The full exact-five tier remains open.

The disconnected hand join already rules out every disconnected graph, including both minimum-cover-three types: [Paw plus a paid pair and detached triangle plus two-spoke star](../funded-pair-5-unpadded-repairs/DISCONNECTED-FIVE.md). For connected graphs, five edges imply at most six non-isolated vertices; four or fewer cannot have minimum cover three (the only relevant four-vertex graph is a clique minus one edge). Run `node connected-min-cover-three-census.js` to enumerate every connected five-edge graph on five or six vertices with no two-good cover, modulo physical relabelling. The same-row equal-sum alternative-matching test is a necessary condition on paid row books. Retain at least three active rows, one genuinely disjoint distinct-sponsor matching, and no disjoint triple with distinct sponsors (those three pairs plus bare h would give four-funded literal EFX). This leaves exactly two connected shapes:

- `01 02 13 24 34`: [a five-cycle](C5-HAND.md), direct hand proof, no one-free source.
- `01 02 03 12 34`: [attached triangle and two-edge tail](attached-triangle-two-edge-tail/README.md), sole-triangle hand and two exact replays for the other actors, independently cold-checked.

Together these exhaust minimum-cover-three at five. The exact-five residue is **connected with minimum physical cover two**: connected five-edge graphs admit a three-good cover, and a real disjoint pair matching excludes cover one. This argument never invokes the disputed universal three-good-cover result at other counts. No end-to-end Lean claim is made.

## Superseded archive notes (not proof premises)

# Five funded pairs with minimum physical cover three

> **Source audit:** Treat exact source scopes using the padded-room funding sign as conditional; preserve separately checked hand results. [Open proof-scope note](../../SOURCE-PREMISE-AUDIT.md).

This ledger treats the genuine simultaneous normalised 4×10 residual with exactly five edges and minimum physical cover three. The full joined exclusion remains conditional where its tapes use the padded-room sign. The finite threshold-support census enumerates 25 physical graph shapes of which 14 can meet the basic active-row and distinct-sponsor matching constraints, including four whose minimum cover is three. The planned hand-and-exact dispatch partitions those four into: a five-cycle, a triangle with an attached edge plus a separate pair, a detached triangle plus two-edge star, and a triangle with an attached two-edge path.

Read `COVERAGE.md` in the archive for the exact actual-price licences. The six exact tapes independently replay 4,560 charts, 8,224 physical words, 114,145 integer cancellations and 187,536 positive-hint RUP steps. This does not exclude graphs with smaller covers, change the normalised range, or give a Lean theorem.

```sh
sha256sum -c SHA256SUMS
cat cover3.part-* > exact-five-mincoverthree-standalone.tgz
printf '%s  %s\n' 5b9d9d722144d5e4a69f3eb96a326a0619a7078a72f9fc0386bed1e92f24926b exact-five-mincoverthree-standalone.tgz | sha256sum -c -
tar -xzf exact-five-mincoverthree-standalone.tgz
cd exact-five-mincoverthree-standalone
./replay.sh
```

Replay is local and solver-free, without GitHub Actions.

