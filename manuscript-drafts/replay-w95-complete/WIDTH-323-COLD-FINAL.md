# Worksheet 95 — complete cold-bank width-(3,2,3) closure

**Status: complete hand closure of the remaining original width-(3,2,3)
case `v_D(P)<=eta`, for the triangle-paying designated row.** This note
uses the original selected prices, real markers, physical receipts and
eligible maximum throughout. Together with the already proved old-bank
price ranges, it closes all width-(3,2,3) sources used in worksheet 095.
It does not by itself declare the other source width or the whole leaf
closed.

The proof uses no numerical infeasibility result, no finite support
enumeration and no cross-edge cap from a separately appointed source.
The only exact graph count below is the explicit bound of eleven in
Section 7. The original-price no-individual-`K4` dependency enters only
through the already audited cold-bank inlet.

## 1. Exact inlet, notation and reused results

Retain the actual selected source

`D:R | A:P={p,b} | C:Q | B:{h}; spare z`,

where `|R|=|Q|=3`, exactly `D,A` are active, and `C,B` pay no ordinary
pair at their unchanged actual markers `f_i=v_i(h)`. Every ordinary
singleton has value strictly below its own marker. Row `D` pays an
actual triangle and has the genuine eligible maximum

`max_g v_D(g)<eta=v_D(R)<f_D`.

The other three source receipts fund. There is no complete literal EFX
map and no four-funded literal EFX partial. An eligible strict increase
above `eta`, with the other three rows funded, is forbidden whether or
not the new `D` receipt itself funds. The eligible maximum is not
restricted to one-free maps or to this source width.

Before width dispatch the finite source was selected lexicographically
by the sum of the two inactive utilities, then the other active utility,
among one-free attained-`eta` sources with the actual `D:R` fixed.
Every rank comparison below keeps this actual room fixed.

Write `S=R+z`. The complete proofs in
[WIDTH-323-COLD-BANK.md](WIDTH-323-COLD-BANK.md) and
[WIDTH-323-COLD-CLOSURE.md](WIDTH-323-COLD-CLOSURE.md) give the following
same-price inlet:

* `D(p+b)<=eta<D(p+z)`, `D(b)<D(z)<=min_R D`, and
  `D(p+x)>eta` for every actual `x in S`.
* `A(z)<=min(A(p),A(b))`. At both active rows `p` is dearer than
  every physical pair of `R`.
* Every pair inside `S` or `Q` is globally cold. Every actual triple
  in `S` has `D` value at most `eta` and has `A,B` values below their
  actual markers.
* `D(Q)<=eta`, `A(Q)<f_A`, and `B(Q)<f_B`.
* The actual bank atom `b` has the sole global paid neighbour `p`;
  its edge `p+b` is paid only by `A`. The actual spare `z` has no
  global paid neighbour other than possibly `p`.
* Every paid edge avoiding `p` joins the actual `R` to the actual
  `Q`. At each active row these paid cross-edges form a star or the
  empty graph.
* The old actual `R` does not fund `C`. Consequently the actual strict
  continuing-inactive veto has the form

  `T=M+z`, `R=M+u`, `|M|=2`,

  with `C(T)>C(Q)>=f_C>C(R)`, hence `C(u)<C(z)`.
* For every actual `q in Q`, the strengthened eligible comparison is

  `D(u+q)<=eta`, `D(z+q)<=eta`, `D(b+q)<eta`.              (1.1)

The last line is Section 2 of the old-trio closure, not just a
below-marker graph assertion. The cold-bank inlet used the verified
original-price no-individual-`K4` theorem exactly where identified there;
its source match and integer replay are saved in
[SCOPE-AUDIT-CONTINUATION.md](SCOPE-AUDIT-CONTINUATION.md).

