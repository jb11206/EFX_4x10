# Worksheet 95 — closure of the cold overlapping mixed bank

**Status: complete hand closure of the subcase specified below.** This is
an additional reduction of the original mixed width `(2,3,3)` source,
with unchanged prices, physical goods, markers, and all literal heads.
It closes the case where the original strong active pair contains the
spare and the substituted, disjoint bank has designated value at most
`eta`. It does not assert closure of the distinct case `e=E=R`.

## 1. Exact inlet and physical names

Use the single lexicographic source choice in
`WIDTH-233-MIXED-CONTINUATION.md`, Section 1. Its rooms are

`D:R={r,u}, A:P=M+{p}, C:Q, B:{h}; spare z`,

where `M` is a physical pair, `Q` is a physical triple, and all nine
ordinary goods in `R,M,{p},Q,{z}` are distinct. Rows `D,A` are active;
`C,B` are inactive. Every ordinary singleton is positive and cheaper
than that row's actual favourite `h`. The actual designated maximum is
`eta=D(R)<f_D`, with `eta` above every ordinary singleton at `D`.
The other three old rooms fund. There is no complete literal EFX
allocation and no four-funded literal EFX partial. The maximum `eta`
is over all eligible partials, including those with more than one free
good; only the secondary source choice restricts to one free good.

The mixed continuing veto is the actual physical triple

`H=M+{z}`, with `C(H)>C(Q)>=f_C`.

The already closed `H=P` alternative at this same source gives
`C(P)<=C(Q)`, hence

`C(p)<C(z)`.                                                   (1.1)

We use the checked mixed-source conclusions

`D(H),D(Q)<=eta`, `B(H),B(Q)<f_B`,                              (1.2)

`A(z)<=A(x)` for every `x in P`,                              (1.3)

and

`A(Q)<max(f_A,m_A(H))<=A(P)`,                                 (1.4)

where `m_A(H)` is its actual largest pair-head. All triples of `P+z`
have `D` value at most `eta`; all such triples are cold at `B`.

The subcase of this note is

`e={r,z}`, `A(e)>A(P)>=f_A`,

where `e` is a maximum-value `A` pair in the old three-set `R+z`.
Its physically disjoint replacement is

`E={r,p}`, with `A(E)>=A(e)>A(P)>=A(H)`.

Assume

`D(E)<=eta=D(r)+D(u)`,                                       (1.5)

so `D(p)<=D(u)`. The original local `D`-pair maximum also gives
`D(z)<=D(u)`. At `A`, maximum-pair choice gives `A(u)<=A(z)`.

The saved strict-old-pair argument leaves the guard

`A(z+q)<=A(P)` for every `q in Q`.                            (1.6)

The original physical paid-pair union has minimum vertex-cover size
three. This proof uses that exact cover condition, but needs no paid
edge count, no no-K4 result, and no new funding assumption about `E`.

## 2. Two ranks forced by the actual source

From `A(r)+A(z)>A(M)+A(p)` and `A(p)>=A(z)`,

`A(r)>A(M)`.

Since each atom of `M` is at least `z` at `A`, the largest pair of
`H=M+z` is `M`. Thus every `H` pair costs less than `A(r)<f_A`.
Equation (1.4) consequently strengthens to

`A(Q)<f_A`.                                                   (2.1)

The same strict bank inequality, after deleting any atom of `P`
whose value is at least `A(z)`, shows that every pair of `P` costs
less than `A(r)`. Moreover `A(M)>=2A(z)`, so

`A(p)+A(z)<A(r)`.

Together with `A(u)<=A(z)`, these comparisons show that the entire
five-set

`L={p,u} union H`

is independent in the actual `A` paid book. Its pairs are: pairs of
`P`; pairs in `H`; `p+z`; `p+u`; and `u+x` for `x in H`. The last
ones are no dearer than pairs in `H`, with `u+z<=2z<=A(M)`.
Also

`A(r)>A(p)>=A(z)>=A(u)`.                                     (2.2)

There is a separate rank at `D`:

`D(x)<=D(r)` for every `x in P`.                             (2.3)

If `D(x)>D(r)`, the physical partial

