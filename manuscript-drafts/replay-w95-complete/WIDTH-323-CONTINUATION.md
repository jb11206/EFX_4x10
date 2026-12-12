# Worksheet 95 — co-funded width-(3,2,3) has at most ten paid pairs

**Status: complete hand closure of the co-funded width-(3,2,3) portion of
worksheet 095.** It does not by itself close the non-co-funded portion or
the width-(2,3,3) portion. The proof is at the original selected prices,
with physical goods and every literal deletion retained. No no-K4 result,
solver infeasibility, Lean, or changed marker is used.

## 1. Precise statement and actual source

Use the actual source notation of [COFUNDED-TRANSFERS.md](COFUNDED-TRANSFERS.md):

`D:R | A:P | C:Q | B:{h}; spare z`,

where `|R|=|Q|=3`, `|P|=2`, the four ordinary sets `R,P,Q,{z}` partition
the nine physical ordinary goods, D and A are the two pair-active rows,
and C and B pay no ordinary pair. The source is literal EFX, A:P and C:Q
are genuinely funded, and

`max_g v_D(g) < eta = v_D(R) < f_D`.

Here eta is the attained maximum over all eligible actual partial EFX
allocations with D deficient and the other three rows funded, regardless
of their number of spare goods. Every ordinary singleton is positive and
strictly below its observer's actual favourite marker. There is neither
a complete literal EFX allocation nor a four-funded literal EFX partial.

This subcase assumes that the actual old bank P is also paid by D:

`v_D(P) >= f_D`.

Select the one-free eta representative before dispatching by width so
that it has no Pareto improvement of the other three receipts while
keeping the physical D-room R fixed. The finite secondary choice in
COFUNDED-TRANSFERS, Section 8, supplies this. It is also supplied by
lexicographically maximizing first the two inactive rows' total receipts
and then the other active row's receipt. Only strict improvements of a
single peer, with all other receipts unchanged, are used below. There is
no maximum over arbitrary-spare peer receipts and no joint choice of
separately nominated sources.

**Theorem.** Under these assumptions the physical union of paid ordinary
pairs has at most ten edges. In particular the co-funded width-(3,2,3)
source cannot occur in the twelve-edge leaf of Worksheet 95. The bound
does not require a minimum cover or triangle assumption.

## 2. Previously checked source facts used

The following are exactly Lemmas 1–5 and the bank rank in Section 8 of
COFUNDED-TRANSFERS; their proofs and the independent review are retained
in [REVIEW.md](REVIEW.md). Write `S=R+z`. There is an actual C-veto

`T=M+z`, where `M` is a physical pair in R,

and let `u` be the remaining good of R. Thus

`R=M+u`, `S=T+u`, and `I=P disjoint-union T disjoint-union Q disjoint-union {u}`.

The facts used are:

1. Q is whole-cold at A and B, and `v_D(Q)<=eta`.
2. S and Q are globally pairquiet: every pair inside either set is
   below every row's marker.
3. Every physical triple inside S has D-value at most eta and A- and
   B-values strictly below their respective markers.
4. `v_C(T)>v_C(Q)>=f_C`, while `v_C(R)<f_C`.
5. D buys every literal three-good head of Q+z from eta.
6. Neither complement of Q nor complement of T contains disjoint paid
   pairs with distinct actual sponsors D,A. This follows by retaining
   the corresponding actual C-funded trio, whose pair heads are
   globally cold.
7. Every pair u+q, q in Q, is globally cold, because P is paid by both
   active rows and is disjoint from u+q in the complement of T.
8. `v_D(z)<=v_D(u)` and `v_A(z)<=v_A(p)` for each p in P.

All statements refer to this one physical source. In item 8, D's rank
comes from the maximum among triples of S; A's rank comes from replacing
one bank good by the actual spare, a legitimate single-peer improvement
if the rank failed.

## 3. The second quadruple has the same outsider head bounds

Put `V=Q+u`, a physical four-set disjoint from P and T. Item 7 and
global pairquietness of Q show that **V is globally pairquiet**.

For every triple H contained in V,

`v_D(H)<=eta`, `v_A(H)<f_A`, and `v_B(H)<f_B`.                 (3.1)

These are actual-source deductions, not extra assumptions.

If `v_D(H)>eta`, use `D:H,A:P,C:T,B:h`. Every rival head of H is a
globally cold pair; A and both inactive rows buy it from their funded
receipts. D buys every head of T because T even whole has D-value at
most eta, and it buys P's singleton heads from its strict improvement
over the old singleton floor. A buys T's globally cold pair heads, and
the two inactive rows buy all pair heads. This is an eligible strict D
improvement or a forbidden four-funded partial.

If A funds H, use `D:P,A:H,C:T,B:h`. The active recipients fund; the
heads of both trios are globally cold pairs and the bank's heads are
ordinary singletons. Every literal comparison is therefore satisfied.
If B funds H, use `D:h,A:P,C:T,B:H`. The new bare D buys all pair heads
because both T and V are globally pairquiet; all other recipients fund
and buy the same pair or singleton heads. This is again a literal
four-funded partial. These three contradictions prove (3.1).

