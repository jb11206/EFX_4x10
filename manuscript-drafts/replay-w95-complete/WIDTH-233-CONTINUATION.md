# Worksheet 95 — closure of the old-triple continuing-inactive veto

**Status: the `H=P` branch of width `(2,3,3)` is closed, with the source
chosen as specified below and the designated row chosen to pay a triangle.**
This is a hand proof at the original prices. It does not by itself close
the mixed `H={z,c,d}` branch or the whole worksheet. No Lean, changed marker,
no-individual-`K4` theorem, or solver infeasibility is used.

The main new points are a legitimate finite secondary source choice,
the repeated head bound on `Q+z`, an actual mixed paid pair at the other
active row, and a final pair/triple recut. Every receipt and deletion below
uses the original physical goods.

## 1. Source choice and precise theorem

In the original Worksheet 95 leaf, at least one active row pays a triangle in
its own book: otherwise the two threshold books are stars, and their
centres give a physical two-cover. Designate such a row as `D`; call the
other active row `A`. This uses the original exact-cover-three hypothesis
only to choose the designated row. All prices and payers remain unchanged.

Before dispatching by source width, choose an attained one-free `eta`
source lexicographically maximizing

1. the sum of the actual utilities of the two inactive labels; and
2. the actual utility of the other active label `A`.

The maximization is over the finite set of one-free attained `eta`
sources, and may be restricted to the same physical deficient packet
`R`. The standing inlet supplies at least one such source. Every
secondary comparison used here retains `D:R`, so it is valid with either
version of this choice. It is essential that this selection is made
before imposing a width or a veto subtype. This is a choice of an actual
available witness, not an additional assumption about the prices.

Suppose the selected source has width `(2,3,3)`:

`D:R={a,b} | A:P | C:Q | B:{h}`, with real spare `z`.

Here `P,Q` are physical triples; `D,A` are active; `C,B` are inactive;
`R,P,Q,{z}` partition all nine ordinary goods. Put

`eta=v_D(R)`, `S=R union {z}`.

The ordinary singleton floor is strict, and

`max_x v_D(x)<eta<f_D`.

