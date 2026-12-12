# Worksheet 95 — the old deficient trio cannot fund the inactive continuer

**Status: complete hand closure of the cold-bank width-(3,2,3) subcase
`v_C(R)>=f_C`.** The final allocation is complete and every literal head
is checked below. This result uses neither the numerical count twelve
nor the separately proved off-hub cross cap. It does not declare the
whole cold-bank branch finished.

All prices, physical goods, real markers and actual source owners are
those of [WIDTH-323-COLD-BANK.md](WIDTH-323-COLD-BANK.md). No Lean,
numerical infeasibility result, changed source prices, or jointly chosen
independent nominee is used.

## 1. Exact source and reusable facts

Retain the selected actual source

`D:R | A:P={p,b} | C:Q | B:{h}; spare z`,

with `|R|=|Q|=3`, exactly `D,A` pair-active, and `C,B` inactive.
The original eligible maximum is

`max_g v_D(g)<eta=v_D(R)<f_D`.

The other three original receipts fund their actual owners. There is
no complete literal EFX map and no four-funded literal EFX partial.
Ordinary values are positive and every ordinary singleton lies below
its row's actual favourite. The finite source rank was selected before
width dispatch and retains the actual `R` in every secondary move.

Write `S=R+z`. The cold-bank proof gives the following exact facts:

* `v_D(p+b)<=eta<v_D(p+z)`, and `v_D(b)<v_D(z)<=min_R v_D`;
* `v_A(z)<=min(v_A(p),v_A(b))`;
* every pair inside `S` or `Q` is globally cold;
* `v_D(Q)<=eta`, while `Q` is whole-cold at `A` and `B`;
* every actual triple in `S` is bounded by `eta` at `D` and is
  whole-cold at `A,B`;
* there is an actual triple `T subset S` with
  `v_C(T)>v_C(Q)>=f_C`; put `u=S\T`;
* the actual spare `z` has no global paid neighbour other than
  possibly `p`. In particular `Q+z` is globally pairquiet.

The theorem proved here is that these facts force

`v_C(R)<f_C`.                                             (1.1)

The veto `T` need not equal `R` in the proof. Only the tested contrary
assertion that `R` funds `C` is used.

## 2. A stronger actual pair budget between the omitted good and Q

For every actual `q in Q`,

`v_D(u+q)<=eta`.                                          (2.1)

If one of these physical pairs exceeded `eta`, use

`D:{u,q} | A:P | C:T | B:{h}`.

The packets are disjoint because `u` is the actual omitted good of `S`
and `q` belongs to the disjoint `Q`. Row `D` strictly improves and buys
`T` even whole from its `eta` bound; the old active bank has singleton
heads, bought from the strict singleton floor. Row `A` keeps its funded
bank, buys `T` even whole from its whole-cold bound, and buys the new
`D` singleton heads from funding. Both inactive rows fund and buy every
pair or singleton head. Thus this is a forbidden eligible strict
improvement or four funding. This proves (2.1).

The spare rank gives `v_D(z)<=v_D(u)`, and the actual cheap bank atom
satisfies `v_D(b)<v_D(z)`. Consequently

`v_D(z+q)<=eta` and `v_D(b+q)<eta` for every `q in Q`.       (2.2)

These are bounds at the original `eta`, stronger than the already
proved statement that the pairs are below the favourite marker.

## 3. If R funds C, every head of Q+z is quiet at D and B

Suppose, for contradiction, that

`v_C(R)>=f_C`.                                            (3.1)

Then every physical triple `J subset Q union {z}` has

`v_D(J)<=eta`.                                            (3.2)

Otherwise use `D:J,A:P,C:R,B:h`. Row `D` strictly improves on `eta`
and buys every pair-head of `C:R`, whose whole `D` value is exactly
`eta`, and every singleton head of the actual bank. Row `A` buys every
pair-head of `J` because `Q+z` is globally pairquiet, and every pair-head
of `R` because `S` is globally pairquiet. Its old pair is genuinely
funded. The two inactive rows also fund and buy every new pair-head.
These physically disjoint packets form a forbidden eligible strict
improvement or four-funded partial.

Likewise no such actual triple `J` funds `B`. If one did, use

`D:{h} | A:P | B:J | C:R`.

All four receipts fund. The newly bare `D` buys every pair-head of `J`
from (2.2) for the mixed `z+q` heads and from `D(Q)<=eta` for internal
`Q` heads. It buys every `R` pair-head from `D(R)=eta`, and the actual
bank's singleton heads from the favourite. Row `A` buys the `R` and
`J` pair-heads from global pairquietness of `S` and `Q+z`. Both inactive
ordinary recipients buy all pair-heads from funding. This is four-funded
literal EFX, impossible. Therefore

