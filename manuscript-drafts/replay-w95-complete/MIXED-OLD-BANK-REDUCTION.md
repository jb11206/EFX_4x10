# Worksheet 95 — the remaining mixed source with e=E=R

**Status: rigorous additional reduction, with its precise remaining gap.**
This note addresses the original mixed width `(2,3,3)` source when the
strong `A` pair is the old designated room itself. It proves new exact
bank and quartet-head bounds, and closes two price regimes. It does not
claim the whole `e=R` branch is finished.

## 1. Unchanged source and inherited facts

Use the single secondary choice in `WIDTH-233-MIXED-CONTINUATION.md`:
first the utilities of the two fixed inactive labels, then the active
peer's utility, among one-free attained sources with fixed physical `R`.
Every source comparison below improves only one inactive label and keeps
the other fixed, so the conclusions also hold for any fixed positive
weighting of the two inactive utilities in that first objective.

Name the physical source

`D:R={r,s}, A:P=M+{p}, C:Q, B:{h}; spare z`,

with `M` a pair and `Q` a triple, all nine ordinary goods distinct.
Rows `D,A` are active, `C,B` inactive. The designated maximum is
`eta=D(R)<f_D`, above every ordinary singleton at `D`. All other old
rooms fund, and no complete EFX or four-funded partial exists. Eligible
strict improvements of `D` may have any number of free goods.

The actual mixed `C` veto is

`H=M+{z}`, with `C(H)>C(Q)>=f_C`.

The already closed `H=P` alternative at this same source implies
`C(P)<=C(Q)`, hence

`C(p)<C(z)`.                                                   (1.1)

The present geometry is

`e=E=R`, `A(R)>A(P)>=f_A`.

Thus `D(E)=eta`; no strict designated improvement or funding is supplied
by that same pair. It is a maximum `A` pair in `R+z`, so

`A(z)<=min(A(r),A(s))`.

The saved source-spare comparison additionally gives

`A(z)<=A(x)` for every `x in P`,                              (1.2)

and the exact remaining old pair guard is

`A(z+q)<=A(P)` for every `q in Q`.                            (1.3)

The inherited whole-room and source-rank bounds are

`D(H),D(Q)<=eta`, `B(H),B(Q)<f_B`,

`A(H)<=A(P)<A(R)`,

`A(Q)<max(f_A,m_A(H))<=A(P)<A(R)`.                            (1.4)

All triples of `P+z` have `D` value at most `eta`. Also
`D(z)<=min(D(r),D(s))`. Since `z` is no dearer than either `M` atom at
`A`, the largest `A` pair of `H` is exactly `M`:

`m_A(H)=A(M)`.                                                (1.5)

The designated row was nominated to pay an actual triangle. That is a
licensed choice under the original minimum-cover-three inlet. The
following arguments use that paid triangle directly.

## 2. Every pair joining p to H or Q has designated budget eta

For every `x in H union Q`,

`D(p+x)<=eta`.                                                (2.1)

Otherwise give `p+x` to `D`, retain the actual strong `R` at `A`, keep
the opposite real `C`-funded trio at `C`, and give `h` to `B`. The rooms
are disjoint. The new designated pair strictly improves and buys that
trio whole by (1.4); the strong `A` bank buys it whole by the same
inherited bounds. All new active heads are singleton heads, and both
inactive rows fund and buy every ordinary pair-head. Thus this is an
eligible strict improvement or four funding, contradiction.

Every `D`-paid triangle therefore has one vertex in each of `R,H,Q`.
Indeed, each of these three sets is `D`-independent by the source and
(1.4). The remaining good `p` has no paid edge to `H` or `Q` by (2.1),
and a triangle on `p,r,s` would contain the cold pair `R`. This exhausts
all placements of a triangle.

## 3. Every p–Q pair is bought by the actual A bank

For every `q in Q`,

`A(p+q)<=A(R)`.                                               (3.1)

Suppose instead `A(p+q)>A(R)>A(P)=A(p)+A(M)`. Then

`A(q)>A(M)=m_A(H)`.