`D:{x,u}, A:e={r,z}, C:Q, B:{h}`

strictly increases `D` above `eta`. Row `A` receives its real strong
pair, remains funded, and retains every old `Q`-head comparison.
Row `D` improves, retains its old `Q` comparisons, and buys the
singleton heads of `e`. Both inactive rows retain funded receipts
and buy all singleton heads. The two unused `P` goods are simply
free. All three non-designated rows fund, so this is an eligible
strict improvement or four funding, contradiction. This proves
(2.3). Every `H` atom is therefore at most `r` at `D`, since the
two `M` atoms satisfy (2.3) and `D(z)<eta` with, more precisely,
`D(z)<=min(D(r),D(u))` from the old local pair maximum.

## 3. No A-paid pair joins p to Q

First every pair `u+x`, with `x in H union Q`, has `D` value at most
`eta`. If one exceeded `eta`, retain `E` at `A` and the opposite
actual `C`-funded trio at `C`, putting `u+x` at `D` and `h` at `B`.
The rooms are disjoint. The new `D` pair improves and buys that trio
whole by (1.2); `A(E)` buys it whole by (1.4) and the inlet bank
bound. All other heads are singleton or empty. This is again an
eligible strict improvement or four funding. Hence

`D(u+x)<=eta` for all `x in H union Q`.                       (3.1)

Suppose `p+q`, for `q in Q`, were paid at `A`. Since `A(r)>A(p)`,
`r+q` would also be paid at `A`. Retain the actual funded `C:H`.
Every `H` pair is cold at `A`, and `D(H)<=eta<f_D`. Consequently
any disjoint pair paid at `D` could be matched to either of those
actual `A` pairs, with bare `h` at `B`, to four-fund literal EFX.
For each `y in Q` different from `q`, this rules out both `D` edges
`r+y` and `p+y`.

If a pair `x+y` with `x in H` and `y in Q\{q}` were paid at `D`,
then (2.3) and the local rank of `z` would make `r+y` paid as well.
Thus no such edge exists. Equation (3.1) already excludes all
`u`–`Q` edges. All remaining `D` edges are incident with `r` or
`q`: within `L`, pairs in `H` are cold by (1.2), `p`–`H` pairs
are contained in the old `P+z` triples, `u`–`H` pairs obey (3.1),
and `p+u<=r+u=eta` by (2.3). Within `Q` all pairs are cold by
(1.2).

At `A`, both `L` and `Q` are independent. The cross-book between
these sets is a star or empty: two vertex-disjoint paid cross-pairs
would have sum at least `2f_A`, whereas the two corresponding
internal pairs have sum strictly below `2f_A`; these are the same
four singleton values. Since `p+q` is paid, either all cross-edges
meet `q`, or there is another edge `p+y`, `y!=q`, and all cross-edges
meet `p`.

In the first case `{r,q}` covers both actual books. In the second,
repeat the preceding matching argument using `p+y`. Combining its
conclusions with those for `p+q` removes every `D` edge between
`L` and `Q`; every remaining `D` edge meets `r`, while every `A`
edge meets `r` or `p`. Thus `{r,p}` covers the union. Both cases
contradict its exact minimum-cover size three.

Therefore every `A` pair `p+q` is cold. By (1.3) and `A(u)<=A(z)`,
all pairs `z+q,u+q` are cold too. We have established that all pairs
in each four-set `H+u` and `Q+u` are globally cold. For `D`, this
uses (1.2), (3.1), and `eta<f_D`; for `A`, it uses Section 2,
(2.1), and the present argument; inactive rows pay no pairs.

## 4. Every D triple in the two enlarged trios is bounded by eta

For every actual triple `J` contained in `H+u` or `Q+u`,

`D(J)<=eta`.                                                  (4.1)

Indeed, if it exceeded `eta`, put `J` at `D`, keep `E` at `A`,
keep the opposite original trio at its actual funded owner `C`,
and keep `h` at `B`. All physical rooms are disjoint. Every `J`
head is globally cold by Section 3, hence is bought by funded `A`.
Row `A` also buys the opposite trio whole from its bank bounds.
Row `D` improves and buys the opposite trio whole from (1.2), as
well as every singleton head of `E`. Both inactive rows buy every
pair-head. Thus all three non-designated rows truly fund, giving
an eligible improvement or four funding. This proves (4.1).