We also use the three-funded-stock observation from
[SOURCE-AUDIT.md](SOURCE-AUDIT.md), “Guard observation”: three disjoint, internally
literal-EFX funded ordinary receipts are impossible. Giving `h` to the
omitted label and iteratively handing an offending actual deletion head
to the bare owner yields a four-funded literal EFX partial. This
observation uses every literal deletion and unchanged prices.

## 2. The actual omitted good is quiet against Q at both active rows

We strengthen (1.1) to global pairquietness of

`V=Q+u`.                                                  (2.1)

Only the other active row needs proof. Suppose `A(u+q)>=f_A` for some
actual `q in Q`. For any `q' in Q\{q}`, the inequality
`D(p+q')>eta` would license the actual partial

`D:{p,q'} | A:{u,q} | C:T | B:{h}`.                        (2.2)

The packets are disjoint, because the actual `u` is outside `T=M+z`.
The designated row strictly improves and buys `T` even whole from its
`eta` bound. The funded `A` pair buys `T` even whole from its strict
whole-cold bound. All heads of the two active pairs are ordinary
singletons, bought by all other recipients from either funding or the
designated strict singleton floor. Both inactive rows fund and buy
every remaining pair-head. Thus (2.2) is a forbidden eligible strict
improvement or four funding. Therefore, for every such `q'`,

`D(p+q')<=eta<D(p+z)`, so `D(q')<D(z)`.                   (2.3)

It follows that no `D`-paid off-`p` edge meets `q'`: every such possible
edge is `r+q'`, `r in R`, and

`D(r+q')<D(r+z)<=eta<f_D`.

Thus all `D`-paid off-`p` edges meet `q`. Since `D` pays an actual
triangle, and its graph away from `p` is bipartite on `R,Q`, that
triangle must use `p,q` and a physical good of `R`. In particular

`D(p+q)>=f_D`.                                           (2.4)

If all `A`-paid off-`p` edges also met `q`, the physical two-set
`{p,q}` would cover every paid edge, contrary to minimum cover exactly
three. Thus `A` has an off-`p` edge avoiding `q`. Its off-`p` graph is
a star containing the assumed edge `u+q`, so that avoiding edge must
be `u+q''` for some actual `q'' in Q\{q}`. Now

`D:{p,q} | A:{u,q''} | C:T | B:{h}`                       (2.5)

is four-funded literal EFX. Both active pairs fund by (2.4) and the
chosen edge; both buy `T` even whole from its `D` bound below `f_D`
and its `A` whole-cold bound; all other heads are atomic or are bought
by inactive funded rows. Physical disjointness again uses `u notin T`
and `q''!=q`.

This contradiction excludes every `A`-paid `u+q`. Together with (1.1),
global pairquietness of `Q`, and inactivity of the other two rows, it
proves (2.1).

For later whole-packet comparisons, `p` is also the strict dearest
ordinary good at `A`. Here is the full justification. The `A` off-`p`
star is nonempty; otherwise its edges all meet `p`, and the other
row's single off-`p` star would supply a physical two-cover. The paid
edge `p+b` and the cold pairs `b+x` give `A(p)>A(x)` for every ordinary
`x` distinct from `p,b`. Choose an actual `A`-paid off-`p` edge `r+q`.
Its funding and the cold pair `b+r` imply `A(q)>A(b)`, so
`A(p)>A(q)>A(b)` as well. Hence

`A(p)>A(x)` for every ordinary `x!=p`.                    (2.6)

## 3. All actual heads of the enlarged Q packet at D and B

Every actual triple `J subset V=Q+u` satisfies

`D(J)<=eta` and `B(J)<f_B`.                               (3.1)

If the first inequality failed, use

`D:J | A:P | C:T | B:{h}`.

Row `D` strictly improves, buys `T` even whole from `eta`, and buys
the old bank's singleton heads. Row `A` retains its funded old bank
and buys every pair-head of `J` by (2.1), and every `T` head from
global pairquietness of `S`. Both inactive rows fund and buy all
pair-heads. This is a forbidden eligible strict improvement or four
funding.

If the second inequality failed, use