The singleton `q` is cheaper than `f_A`, so every `H` pair is cold at
`A`, and (1.4) implies `A(Q)<f_A`.

There can be no actual `D`-paid edge `x+q` with `x in H`. For such an
edge, the physical complementary quartet

`U=(H union Q) minus {x,q}`

satisfies

`A(U)=A(H-x)+A(Q-q)<A(q)+A(Q-q)=A(Q)<f_A<A(R)`.

The checked mixed quartet lemma
`WIDTH-233-MIXED-CONTINUATION.md`, Section 6, therefore exits: `C(U)`
really funds, `D(U)<eta`, and the actual disjoint bank `R` buys every
literal triple-head even whole. The possible bare-`B` head veto is
explicitly discharged in that lemma with its actual funded head.

Take the actual designated paid triangle from Section 2. Its `Q`
vertex is a good `y!=q`, because the triangle has a paid `H`–`Q` edge
and no such edge can use `q`. Its paid edge between `R` and `y` is
physically disjoint from the actual `A`-paid pair `p+q`. Assign those
two pairs to their payers, retain `C:H`, and put `h` at `B`. All four
receipts fund. At `D`, the paid pair buys `H` whole by (1.4). At `A`,
its funded pair buys every `H` pair-head because those heads are cold.
Both inactive rows buy all pair or singleton heads; the two active
pairs have only singleton heads. This is four-funded literal EFX,
contradiction. The proof of (3.1) is complete.

The conclusion is a real bank-budget inequality. It does not assert
that `p+q` is below `f_A`.

## 4. Every literal head of Q+p is bounded at D and cold at B

Put `V=Q+p`, a physical quartet. Then every triple-head `J` of `V`
satisfies

`D(J)<=eta` and `B(J)<f_B`.                                   (4.1)

For the designated assertion, the old head `Q` is covered by (1.4).
If a mixed head `J=p+N`, `N` a pair of `Q`, exceeded `eta`, use

`D:J, A:R, C:H, B:h`.

At `A`, each head `p+q` is bought by (3.1), and the head `N` was an
old `Q` head, bought already by `A(P)<A(R)`. The strong bank buys `H`
whole as well. At `D`, the new triple strictly improves and buys `H`
whole by (1.4) and all singleton heads of `R`. Both inactive rows fund
and buy every pair-head. This is an eligible improvement or four
funding. Hence no such `J` exists.

For the bare inactive assertion, suppose a head `J` funded `B`.
The real triples `J` and `H` are disjoint and fund distinct inactive
rows. Their complementary triple is `R+v`, where `v` is the actual
remaining good of `V`; it has designated value `eta+D(v)>eta`.
Every pair-head of `J,H` costs at most `eta` by the just-proved
bound and (1.4). These are precisely the premises of
`WIDTH-233.md`, Section 5, the two-funded-inactive-triples lemma.
Its complete-allocation / eligible-improvement / four-funding
argument gives an exit, without assuming the complementary triple
funds `D`. Thus every `J` is cold at `B`.

## 5. Once Q+z has designated head budget eta, the branch closes

We prove the following conditional closure at the same actual source:

`D(J)<=eta` for every triple-head `J` of `Q+z` implies an exit. (5.1)

First (5.1) licenses the old spare swap at `C`. If some `q in Q`
had `C(q)<C(z)`, replace its receipt by `Q-q+z`, retaining
`D:R,A:P,B:h`. Row `C` improves and funds. The old active receipt
`A(P)` buys the new mixed heads from (1.3), and its unchanged `Q`
pair-head from source EFX. Row `D` buys every new pair-head because
it is a subset of a `Q+z` triple covered by (5.1). Bare inactive `B`
buys all pairs. Thus this is a one-free source fixing `R` and
strictly improving only the continuing inactive utility, contrary
to the chosen source. Consequently

`C(z)<=min_{q in Q} C(q)`,

and, by (1.1),

`C(p)<C(z)<=min_{q in Q} C(q)`.                              (5.2)

Consider the two complete physical words

`D:R, A:H, C:V=Q+p, B:h`,

`D:R, A:V=Q+p, C:H, B:h`.