It is also true that every such `J` is cold at `B`: otherwise
`D:h,A:E,C:opposite,B:J` four-funds, since all its trio heads are
globally cold. No analogous cold-whole-triple assertion at `A` is
needed or asserted here.

Since `D(p),D(z)<=D(u)`, (4.1) gives

`D(J)<=eta` for every triple `J` of `Q+p` or `Q+z`.            (4.2)

The unchanged head `Q` is covered by (1.2); every other head is
obtained by replacing `u` in a triple of `Q+u` by the indicated
no-dearer physical good.

## 5. The old guard licenses the actual C rank

We claim

`C(z)<=C(q)` for every `q in Q`.                             (5.1)

Otherwise, at the original source replace `C:Q` by `C:Q-q+z`,
keeping `D:R,A:P,B:h`. This remains one-free and fixes the actual
room `R`. Row `C` strictly improves and remains funded. At `D`,
every pair-head of its new trio is a subset of a `Q+z` triple,
whose whole value is at most `eta` by (4.2). At `A`, the old `Q`
pair-head remains affordable, and every new mixed pair `z+q'`
is afforded by the exact old guard (1.6). Inactive `B` buys all
pair-heads. All other comparisons persist. The inactive-utility
sum strictly increases, contradicting the selected source. This
proves (5.1), at the original prices and the original budget `A(P)`.
Combining it with (1.1),

`C(p)<C(z)<=min_{q in Q} C(q)`.                              (5.2)

## 6. The quartet Q+p is cold at B on every literal head

Its old head `Q` is cold by (1.2). Suppose another head
`J={p} union N`, where `N` is a pair in `Q`, were funded at `B`.
Let `y` be the remaining physical good of `Q`. Then the nine
ordinary goods partition into the three physical triples

`R+y`, `H`, `J`.

The first has designated value `eta+D(y)>eta`. Every `H` pair-head
costs at most `eta` by (1.2); every `J` pair-head costs at most
`eta` by (4.2). The triples `H,J` genuinely fund the two distinct
inactive rows `C,B`.

These are exactly the premises of the checked two-funded-inactive-
triples lemma in `WIDTH-233.md`, Section 5. That lemma gives a
complete allocation or an eligible strict improvement or four
funding, and checks all literal pair-heads in each branch. It does
not require `R+y` to fund `D`. Thus no such `J` exists. We have
proved

`B(J)<f_B` for every triple-head `J` of `Q+p`.                (6.1)

## 7. Two complete words force small whole packets at A

Put `V=Q+p`. Consider the actual complete words

`D:R, A:H, C:V, B:h`,                                       (7.1)

and

`D:R, A:V, C:H, B:h`.                                       (7.2)

In both words the physical room sizes are `2,3,4,1`, in the
appropriate order, and all ten goods are used exactly once.
Row `D` buys every `H` pair-head by (1.2) and every `V` triple-head
by (4.2). Bare `B` buys every `H` pair-head by inactivity and every
`V` triple-head by (6.1). Row `C` holding `V` is funded and buys
all `H` pair-heads. Row `C` holding `H` buys every `V` triple-head:
its largest such head is `Q`, by (5.2), and `C(H)>C(Q)`.
Both `C` receipts buy the singleton heads of `R` from funding.

Give `A` the more valuable of the two whole physical packets
`H,V`. It buys all heads of the other packet by positivity and
whole-packet comparison. By (2.2), the dearest singleton head of
`R` at `A` is `r`. Thus if that chosen packet were at least `A(r)`,
the corresponding word (7.1) or (7.2) would be complete literal
EFX. No funding assumption about the chosen `A` room is needed.
It follows that

`A(H)<A(r)` and `A(Q)+A(p)<A(r)`.                            (7.3)

Since `A(z)<=A(p)`, every triple-head of `Q+z` is now worth less
than `A(r)<f_A<=A(P)`: the head `Q` is smaller than `Q+p`, and
any mixed head is at most `A(Q)+A(z)<=A(Q)+A(p)<A(r)`.

