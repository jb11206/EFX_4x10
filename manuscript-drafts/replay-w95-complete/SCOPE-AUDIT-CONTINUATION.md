# Worksheet 95 — original-price no-K4 dependency audit

> Intermediate result. Statements about open cases refer to this step only. See the [assembled proof](PROOF.md) and [final audit](FINAL-AUDIT.md).

**Status: verified reusable dependency, not a proof of the whole worksheet.**
This continues `K4-SOURCE-AUDIT.md`. Its previously unreplayed no-individual-K4
dependency has now been independently replayed and its physical source
licences checked. No price, physical good, actual recipient, or literal
deletion was changed.

## 1. Exact imported statement and source match

See the [original-price theorem](../../frontier-package/original-no-k4/README.md) and its
[physical case licences](../../frontier-package/original-no-k4/CASE-LICENCES.md). The historical texts reviewed had Git blobs
`100977b6a2674f40a173e0f9b26545f56d8e1d80` and
`184476ed7d0743a96ac1026c851f0284255cfcc7`, respectively.

The theorem excludes an individually paid physical four-clique at every
row of a positive, ordinary-subset-generic, strict-common-favourite bad
profile with actual attained designated one-free sources. In particular it
allows exactly two active rows. The price called `f` in this theorem is
the actual profile price, not a replacement quote just above `eta`.

The hypothesis correspondence with the original worksheet is exact:

| Imported premise | Worksheet 95 licence |
|---|---|
| Four actual labels, nine ordinary physical goods, one strict common favourite | Original `README.md` and the standing source in `SOURCE-AUDIT.md` |
| Positive ordinary values, distinct ordinary subset sums and genuine generic marker quotes | The original selected positive/generic simultaneous-marker inlet |
| No complete literal EFX allocation | Original bad-profile hypothesis |
| No actual four-funded literal EFX partial | Original bad-profile hypothesis; funding remains at the actual marker |
| An actual attained designated maximum, strictly between the largest ordinary singleton and the actual favourite | Original attained-source inlet for each nominee, with maximum over all eligible partial allocations |
| A one-free eligible representative with bare favourite and two genuinely funded ordinary continuers | The original source representative, independently appointed for the chosen row |
| Peer Pareto saturation among the relevant one-free representatives | Finite secondary maximisation described immediately below |

Fix a nominee and its actual attained deficient room. Choose, among the
nonempty finite set of eligible one-free representatives with that room,
one maximising the sum of the other three actual utilities. A one-good
spare-for-held-good substitution preserving the deficient room and weakly
improving all peers, strictly one, is impossible at that choice. Ordinary
subset genericity makes any equal-valued deficient room the same physical
room. This does not select independent nominees jointly and changes no
prices. It is also not a maximum over arbitrary-spare peer allocations.
That narrower Pareto property suffices: the distinct-clique generator
uses it only for these literal one-free substitutions. Its designated
improvement clauses use the original global designated maximum instead.

The original no-K4 import therefore adds no premise to worksheet 95.
It can be applied before choosing a later source for a new argument,
because its conclusion is a fact about the fixed actual paid graphs.

## 2. Source-to-chart audit

The four archived generators and their elementary integer verifier were
read, in addition to the hand licences. The exhaustive theorem dispatch is:

1. Two distinct paid four-cliques at one row: ten charts, after the hand
   paid-five-clique exit. The actual top-five marks and two-leaf split are
   obtained from threshold order and literal old source heads.
2. One actual clique actor after same-row uniqueness: five charts. This
   uses the displayed actual single-clique escrow and the five physical
   layouts; it does not lower a marker. The later shifted use of the same
   tapes has a different entrance and is not imported here.
3. At least two actors with the same physical four-clique: fifteen
   charts. The all-row pure-pair and minimum-packet exclusions use their
   named real funding authors; they require no third active row.
4. Distinct actual clique sets with a five-good union: seventy-five
   charts. The outside-row pair clause says only that **if** an outside
   row pays a pair, that pair lies within the union. A third actual payer
   is not asserted or needed. The generated source contains no activity
   lower bound.
