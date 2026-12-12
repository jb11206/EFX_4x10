# Worksheet 95: width (2,3,3), checked reduction and remaining inactive veto

> Intermediate result. Statements about open cases refer to this step only. See the [assembled proof](PROOF.md) and [final audit](FINAL-AUDIT.md).

Status: partial written proof only. The inactive-observer residual below is unresolved. No Lean was written or run.

## 1. Exact source

The physical source is

`D:R={a,b} | A:P={c,d,p} | C:Q (three goods) | B:{h}`,

with spare ordinary good `z`. Ordinary singleton values are strictly positive, as supplied by the standing marked inlet. Exactly `D,A` are active; `C,B` pay no ordinary pair. The other three receipts are funded. The actual designated maximum is `eta=v_D(R)`, above every ordinary singleton at `D` and below the actual marker `f_D=v_D(h)`. The source is literal EFX, no complete EFX allocation exists, and no four-funded literal EFX partial exists. Every maximisation and comparison below uses these unchanged prices.

Write `S=R union {z}`. An inactive row with a funded receipt buys every ordinary pair. In the proposed three-good rooms below, this checks every literal head, not only a chosen deletion.

## 2. Local pair maximum and the actual active veto

Every physical pair inside `S` has `D`-value at most `eta`, by replacing `R` with a strictly better such pair if one existed. All other rows have funded receipts and hence buy its singleton heads; `D`'s larger receipt would preserve its old comparisons. This yields either an eligible improvement or a four-funded partial. Therefore

`v_D(z)<=min(v_D(a),v_D(b))`.                        (2.1)

Appending `z` to `D`'s pair must fail at row `A`, since both inactive rows buy every new pair-head. Choose a pair `e subset S` of maximum `A`-value, and let `t=S\e` be its remaining good. Then

`v_A(e)>v_A(P)>=f_A`,                               (2.2)

and `t` is `A`-cheapest in `S` (allow ties).

The partial recut `D:P | A:e | C:Q | B:{h}` shows

`v_D(P)<=eta`:                                     (2.3)

if its value exceeded `eta`, both active rows would improve, all changed foreign heads would be old `P` pair-heads or singleton heads, and the inactive rows would retain their funded receipts. Thus maximality or no-four-funded would fail.

More generally, for every physical pair `U subset P union {t}`,

`v_D(U)<=eta`.                                     (2.4)

Otherwise `D:U | A:e | C:Q | B:{h}` is a strict eligible improvement or a four-funded partial: both active rows improve, `D` still buys the old `Q` heads, `A` still buys those heads, and all new mutual heads are singleton heads. The inactive observers also buy these singleton heads.

Since `v_D(z)<=v_D(t)` by (2.1), (2.3)–(2.4) imply

`v_D(U)<=eta` for every pair `U subset P union {z}`. (2.5)

This is stronger than knowing that these pairs are merely unpaid at `D`.

## 3. The bare inactive row cannot fund the old active triple

We have

`v_B(P)<f_B`.                                      (3.1)

If not, use the four-funded partial

`D:{h} | A:e | C:Q | B:P`.

At `D`, the new `h` improves on `R`, so the old `P,Q` pair-heads remain affordable, and the new `e` heads are singleton heads. At `A`, `e` improves on its old `P`, so every old `Q` head and every head of `P` is paid. At inactive `C,B`, funded receipts buy all ordinary pair-heads. This is a forbidden literal-EFX four-funded partial.

## 4. D cannot veto any head of the enlarged active room P+z

**Claim.** Every triple contained in `P union {z}` has `D`-value at most `eta`.

The triple `P` is covered by (2.3). Suppose, after naming the physical goods of `P`, that

`v_D({z,c,d})>eta>=v_D({c,d,p})`.

Then

`v_D(p)<v_D(z)`.                                   (4.1)

Consider the complete physical recut

`D:{c,d,t} | A:e union {p} | C:Q | B:{h}`.          (4.2)

The six goods in `R union P union {z}` are partitioned by the first two rooms. At `D`, its new receipt is strictly better than `eta`, because `v_D(t)>=v_D(z)`. It buys all new `A` pair-heads: the head `e` is at most `eta`, while each `{s,p}`, with `s in S`, is at most `eta` by (4.1), (2.1), and local pair maximality. Its old `Q` heads remain affordable. Row `A` improves because its new receipt contains `e`, so all old `Q` heads remain affordable. The inactive rows buy all pair-heads.

