# Worksheet 95 — exact cold-bank width-(3,2,3) inlet

> Intermediate result. Statements about open cases refer to this step only. See the [assembled proof](PROOF.md) and [final audit](FINAL-AUDIT.md).

**Status: rigorous reduction of the remaining `v_D(P)<=eta` source,
not a whole-branch closure.** This note combines the actual append veto
with finite secondary source choice and the now-verified original-price
no-individual-`K4` dependency. Every price and physical receipt is unchanged.
No Lean or numerical infeasibility is used.

## 1. Original source and the actual mixed-pair veto

The source is

`D:R | A:P={p,b} | C:Q | B:{h}; spare z`,

with `|R|=|Q|=3`, exactly `D,A` pair-active, and both inactive rows
`C,B` paying no ordinary pair. The source is literal EFX, `A:P` and
`C:Q` fund their actual owners, and

`max_g v_D(g)<eta=v_D(R)<f_D`.

The actual maximum is over all eligible partial EFX maps; there is no
complete EFX map or four-funded partial. Prices are positive and each
ordinary singleton is below its actual favourite marker. The one-free
source was chosen before width dispatch by maximizing the inactive
utility sum and then the other active utility, with `D:R` fixed.

The remaining case is

`v_D(P)<=eta`.                                            (1.1)

Put `S=R+z`. Every pair inside `S` has `D` value at most `eta`: if one
were more expensive, giving it to `D` while retaining `A:P,C:Q,B:h`
would expose only singleton heads, preserve all old `D` comparisons
by strict improvement, and contradict eligible maximality or four funding.

Append `z` to the actual active pair `P`. The complete map

`D:R | A:P+z | C:Q | B:{h}`

can fail only at `D`: both inactive funded rows buy all new pair-heads,
and `A` improves. The old pair `P` costs at most `eta` by (1.1), so after
naming its actual endpoints the veto has the form

`v_D(p+z)>eta>=v_D(p+b)`, hence `v_D(b)<v_D(z)`.             (1.2)

There is no assertion here that `p+z` funds `D`.

## 2. Every head of the enlarged deficient room is quiet at `A`

For every triple `J subset R union {b}`,

`v_A(J)<v_A(P)`.                                          (2.1)

If not, use the actual partial

`D:{p,z} | A:J | C:Q | B:{h}`.

Row `D` strictly improves on `eta` by (1.2), so it retains the old `Q`
head comparisons. It buys every pair-head of `J`: an internal `R` pair
costs at most `eta`, and a mixed pair `b+r` is strictly cheaper than
`z+r<=eta` for `r in R`. Row `A` remains funded and buys every old `Q`
head from its new value at least its old `P` budget. The new `D` room
has singleton heads, and both inactive funded rows buy all pair-heads.
The sets are disjoint, with `J` contained in the four-set `R+b` outside
`p+z` and `Q`. Thus this is a forbidden eligible strict improvement or
four funding, proving (2.1).

In particular,

`v_A(R)<v_A(P)`, and `v_A(M)<v_A(p)` for every pair `M subset R`.

The second assertion follows by taking `J=M+b` in (2.1) and subtracting
the actual price of `b`. Consequently `R` is globally pairquiet: its
`A` pairs are below the ordinary singleton price `A(p)<f_A`; its `D`
pairs are below `eta<f_D`; and the other rows are inactive.

The single-good replacement of a bank atom by the spare gives the usual
secondary rank

`v_A(z)<=min(v_A(p),v_A(b))`.                              (2.2)

Indeed, a contrary replacement strictly improves `A`, retains its old
`Q` comparisons, exposes only singleton heads to the other funded rows,
and leaves `D:R` and both inactive receipts unchanged.

Combining (2.1)–(2.2), every actual triple `J subset S` satisfies

`v_A(J)<v_A(P)`.                                          (2.3)

For the head `R`, use (2.1); for a head `z+M`, use
`A(z)<=A(b)` and `A(M)<A(p)`.

## 3. Designated spare rank and the true inactive veto

Every triple `J subset S` has `D` value at most `eta`. Otherwise replace
`D:R` by `D:J` and retain `A:P,C:Q,B:h`. Row `A` buys every head of `J`
because even its whole value is below `A(P)` by (2.3); both inactive
funded rows buy all its pair-heads. The improved `D` receipt preserves
the old `Q` comparisons and buys the old bank's singleton heads. This
contradicts eligible maximality or four funding.

Thus `R` is a dearest `D` triple of `S`, and

`v_D(z)<=min_{r in R}v_D(r)`.                              (3.1)