`D:{h} | A:P | B:J | C:T`.

All four receipts fund. The newly bare `D` buys every `J` pair-head
from (1.1) and `D(Q)<=eta`, and every `T` pair-head from the `eta`
bounds on `S`. Row `A` buys the `J,T` pair-heads from their proved
global pairquietness. Both inactive funded rows buy all pair-heads;
the actual old bank exposes only singletons. This is four-funded
literal EFX, impossible. These two explicit words prove (3.1).

Since `D(z)<=D(u)`, every actual triple of `Q+z` also satisfies

`D(J)<=eta` for `J subset Q+z`, `|J|=3`.                  (3.2)

For the head `Q` this is the old whole-room bound. For a head `z+N`,
replace only the price in the displayed inequality by `u+N` to apply
(3.1); the allocations themselves retain their actual physical goods.

The original source rank gives

`C(z)<=min_{q in Q}C(q)`.                                 (3.3)

Indeed, if `C(z)>C(y)` for some actual `y in Q`, replace only the
continuing receipt by `C:Q-y+z`, keeping `D:R,A:P,B:h` and leaving `y`
free. It is a one-free attained-`eta` source: the new `C` receipt
strictly improves and funds; `D` buys its pair-heads from (1.1) and
the old `Q` bound; `A` buys them because `Q+z` is globally pairquiet;
the bare inactive row buys every pair. All other comparisons are
unchanged. This strictly increases the primary inactive-utility sum,
contradicting the source choice.

Consequently, for every actual `y in Q`, the physical trio

`U_y=M+y` satisfies `C(U_y)>=C(T)>C(Q)>=f_C`.              (3.4)

Moreover `C(u)<C(z)<=min_Q C`. Thus the actual `C:T` buys every
literal triple-head of `V=Q+u`: the head `Q` costs less than `C(T)`,
and each head `u+N` costs at most `C(Q)` by replacing the omitted
`Q` good with the cheaper `u`.

## 4. The bare inactive row cannot veto a head of Q+z

No actual triple `X subset Q+z` funds `B`. The old `Q` is already
whole-cold at `B`, so a contrary funded triple must be

`X=z+N`, `Q=N+y`, `|N|=2`.                                (4.1)

Since `B(X)>=f_B>B(Q)`, one has `B(z)>B(y)`. Let
`U_y=M+y`; it funds `C` by (3.4). Every pair-head of `U_y` is bought
by `B` from its funded `X`: the internal `M` head is globally cold,
and each mixed head `m+y` is strictly cheaper at `B` than the cold
pair `m+z` inside `S`.

If the actual old bank `P` buys every `U_y` pair-head at `A`, then

`A:P | B:X | C:U_y`                                      (4.2)

is a forbidden three-funded internally literal-EFX stock. Row `A`
buys `X`'s pair-heads because `Q+z` is globally pairquiet. Row `B`
buys the checked `U_y` heads and the bank's singleton heads. Row `C`
is inactive and funded, so buys every foreign pair or singleton head.
All three packets are physically disjoint.

Otherwise, the offending actual head of `U_y` has the form

`F={m,y}`, `m in M`, with `A(F)>A(P)>=f_A`,                (4.3)

because the internal `M` head is globally cold. Use

`D:{p,u} | A:F | B:X | C:{h}`.                            (4.4)

The designated pair strictly improves on `eta` by the inlet. It buys
`X` even whole by (3.2) and the new active pair's singleton heads from
the strict singleton floor. The improved funded `A` pair buys every
`X` head from global pairquietness of `Q+z`. Both inactive rows fund
and buy every pair-head; all other new heads are ordinary singletons
or empty. Physical disjointness follows from `R=M+u`, `Q=N+y` and
`X=z+N`. This is a forbidden eligible strict improvement or four
funding. Thus neither (4.2) nor (4.3) can occur, proving

`B(J)<f_B` for every triple `J subset Q+z`.                (4.5)

## 5. The actual active veto of Q+z