Thus (4.2) is complete EFX unless `A` fails to buy a pair-head of `{c,d,t}`. The head `{c,d}` costs less than `P`, hence less than `e`; it cannot fail. Rename `c,d` so a failing head is `{t,c}`. At row `A`, abbreviate the singleton prices by their letters and write `E=v_A(e)`. Then

`t+c>E+p`, and `c+d+p<E`.

Subtracting gives

`t>d+2p`, in particular `d<t`.                      (4.3)

Since `t` is `A`-cheapest in `S`, we also have `z>=t`. Consequently the different complete allocation

`D:R union {d} | A:{z,c,p} | C:Q | B:{h}`           (4.4)

is literal EFX, as follows.

At `D`, its new receipt is `eta+v_D(d)>eta`. Every new `A` head is a pair in `P union {z}`, so it costs at most `eta` by (2.5). Its old `Q` heads stay affordable.

At `A`, `c+z>=c+t>E+p`, so its new receipt is strictly larger than `E`, and hence larger than its old `P`. Every head of `R union {d}` costs at most `E`: the head `R` is a pair of `S`, whose maximum pair value is `E`; each other head is `{r,d}` for `r in R`. If `r!=t`, then `r+d<r+t<=E` by (4.3); if `r=t`, then `t+d<2t<=E`, since both elements of the maximum pair `e` have value at least `t`. Thus `A` buys every new `D` head and all unchanged `Q` heads.

Both inactive rows buy every ordinary pair-head from their unchanged funded receipts. The head of bare `h` is empty. Allocation (4.4) partitions all ten physical goods, so it is complete EFX, contradiction.

This proves the claim. No claim that `P+z` funds `D` was used.

## 5. Two funded inactive triples force an exit

The following auxiliary argument will remove the bare inactive veto completely.

Suppose the nine ordinary goods are partitioned into three physical triples `T,H,J`, where

* `v_D(T)>eta`;
* every pair-head of `H,J` has `D`-value at most `eta`; and
* `H,J` are funded at the two distinct inactive rows, one at each row.

Then the genuine source assumptions are contradictory. This assertion does not assume that `T` is funded at its prospective owner.

**Step 1: every pair in T is cold at D.** If a pair `F subset T` funded `D`, the three physical ordinary receipts `F` at `D`, `H` at its inactive payer, and `J` at the other inactive payer would be internally literal EFX and all funded. At `D`, its funded pair buys all heads of `H,J`, which cost at most `eta<f_D`; at both inactive rows their funded receipts buy all pair-heads and singleton heads.

Here is an explicit four-funded extension, without an unstated bare-holder swap. First put bare `h` at the omitted active row `A`. If it buys all three ordinary rooms' heads, the extension is already four-funded EFX. Otherwise choose, at row `A`, a most-valued whole room among `F,H,J`, give that whole room to `A`, and give bare `h` to its former owner. The chosen room is funded at `A`, because some ordinary head was worth more than its `h`, and the chosen whole room is at least as valuable. Row `A` buys all remaining heads by maximal whole-room value. The two unchanged ordinary owners retain their old comparisons with the same physical rooms. The newly bare owner buys all heads as well: if it is inactive, every remaining ordinary room has size at most three, so its heads are cold pairs or singletons; if it is `D`, the remaining rooms are `H,J`, whose heads are at most `eta<f_D`. The new head of bare `h` is empty. This is a four-funded partial, contradiction.

Thus every pair in `T` is strictly cheaper than `f_D` at `D`.

**Step 2: compare A's whole T with the other heads.** Let

`M=max{v_A(H\{g}):g in H, v_A(J\{g}):g in J}`.

If `v_A(T)>=M`, allocate `T` to `A`, bare `h` to `D`, and retain `H,J` at their two inactive funded payers. This is complete EFX. Row `A` buys the two other triple-heads by the displayed comparison. Row `D` buys `T` heads by Step 1 and `H,J` heads from the `eta` bound. Both inactive rows buy all pair-heads. There is no requirement that `A` fund `T` in this complete-allocation branch.