In combination with (1.2), this gives

`v_D(b)<v_D(z)<=min_R v_D(r)`;

`v_D(p)>v_D(M)` for every physical pair `M subset R`;

`v_D(p+x)>eta` for every physical good `x in S`.            (3.2)

For the middle inequality, if `r` is the omitted good of `R`,
`D(p)>eta-D(z)>=eta-D(r)=D(M)`. The last inequality follows by replacing
`z` in (1.2) with any `x in S` using (3.1).

No actual triple `J subset S` funds `B`. If one did, the map

`D:{h} | A:P | C:Q | B:J`

would be four-funded EFX. The new bare `D` buys every `J` pair-head
from the `eta` bound on `S` pairs, and the old `Q` heads from its old
`eta` comparison. Row `A` buys `J` even whole from (2.3), and retains
its old `Q` comparisons. Both inactive rows buy pair-heads from funding.
The actual bank has only singleton heads, and bare `h` has an empty head.

Appending `z` to `R` therefore must fail only at `C`: `A` buys every
new triple-head by (2.3), `B` buys each from its strict whole-triple
coldness, and `D` improves. There is an actual physical triple

`T subset S`, with `v_C(T)>v_C(Q)>=f_C`.                    (3.3)

Write `u=S\T`. At this stage `T` may equal the old `R`; it is not
legitimate to assert that it contains `z`.

## 4. Every pair of `S` is globally cold

This is the only use in this note of the independently verified
original-price no-individual-`K4` theorem. Its exact source match, pinned
proof, and fresh integer replay are saved in
[SCOPE-AUDIT-CONTINUATION.md](SCOPE-AUDIT-CONTINUATION.md). It excludes an
individually paid `K4` in the present original two-active marked profile.

A threshold graph with no `K4` cannot contain three disjoint paid pairs.
For clarity, sort the six endpoints of a proposed three-pair matching
by that row's actual singleton prices. A matching pair avoids the two
dearest endpoints. Its price is at most the sum of the third and fourth
dearest endpoints; because it is paid, that sum reaches the marker.
Every pair among the four dearest endpoints then reaches the marker,
giving a paid physical `K4`. This elementary implication uses the actual
prices, not graph-isomorphic replacement values.

Suppose `A` paid a pair in `S`. Since internal `R` pairs are cold by
Section 2, this pair must be `e={z,r}` for some actual `r in R`. If `A`
also paid a pair inside `Q`, that pair, `e`, and the actual old pair
`P` would be three disjoint paid pairs, contradicting no-individual-`K4`.
Thus every pair of `Q` is strictly below `f_A`.

Choose any `r' in R\{r}`. The physical partial

`D:{p,r'} | A:{z,r} | C:Q | B:{h}`

strictly improves `D` by (3.2). It buys all old `Q` heads from `eta`,
and its other new foreign heads are singleton heads. The `A` pair
genuinely funds and buys all `Q` heads from their just-proved strict
coldness. Both inactive rows retain funded receipts and buy all pair
or singleton heads. This is an eligible strict improvement or four funding,
a contradiction.

Therefore every `A` pair in `S` is cold. All `D` pairs in `S` were already
bounded by `eta`; the other rows are inactive. Hence **S is globally
pairquiet**.

## 5. Whole-room bounds on the old inactive trio

At the original selected prices,

`v_D(Q)<=eta`, `v_A(Q)<f_A`, and `v_B(Q)<f_B`.               (5.1)

If `v_D(Q)>eta`, use `D:Q,A:P,C:T,B:h`. Row `D` strictly improves and
buys every `T` head from the `eta` pair bound on `S`. Row `A` buys `T`
even whole by (2.3). Row `C` is funded above its old `Q` and buys every
pair-head automatically by inactivity; the same is true of `B` on `h`.
All other new heads are ordinary singletons. This is a forbidden eligible
improvement or four funding.

If `A` funded `Q`, use

`D:{p,u} | A:Q | C:T | B:{h}`,

where `u=S\T`. The actual pair `p+u` strictly improves `D` by (3.2).
It buys the old `Q` pair-heads from `eta` and every `T` pair-head from
the `eta` pair bound on `S`. The funded `A:Q` buys every `T` head because
`S` is globally pairquiet, and buys the new `D` singleton heads from its
funding. The two inactive funded rows buy all pair-heads. The sets are
physically disjoint; the old bank good `b` is free. This is again a
forbidden eligible strict improvement or four funding.