Append the actual spare to the old inactive continuing room:

`D:R | A:P | C:Q+z | B:{h}`.

This is complete. Row `C` improves, `D` buys every new literal head
by (3.2), and `B` buys every new literal head by (4.5). Thus `A` must
veto a head from its actual old bank `P`. The old head `Q` is
whole-cold at `A`, so some actual mixed head satisfies

`A(z+N)>A(P)`, `Q=N+y`, `|N|=2`.                          (5.1)

Choose `N` to be a maximum-`A` physical pair of `Q`; (5.1) still
holds. As `A(Q)<f_A<=A(P)`, it implies

`A(y)<A(z)<=min(A(p),A(b))`.                              (5.2)

The same actual pair also satisfies

`A(u+N)>A(P)`.                                           (5.3)

To prove (5.3), suppose the contrary. Since `N` is a maximum-`A`
pair of `Q`, every mixed triple-head of `V=Q+u` then costs at most
`A(P)`, and its old head `Q` costs strictly less. Thus `A:P` buys
every literal head of `V`.

First, if `D(V)>=D(p)`, consider the complete physical map

`D:V | A:P | C:T | B:{h}`.                                (5.4)

Row `D` buys the bank singleton heads, since `D(p)>D(b)`. It buys
every pair-head of `T`: each internal `M` pair is below `D(p)` by
the inlet, and each `z+m` pair is at most an `R` pair because
`D(z)<=D(u)`, hence is also below `D(p)`. Row `A` buys all `V`
heads by the contrary assumption and all `T` pair-heads by global
pairquietness. Row `C:T` buys every `V` head by the end of Section 3
and every bank singleton from funding. Row `B` buys every `V` head
by (3.1), and buys the remaining pair and singleton heads by
inactivity. This is complete literal EFX, impossible. Hence

`D(V)<D(p)`.                                             (5.5)

Next, if `max(A(T),A(V))>=A(p)`, give the physically larger-valued
packet among `T,V` to `A`, the other to `C`, retain `D:P`, and put
`h` at `B`. Both packets fund `C`: `T` already does, and `V` contains
its old funded `Q`. These packets, `P` and `h` partition all goods.

The actual `D:P` buys `V` even whole by (5.5), and every `T` pair-head
by the strict bounds below `D(p)` checked for (5.4). The chosen `A`
packet buys the other even whole and buys the bank's singleton heads
by (2.6) and its value at least `A(p)`. The funded `C` packet buys
every bank singleton; if it is `T`, it buys the `V` triple-heads by
Section 3; if it is `V`, it buys the `T` pair-heads by inactivity.
Row `B` buys all `V` heads by (3.1) and all `T` pair-heads by
inactivity. Thus this too is complete literal EFX. Neither the old
`D:P` nor the chosen `A` packet had to be called funded.

It follows that `max(A(T),A(V))<A(p)`. But then

`A(z+N)<A(z)+A(V)<A(z)+A(p)<=A(b)+A(p)=A(P)`,

contradicting (5.1). The first strict comparison uses the positive
actual price of `u` and the omitted `Q` good. This proves (5.3).

## 6. The actual omitted Q good has no off-bank neighbours

One must have

`D(p+y)<=eta`, hence `D(y)<D(z)`.                          (6.1)

Otherwise use

`D:{p,y} | A:{u} union N | C:T | B:{h}`.                  (6.2)

The designated pair strictly improves. Every literal pair-head of
the new active trio lies inside `V`, and costs at most `eta` at `D`
by (1.1) and the old `Q` bound. Row `D` also buys `T` even whole
from `eta`. The actual new `A` trio funds and exceeds its old bank
by (5.3); it buys every `T` pair-head from global pairquietness of
`S` and buys the new designated singleton heads from funding.
Both inactive rows fund and buy every actual pair-head. The physical
rooms in (6.2) are disjoint: `T=M+z`, the active trio is `u+N`, and
the designated pair is `p+y`. Thus (6.2) is an eligible strict
improvement or four funding. Its impossibility proves the first
part of (6.1); comparison with `D(p+z)>eta` proves the second.