Assume henceforth `M>v_A(T)`. If `f_A>=M`, allocate `T` to `D`, bare `h` to `A`, and retain `H,J` at the inactive payers. This too is complete EFX: `D` strictly improves on `eta` and buys both other triple-heads; `A` buys all heads of `H,J` by `f_A>=M`, and all heads of `T` since each costs at most `v_A(T)<M`; the inactive rows buy all pair-heads.

Finally suppose `M>f_A`. Choose an actual pair-head `G` of `H` or `J` with `v_A(G)=M`. Give `G` to `A`, give `T` to `D`, give bare `h` to the inactive row whose old triple contained `G`, and retain the other inactive funded triple. These physical receipts are disjoint. The other three rows of `D` are genuinely funded: `A` has `G` worth more than `f_A`, one inactive row retains its funded triple, and the other has bare `h`. At `D`, `T` is worth more than `eta`, buys the unchanged old triple's heads (at most `eta`), and buys the singleton heads of `G` because `eta` exceeds every ordinary singleton. At `A`, `G` buys every `T` head since `M>v_A(T)`, and every unchanged triple-head by the definition of `M`. Both inactive rows buy all pair-heads from their funded receipts. Thus this is an eligible strict improvement of `D`, or a four-funded partial if `T` funds `D`, both contradictions.

This exhausts all comparisons and proves the auxiliary assertion.

## 5a. The bare inactive observer B cannot fund any triple in P+z

The old triple `P` is cold at `B` by (3.1). Suppose some other triple `H={z,c,d}` in `P union {z}` funded `B`, and put `p=P\{c,d}` and `T=R union {p}`. Then `T,H,Q` partition the nine ordinary goods, and positivity gives `v_D(T)=eta+v_D(p)>eta`. All `H` pair-heads are at most `eta` by (2.5), and all `Q` heads were affordable in the old source. The triples `H,Q` are funded at the two distinct inactive rows `B,C`. Section 5 applies and gives a contradiction.

Therefore **every triple in P+z is cold at the bare inactive row B**. In particular, `B` cannot be the remaining observer vetoing the enlarged active room.

## 5b. Exact remaining obstruction: the continuing inactive row C

Try the original source with `z` appended to the active triple at `A`:

`D:R | A:P union {z} | C:Q | B:{h}`.

It is complete. Row `A` improves. Section 4 proves that `D` buys every newly introduced triple-head, and Section 5a proves that `B` buys every such head from its actual `h`. Failure of EFX must therefore occur at the actual continuing inactive row `C`:

`v_C(H)>v_C(Q)>=f_C`

for a physical triple `H subset P union {z}`. The two possibilities are `H=P` and `H={z,c,d}`. In either case `H` is genuinely funded at `C`, has whole `D`-value at most `eta` by Section 4, and has whole `B`-value below `f_B` by Section 5a.

Let `s` be the unique good of `(P union {z})\H`, and put `T=R union {s}`. Then `T,H,Q` partition the nine ordinary goods and `v_D(T)>eta`. The old `Q` is also cold at `B`:

`v_B(Q)<f_B`.                                      (5b.1)

Indeed, if `B` funded `Q`, the triples `H,Q` would be funded at the two distinct inactive rows `C,B`, while their `D` pair-heads are at most `eta`. Section 5 would give an exit.

When `H=P`, one further comparison follows:

`v_D(Q)<=eta`.                                     (5b.2)

If `v_D(Q)>eta`, then `D:Q | A:e | C:P | B:{h}` strictly improves `D,A,C` and preserves literal EFX. Row `D` buys every `P` head from `v_D(P)<=eta` and the singleton heads of `e`; `A` buys every `Q` head from its old `P` budget and every `P` head from its improved `e`; both inactive rows buy pair-heads. This is eligible or four-funded, contradiction.

The continuing-inactive branch remains unresolved. The actual strong pair `e subset S` can overlap `H` at `z`, and a merely funded replacement at `A` need not buy a larger mixed triple-head. Those physical and price conditions cannot be omitted.

## 6. Additional source-preserving constraints relevant to the twelve-edge leaf

Every `D`-paid pair inside `S union P` must intersect every pair `e' subset S union P` with `v_A(e')>=v_A(P)`. Otherwise give the two disjoint pairs to their actual active payers and retain `C:Q,B:{h}`. The designated pair is funded and therefore buys the old `Q` heads, which were affordable below `eta`; the `A` pair buys old `Q` heads from its old `P` budget. All other heads are singleton heads. This is four-funded literal EFX.