`v_B(J)<f_B` for every triple `J subset Q union {z}`.        (3.3)

No comparison between the whole `C` values of `R` and `Q` was needed.
It suffices that the actual physical `R` funds `C` as in (3.1).

## 4. The actual active veto determines the final two triples

Append the true spare to the old inactive continuing room:

`D:R | A:P | C:Q union {z} | B:{h}`.

This is complete. Row `C` improves. Row `D` buys every new triple-head
by (3.2), and `B` buys every new triple-head by (3.3). The remaining
failure must therefore be at `A` from its actual old bank `P`.

The old head `Q` is whole-cold at `A`, hence costs less than
`f_A<=v_A(P)`. Thus an offending actual head has the form

`X={z} union N`, where `N` is a physical pair in `Q`,

and

`v_A(z+N)>v_A(p+b)`.                                      (4.1)

Let `y` be the unique remaining physical good of `Q`, so `Q=N+y`.
Since `A(Q)<f_A<=A(P)`, (4.1) implies

`v_A(y)<v_A(z)<=min(v_A(p),v_A(b))`.                       (4.2)

We keep this actual price witness and these actual physical packets.
There is no assertion that `p+z` funds either active row.

## 5. Complete literal EFX allocation

Consider the physical allocation

`D:{p,z,y} | A:{b} union N | C:R | B:{h}`.                 (5.1)

It partitions all ten original goods: the two bank goods `p,b`, the
actual spare `z`, the original `Q=N+y`, the original `R`, and `h`.
The ordinary widths are exactly `3,3,3`.

At `D`, the new utility exceeds `eta` because already
`v_D(p+z)>eta`. Every literal head of `A`'s actual triple is bought:

* the head `N` costs at most `v_D(Q)<=eta`;
* the two heads `b+q`, `q in N`, cost strictly less than `eta` by (2.2).

Every pair-head of `C:R` costs at most its whole value `eta`. These
are all nonempty foreign heads at `D`, since bare `h` has an empty head.

At `A`, adding `A(b)` to the strict inequality obtained by subtracting
`A(z)` in (4.1) gives

`v_A(b+N)>v_A(p)+2v_A(b)-v_A(z)>=v_A(p+z)`,               (5.2)

where the weak step uses `A(b)>=A(z)`. Thus `A` buys the literal
`D` head `p+z`. It buys the other two actual `D` heads as well:

`v_A(p+y)<v_A(p+z)`,

`v_A(z+y)<v_A(z+p)`,

by (4.2). The new `A` receipt is genuinely funded, since

`v_A(b+N)>=v_A(z+N)>v_A(P)>=f_A`.

Therefore it buys every pair-head of `C:R`, which is globally cold.
These are all nonempty foreign heads at `A`.

The actual `C:R` funds by the contrary assumption (3.1), and `B:{h}`
funds at its unchanged marker. Both rows are inactive, so each funded
receipt buys every ordinary pair, including all six actual pair-heads
of the two new active triples, and every remaining singleton or empty
head. This includes every literal deletion; no preferred deletion was
selected.

Thus (5.1) is a complete literal EFX allocation at the original prices,
contradicting the standing inlet. It is not necessary to call `D`'s
new triple funded: completeness itself is the permitted exit. This
proves (1.1). ∎

## 6. Consequence for the remaining true veto

The actual continuing-inactive veto `T subset S` from the cold-bank inlet
funds `C`, whereas (1.1) shows that the old `R` does not. Consequently
the true veto necessarily contains the actual spare:

`T={z} union M`, with `M` a pair in the original `R`.

Write `u=R\M`. Then

`v_C(M+u)<f_C<=v_C(Q)<v_C(M+z)`,

so `v_C(u)<v_C(z)`. Together with the original designated spare rank,
the remaining branch has the two genuine opposite comparisons

`v_D(u)>=v_D(z)` and `v_C(u)<v_C(z)`.

Section 2 also preserves the stronger actual bounds
`D(u+q)<=eta`, `D(z+q)<=eta`, and `D(b+q)<eta` for all `q in Q`.
These may be used in further recuts. The remaining branch still needs
its own complete exit; this document proves the whole `C`-funded-old-`R`
portion and the displayed forced shape of the real veto, not the whole
worksheet.
