# Worksheet 95: complete exclusion of source width (2,2,4)

This is a checked written proof of one source-width subcase. It is not a proof of the whole Worksheet 95 leaf.

## Assumptions and physical notation

Work at the actual common-favourite prices of the worksheet's genuine bad marked profile. The four rows are `D,A,C,B`; only `D,A` pay an ordinary pair. Each ordinary singleton is strictly cheaper than the true favourite `h` in its observer's row. An inactive row consequently values every ordinary pair strictly below its own `h`.

The appointed actual one-free source is

`D:R={a,b} | A:P={c,d} | C:Q (four goods) | B:{h}`,

with a single free ordinary good `z`. All displayed goods and rooms are physically disjoint. The receipts of `A,C,B` are genuinely funded. The designated value `eta=v_D(R)` satisfies

`max_{g in I} v_D(g) < eta < v_D(h)`, where `I` is the set of ordinary goods,

and is the maximum over eligible actual partial EFX allocations with `D` deficient and the other three rows funded. There is no complete EFX allocation and no four-funded literal EFX partial. No padded-funding assumption is made.

## Preliminary maximality comparisons

Put `S=R union {z}`. Every physical pair `U subset S` has `v_D(U)<=eta`. Indeed, if it were larger, replace `R` by `U`, retaining the other three receipts. At `D`, its larger utility preserves every old comparison. At every other row the new pair has only singleton heads, each paid from that row's funded receipt. This would be an eligible strict improvement or a four-funded partial. In particular,

`v_D(z)<=min(v_D(a),v_D(b))`.                         (1)

Appending `z` to `R` would complete the allocation. Both inactive rows automatically buy its new pair-heads from their funded receipts. Hence failure of completion supplies a pair `e subset S` at the actual continuing row `A` such that

`v_A(e)>v_A(P)`.                                   (2)

We also have

`v_D(P)<=eta`.                                     (3)

For otherwise the physical partial allocation

`D:P | A:e | C:Q | B:{h}`

strictly improves `D` and `A`, while all newly introduced heads are singleton heads. The unchanged heads of `Q` remain affordable to the improved active recipients. The inactive rows retain funded receipts and buy the new singleton heads. This contradicts eligible maximality or no-four-funded, according as `P` is deficient or funded at `D`.

## The recut

Try appending `z` to `P` at row `A`. All changed foreign heads are ordinary pairs. Inactive `C,B` buy all of them, and `A` itself improves. Thus, unless this is already complete EFX, row `D` must strictly veto some pair contained in `P union {z}`. The pair `P` cannot be the veto by (3). Rename the two physical elements of `P`, if necessary, so that the veto is `{c,z}`:

`v_D(c)+v_D(z)>eta>=v_D(c)+v_D(d)`.

Consequently,

`v_D(d)<v_D(z)`.                                   (4)

Let `t` be the unique good in `S\e`, and make the complete physical allocation

`D:{c,t} | A:e union {d} | C:Q | B:{h}`.            (5)

The rooms in (5) partition all ten goods: the first two rooms partition the five goods `R union P union {z}`, while `Q` and bare `h` are unchanged.

## Every literal EFX comparison

**Row D.** By (1), every element of `S` is worth at least `z` at `D`; hence

`v_D({c,t})>=v_D({c,z})>eta`.

Thus every unchanged literal head of `Q` remains affordable. The new `A` triple has one head `e`, which costs at most `eta` by local pair maximality. Its other heads are `{s,d}` with `s in e subset S`. If `s=a` or `b`, (4) gives

`v_D({s,d})<v_D({s,z})<=eta`.

If `s=z`, then (1) and (4) give

`v_D({z,d})<2v_D(z)<=v_D(a)+v_D(b)=eta`.

So `D` buys every head of the new `A` room. Bare `h` has only its empty head.

**Row A.** Its new triple contains `e`, whose value is strictly greater than its old funded `P` by (2). It therefore still buys all unchanged heads of `Q`. The new `D` pair has singleton heads; its old funded `P` already bought every ordinary singleton, so the improved receipt buys these too. The head of bare `h` is empty.

**Rows C and B.** Their own receipts remain funded. Every new foreign head from the active rooms has size at most two. Both rows are inactive, so every such pair is strictly cheaper than their own favourite; singletons and the empty set are cheaper still. Their comparison with the other unchanged inactive room is the original EFX comparison.

Thus (5) is complete literal EFX, contradiction. This proves that the genuine two-active inlet admits no appointed active source of width `(2,2,4)`.

## Scope and dependencies

The proof is entirely at the original selected marker and uses no altered price, marker-padding sign, graph catalogue, no-individual-K4 assertion, or joint choice of appointed witnesses. It needs only the genuine maximum and funded-source inlet specified above. It does not use the exact count twelve or the cover-three condition, so within Worksheet 95 it closes this entire source-width subcase.

The remaining source widths for Worksheet 95 are `(2,3,3)` and `(3,2,3)`. They are not discharged by this file.