Since `S` and `P` are each `D`-independent, the `D`-paid graph on `S union P` is bipartite. A bipartite additive-threshold graph is a star or empty: two disjoint paid edges would, by comparing their endpoint values, force a paid triangle. In particular every `D`-paid edge between `S,P` uses an endpoint of the actual `A` veto pair `e`.

Suppose such an edge is `{s,q}`, where `s in e`, `q in P`, and `y=e\{s}`. Then

`v_A(q)>v_A(y)`.                                   (6.1)

Indeed, `D`-funding and (2.3) imply `v_D(s)>v_D(P\{q})`, while funding and local pair maximality imply `v_D(q)>v_D(y)`. If `v_A(y)>=v_A(q)`, the partial recut

`D:{s,q} | A:{y} union (P\{q}) | C:Q | B:{h}`

would fund all four. Row `A` retains at least its old `P` budget. At `D`, every pair-head of the new `A` triple is cheaper than its new pair: the two `P\{q}` goods together cost less than `s`, and a mixed pair costs less than `q+s`. The old `Q` heads cost at most `eta<f_D`. The inactive rows buy every new pair-head. This proves (6.1).

Finally, the specified global cover-three leaf permits choosing an active row with a paid triangle: if both active threshold graphs were triangle-free, each would be a star, and their two centres would cover the union. With a triangle-paying designated row, every individual paid triangle in width `(2,3,3)` uses one vertex from each of `S,P,Q`.

## 7. Failed shortcut: balanced local Pareto extension is not automatic

The following positive integer profile illustrates a failed local approach. These integer data are not asserted to be subset-generic, and no appointed maximum is certified for them. They are not a bad marked profile and are not a counterexample to EFX. In particular, the last paragraph displays a complete EFX allocation. All pair-funding signs and the displayed EFX inequalities have strict slack, so sufficiently small generic perturbations preserve those explicitly checked facts; no claim about an unverified maximum or unchanged upper-marker normalisation is inferred from that observation.

| Row | x | y | z | p1 | p2 | p3 | q1 | q2 | q3 | h |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| D | 31 | 29 | 1 | 17 | 13 | 11 | 50 | 4 | 3 | 66 |
| A | 81 | 79 | 1 | 40 | 39 | 38 | 30 | 29 | 10 | 100 |
| C | 3 | 4 | 2 | 5 | 6 | 7 | 38 | 37 | 36 | 100 |
| B | 20 | 21 | 22 | 23 | 24 | 25 | 26 | 27 | 28 | 100 |

The physical partial `D:{x,y}, A:{p1,p2,p3}, C:{q1,q2,q3}, B:{h}` is literal EFX with `z` free. Its budgets at the active rows are 60 and 117, both above every ordinary singleton in the respective row. The paid `D` pairs are `q1x,q1y,q1p1`; the eleven paid `A` pairs are `xy`, all six pairs from `{x,y}` to `{p1,p2,p3}`, and all four pairs from `{x,y}` to `{q1,q2}`. The union has twelve pairs and minimum cover three: `{x,y,q1}` covers it; any two-cover would have to contain both `x,y` to cover their five common neighbours and would then miss `q1p1`.

On the six local goods `{x,y,z,p1,p2,p3}`, there are twenty ordered partitions with three goods at each active row. Exactly two meet both old value floors 60 and 117:

| D's triple | A's triple | D value | A value | A-value of a forbidden D head |
|---|---|---:|---:|---:|
| `{x,y,z}` | `{p1,p2,p3}` | 61 | 117 | `v_A({x,y})=160` |
| `{x,p1,p2}` | `{y,z,p3}` | 61 | 118 | `v_A({x,p1})=121` |

Thus neither is EFX. Checking all twenty is a short exact arithmetic check, but the two displayed failures are the substantive reason that this attempted local theorem is unavailable.

This profile does have complete EFX: append `z` to the old `A` triple. The resulting rooms are `D:{x,y}, A:{p1,p2,p3,z}, C:{q1,q2,q3}, B:{h}`. At `D`, the largest `A` triple-head has value 41 and the largest `C` pair-head has value 54, both below 60. At `A`, its value 118 exceeds every rival head. At `C`, its value 111 exceeds every rival head. At `B`, the largest `A` triple-head has value 72 and largest `C` pair-head 55, both below 100. The profile therefore demonstrates only that source width and pair-support geometry alone do not force a balanced local repair. The genuine no-complete and maximum assumptions remain indispensable.