Also, item 4 gives a strict rank at the actual inactive continuer:

`v_C(u)<v_C(z)`.                                           (3.2)

Indeed subtract the common M from
`v_C(M+u)<f_C<=v_C(Q)<v_C(M+z)`.

## 4. A whole-packet exchange closes the spare-pair-quiet branch

Suppose first that the old active bank buys every mixed spare pair:

`v_A(z+q)<=v_A(P)` for every q in Q.                        (4.1)

For any y in Q, replacing C:Q by C:(Q-y+z) retains a one-free source
with the same D:R. D buys that new trio even whole from eta by item 5;
A buys its pair heads by (4.1) and Q's cold internal pairs; B is
inactive. Thus a strict improvement for C would contradict the
secondary choice. Consequently

`v_C(z)<=v_C(y)` for every y in Q.

Together with (3.2), this says that u is strictly cheaper at C than
each good of Q. Therefore Q is C's most valuable literal head of V,
and

`v_C(T)>v_C(Q)=max_{w in V} v_C(V-w)`.                     (4.2)

Let `alpha=max_{p in P}v_A(p)` and `beta=min_{p in P}v_A(p)`, so
`v_A(P)=alpha+beta` and `v_A(z)<=beta`.

Consider these two complete physical allocations:

| Allocation | D | A | C | B |
|---|---|---|---|---|
| I | P | T | V | {h} |
| II | P | V | T | {h} |

Both partition all ten goods, with ordinary widths 2,3,4 in the
appropriate order. At either allocation D's funded P buys T's cold
pair heads and V's triple heads by (3.1). B buys T's pair heads by
inactivity and V's triple heads by (3.1). In I, C funds V because it
contains its old funded Q, and buys T's pair heads by inactivity. In
II, C funds T and buys V's triple heads by (4.2). Every head of P is
one actual ordinary singleton; every head of the bare h is empty.

If `max(v_A(T),v_A(V))>=alpha`, give A whichever of T,V has larger
A-value. Its receipt buys the other packet even whole, and also buys
both singleton heads of P. The corresponding displayed allocation is
therefore complete literal EFX. The standing contradiction assumption
implies

`v_A(T)<alpha` and `v_A(V)<alpha`.                         (4.3)

In particular `v_A(Q)<alpha`. Every literal head of Q+z is either Q
or `z+(Q-y)`. Its A-value is therefore strictly below
`alpha+beta=v_A(P)`, using `v_A(z)<=beta` and positivity. Thus A cannot
strictly veto any head of Q+z from its old bank.

This contradicts the already proved Section 8 dichotomy in
COFUNDED-TRANSFERS. Under (4.1), that argument states that a surviving
source must have an A-veto `z+(Q-y)>A(P)` (and a further D-head failure).
Its other possible observer, B, is explicitly discharged there by the
physical packets `X=z+(Q-y)` and `U'=y+M`, using precisely the C-rank
proved above. D's possible veto was already excluded by item 5.
The proof of that B discharge checks every literal head and uses the
same original source; it requires neither a count assumption nor
no-K4. The additional D-head failure is not needed here.

Hence (4.1) is impossible. A surviving co-funded source has some actual
q in Q with

`v_A(z+q)>v_A(P)`.                                        (4.4)

This is the only surviving price alternative needed for the count.

## 5. The strict spare-pair veto localizes the physical books

Fix q satisfying (4.4), and write `Q'=Q-{q}`. From the bank rank,

`v_A(q)>max_{p in P}v_A(p)`.                              (5.1)

For example, `v_A(q)>v_A(P)-v_A(z)>=v_A(p)` for either bank good p,
because z is no dearer than the other bank good. In particular A pays
both pairs joining q to P, as well as P itself. Thus the triangle on
the physical set P+q is paid by A.

Both active rows have no paid pair joining P to `Q'+u`:

* At A, q+y is cold for y in Q' because Q is pairquiet, and q+u is
  globally cold. Since each bank atom is strictly cheaper at A than
  q, the corresponding bank-y and bank-u pairs are cold too.
* At D, a bank-y or bank-u pair would be disjoint from A's pair
  joining q to the **other** bank endpoint. Both pairs lie in the
  complement of T, contradicting the retained-trio matching
  restriction in item 6.

It follows that u is isolated in the physical paid graph: its edges
to T are cold inside S, its edges to Q are cold by item 7, and its
edges to P were just excluded. Moreover

`v_D(z)<=v_D(u)` implies every D-paid bank-z pair is absent. (5.2)

A has no paid pair joining T to Q'. For t=z, (5.1) and
`v_A(z)<=min_P v_A(p)` give `v_A(z+y)<v_A(q+y)<f_A`.
For t in M, paid t+y would be disjoint from the A-paid z+q. Adding
the two paid inequalities would give at least `2f_A`, while regrouping
the same four physical goods as the cold pairs t+z and q+y gives
strictly less than `2f_A`. This is impossible.

