# Worksheet 95 — the mixed new bank above eta also exits

**Status: complete hand closure of the mixed width-(2,3,3) source when
`eta<D(E)<f_D` and the old spare-pair guard is quiet.** Together with the
saved cofunded closure this excludes every new-bank value above eta.
The new bank is never called funded at D in this proof. Its strict
improvement is used only when all three other actual receipts fund.

## 1. Original source and physical notation

Use the selected source and actual mixed veto in
[WIDTH-233-MIXED-CONTINUATION.md](WIDTH-233-MIXED-CONTINUATION.md).
The designated row D was chosen to pay a triangle, and the one-free
attained source was chosen before width dispatch by maximizing the
inactive utility sum, then the active peer's utility, with its physical
D-room fixed. Its genuine maximum is over all eligible partial EFX maps.

The old-whole-trio branch is already excluded by
[WIDTH-233-CONTINUATION.md](WIDTH-233-CONTINUATION.md). Write the
remaining actual source as

`D:R, A:P_old={p}+M, C:Q, B:{h}; spare z`,

with M a pair, Q a triple, and actual mixed veto `H=M+z` satisfying

`C(P_old)<=C(Q)<C(H)`, hence `C(p)<C(z)`.                  (1.1)

The original actual maximum A-pair e in R+z strictly exceeds A(P_old).
Its disjoint replacement bank is E. Assume the present price range

`eta<D(E)<f_D`.                                           (1.2)

Then e must contain z: otherwise e=R=E has D-value eta. Consequently
name `R={r,u}`, `e={r,z}`, and `E={r,p}`. The ordinary goods partition as

`I=E disjoint-union H disjoint-union Q disjoint-union {u}`.

Retain the proved original-source facts:

* `eta=D(r+u)` strictly exceeds every D-singleton and is below f_D;
* `A(e)>A(P_old)>=f_A`, `A(E)>=A(e)>A(P_old)>=A(H)`;
* `A(z)<=min_{x in P_old} A(x)`, `A(u)<=A(z)`;
* `D(z)<=min(D(r),D(u))`;
* every triple in P_old+z has D-value at most eta;
* `D(H),D(Q)<=eta`, and `B(H),B(Q)<f_B`;
* `A(Q)<max(f_A, largest A-pair-head of H)<=A(P_old)`.

The remaining old-bank pair guard is

`A(z+q)<=A(P_old)` for every q in Q.                     (1.3)

Exactly D,A are pair-active. Both inactive rows buy every ordinary pair
from any funded receipt. All ordinary singleton prices are positive and
strictly below their actual favourite markers. No complete literal EFX
map and no four-funded literal EFX partial exists.

## 2. Original ranks and outsider whole bounds

### 2.1 The actual designated bank ranks

`D(r)>=D(p)>D(u)>=D(z)`.                                 (2.1)

If p were dearer than r at D, the partial word

`D:{p,u}, A:e={r,z}, C:Q, B:h`

would strictly improve D above eta. The two changed active receipts
improve on their actual old receipts and retain every Q-head comparison;
their own new heads are singletons. The other three rows fund, so this
is forbidden by eligible maximality or four funding. Hence p is no
dearer than r. Formula (1.2) gives `D(r+p)>D(r+u)`, hence p is dearer
than u, and the last comparison is the original spare rank.

For every pair F inside H, the physical triple p+F lies in P_old+z.
Thus

`D(F)<=eta-D(p)=D(r)+D(u)-D(p)<D(r)`.                    (2.2)

In particular every H-atom is strictly cheaper than r at D. These are
eta-head comparisons; no funding of E at D is inferred.

### 2.2 H and Q are whole-cold at A

If `A(H)>=max(f_A, largest A-head of Q)`, the word

`D:E, A:H, C:Q, B:h`

is an eligible strict D improvement. D buys both trios' heads from eta,
A is funded and buys Q heads by the displayed guard, and the inactive
funded rows buy all pair heads. Hence

`A(H)<max(f_A, largest A-head of Q)`.

Combine this with the last inherited inequality in Section 1. If Q
funded A, its inequality would force an H-head above A(Q), hence
`A(H)>A(Q)>=f_A`; the other inequality would then force a Q-head above
A(H), hence `A(Q)>A(H)`, a contradiction. Therefore

`A(Q)<f_A` and `A(H)<f_A`.                                (2.3)

H and Q are now globally pairquiet, since their whole D-values are
below f_D and the other rows are inactive or satisfy (2.3).

## 3. Both actual enlarged trios have full eta-head budgets

Every u-to-H or u-to-Q pair is globally cold. For a D-paid such pair,
give it to D, give E to A and retain the opposite actual C-funded trio;
both active receipts fund and buy that trio whole from the proved
budgets. This is four-funded EFX. For an A-paid such pair, instead give
E to D and the pair to A, retaining the opposite C-trio and B:h. D's
underfunded E strictly exceeds eta and buys the retained trio even
whole; A's funded pair buys its globally cold heads. All remaining new
heads are singleton heads. This is a forbidden eligible D improvement.