At both active rows the actual `y` is strictly cheaper than the spare
`z`, by (5.2) and (6.1). Since `z` has no paid neighbour except
possibly `p`, neither does `y`. More explicitly, its pairs with
`R` are cheaper than the globally cold `z+R` pairs; its pairs with
`Q` and `z` lie inside the globally pairquiet `Q+z`; and its pair
with `b` is cold from the exact pendant property. Both inactive
rows pay no pair. Thus

`every paid neighbour of y, if any, is p`.                (6.3)

## 7. The actual alternative bank p+z must fund A

Suppose `A(p+z)<f_A`. Then `A(p+y)<f_A` by (5.2), while
`D(p+y)<=eta<f_D` by (6.1). Together with (6.3), this makes the
physical good `y` globally isolated.

Every paid edge avoiding `p` lies in `R x Q` by the inlet. Section 2
excludes all `u`-to-`Q` edges, and `y` is isolated. Since
`R=M+u`, `Q=N+y`, every off-`p` edge therefore lies in the actual
two-by-two product `M x N`. There are at most four such physical
pairs. Among the eight other ordinary goods, `p` has no edge to
`y`, so its degree is at most seven. Thus the whole physical union
has at most

`4+7=11`

paid pairs, contradicting the original exact count twelve. Therefore

`A(p+z)>=f_A`.                                           (7.1)

This uses neither a count inference from prices nor a support
enumeration. It counts only the exact physical pairs left after the
proved exclusions.

## 8. A new source-rank comparison for the actual cheap bank atom

The actual funding (7.1) gives

`C(b)<=min_{q in Q}C(q)`.                                 (8.1)

If `C(b)>C(q_0)` for some actual `q_0 in Q`, use the one-free map

`D:R | A:{p,z} | C:Q-q_0+b | B:{h}; spare q_0`.

It keeps the actual `D:R` and its value `eta`. The new active pair
funds by (7.1), and the new inactive trio strictly improves its old
funded receipt. At `D`, its new mixed `b+q` pair-heads cost strictly
less than `eta` by (1.1), and its internal `Q` heads cost at most
`eta`; the new active pair exposes only ordinary singletons.
At `A`, all pair-heads of the new inactive trio are globally cold:
internal `Q` pairs are quiet and `b` has no paid neighbour except
`p`, which is outside the trio. The old `R` heads are globally cold.
Both inactive rows fund and buy all ordinary pair and singleton heads.
Thus this is a genuine one-free attained-`eta` source with strictly
larger primary inactive-utility sum. The possible decrease in `A`'s
utility is irrelevant to that primary strict increase. This
contradiction proves (8.1).

## 9. Final quartet and every actual deletion

Keep the actual `N,y` from Section 5, and put

`F={p,z}`, `W={b,u} union N`, `U=M+y`.                    (9.1)

These are physical packets of sizes two, four and three, and together
with `{h}` partition all ten original goods. The actual inactive
trio `U` funds `C` by (3.4).

Every pair in `W` is globally cold: the pairs involving `b` are
cold by its pendant property, and all other pairs lie inside the
globally pairquiet `V=Q+u`. Every pair-head of `U` is globally cold
as well. Its internal `M` pair lies in `S`; each mixed head `m+y`
is cheaper than `m+z` at both active rows by (5.2) and (6.1), while
both remaining rows are inactive. In fact,

`D(U)<D(T)<=eta`, `A(U)<A(T)<f_A`.                        (9.2)

The actual `A:W` is funded, since already

`A(b+N)>=A(z+N)>A(P)>=f_A`.                              (9.3)

The designated pair satisfies `D(F)>eta`. The fact that it need not
fund `D` will be respected throughout.

### C buys every literal W head