Consequently every A-paid pair belongs to exactly one of these
three physical edge classes: the triangle on P+q, bank-to-T pairs,
or q-to-T pairs. D has these same possible edge classes and may in
addition pay pairs joining T to Q'. No row other than D,A is active.

## 6. If D reaches Q', at most ten edges are possible

Suppose D pays t+y for some t in T and y in Q'. All bank-y pairs are
D-cold by Section 5, so t is strictly dearer at D than both bank
atoms. Since P funds D, both bank-t pairs fund D.

Every other D-paid bank-to-T edge is absent: for s in T-{t},
the pair t+s is cold inside S, and replacing its dearer t by either
cheaper bank atom preserves coldness. Every A-paid bank-to-T edge
also uses t: an A-paid bank-s with s different from t would be
disjoint from D's pair joining t to the other bank endpoint, inside
the complement of Q.

All D-paid T-to-Q edges use t. To verify this without any implicit
graph theorem, first note that y is cheaper at D than t. Indeed,
for bank endpoints p,b,

`v_D(y)<f_D-v_D(p)<=v_D(b)<v_D(t)`.

Thus y+s is cold for s in T-{t}, since t+s is cold. If a pair s+y'
with s different from t and y' different from y were D-paid, adding
it to the paid t+y would contradict the cold pairs t+s and y+y'
by the same four-good sum argument used above. These two observations
exclude every other possible center for a D-paid cross pair.

The entire physical union is consequently contained in these
pairwise disjoint lists:

| Physical edge class | Maximum number |
|---|---:|
| Triangle on P+q | 3 |
| P joined to t | 2 |
| q joined to T | 3 |
| t joined to Q' | 2 |
| **Total** | **10** |

This proves the bound in this case.

## 7. If D does not reach Q', at most ten edges are possible

Now suppose D pays no pair between T and Q'. By Section 5, every
paid edge lies in the triangle on P+q, the three possible q-to-T
edges, or the bank-to-T graph. It remains to show that this last
graph has at most four physical edges.

Let F_D and F_A be the D-paid and A-paid subsets of P times T.
By (5.2), F_D is contained in P times M. No edge of F_D can be
disjoint from an edge of F_A, by retaining C:Q.

First suppose F_D is nonempty. If F_A has no bank-z edge, their
union is contained in P times M and has at most four edges. If A
pays p+z for some bank endpoint p, let b be the other endpoint.
Every F_D edge must then use p, since its T endpoint is in M and
an edge using b would be disjoint from p+z. Fix one such D edge
p+m. Every A-paid bank-to-T edge using b must use that same m.
Hence

`F_D union F_A is contained in ({p} times T) union {{b,m}}`,

which again has at most four physical edges.

It remains to consider F_D empty. A cannot pay a matching of size
two between P and M. If it paid p+m_1 and b+m_2, where
`P={p,b}` and `M={m_1,m_2}`, add their inequalities to obtain

`v_A(M)>=2f_A-v_A(P)`.

On the other hand (4.4) gives
`v_A(z)>v_A(P)-v_A(q)`. Adding yields

`v_A(T)>2f_A-v_A(q)>f_A`,

because q is an ordinary singleton below the actual favourite.
This contradicts the saved whole-T coldness in item 3. A bipartite
graph on two bank vertices and two M vertices with no matching of
size two has at most two edges: any three of its four possible
edges contain the two diagonally opposite edges of a matching.
Adding the two possible bank-z edges gives at most four A-paid
bank-to-T edges. This settles the F_D-empty case too.

The physical edge total is at most

`3 (triangle P+q) + 3 (q-to-T) + 4 (bank-to-T) = 10`.

Together with Section 6, this proves the theorem. In particular
exactly twelve physical paid pairs is incompatible with any such
co-funded width-(3,2,3) source. ∎

## 8. Scope, evidence, and continuation

This proof uses the actual co-funded bank, the actual C-funded veto
T, the actual omitted u and spare z, source maximality, and single-peer
secondary swaps. Its strict inequalities are original-price
inequalities. The newly displayed complete allocations permit an
unfunded active receipt: completeness, rather than a funding assertion
about that receipt, is the exit in Section 4.

The argument is entirely hand written. An exploratory exact-SMT screen
suggested the added whole-packet moves; no SAT or UNSAT answer is a
premise of the theorem, and no archived or live solver is required to
replay this proof. In particular the prior expanded-quartet tests and
no-individual-K4 theorem are not used in the cap-ten argument.

For Worksheet 95, the co-funded case is thereby excluded.
The other source widths must be addressed by
their own original-source proofs. In particular the theorem must not
be applied to a different source merely because a graph-isomorphic
bank is jointly paid; P and every rank above must be the real
physical objects at that source.