Thus both H+u and Q+u are globally pairquiet. For every triple J inside
either four-set,

`D(J)<=eta`, `A(J)<f_A`, `B(J)<f_B`.                       (3.1)

Prove the D bound first. If D(J)>eta, use `D:J,A:E,C:opposite,B:h`.
The J-heads are globally cold pairs, and D's strict improvement buys
the opposite trio even whole from eta. A's E funds and buys the
opposite trio by (2.3). This contradicts maximality or four funding.

These triple bounds also bound every D-pair inside the four-sets by
eta, by containment. If J funded A, `D:E,A:J,C:opposite,B:h` would
therefore be a strict eligible D improvement: E buys all actual trio
heads from eta, A buys the opposite cold pair heads, and both inactive
rows fund. If J funded B, use `D:h,A:E,C:opposite,B:J`; newly bare D
buys all pair heads from their coldness. This is genuinely four-funded
EFX. The three claims in (3.1) follow in the stated order.

## 4. Inactive ranks and two complete whole-packet exchanges

First `C(M+u)<f_C`. Suppose X=M+u funded C. Append the actual spare z
to the original C:Q. If no outside row vetoes a head, the original
allocation completes. Otherwise choose a minimum-cardinality demanded
subset J of a failed three-good head, using budgets eta at D,
A(P_old) at A, and f_B at B, and no C budget. Then J has size two
or three, and every J-head is bought by all three budgets.

If D demands J, use `D:J,A:E,C:X,B:h`: the strict improvement buys X
whole from (3.1), A's E exceeds the old A-budget, and all other head
checks are the minimal budgets or inactive pairlessness. If A demands
J, use `D:E,A:J,C:X,B:h`; all three non-D receipts fund and E buys
both trios' heads from eta. If B demands J, use
`D:h,A:E,C:X,B:J`; the new bare D buys J-heads from eta and X's cold
heads. These physically disjoint words contradict eligible maximality
or four funding in every case. Thus X is cold and, subtracting M from
`C(M+u)<f_C<=C(Q)<C(M+z)`,

`C(u)<C(z)`.                                              (4.1)

For each y in Q, the original-source replacement C:Q-y+z buys its D
heads even whole: replace z by the D-dearer u and apply (3.1). Its A
heads are bought by the **old** guard (1.3), and B is inactive. A strict
C improvement would violate the selected source rank. Hence

`C(z)<=C(y)` for every y in Q.                            (4.2)

Put V=Q+u. By (4.1)–(4.2), Q is C's dearest V-head and C:H buys
every V-head. The two complete words

`D:E,A:H,C:V,B:h` and `D:E,A:V,C:H,B:h`

have all non-A comparisons satisfied: underfunded E buys H-pair and
V-triple heads from their eta bounds, B buys the same heads from
coldness, and C buys them from pairlessness and the just-derived rank.
The actual e-veto gives A(r)>A(p). Thus if the larger of A(H),A(V)
were at least A(r), giving that packet to A would buy the other whole
packet and both singleton heads of E. Completeness would contradict
the inlet, whether or not D funds. Therefore

`A(H)<A(r)` and `A(Q+u)<A(r)`.                            (4.3)

The physical r is consequently A's dearest ordinary good.

## 5. The remaining true append veto is a triple at A

Append z to the original Q. D buys all triple heads using (3.1) and
`D(z)<=D(u)`; whole Q is cold at A,B. A remaining veto has form

`X=z+N`, with N a pair in Q and y=Q-N.

A B-veto of X is impossible. The ranks give C:U'=M+y funded, and
`B(X)>f_B>B(Q)` gives `B(z)>B(y)`, so B buys U' pair heads by
replacement in the cold H pairs. If A:E buys all U' heads, the
ordinary funded receipts A:E,B:X,C:U' are internally EFX: A buys X
pair heads from (1.3). Put h at D. D buys X heads from eta; if it
vetoes an U' head F, that head is a paid mixed pair y+m. Then
`D:F,A:E,B:X,C:h` four-funds; D's paid pair buys X even whole from
eta, and every other new head is bought by funding or pairlessness.
If A:E fails an U' head F instead, use `D:E,A:F,B:X,C:h`. A:F is
funded above E and the old A-budget; E buys X even whole from eta.
This is an eligible strict D improvement, not a four-funding claim
about E. Thus the B-veto also exits.

An actual remaining A-veto must therefore satisfy

`A(z+N)>A(P_old)>=f_A`, and hence `A(z)>A(y)`.              (5.1)

Since A(Q)<f_A, (5.1) gives A(P_old)<f_A+A(z). Deleting any old
P-good, whose value is at least A(z), leaves an A-cold pair. Thus
p-to-M, p+z and p+u are A-cold; the last uses A(u)<=A(z).
Together with the H-pair bounds, the physical set L={p} union H
is A-independent. Q is A-independent too, so its paid L-Q graph
is a star or empty: two disjoint paid cross pairs would contradict
the sum of the two cold within-side pairs.

## 6. A paid A-p-to-Q edge contradicts the three-cover