## 8. The only possible append veto also exits

Append `z` to the old `C` room:

`D:R, A:P, C:Q+z, B:h`.                                     (8.1)

This is complete. Row `C` improves. Row `D` buys every new triple-
head by (4.2), and row `A` buys every one by (7.3). Therefore, if
(8.1) is not EFX, its actual veto is at `B` on a physical head

`X=z+N`, with `N subset Q`, `|N|=2`, and `B(X)>f_B`.

The head `Q` cannot veto by (1.2). Write `y=Q\N` and put
`U=M+y`. By (5.1), `C(U)>=C(H)>f_C`, so `U` actually funds `C`.
Because `B(X)>f_B>B(Q)`, subtraction gives `B(z)>B(y)`.
Consequently `B:X` buys every pair-head of `U`: its head `M`
costs less than `B(H)<f_B`, and each `y+m` is cheaper than
`z+m`, also a head of `H` and below `f_B`.

The actual bank `A:E` buys all pair-heads of `X`. The old head
`N` was an old `Q` head, and the mixed pairs `z+q` are covered by
the exact guard (1.6); all cost at most `A(P)<A(E)`. Also

`D(X)<=eta`                                                  (8.2)

by (4.2), so every `X` pair-head is bought by `eta`, hence by `h`.

First suppose `A(E)` buys every `U` pair-head. If `f_D` also buys
every `U` pair-head, the physical partial

`D:h, A:E, B:X, C:U`

is four-funded literal EFX. Row `D` buys `X` heads by (8.2),
`U` heads by this branch, and `E` singleton heads because `h` is
the actual strict favourite. Rows `A,B` buy `U` heads by the
just-established comparisons; all remaining heads are singleton,
empty, or ordinary pairs bought by the funded inactive owners.
If instead some `U` pair-head exceeds `f_D`, its whole triple
`U` truly funds `D`. Use

`D:U, A:E, B:X, C:h`.

Row `D` buys `X` heads by (8.2) and `E` singleton heads. The
unchanged `A,B` budgets buy all `U` heads; newly bare inactive
`C` buys all pair-heads. This too is four-funded literal EFX.

It remains that `A(E)` fails some `U` pair-head. The head `M`
costs less than `A(r)<A(E)` by Section 2, so the failing head is
an actual pair

`F={y,m}`, `m in M`, with `A(F)>A(E)`.

Use the disjoint physical partial

`D:T=R+p, A:F, B:X, C:h`; spare `M\{m}`.                    (8.3)

Its three non-designated receipts really fund: `F` strictly
exceeds the funded bank, `X` was the actual `B` veto, and `h`
funds `C`. Row `D` has value `eta+D(p)>eta`, buys every `X`
pair-head from (8.2), and buys the singleton heads of `F` because
`eta` exceeds every ordinary singleton. At `A`, (2.2) says that
`E={r,p}` is a maximum-value pair of the actual triple `T={r,u,p}`.
Thus `F` buys every `T` pair-head, and also buys all `X` pair-heads
that were affordable by `E`. Both inactive funded rows buy every
ordinary pair-head. The favourite has only its empty head.
Therefore (8.3) is an eligible strict improvement of `D`, or a
four-funded partial if `T` funds `D`. Both are forbidden.

This exhausts every literal veto of (8.1), proving the claimed
cold-overlap closure.

## 9. Scope of the conclusion

The proof uses the existing mixed-source lemmas, the exact old guard,
the same source's already excluded `H=P` branch, and the inherited
minimum cover three. It never gives `E` to `D`, never promotes its
cold value to funding or to a strict improvement, and never compares
against a replacement marker. In particular it remains valid at the
boundary `D(E)=eta`.

Together with `MIXED-COFUNDED-CLOSURE.md`,
`MIXED-INTERMEDIATE-BANK-CLOSURE.md`, and the saved strict-old-pair
exit, this removes every mixed source in which the original strong
pair `e` contains `z`. The other physical geometry `e=E=R` is
separate and is not settled by this note. No Lean was written or run.