If `B` funded `Q`, use `D:h,A:P,B:Q,C:T`. The newly bare `D` buys every
`T` head from the `eta` pair bound and every old `Q` head from the
original source. Row `A` buys `T` whole by (2.3) and retains its old `Q`
head comparisons. Both inactive ordinary recipients fund and buy all
pair-heads. This is directly four-funded EFX. The three contradictions
prove (5.1), so `Q` is globally pairquiet too.

## 6. Every triple of `S` is whole-cold at `A` as well

Suppose some actual triple `J subset S` funded `A`. Let `x=S\J`. Use

`D:{p,x} | A:J | C:Q | B:{h}`.

The `D` pair strictly improves `eta` by (3.2), buys every `J` pair-head
from the `eta` bound on `S`, and buys the old `Q` heads from the old
source (indeed `Q` is now whole-bounded by `eta`). The funded `A:J`
buys `Q` even whole by (5.1), and the new `D` singleton heads from its
funding. Both inactive rows retain funded receipts and buy every pair
head. The packets are disjoint, with `b` again free. This is a forbidden
eligible strict improvement or four funding.

Consequently, for every physical triple `J subset S`,

`v_D(J)<=eta`, `v_A(J)<f_A`, and `v_B(J)<f_B`.               (6.1)

These are whole-packet inequalities at the original marker, not signs
assigned from the pair graph.

## 7. The actual cheap bank atom is globally pendant

The physical good `b` has exactly one paid neighbour in the union: its
actual old bank partner `p`, and that edge is paid only by `A`.

At `A`, suppose `b+s` funded for some `s in S`. Choose any different
actual `x in S\{s}`. Then

`D:{p,x} | A:{b,s} | C:Q | B:{h}`

is an eligible strict `D` improvement or four funding. The designated
pair exceeds `eta` by (3.2) and buys `Q` even whole from (5.1); the
funded `A` pair buys `Q` even whole from its whole-cold bound. All
other new heads are ordinary singletons or old pair-heads at the
inactive funded rows. Thus every `b`–`S` pair is `A`-cold.

If `A` paid `b+q` for `q in Q`, use instead

`D:{p,u} | A:{b,q} | C:T | B:{h}`,

where `u=S\T`. The designated pair again strictly improves `eta`;
`T` is bounded whole by `eta` at `D` and is whole-cold at `A`, so both
active owners buy its actual heads. Every other new head is a singleton,
and both inactive rows fund. This gives the same contradiction. Thus
all `A` pairs from `b` to `Q` are cold too.

At `D`, every `b+s`, `s in S`, is cold: for `s in R`, replace `b` by
the dearer `z` in the pair bounded by `eta`; for `s=z`, use
`D(b+z)<2D(z)<=D(R)=eta`, with the last inequality following from
`D(z)<=min_R D` and positivity.

Every `u+q`, `q in Q`, is also `D`-cold. Otherwise retain the actual
funded `A:P,C:T,B:h` and give the paid pair to `D`. At `D`, `T` is
bounded even whole by `eta<f_D`; at `A`, it is whole-cold by (6.1).
The two active rooms have singleton heads, and both inactive rows buy
every pair-head. This would be four-funded EFX. As
`D(b)<D(z)<=D(u)`, every `b+q` is then cold at `D` by monotonicity.
Finally, `D(p+b)<=eta<f_D` by the branch assumption.

The only remaining possible incident edge is `p+b`, which really is
paid at its original owner `A`. This proves the claimed exact physical
degree and its actual payer. It does not assert that `b` has zero price.

The actual spare `z` has no paid neighbour other than possibly `p`.
At `D`, every `z+q`, `q in Q`, is cold by the just-proved coldness of
`u+q` and `D(z)<=D(u)`. Its pairs inside `S` are already cold, and
`z+b` is cold as above. At `A`, `A(z)<=A(b)` and the complete list of
`b`'s cold neighbours exclude every `z+x` with `x!=p,b,z`; the mutual
pair `z+b` was already excluded in the `A` bank-to-`S` argument. Thus
all paid edges avoiding `p` join a good of the actual `R` to a good of
the actual `Q`; both `b` and `z` are isolated after removing `p`.

On these two globally independent three-sets, each active row's paid
bipartite graph is a star or empty. Two disjoint paid cross-pairs would
force a paid triangle by choosing their dearest endpoint, contrary to
bipartiteness. A triangle-free pairwise-intersecting pair family is a
star. Therefore the exact residual graph after removing `p` is a union
of two actual bipartite threshold stars on `R,Q`. These are necessary
physical restrictions, not a claim that the stars have a simultaneous
price witness for every proposed abstract shape.