Assume the continuing inactive veto in
[`WIDTH-233.md`, Section 5b](WIDTH-233.md#5b-exact-remaining-obstruction-the-continuing-inactive-row-c)
is the old whole triple:

`v_C(P)>v_C(Q)>=f_C`.                                      (1.1)

**Theorem.** These actual-source hypotheses are contradictory. Thus a
triangle-paying designated row at the secondary source choice cannot
remain in the `H=P` branch.

### Previously checked facts used below

From Sections 2–5b of `WIDTH-233.md`, retain the actual maximum-`A` pair
`e subset S` and its remaining physical good `t=S\e`. Write

`E=v_A(e)>v_A(P)>=f_A`.

The good `t` is `A`-cheapest in `S`; the actual spare `z` is `D`-cheapest
in `S`. Every `D`-pair of `S` costs at most `eta`. Also

`v_D(P)<=eta`, `v_D(Q)<=eta`,                              (1.2)

and every triple in `P+z` costs at most `eta` at `D`. Both whole triples
`P,Q` are cold at the actual bare inactive row `B`. Their funding at `C`
is real, by (1.1). The old source is literal EFX, and `D`'s maximum ranges
over all eligible partial allocations, not just one-free representatives.

These are exactly the already proved old-triple branch facts. No assertion
about a differently nominated source is used.

## 2. Two consequences of the secondary choice

First,

`v_A(z)<=v_A(p)` for every `p in P`.                         (2.1)

If `z` were dearer than some `p` at `A`, replace the actual receipt `P`
by `P-p+z`, leaving `D:R,C:Q,B:{h}` fixed and leaving `p` free. Row `A`
strictly improves, so it remains funded and buys every old head of `Q`
and every singleton head of `R`. Row `D` buys every pair-head of the new
triple because each is a subset of a triple in `P+z`, whose whole value
is at most `eta`. Both funded inactive rows buy every ordinary pair-head.
Thus this is another one-free attained `eta` source, with the same inactive
utilities and a strictly larger secondary `A` utility, a contradiction.

Second, put

`m_A(P)=max_{p in P} v_A(P\{p})`.

Then

`v_A(Q)<max(f_A,m_A(P))<=v_A(P)<E`.                         (2.2)

Indeed, if `A` funded `Q` and bought every pair-head of `P` from it, the
physical swap

`D:R | A:Q | C:P | B:{h}`

would be a one-free attained `eta` source. Row `D` buys both triples'
heads by (1.2). Row `A` buys `P`'s heads by the tested inequality and buys
`R`'s singleton heads from its funding. Both inactive rows buy every pair
head from their funded receipts. The inactive sum strictly increases by
(1.1), regardless of whether `A`'s utility decreases. This contradicts
the primary secondary rank. Strict positivity gives `m_A(P)<v_A(P)`, and
the old receipt funds `A`, proving the rest of (2.2).

## 3. Every `D` triple-head in `Q+z` is bought from `eta`

This section repeats the checked two-recut mechanism on the other actual
triple. It does not assume that `Q` funds `A`.

First every physical pair `F subset Q union {t}` has

`v_D(F)<=eta`.                                             (3.1)

Otherwise use

`D:F | A:e | C:P | B:{h}`.

The new `D` receipt improves on `eta` and buys the old `P` pair-heads from
(1.2), and the singleton heads of `e` from its strict singleton floor.
The actual pair `e` funds `A` and buys `P` even whole from `E>v_A(P)`.
Both inactive funded rows buy all remaining pair or singleton heads.
This contradicts either eligible maximality or absence of four funding.
The sets are disjoint because `F subset Q+t`, `e subset S`, and `t` is
the sole element of `S` outside `e`.

As `v_D(z)<=v_D(t)`, (3.1) yields the same bound on every pair in `Q+z`.
The old triple `Q` is bounded by (1.2). Suppose another triple violates
the desired bound, and name the physical goods of `Q` so that

`v_D(z+q1+q2)>eta>=v_D(q1+q2+q3)`.

Thus `v_D(q3)<v_D(z)`. Consider the complete allocation

`D:{q1,q2,t} | A:e union {q3} | C:P | B:{h}`.               (3.2)

At `D`, the new utility is above `eta`, since `D(t)>=D(z)`. Its incoming
heads from `A` are the pair `e`, already bounded by `eta`, and the two
pairs `x+q3` with `x in e`. Each of these is also at most `eta`: `q3` is
cheaper at `D` than the cheapest `S` good, and `R` is a maximum `D` pair
of `S`. The old `P` pair-heads remain affordable by (1.2). Row `A` has
utility above `E>v_A(P)` and buys all heads of `P`. The inactive rows buy
all pair-heads.

Therefore (3.2) is complete EFX unless `A` rejects a pair-head of the new
`D` triple. The head `q1+q2` costs less than `v_A(Q)<E` by (2.2), so a
failure, after exchanging the names `q1,q2` if necessary, must satisfy

`v_A(t+q1)>E+v_A(q3)`.

Combining it with `v_A(Q)<E` gives

`v_A(t)>v_A(q2)+2v_A(q3)`, hence `v_A(q2)<v_A(t)`.          (3.3)

Now use the different complete allocation

`D:R union {q2} | A:{z,q1,q3} | C:P | B:{h}`.              (3.4)

Row `D` has utility `eta+v_D(q2)>eta`. Every head of the new `A` triple
is a pair in `Q+z`, already bounded by (3.1) and the spare rank. All old
`P` heads cost at most `eta`. At `A`, since `t` is its cheapest `S` good,

`v_A(z+q1)>=v_A(t+q1)>E+v_A(q3)`,

so the new receipt exceeds `E` and buys `P` whole. Every pair-head of
`R+q2` costs at most `E`: the head `R` is an `S` pair; a mixed head
`r+q2` is cheaper than `r+t` when `r!=t`, and when `r=t` it is cheaper
than `2t<=E`. These inequalities use (3.3) and that `e` is a maximum
`A` pair of `S`. Both inactive rows buy every pair-head. All ten physical
goods are allocated in (3.4), giving complete EFX and a contradiction.

Consequently

`v_D(J)<=eta` for every triple `J subset Q union {z}`.       (3.5)

## 4. No triple in `Q+z` funds the bare inactive row

The old `Q` is already cold at `B`. If another actual triple
`J={z,q1,q2}` funded `B`, let `q3` be the remaining good of `Q`, and set
`T=R union {q3}`. The three triples `T,J,P` partition all nine ordinary
goods. Positivity gives `v_D(T)>eta`. Every pair-head of `J` is bounded
by (3.1), and every pair-head of `P` is bounded by (1.2). The triples
`J,P` really fund the two distinct inactive rows `B,C`.

These are precisely all hypotheses of the checked two-funded-inactive-
triples argument in `WIDTH-233.md`, Section 5. That argument produces
either a complete EFX allocation, an eligible strict `D` improvement,
or a four-funded partial, without assuming that `T` itself funds `D`.
It therefore applies to these actual physical triples and rules out `J`.

Thus

`v_B(J)<f_B` for every triple `J subset Q union {z}`.        (4.1)

## 5. An actual paid `z`–`Q` pair is forced at `A`

Append `z` to the actual continuing room `Q`:

`D:R | A:P | C:Q union {z} | B:{h}`.

This is complete. Row `C` improves. Row `D` buys every new triple-head by
(3.5), and row `B` buys every such head by (4.1). The only possible failure
is therefore at the actual other active row `A`, from its old receipt `P`.
Because `v_A(Q)<v_A(P)` by (2.2), an offending head contains `z`; in
particular

`v_A(Q union {z})>v_A(P)`.                                 (5.1)

Try the complete physical swap-and-append

`D:R | A:Q union {z} | C:P | B:{h}`.                       (5.2)

At `D`, all `Q+z` triple-heads are bounded by (3.5), and the `P` pair-heads
are bounded by (1.2). At `A`, (5.1) buys `P` even whole, and funding buys
`R`'s singleton heads. Row `B` buys the `Q+z` triple-heads by (4.1) and
all other pair-heads by inactivity. Thus the only possible failure in
(5.2) is a strict `C` veto of a triple `J subset Q+z`:

`v_C(J)>v_C(P)>v_C(Q)`.

Suppose `A` bought every mixed pair `z+q`, `q in Q`, from its old `P`.
Then

`D:R | A:P | C:J | B:{h}`

would be a one-free attained `eta` source. Its new `C` room is a triple
funded above `C`'s old receipt. Row `D` buys every head of it by (3.5).
Row `A` buys its pair-heads: old `Q` pairs cost less than `v_A(P)` by
(2.2), and mixed pairs were assumed affordable. The two inactive rows
buy all pair-heads from their funded receipts. The inactive sum increases
strictly, contradicting the selected rank.

Therefore an actual physical good `q in Q` satisfies

`v_A(z+q)>v_A(P)>=f_A`.                                    (5.3)

This is an actual paid pair at the selected marker. It is not a changed
source receipt or an inferred funding sign for a padded room.

## 6. The forced good `q` has no `D`-paid neighbour in `P`

Combine (5.3) with (2.1). For every `p in P`,

`v_A(q)>v_A(P)-v_A(z)>=v_A(P\{p})`.                        (6.1)

Since the ordinary singleton `q` is strictly cheaper than `h`, all pair
heads of `P` are now strictly below `f_A`. Formula (2.2) therefore sharpens
to

`v_A(Q)<f_A`.                                             (6.2)

Suppose some `d={p,q}`, `p in P`, were paid by `D`. Let

`U=(P union Q)\{p,q}`,

an actual quartet. It funds `C`, because `C` funds both old triples while
every ordinary pair is cold at `C`:

`v_C(U)=v_C(P)+v_C(Q)-v_C(p+q)>f_C`.

Its whole `D` value is at most

`2eta-f_D<eta`,

by (1.2) and the supposed funding of `d`. Its whole `A` value satisfies

`v_A(U)=v_A(P\{p})+v_A(Q\{q})<v_A(Q)<f_A`,

using (6.1) and (6.2). Thus

`D:d | A:e | C:U | B:{h}`

has four funded receipts, and both active rows buy `U` even whole.
Every other foreign head is a singleton or empty, except possibly the
view of `U` from bare `B`. If `B` buys all its actual triple-heads, this
is a four-funded EFX partial. If `B` rejects an actual triple-head `J`
of `U`, use instead

`D:d | A:e | B:J | C:{h}`.

All four receipts fund. The active rows buy every head of `J` because they
buy `U` whole; both inactive funded rows buy every pair-head. The two
active rooms have only singleton heads. This is again a four-funded
literal EFX partial.

Both outcomes are forbidden. Hence

`v_D(p+q)<f_D` for every `p in P`.                          (6.3)

## 7. Final physical recut from the designated triangle

The blocks `S,P,Q` are each `D`-independent: all their pairs are below
`f_D`, by the local pair bound and (1.2). Thus a `D`-paid triangle has one
vertex in each of these three physical blocks. Let its `P` vertex be
`p0`. Choose `s` to be a `D`-dearest good of `S`, choosing one in `R`,
and choose `r` to be a `D`-dearest good of `Q`. The spare rank permits
the choice of `s` in `R`. Raising the other two vertices of the paid
triangle to these maxima preserves all three payment inequalities:

`{s,p0}, {s,r}, {p0,r}` are paid by `D`.                    (7.1)

Necessarily `s in e`. Otherwise `{s,p0}` is disjoint from the actual
strong pair `e`, and

`D:{s,p0} | A:e | C:Q | B:{h}`

is a four-funded EFX partial: `D` improves beyond `eta` and retains every
old `Q` head, `A:e` exceeds its old `P` and retains the same heads, the
two changed rooms have singleton heads, and both inactive rows retain
funded receipts. This is impossible.

Let `y` be the other physical member of `e`. Then

`v_D(y)<=v_D(s)` and `v_A(y)>=v_A(z)`.                     (7.2)

The first inequality uses the choice of `s` as the `D` maximum of `S`.
For the second, if `z in e` then `y=z`, since `s in R`; if `z notin e`,
both elements of the maximum `A` pair `e` are at least as dear as the
omitted good `z`.

Also `r!=q`: the pair `{p0,r}` is paid by (7.1), whereas `{p0,q}` is cold
by (6.3). Now use the actual partial allocation

`D:{s,r} | A:{y} union (Q\{r}) | C:P | B:{h}`.             (7.3)

The rooms are physically disjoint. They allocate eight ordinary goods
and `h`; the single free ordinary good is `S\e`. Every receipt is funded:
`D` has the paid pair from (7.1), `C` has its actual funded `P`, `B` has
the actual favourite, and `A`'s triple contains `{y,q}` because `r!=q`.
By (7.2) and (5.3),

`v_A(y+q)>=v_A(z+q)>v_A(P)>=f_A`.

Here are all literal head checks.

* At `D`, every head of `P` costs at most `eta<f_D`, by (1.2). The three
  pair-heads of `A`'s new triple are `Q\{r}`, whose value is at most
  `v_D(Q)<=eta`, and the two pairs `{y,x}` with `x in Q\{r}`. For each
  such physical `x`, the choices of `s,r` give
  `v_D(y+x)<=v_D(s+r)`. Thus all heads are affordable from `D`'s actual
  new pair.
* At `A`, the new receipt exceeds its old whole `P`, so it buys every
  pair-head of `C:P`. Its funded receipt buys both singleton heads of
  `D:{s,r}`, since every ordinary singleton is below its marker.
* At `C` and `B`, the actual funded receipts buy every ordinary pair
  and every singleton, because these rows are inactive. These are all
  the nonempty heads of the ordinary rooms in (7.3).
* Every deletion head of bare `{h}` is empty.

Thus (7.3) is a literal-EFX four-funded partial at the unchanged prices,
contradicting the standing inlet. This proves the theorem.

## 8. Scope and dependencies

The proof uses the already checked source-width lemmas and the two-funded-
inactive-triples lemma in `WIDTH-233.md`, the standing attained maximum,
strict positivity, actual inactive pairlessness, the actual paid triangle
of the chosen designated row, and the finite secondary choice stated in
Section 1. Each use retains the original labels and marker budgets.

It uses no no-individual-`K4` exclusion. The numerical count twelve does
not enter after the original cover-three leaf supplies a triangle-paying
nominee. There is no merger of independently appointed sources. The
physical ordinary receipts in the final recut are exactly the displayed
sets, and all their actual deletion heads have been checked.

The mixed continuing veto `H={z,c,d}` remains separate in this document.
It cannot be declared closed merely by renaming it to `P`, because the
actual old active receipt, the free good, and the applicable secondary
ranks would change. The [assembled proof](PROOF.md) treats that branch
and the width `(3,2,3)` obligation separately.