All ten goods occur exactly once. Row `D` buys every `H` pair-head
and every `V` triple-head by (1.4) and (4.1). Bare `B` buys the
`H` pair-heads by inactivity and the `V` triple-heads by (4.1).
Row `C` holding `V` funds and buys every `H` pair-head. Row `C`
holding `H` buys every `V` triple-head: by (5.2), the largest at
`C` is `Q`, and `C(H)>C(Q)`. Both `C` receipts buy the singleton
heads of `R` from funding.

Give `A` the whole packet it values more, `H` or `V`. It buys all
heads of the other packet. If its chosen packet also bought the two
singleton heads of `R`, the resulting word would be complete EFX;
no funding requirement on this chosen `A` packet is needed. Therefore

`A(H),A(V)<a_*:=max(A(r),A(s))<f_A<=A(P)`.                   (5.3)

Since `A(z)<=A(p)`, every head of `Q+z` is at most `A(V)`, hence
is bought by the actual old receipt `A(P)`.

Append `z` to the old `C` room, giving the complete word

`D:R, A:P, C:Q+z, B:h`.

Row `C` improves; `D` buys every new triple-head by (5.1), and
`A` buys them by (5.3). If this is not EFX, its actual veto is a
physical head

`X=z+N`, `N subset Q`, `|N|=2`, with `B(X)>f_B`.

The old head `Q` is cold at `B` by (1.4). Write `y=Q\N`, and
put `U=M+y`. By (5.2), `C(U)>=C(H)>f_C`, so `U` funds `C`.
The actual bank `A:R` buys every `X` pair-head: its mixed heads
are bought by (1.3), and its old `Q` head was bought by the old
`A(P)<A(R)`. Every `X` pair-head is also bought by `eta`, by
(5.1).

If any physical pair `F subset U` had `D(F)>eta`, use

`D:F, A:R, B:X, C:h`.

These rooms are disjoint. The new `D` pair strictly improves and
buys all `X` pair-heads from their `eta` budget and the singleton
heads of `R`. Row `A` retains its funded strong pair, buys every
`X` pair-head as just checked, and buys the singleton heads of `F`.
Both inactive rows genuinely fund and buy all ordinary pair-heads.
This is an eligible strict improvement or four funding.

Therefore every `U` pair-head costs at most `eta`. Now `U,X`
are two disjoint triples funded at distinct inactive rows `C,B`,
all their designated pair-heads are bounded by `eta`, and their
complementary triple is `R+p`, worth `eta+D(p)>eta`. The exact
same two-funded-inactive-triples lemma again gives an exit. This
exhausts the only possible append veto and proves (5.1).

## 6. Two full price-regime closures

The sufficient head budget (5.1) holds in either of the following
actual price regimes.

### 6a. The omitted old active good is no cheaper than the spare at D

If `D(z)<=D(p)`, every mixed head `z+N` of `Q+z` is no dearer
than the physical head `p+N` of `Q+p`. The latter costs at most
`eta` by (4.1); the unchanged head `Q` is covered by (1.4).
Thus (5.1) holds, and Section 5 closes this entire regime.

### 6b. The old active triple really funds the continuing inactive row

Suppose `C(P)>=f_C`. If a head `J=z+N` of `Q+z` exceeded `eta`
at `D`, use the disjoint physical word

`D:J, A:R, C:P, B:h`.

At `D`, the new receipt strictly improves and buys every old `P`
pair-head from source EFX, as well as all singleton heads of `R`.
At `A`, its real strong pair buys every new `J` pair-head: its old
`Q` pair is afforded by the old `A(P)` budget and its mixed pairs
`z+q` are afforded by (1.3). It also buys `P` even whole because
`A(R)>A(P)`. Both inactive rows truly fund and buy every pair-head.
Thus this is an eligible strict improvement or four funding. The
head `Q` is already at most `eta`, so (5.1) follows. Section 5
closes this regime as well.

## 7. Exact gap after these deductions

Only the simultaneous original-price chamber

`D(p)<D(z)<=min(D(r),D(s))`,