## 8. Actual-cross quartet tests and exclusive off-bank authorship

Let `d={t,q}`, `t in T`, `q in Q`, be any actual cross-pair, and put

`U=(T union Q)\d`.

This quartet genuinely funds `C`:

`C(U)=C(T)+C(Q)-C(d)>f_C`,

because both actual trios fund `C` while the physical pair `d` is cold
at the inactive row. The following two original-price tests hold.

**D-paid cross.** If `d` funds `D` and the actual old bank `P` buys every
literal triple-head of `U` at `A`, use

`D:d | A:P | C:U | B:{h}`.

Here `D(U)<=2eta-f_D<eta`, by (5.1) and (6.1), so `D` buys `U` even
whole. The active mutual heads are singletons and both active receipts
fund. If `B` buys all `U` heads, this is four-funded EFX. If `B` rejects
an actual triple-head `J` of `U`, use `D:d,A:P,B:J,C:h`; the active
rows buy `J` even whole from the just-checked budgets, and both inactive
funded rows buy all remaining pair-heads. This is four-funded EFX too.
Consequently every surviving `D`-paid cross must satisfy

`max_{w in U} A(U\{w})>A(P)`.                             (8.1)

**A-paid cross.** If `d` funds `A` and the actual improved pair `p+u`
buys every literal triple-head of `U` at `D`, use

`D:{p,u} | A:d | C:U | B:{h}`.

This time `A(U)<f_A` because `T,Q` are whole-cold at `A` and `d` is
paid there. The actual `D` receipt strictly exceeds `eta` by (3.2).
If `B` buys `U`'s heads, the map is an eligible strict improvement or
four funding. If `B` rejects a head `J`, use
`D:{p,u},A:d,B:J,C:h`; all three non-designated receipts fund, both
active rows buy `J` even whole, and the inactive pair-head comparisons
hold by pairlessness. This yields the same contradiction. Thus every
surviving `A`-paid cross between these true trios satisfies

`max_{w in U} D(U\{w})>D(p+u)>eta`.                        (8.2)

These are real-head price restrictions; neither is inferred merely from
an abstract support shape.

In particular no physical paid edge avoiding `p` can be paid by both
active rows. Every such `D` edge lies between `T,Q`: Section 7 excluded
`b`, every `S` or `Q` internal edge, and every `u`–`Q` edge. If it also
funded `A`, then

`A(U)=A(T)+A(Q)-A(d)<f_A<=A(P)`,

so the `D`-paid quartet test would pass automatically, contradicting
(8.1). Therefore **all common paid edges are incident to `p`**, while
the two bipartite stars on the remaining actual `R,Q` have disjoint
paid edge sets.

## 9. Exact remaining scope

The still-open cold-bank source has all of the following actual facts:

* `P={p,b}` is paid at `A`, with `D(P)<=eta`;
* `D(p+z)>eta`, `D(b)<D(z)<=min_R D`, and `A(z)<=min_P A`;
* `p` is dearer than every `R` pair at both active rows;
* every pair of `S=R+z` and of `Q` is globally cold;
* every `S` triple is bounded by `eta` at `D` and is whole-cold at `A,B`;
* `D(Q)<=eta`, while `Q` is whole-cold at `A,B`;
* the actual continuing inactive row has a true strict veto
  `T subset S`, `C(T)>C(Q)>=f_C`, and `p+(S\T)` strictly improves `D`.
* the actual bank atom `b` has physical union degree one, with sole edge
  `p+b` paid only by `A`; in particular `b` is isolated in `D`'s book.
* the actual spare `z` has global neighbours contained in `{p}`; all
  other edges avoiding `p` are the union of two bipartite stars on the
  actual three-sets `R,Q`.
* no edge avoiding `p` is paid by both active rows, and every paid
  cross of the true `C` trios obeys its strict quartet-head failure
  (8.1) or (8.2).

No proof here excludes `C` funding the old `R`, proves that `T` contains
the true spare, or bounds every `D` triple-head in `Q+z` from `eta`.
Those statements must not be copied from the co-funded proof merely
because the displayed whole-room facts now look similar: its old bank
was a strict designated improvement, while the bank in this source is
at most `eta`. A demand packet containing `z` can physically conflict
with the replacement improvement `p+z`; that is a real remaining guard.

This note therefore advances the exact inlet but does not close the
original worksheet. Further progress must preserve the displayed old
bank, actual veto triple, and source maximum, or supply another literal
complete/four-funded recut.