Suppose A pays p+q. It also pays r+q because r is A-dearer than p.
Retaining C:H excludes every D-paid bank-to-Q' or bank-to-u pair,
where Q'=Q-q: it would be disjoint from A's pair joining q to the
other endpoint of E. This argument uses two actual **paid** pairs
and the true retained trio, not funding of E at D.

No D-paid H-to-Q' pair t+y can exist. The cold r+y would make t
dearer at D than r, contrary to (2.2). All D-paid L-Q edges therefore
use q, and all D-paid r-Q edges use q. The other possible D-paid
edges meet r: p-to-H pairs are below eta by the inherited old-triple
bounds; p+u<=eta by (2.1); the two enlarged trios are pairquiet.

If A's cross star is centered at q, {r,q} covers the entire union.
If that star has another edge p+q', q' different from q, apply the
same D restriction with q' as well. D then has no paid L-Q or r-Q
edge, while A's cross star is centered at p; {r,p} covers the union.
These exhaust the star possibilities and contradict exact cover
three. Thus

`A(p+q)<f_A` for every q in Q.                            (6.1)

In particular every pair in W={p,u} union N is A-cold. No claim is
made here that its p-Q pairs are D-cold.

## 7. The actual residual is above E, and therefore above eta

The physical U'=M+y funds C by (4.2). A's funded X=z+N buys U' pair
heads because A(y)<A(z) and H is pairquiet. Try

`D:E,A:X,C:U',B:h`.

D buys X whole from its eta bound. If E also bought every U' head,
the word would be an eligible strict D improvement with all other
rows funded. Hence some actual m in M satisfies

`D(y+m)>D(E)>eta`.                                        (7.1)

The internal pair M cannot be the failed head by (2.2). Since
D(m)<D(r), (7.1) implies D(y)>D(p)>D(u). Set F={r,y}. Then

`D(F)>D(E)>eta`.                                          (7.2)

We do not infer that F or y+m is paid at f_D.

## 8. The complete pair/quartet word and every literal fallback

Use F={r,y}, W={p,u} union N, H=M+z. They partition the nine
ordinary goods. W funds A, since

`A(W)>A(P_old)+A(p)-A(z)+A(u)>A(P_old)`.

Both p and u are no dearer at C than every Q-good, by (1.1),
(4.1), and (4.2). Every actual triple head of W is therefore at
most C(Q): N+p or N+u replaces y, and p+u+n replaces the other
two Q-goods. Thus C:H buys all W heads.

D:F buys the W head N+u from eta, using (3.1) and (7.2). It buys
N+p as well, because

`D(p+N)<=D(r)+D(p)+D(u)-D(y)<D(r)+D(y)`;

the first inequality uses D(Q)<=eta, and the second uses
`D(y)>D(p)>D(u)`.

If a remaining actual head J=p+u+n exceeds D(F), use

`D:J,A:e={r,z},C:U'=M+y,B:h`.                             (8.1)

This leaves only the other N-good unassigned. D strictly improves
above eta and buys M and every y+m' head from (2.2) and
`D(J)>D(r+y)`. Its other foreign heads are singleton heads of e,
bought from the original eta singleton floor. A:e funds and buys
J's heads from the A-cold W pairs in (6.1); it buys U' heads by
replacing y with the A-dearer z in H's cold pairs. Both inactive
rows fund and buy every pair head. Thus (8.1) is an eligible
strict D improvement or four funding, according to J's actual
price. No D-funding premise is missing.

Otherwise F buys every W head. The word

`D:F,A:W,C:H,B:h`                                         (8.2)

is complete on all ten goods. D buys H's pair heads from eta and
the W heads just proved. A funds and buys H's cold pairs and F's
singletons. C funds and buys W heads by comparison to Q. B buys
H's pair heads and F's singleton heads. If it also buys W heads,
(8.2) is complete literal EFX, with no D-funding requirement.

If B vetoes an actual triple head J of W, use instead

`D:F,B:J,C:H,A:h`.                                        (8.3)

Every non-D row funds. D buys J even whole from its proved W-head
budget and H's heads from eta. Both inactive funded rows buy all
pair heads. Newly bare A buys J's heads because W's pairs are
A-cold, buys H's cold pair heads, and buys F's ordinary singleton
heads from its actual marker. Formula (7.2) makes (8.3) a strict
eligible D improvement or four funding. This final alternative
is impossible too.

Hence the intermediate mixed bank above eta exits. Combined with
the saved cofunded proof, every mixed source with D(E)>eta is
excluded in the original leaf. ∎

## 9. Exact remaining mixed bank price

The remaining cold new-bank range is

`D(E)<=eta`.

This includes E=R when the original A-veto pair omitted z. If e
contains z, E={r,p} and this range instead gives D(p)<=D(u),
reversing the strict designated rank used throughout the present
proof. The proof must not be copied to that range: its transfers
used an actual designated improvement above eta, and its final
pair/quartet budgets used D(p)>D(u). The old A-receipt remains
P_old, with the original quiet guard (1.3), in either remaining
physical geometry.