`C(P)<f_C<=C(Q)<C(H)`,                                      (7.1)

can remain in the `e=E=R` geometry. In this chamber `p` is isolated
in the designated paid book: its edges to `H,Q` obey (2.1), while
each edge `p+r` or `p+s` is no dearer than the corresponding old
`z`–`R` pair and is at most `eta`.

Moreover a remaining source must have an actual mixed head

`J=z+N` of `Q+z` with `D(J)>eta`;                            (7.2)

otherwise Section 5 closes it. If `y=Q\N`, subtracting the
whole-Q bound gives `D(y)<D(z)`. This is a true physical price
comparison, not a renormalisation or a replacement of the actual
maximum.

Sections 2–6 are proved hand deductions. What is still needed in
this note is an exit in the exact chamber (7.1) with the actual
veto (7.2), preserving the full old guard (1.3), source choice,
and every literal deletion. The twelve-edge and no-personal-K4
restrictions have not been used here. No Lean was written or run.

## 8. Both active books must contain a triangle

This conclusion applies to every surviving `e=E=R` source in this note,
even before the further price split (7.1). It justifies separately
nominating the other active row when applying the finite source census;
it does not identify that other row's independently appointed source.

Suppose the other active book `A` were triangle-free. Any triangle-free
additive-threshold graph is a star or empty. For a direct justification,
two disjoint paid edges would let the dearest of their four endpoints
join both endpoints of the other edge, forming a paid triangle. Thus
a triangle-free threshold book has no two disjoint edges; a nonempty
pairwise-intersecting graph with no triangle is a star. The actual paid
pair `R` makes this book nonempty.

Take an actual paid `D` triangle. By Section 2 its vertices are
`r in R`, `m in H`, and `q in Q`, naming the other `R` atom `s`.
The vertex `m` belongs to `M`: all pairs joining `z` to `R` cost at
most `eta`, so `m=z` cannot lie in this triangle. The actual `D`-paid
edge `r+m` is therefore an old `R`–`P` edge.

Apply the original source shared-spoke lemma in `WIDTH-233.md`, Section
6, to the actual bank `e=R={r,s}`. It gives

`A(m)>A(s)`, hence `A(r+m)>A(R)>A(P)>=f_A`.                   (8.1)

For clarity, that lemma has an exact old-source recut here. If instead
`A(s)>=A(m)`, give `r+m` to `D` and `s+(P-m)` to `A`, retaining
`C:Q,B:h`. The active triple keeps at least its real old `A(P)` budget.
At `D`, funding of `r+m` and `D(P)<=eta` give
`D(r)>D(P-m)`, while funding and `D(R)=eta` give `D(m)>D(s)`.
Thus its new paid pair buys the `P-m` head of the new active triple,
every mixed head `s+x` with `x in P-m`, and all old `Q` heads. The
active triple buys the new pair's singleton heads from funding and
keeps its old `Q` comparisons. Both inactive rows buy pair-heads.
This is four-funded literal EFX, proving (8.1).

The two actual `A` edges `r+s` and `r+m` force the alleged star's
centre to be `r`. There can be no `D`-paid edge `s+x` with `x in M`:
applying the same exact shared-spoke lemma to that edge gives
`A(x)>A(r)`, hence `A(s+x)>A(R)>=f_A`, an `A` edge not incident
with its forced centre.

Delete the physical vertex `r` from the `D` paid book. The induced
threshold graph has no triangle. Indeed every `D` triangle must have
one vertex in each of `R,H,Q`; after deleting `r`, its required
`R` vertex is `s`, but `s` has no paid edge to `M` by the preceding
paragraph and no paid edge to `z` by the old local pair bound.
The induced graph is therefore a star or empty. Its centre, together
with `r`, covers the entire `D` book and also the entire alleged
`A` star. This would give a physical union cover of size at most two,
contrary to the original exact minimum-cover-three condition.

Thus the actual other active book contains a paid triangle as well.
The two nominees can now be treated separately using the same proved
triangle-nominee source reductions. No joint source maximisation or
simultaneous assignment of their rooms is involved.