By (8.1) and `C(u)<C(z)<=min_Q C`, both `b` and `u` are at most
every original `Q` good at `C`. Therefore every actual triple-head
of `W` costs at most `C(Q)`: the heads `N+b` and `N+u` replace the
omitted `y`; a head `b+u+n`, `n in N`, replaces the two other
`Q` goods by `b,u`. Since `C(U)>=C(T)>C(Q)`, the actual funded
`C:U` buys all four literal `W` heads.

### D buys every literal W head

The heads `N+u` and `N+b` cost at most `eta` at `D`, by (3.1) and
`D(b)<D(u)`. Consider either remaining actual head

`J={b,u,n}`, `n in N`.

If `D(J)>D(F)`, use

`D:J | A:F | C:U | B:{h}`.                               (9.4)

Row `D` strictly improves on `eta`, buys `U` even whole by (9.2),
and buys every singleton head of `A:F` from its strict singleton
floor. The actual `A:F` funds by (7.1), so it buys all pair-heads
of `J` and `U`, proved globally cold above. Both inactive rows
fund and buy every pair-head. Physical disjointness follows from
(9.1), with only the unused fourth good of `W` free. Thus (9.4)
is a forbidden eligible strict improvement or four funding.
Consequently `D(J)<=D(F)` for each of the two remaining literal
heads, proving that the actual `D:F` buys all four `W` heads.

### Complete map or an eligible strict improvement

Consider the complete physical map

`D:F | A:W | C:U | B:{h}`.                               (9.5)

Row `D` buys every `W` head by the preceding argument and every
`U` head even whole by (9.2). Row `A` funds by (9.3), buys the
designated singleton heads, and buys `U` even whole by (9.2).
Row `C:U` funds, buys every `W` head by its explicit comparison
with `C(Q)`, and buys the designated singleton heads. Row `B`
buys the designated singleton heads and every `U` pair-head by
inactivity. Bare `h` has only the empty literal head. Thus the
only possible failure of (9.5) is a `B` veto of an actual triple
head `J` of the quartet `W`.

If no such veto exists, (9.5) is complete literal EFX and exits.
If `B(J)>f_B` for an actual head `J subset W`, use instead

`D:F | B:J | C:U | A:{h}`.                               (9.6)

The designated receipt is unchanged and strictly exceeds `eta`.
It buys `J` even whole from the proved bound on every `W` head,
and buys `U` even whole from (9.2). The newly bare `A` buys every
pair-head of `J` because `W` is globally pairquiet, every pair-head
of `U` by its already proved global pairquietness, and every
designated singleton from the original marker. Both inactive
ordinary recipients genuinely fund and buy every actual pair or
singleton head. These disjoint packets omit only the discarded
fourth good of `W`; all three non-designated rows fund. Therefore
(9.6) is an eligible strict improvement or four funding, forbidden
at the original maximum.

Both alternatives exit. This contradiction closes the remaining
mixed-veto cold-bank width-(3,2,3) source. Together with
[WIDTH-323-COLD-CLOSURE.md](WIDTH-323-COLD-CLOSURE.md), which excludes
`C(R)>=f_C`, it closes the whole original range `D(P)<=eta`. ∎

## 10. Dependency and scope check

This proof used the exact count twelve only in Section 7; minimum
physical cover three only in Section 2; and an actual triangle paid
by the designated row in (2.4). It used the real source rank only in
(3.3) and (8.1), always with the original physical `R` fixed. The
designation of a triangle-paying row is justified before source
dispatch: if both active threshold books were triangle-free, each
would be a star, giving a two-cover.

Every new allocation is either complete, a genuine four-funded
literal partial, a three-funded internally literal-EFX ordinary stock,
or an eligible strict designated improvement with the other three
rows funded. In particular `D(p+z)>eta` is never silently upgraded
to `D(p+z)>=f_D`. Neither the separately appointed other-active source
nor the exploratory SMT search is a dependency. No prices, physical
goods, literal deletions or original assumptions have been replaced.