## 8. Exact next step

Resolve the continuing inactive veto in Section 5b at the same marker. Separate the actual `C`-veto `H=P` from `H={z,c,d}`. Retain that `C` funds both disjoint triples `H,Q`, `D` values `H` whole at most `eta` and every `Q` head at most `eta`, and `B` values both triples whole below its marker. In the `H=P` branch, `D` also values `Q` whole at most `eta`. The paid pair `e` remains at the other actual active row; it may overlap `H` in the mixed branch. Use the twelve-edge/cover-three restrictions to force an actual recut, with all mixed heads checked. No whole-leaf conclusion is presently justified.


## 9. Exploratory addendum: quartet route in the H=P branch

This is a conditional recut and a precise remaining count question. It is not a closure of the `H=P` branch or of Worksheet 95. No theorem excluding individual paid `K4` graphs is imported here.

In this branch, `C` funds both disjoint triples `P,Q`, `D` values each whole triple at most `eta`, the maximum pair `e subset S` is funded at `A` with `v_A(e)>v_A(P)`, and every `D` pair in `S` costs at most `eta`.

Let `d={p_i,q_j}` be any actual `D`-paid cross-pair between `P,Q`. Put

`U=(P union Q)\d`, a four-good physical packet.

Two useful inequalities are automatic:

`v_C(U)=v_C(P)+v_C(Q)-v_C(d)>f_C`,

because both triples fund `C` while the pair `d` is cold at inactive `C`; and

`v_D(U)=v_D(P)+v_D(Q)-v_D(d)<=2eta-f_D<eta`.

Therefore **if the actual A-pair e buys every triple-head of U**, the physical partial allocation

`D:d | A:e | C:U | B:{h}`

is four-funded EFX unless bare row `B` objects to a head of `U`. The other checks are direct: `D` buys `U` even whole from the displayed inequality, `A` buys its heads by hypothesis, and funded `C` buys all singleton heads of the two active pairs. All heads of bare `h` are empty.

If `B` does object, some actual triple-head `J subset U` has `v_B(J)>f_B`. Instead use

`D:d | A:e | B:J | C:{h}`.

All four receipts are funded. At `D`, every pair-head of `J` costs less than `v_D(U)<eta`; at `A`, every such pair-head is a subset of a triple-head of `U` and is therefore affordable by the stated hypothesis. Inactive `B` buys the singleton heads of the two active pairs, and newly bare inactive `C` buys every pair-head of `J` and all singleton heads. This is a four-funded literal EFX partial as well.

Consequently, at a genuine obstruction, **every actual D-paid P–Q cross-pair d must leave a quartet U with an A-unaffordable triple-head**:

`max_{u in U} v_A(U\{u}) > v_A(e) > v_A(P)`.      (9.1)

If the designated row was chosen to have a paid triangle, its independent blocks `S,P,Q` force at least one such cross-pair, so (9.1) is not vacuous.

There is also an available shared-spoke comparison. For a `D`-paid edge `{s,p_i}` with `s in e` and `y=e\{s}`, Section 6 gives `v_A(p_i)>v_A(y)`. Thus

`v_A({s,p_i})>v_A(e)>v_A(P)`.

In particular this physical edge is also paid at `A`, with a stronger budget than the original `e`. It cannot simply replace the bank `e` when it overlaps the selected `D` cross-pair; that physical overlap is part of the unresolved problem.

**Unproved count step.** It remains to show that the actual two threshold books with exactly twelve union edges and minimum cover three cannot satisfy all of (9.1), or to construct a different literal recut for the surviving books. A tentative idea is that all these failed quartet tests may force too many physical paid pairs or an individual paid `K4`. Neither implication has been proved. Even a proof of the latter implication would require a separately justified same-marker `K4` exclusion, which this note does not assume. The mixed `H={z,c,d}` branch also lacks the general whole-room bound `v_D(Q)<=eta`, so the displayed quartet argument is not presently available there without another argument.

All core arguments through Section 5b have been independently checked in the proof audit. This final addendum records the conditional physical recut and the exact open implication; it does not upgrade the status of the whole leaf.