5. Distinct clique sets with union at least six: the separate hand proof
   in the [case licences](../../frontier-package/original-no-k4/CASE-LICENCES.md), checked at its actual source. A third paid pair
   would allow disjoint pairs from the two clique actors. Thus exactly
   the two clique actors remain active. Their cofunded old pair is the
   physical clique intersection; the pairless continuing tripod has
   globally cold heads; and the two remaining private marks give disjoint
   actual paid pairs while retaining that tripod. All resulting heads
   are the original cold pair heads or atomic heads, giving forbidden
   ordinary funded stock.

The archive's frozen README says the distinct-clique entrance requires
three pair-capable rows. The pinned external licence explicitly supersedes
that stronger historical sentence. The audit checked the actual
seventy-five-case generator: its outside-pair units are conditional
consequences of the five-label union, and no existence of an outside pair
occurs. The separate remote hand proof covers the remaining unions.
This is the reason exactly two active rows are included; replay alone
would not repair the frozen README's scope.

Each alternative allocation word in the generator is checked for
physical disjointness and its specified completion/funding/maximality
status. Its inequalities include every nonempty literal deletion head;
empty heads are automatically afforded by nonnegative receipts. The
integer kernel validates strictly positive integer multipliers cancelling
all forty actual price coordinates, with at least one strict inequality,
then checks positive-hint reverse unit propagation to the empty clause.
This proves each licensed finite conditional without floating point or
an external search solver.

## 3. Fresh exact replay

The [105-chart archive](../replay-shared-no-k4/original-k4-105-exact.tar.xz) is supplied locally. The original
binary is 1,904,024 bytes with Git blob
`fd362e25136b7b2dfd05c4a7e852ea62a20ad485` and SHA-256
`3c1f3c29497150c2e746fd6ece7e2039be51440fef36cd8eb9ef3f892bed3fc2`.
The archive hash matched before extraction. All 325 entries of its
internal `SHA256SUMS` passed. A fresh standard-Python replay returned:

| Portfolio | Charts | Exact integer cancellations | RUP additions |
|---|---:|---:|---:|
| Repeated clique | 10 | 22,992 | 34,703 |
| Single actor | 5 | 9,962 | 15,413 |
| Common clique | 15 | 18,488 | 27,129 |
| Distinct, union five | 75 | 2,932 | 6,595 |
| Total | **105** | **54,374** | **83,840** |

From a fresh extraction of that exact archive, the replay commands are:

```sh
sha256sum -c SHA256SUMS
python3 -I -S -B replay_all.py
```

The [shared replay record](../replay-shared-no-k4/RECEIPT.md) summarises this dependency.
The earlier standard-output transcript had SHA-256
`e81c32afa0ed60413ebf0c487900b2752b360a486b2c0bca6099f49a5c44e973`.
That transcript is not a required input or a new worksheet chart.

## 4. Consequence and remaining scope

At the original worksheet input, **neither active row pays a physical
K4**. Hence each nonstar personal book has the threshold form

`{uv} union {ux : x in U} union {vx : x in V}`,

where `u,v` are its two dearest ordinary goods and
`empty != V subset U subset I minus {u,v}`. The two dearest goods cover
the row's edges: an avoiding paid pair together with them would form a
paid K4 by upward replacement. The remaining labels are independent,
and the cheaper core's neighbours are nested inside the dearer core's.
This now is an unconditional necessary normal form at the original
worksheet inlet, rather than the merely conditional statement in
`K4-SOURCE-AUDIT.md`.

It does not close the twelve-edge, two-active, cover-three case.
`STRUCTURE.md` already gives strict actual prices with twelve union
edges, minimum cover three, no individual K4, and personal book sizes
nine and four. Thus even adding the individual cap-ten conclusion to
no-K4 cannot prove pure support emptiness. A real-source exclusion or
literal EFX recut remains necessary in the open width-(2,3,3) and
width-(3,2,3) portions.

For the other reusable original-price source lemmas see
[Worksheet 80, Sections 3–6](../../01-funded-receipts-extension/pro-prompts/pro-prompt-080/SOURCE-LEMMAS-READING.md). Its actual bank must buy the actual continuing
room's heads; only such a bank is forced to meet every designated-row
triangle. It is invalid to apply that condition indiscriminately to an
arbitrary paid pair. The Worksheet 80 count/cover hypotheses control the support
enumeration, not these physical source lemmas. A Worksheet 95 census may
reuse the source lemmas only after enumerating its own exact count and
cover and retaining independent nominated-source quantifiers.
