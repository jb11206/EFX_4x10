# Worksheet 95 — a strict old-bank spare-pair veto forces a two-cover

**Status: complete exclusion of the stated mixed width-(2,3,3) subcase.**
This is a hand proof at the original prices. It uses no no-K4 result or
finite enumeration. It does not claim to close the remaining mixed
branch with a quiet old-bank spare-pair guard.

## 1. Exact physical inlet

Use the licensed secondary choice and the actual mixed-veto source in
[WIDTH-233-MIXED-CONTINUATION.md](WIDTH-233-MIXED-CONTINUATION.md):

`D:R, A:P_old, C:Q, B:{h}; spare z`,

with two active rows D,A, inactive rows C,B, `|R|=2`,
`|P_old|=|Q|=3`, and `eta=D(R)<f_D`. The actual inactive continuer
strictly demands

`H=(P_old-{p})+z`.

Write `M=P_old-{p}`, so `P_old=M+p` and `H=M+z`. The two trios
H,Q are disjoint actual C-funded receipts, with `C(H)>C(Q)`.

Assume the **new actual bank E** of Section 3 of that note is cofunded:

`D(E)>=f_D`.

Then the original maximum-value A-veto pair e in R+z must contain z.
Otherwise e=R, E=e, and `D(E)=eta<f_D`. Hence, naming the member of R
in e as r and the other as u,

`R={r,u}`, `e={r,z}`, `E={r,p}`.

The physical partition of the ordinary goods is therefore

`I=E disjoint-union H disjoint-union Q disjoint-union {u}`.

The following actual-price/source facts have already been proved in
the mixed-continuation note and `WIDTH-233.md`:

* `A(r+z)>A(P_old)>=f_A`.
* `A(z)<=A(x)` for each x in P_old.
* `D(z)<=D(u)` from the actual deficient pair's spare rank.
* H+u and Q+u are globally pairquiet (all their physical pairs are
  below every row's marker).
* E is paid at both active rows, and neither complement of H nor
  complement of Q admits disjoint paid pairs with distinct actual
  sponsors D,A. The retained C-funded trio has globally cold heads,
  so such a matching would give an explicit four-funded partial.

All ordinary singleton prices are strictly below their actual
favourite markers. No independently nominated source is being
identified with this source.

## 2. Precise additional subcase and conclusion

Suppose the **old actual A-receipt**, not the larger new bank E, is
strictly vetoed by some spare pair:

`A(z+q)>A(P_old)` for some actual q in Q.                 (2.1)

**Claim.** The full physical union of paid pairs is covered by the two
goods `{r,q}`. Thus this subcase is incompatible with worksheet 095's
minimum physical vertex-cover size exactly three, independently of
the twelve-edge count.

Write `Q'=Q-{q}`. From (2.1) and the old spare rank,

`A(q)>A(P_old)-A(z)>=A(x)` for every x in P_old.

The same calculation with the actual e-veto gives

`A(r)>A(P_old)-A(z)>=A(x)` for every x in P_old.

In both inequalities, the last comparison holds because after
subtracting x, two positive old-room goods remain, each at least as
dear as z. In particular r and q are each dearer at A than z and
than p. For every x in H union {p}, its value is at least A(z), so

`A(r+x)>=A(r+z)>f_A`,

`A(q+x)>=A(q+z)>f_A`.                                     (2.2)

Also r+q is A-paid, since q is dearer than z and r+z is paid.

## 3. Every A-paid edge meets r or q

Since q is an ordinary singleton, (2.1) gives

`A(P_old)<f_A+A(z)`.

Deleting any actual old-room good, whose A-value is at least A(z),
leaves a pair strictly below f_A. Thus all pairs in P_old are
A-cold. The pairs p+z are cold as well: replace z by either good
of M, which is no cheaper, and use that cold old pair. Consequently
all p-to-H pairs are A-cold.

Every p-to-Q' pair and p+u is A-cold, because the corresponding
q-to-Q' pair and q+u are cold inside Q+u, and p is A-cheaper than q.

Every H-to-Q' pair is A-cold. For z+y, y in Q', replace z by the
dearer q and use Q's cold pair q+y. For t+y with t in M, a paid
pair would be disjoint from the A-paid z+q. Adding the two paid
inequalities would give at least `2f_A`; regrouping those same four
physical goods as the cold pairs t+z and q+y gives strictly less
than `2f_A`, a contradiction.

All other pairs avoiding r,q are internal to H+u or Q+u and are
already globally cold. This proves that `{r,q}` covers A's book.
No assertion that r-to-Q' or r+u is cold is needed: those edges
already meet r.

## 4. Every D-paid edge meets r or q

First, every pair joining either bank endpoint in E to Q'+u is
D-cold. If such a pair were paid, it would be disjoint from the
A-paid pair joining q to the **other** endpoint of E, supplied by
(2.2). Both pairs lie in the complement of H, contrary to its
retained-trio matching restriction.

Every D-paid p-to-H pair is also absent. For t in H-{z}, the pair
p+t would be disjoint from the A-paid r+z, and both pairs are in
the complement of Q. For t=z, use the just proved coldness of p+u
and the original D-spare rank `D(z)<=D(u)`.

Finally suppose D paid t+y for t in H and y in Q'. Both bank-y
pairs are D-cold by the first paragraph, so t is strictly dearer
at D than both r and p. Since E={r,p} is D-paid, replacing r by
the dearer t makes p+t D-paid. This contradicts the preceding
paragraph. Thus every H-to-Q' pair is D-cold as well.

We have now excluded every D-edge avoiding r,q: the remaining
possibilities are internal to H+u or Q+u, already globally cold.
The two inactive rows pay no pairs. Therefore `{r,q}` covers the
entire physical union, proving the claim. ∎

## 5. What can and cannot be carried forward

This proof keeps the old A-budget `A(P_old)` in (2.1). Replacing it
by `A(E)` would be a different condition and would lose the actual
source comparison used to obtain the spare-price ranks.

The graph conclusion is a **two-cover**, not a universal bound of
nine edges. Additional A-paid spokes from r to Q' or u can exist;
they do not affect the cover argument. Every relevant physical
edge is treated above without discarding such spokes.

Together with the separately proved cold-E strict-old-pair branch,
this removes the strict-old-pair-veto regime from the mixed
width-(2,3,3) case in worksheet 095. The residual must retain

`A(z+q)<=A(P_old)` for every q in Q.

The remaining whole-triple vetoes and actual continuing inactive
owner still require their own original-source analysis. This file
does not identify the new cofunded bank with an old width-(3,2,3)
bank, does not transfer a peer rank across incompatible sources,
and does not claim whole-worksheet closure.
