# Worksheet 95 — complete closure of the quiet mixed co-funded source

**Status: complete hand closure of the quiet mixed co-funded source, after
the old-whole-trio veto branch has been excluded for the triangle-paying
designated row.** Sections 1–8 preserve the intermediate reductions;
Section 9 supplies the final explicit exit for both of their cross-graph
regimes. Every construction uses the original prices and actual old
source. The old A-receipt is never replaced by the larger new bank when
invoking a source-preserving secondary swap.

## 1. Physical notation and inherited inlet

Use the mixed co-funded source of
[MIXED-COFUNDED-CONTINUATION.md](MIXED-COFUNDED-CONTINUATION.md) and
[WIDTH-233-MIXED-CONTINUATION.md](WIDTH-233-MIXED-CONTINUATION.md):

`D:{r,u}, A:P_old={p}+M, C:Q, B:{h}; spare z`,

where M is a physical pair, Q a physical triple, and all displayed
ordinary goods are distinct. Set

`eta=D(r+u)`, `e={r,z}`, `E={r,p}`, `H=M+z`, `V=Q+u`.

The original source is literal EFX and has its genuine eligible
maximum eta at D. The actual e-veto satisfies

`A(e)>A(P_old)>=f_A`.

Both active rows pay E. The actual inactive continuer satisfies
`C(H)>C(Q)>=f_C`. The two four-sets H+u and Q+u are globally
pairquiet, and every triple J inside either has

`D(J)<=eta`, `A(J)<f_A`, `B(J)<f_B`.                       (1.1)

The retained-trio matching exclusions for both H and Q hold. The
actual original spare ranks are

`D(z)<=D(u)`, `A(z)<=A(x)` for each x in P_old.            (1.2)

Because e is a maximum A-pair of the actual set {r,u,z},
`A(u)<=A(z)` as well. The one-free source was selected by first
maximizing the two inactive rows' total receipt values and then A's
value, with its physical D-room fixed, before dispatching by width.

The strict-old-pair branch was excluded in the companion note. Here
the remaining guard is

`A(z+q)<=A(P_old)` for every q in Q.                     (1.3)

Every marker and every valuation in this note is unchanged. The
standard inlet supplies positivity, actual singleton prices below
their markers and below eta at D, no complete literal EFX allocation,
and no four-funded literal EFX partial.

## 2. Two further actual-source ranks

### 2.1 The substituted C-trio M+u is not funded

`C(M+u)<f_C`, and consequently `C(u)<C(z)`.                (2.1)

Suppose instead X=M+u funds C. Append the actual spare z to the
original C-room Q. If there is no outside head veto, the original
allocation with this append is complete EFX, impossible. Otherwise
choose a smallest-cardinality subset J of a failed three-good head
of Q+z that strictly exceeds one of the budgets

`eta at D`, `A(P_old) at A`, `f_B at B`.

Minimize over all such subsets of all possible failed heads. No C
budget enters this choice. Every singleton is below those budgets,
so J has size two or three; every literal head of J is affordable
at all three listed budgets. Funded pairless C:X buys all J heads.

* If D demands J, use `D:J,A:E,C:X,B:h`. D strictly improves on eta,
  buys X even whole from (1.1), and buys E's singleton heads. A's
  E exceeds its old P budget, so it buys J heads; the other two
  rows buy them by the minimal choice or pairlessness. All X heads
  are globally cold. This is an eligible improvement or four funding.
* If A demands J, use `D:E,A:J,C:X,B:h`. A funds and buys X's cold
  pair heads; D buys J heads from its paid E above eta. The two
  inactive funded rows buy all pair heads. This is four-funded EFX.
* If B demands J, use `D:h,A:E,C:X,B:J`. The new bare D buys J heads
  from eta and X's cold pair heads. A's E buys J heads from the old
  P budget; the other ordinary holders fund and buy the remaining
  pair or singleton heads. This too is four-funded EFX.

These are physically disjoint words: E, X and Q+z partition the
nine ordinary goods, with J a subset of Q+z. The contradictions prove
the first claim. Subtracting M from `C(M+u)<f_C<=C(Q)<C(M+z)` proves
the second.

### 2.2 The new bank's p is no dearer than r at D

`D(r)>=D(p)>D(u)>=D(z)`.                                 (2.2)

If `D(p)>D(r)`, the partial word

`D:{p,u}, A:e={r,z}, C:Q, B:{h}`

strictly improves D over eta. Both changed receipts buy the old Q
heads by their strict improvements over their original receipts;
all other new heads are ordinary singletons. A remains funded, C
and B are unchanged, and the maximum applies to this partial even
though two ordinary M-goods are unassigned. This is forbidden.
Hence `D(p)<=D(r)`. Cofunding of E and deficiency of r+u give
`D(r+p)>=f_D>D(r+u)`, whence `D(p)>D(u)`. The last rank is (1.2).

## 3. Quiet old-bank heads license the inactive rank and whole moves

Replacing the original C:Q by C:(Q-y+z), for any actual y in Q,
keeps D:{r,u}, A:P_old and B:h fixed. D buys the new trio even whole:
each D-value z+two-Q is at most that of u+the-same-two-Q by (1.2),
and the latter is at most eta by (1.1). A buys its pair heads by
the **old** guard (1.3); both inactive funded rows buy all pairs.
Thus a strict improvement for C would violate the secondary choice,
so

`C(z)<=C(y)` for every y in Q.

Together with (2.1), u is cheaper at C than every Q-good. Q is C's
largest literal head of V=Q+u, and C:H buys all V heads because
`C(H)>C(Q)`.

The following two physical words are complete:

`D:E, A:H, C:V, B:h`, and `D:E, A:V, C:H, B:h`.

At both, D buys H's pair heads and V's triple heads by (1.1) and
funding of E; B buys H's pair heads by inactivity and V's triple
heads by (1.1). In the first, C:V funds and buys every H pair head.
In the second, C:H funds and buys V's triple heads by the preceding
rank. The only other nonempty heads are the singleton heads of E.

The actual e-veto and old spare rank imply `A(r)>A(p)`. Indeed
`A(r)>A(P_old)-A(z)>=A(p)`. Thus if either H or V had A-value at
least A(r), choose the A-dearer of H,V for A. It buys the other
packet even whole and buys both singleton heads of E, giving a
complete EFX word. Consequently

`A(H)<A(r)` and `A(Q+u)<A(r)`.                            (3.1)

In particular r is A's dearest ordinary good: (3.1) treats H,Q,u,
and the preceding comparison treats p. These are whole-packet
comparisons, not an assertion that the new E is the old A-budget.

## 4. The actual append obstruction is an A-veto triple

Append z to the original Q. D buys every triple head by (1.1) and
`D(z)<=D(u)`. Q itself is whole-cold at A and B. Since the append
cannot complete, a possible outside veto is an actual triple

`X=z+N`, where N is a pair in Q; write `y=Q-N`.

A B-veto of X is impossible. To check this directly, let
`U'=y+M`. The inactive rank gives `C(U')>=C(H)>C(Q)`, so U'
funds C. A strict B-veto, together with `B(Q)<f_B`, gives
`B(z)>B(y)`; replacing y by the dearer z shows that B buys U'
pair heads from its funding, using the cold pairs in H.

If A:E buys all U' heads, give the ordinary rooms E,X,U' to A,B,C
and put D on h. These three funded rooms are internally literal
EFX: A buys X's pair heads from its old P budget by (1.3), C is
pairless and funded, and B has just been checked. The bare D buys
X heads from eta and E heads from singleton affordability. If D
also buys U' heads, the word four-funds; otherwise its veto must be
a mixed pair F=y+m, m in M, above f_D. Give D:F,A:E,B:X,C:h.
D then buys X even whole from the proved bound `D(X)<=eta`;
the other new heads are singleton or pair heads already bought
from funding and (1.3). This is four-funded literal EFX.

If A:E fails an U' head instead, its failed head is a mixed pair
F=y+m strictly above A(E). Use `D:E,A:F,B:X,C:h`. D buys X even
whole from eta; A improves above E and hence above its old P and
keeps all X pair-head comparisons; both inactive funded rows buy
every pair head. This again four-funds. All displayed rooms are
physically disjoint.

Therefore an actual remaining veto has the A-sign

`A(X)=A(z+N)>A(P_old)`.                                  (4.1)

Since `A(Q)<f_A`, (4.1) implies `A(P_old)<f_A+A(z)`. Every
actual deletion pair of P_old is A-cold, because the deleted good
is at least as dear as z. Thus all p-to-M pairs are A-cold; so is
p+z, since z is no dearer than either M-good, and p+u is cold
because `A(u)<=A(z)`.

At D, all p-to-H pairs and p+u are cold too. For m in M, paid
p+m or p+u would be disjoint from the A-paid r+z in the complement
of Q. For p+z, use `D(z)<=D(u)` and cold p+u. Therefore both rows'
sets `L={p} union H` and Q are separately pairquiet. Their paid
cross edges form stars: two disjoint paid L-Q edges would sum to
at least twice the marker, while regrouping as the two cold
internal pairs sums to less than twice the marker. A pairwise
intersecting family of bipartite edges is a star.

## 5. A paid A-p-to-Q pair would force a two-cover

Suppose A pays p+q for some q in Q. It also pays r+q because r
is A-dearer than p. Retaining H shows that D has no bank-to-Q'
or bank-to-u paid pair, where `Q'=Q-q`: it would be disjoint from
the A-paid pair joining q to the other bank endpoint.

D also has no H-to-Q' paid pair. Such t+y would make t dearer
than both D-bank atoms, since both bank-y pairs are cold; with
E paid, this would make p+t paid, contrary to Section 4. Thus
all D-paid L-Q edges use q, and all D-paid r-Q edges use q.

If A's L-Q star is centered at q, the entire paid union is covered
by {r,q}. If it has an additional edge p+q' with q' different from
q, apply the same restriction with q' as well. D then has no L-Q
edge and no r-Q edge; its remaining possible paid edges meet r.
A's cross star is centered at p, so {r,p} covers the full union.
The singleton case is included in the first alternative.

Both conclusions contradict exact minimum cover three. Hence

`A(p+q)<f_A` for every q in Q.                            (5.1)

As `A(z)<=A(p)`, every A-paid z-Q pair is absent as well.

## 6. Two explicit triple recuts rule out D paying the omitted p+y

Use the actual A-veto X=z+N of Section 4 and its actual omitted
good y. For each x in N,

`A(r+x)>A(P_old)`.                                       (6.1)

To see this, write `N={x,n}`. By (5.1),
`A(n)<f_A-A(p)<=A(P_old)-A(p)=A(M)`. Subtract n from (4.1) to
obtain `A(x)>A(p)-A(z)`. By (3.1),
`A(r)>A(M)+A(z)`. Adding gives (6.1).

Suppose D pays p+y. For the two choices x in N, consider the
complete words

`D:{p} union (Q-{x}), A:{r,u,x}, C:H, B:{h}`.             (6.2)

Each D receipt contains the actual paid pair p+y, and each A
receipt funds by (6.1). C:H and B:h fund and buy every ordinary
pair head by inactivity. A buys D's heads because all p-Q and
internal Q pairs are A-cold; A also buys H's cold heads. D buys
H even whole from `D(H)<=eta`, and its receipt exceeds eta.
Of the A-heads, r+u equals eta, while u+x is no dearer than r+x
by (2.2). Thus the sole possible failure in (6.2) is

`D(p+(Q-x))<D(r+x)`.

Both choices cannot fail. Adding their two strict failure
inequalities cancels the two N-goods and gives

`D(p+y)<D(r)`,

contradicting `D(p+y)>=f_D>D(r)`. At least one word (6.2) is
therefore complete literal EFX. Consequently a surviving source
must satisfy

`D(p+y)<f_D`.                                             (6.3)

## 7. Both cross books are confined to the actual two-by-three graph M-Q

The actual veto X also gives `A(z)>A(y)`, because
`A(z+N)>A(P_old)>=f_A>A(Q)=A(y+N)`. Therefore A's funded X
buys every pair head of U'=y+M by replacing y with the dearer z
in H's globally cold pairs. C:U' funds by the inactive rank.

Try `D:E,A:X,C:U',B:h`. D buys X even whole from eta, and the
two inactive rows buy all pair heads. If D bought every U' head,
this would be four-funded literal EFX. Thus a surviving source
has an actual m in M with

`D(y+m)>D(E)`.                                            (7.1)

Every D-paid p-Q pair is now impossible. The pair p+y was excluded
in (6.3). A paid p+q with q different from y would be disjoint
from the paid m+y in (7.1); regrouping those two paid inequalities
as the cold pairs p+m and q+y gives a strict contradiction.
Every D-paid z-Q pair is absent because z is no dearer than u
at D and all u-Q pairs are globally cold.

Together with (5.1), the paid union outside r is therefore a
physical subgraph of **M times Q**, a two-by-three bipartite graph.
Each individual row's subgraph is a star by Section 4. Moreover r
is now dearest at D as well: cold p-q and paid r+p imply
`D(q)<f_D-D(p)<=D(r)` for all q in Q; cold p-m gives the same
comparison for m in M, and (2.2) treats the remaining goods.

## 8. Intermediate physical alternatives at twelve edges

Let k be the number of physical M-Q paid edges and d the paid
degree of r. Every paid edge is either an r-spoke or one of these
cross edges, so `k+d=12`. There are at most eight r-spokes, hence
k is at least four. The four spokes from r to p,z and the two
M-goods are A-paid by `A(r+z)>A(P_old)` and the old spare rank.
Every Q-vertex incident to a cross edge is also adjacent to r,
because r is dearest at its actual cross payer.

Six cross edges would touch all three Q-goods and force at least
seven r-spokes, giving at least thirteen edges. Thus only these
two alternatives remain:

1. **Four cross edges and all eight r-spokes.** The hub r is
   universal, including the actual u-spoke. The two actual
   threshold stars on M-Q have a four-edge physical union.
2. **Five cross edges and exactly seven r-spokes.** The M-Q
   graph is the physical `K_{2,3}` with one edge missing. Each
   active row's cross graph is a star; their centers are the
   two different actual M-goods, with cross degrees three and
   two. All spokes to p,z,M,Q occur, and r-u is cold.

The second assertion about centers is elementary: two stars on
a two-by-three bipartite graph can cover five distinct edges only
when they have different M-centers, since two Q-centers or one
center on each side cover at most four distinct possible edges.

Both alternatives retain every actual-source restriction above,
especially the actual A-veto (4.1), the old-bank quietness (1.3),
the inactive ranks, the whole bounds (1.1), (3.1), and the actual
D cross failure (7.1). These were the exact residuals before the
final construction below; they are now both discharged. The final
construction does not need to distinguish their graphs or use
the twelve-edge equality.

## 9. Complete exit from the actual pair and quartet

The global dispatch chooses the actual designated row D to pay a
triangle, before selecting its source. The old-whole-trio branch
has already been closed by
[WIDTH-233-CONTINUATION.md](WIDTH-233-CONTINUATION.md). Thus any
remaining mixed source has

`C(P_old)<=C(Q)<C(H)`.

Since `P_old=M+p` and `H=M+z`, subtracting M gives

`C(p)<C(z)`.                                               (9.1)

This is the only further price comparison used in the final
construction. Equivalently, one can choose H to be C's most
valuable literal head of the actual four-set P_old+z before
dispatching its veto: a mixed maximizer gives `C(p)<=C(z)`
directly. That is a choice of an already existing actual strict
veto, with no change to the source or prices. The strict comparison
from (9.1) is more than the construction requires.

Use the actual X=z+N, omitted y and strict D-veto (7.1). Put

`F={r,y}`, `W={p,u} union N`, `U'=M+y`.

F,W,H physically partition all nine ordinary goods. W is globally
pairquiet: its p-Q and p+u pairs were excluded in Sections 4–7,
its u-Q and internal Q pairs are cold in Q+u, and inactive rows
pay no pairs by definition.

For every m' in M, cold p+m' and paid E={r,p} give
`D(m')<D(r)`. The actual strict veto `D(y+m)>D(r+p)` therefore
implies

`D(y)>D(p)>D(u)` and `D(F)>D(E)>=f_D`.                    (9.2)

Also W strictly improves A's original funded receipt:

`A(W)>A(P_old)+A(p)-A(z)+A(u)>A(P_old)`,

using the actual A-veto (4.1), `A(p)>=A(z)`, and positivity.
Thus A:W funds and buys H's cold pair heads and F's singleton
heads.

By (9.1) and Section 3, both p and u are no dearer at C than
**every** Q-good. Every actual triple head of W is consequently
worth at most C(Q): N+p and N+u replace the omitted Q-good y
by a cheaper atom, while p+u+n replaces the other two Q-goods
by the two cheaper atoms p,u. Hence C:H buys all W heads from
`C(H)>C(Q)`, as well as F's singleton heads from funding.

### 9.1 Every possible D-head failure has an explicit exit

D buys the W head N+u from eta, which is strictly below D(F)
by (9.2). It also buys the W head N+p, because

`D(p+N)<=D(r)+D(p)+D(u)-D(y)<D(r)+D(y)`.

Here `D(Q)<=eta=D(r+u)` gives the weak bound, and
`D(y)>D(p)>D(u)` gives `2D(y)>D(p)+D(u)` for the strict bound.

Only a head `J={p,u,n}`, n in N, can still fail at D. If it
strictly exceeds D(F), use

`D:J, A:e={r,z}, C:U'=M+y, B:{h}`.                        (9.3)

These are disjoint physical rooms, with the other N-good free.
All four fund: D improves above its funded F, A has its actual
strong veto pair, C:U' is no worse than its funded H, and B has h.
D buys M because `D(M+u)<=eta` gives `D(M)<=D(r)`, and buys
y+m' because `D(m')<D(r)` and `D(J)>D(r+y)`. Its other new
rival heads are the singleton heads of e. A buys J's heads
because all pairs in W are globally cold. It buys U' heads by
replacing y with the A-dearer z in the cold H pairs; (4.1) and
`A(Q)<f_A` supplied `A(z)>A(y)`. C and B are inactive and
funded, so every pair and singleton head is affordable. All
empty heads are automatic. Word (9.3) is four-funded literal EFX.

Thus a surviving source must have F buy all four actual W heads.

### 9.2 Complete word and the actual bare-holder veto

Use the complete allocation

`D:F={r,y}, A:W={p,u} union N, C:H=M+z, B:{h}`.           (9.4)

Its sizes are 2,4,3,1 and it allocates every original good exactly
once. All receipts fund. D buys H's cold pair heads and all W
heads by the preceding argument. A buys F's singleton heads and
H's cold pair heads from its funded W. C buys W heads by the
explicit comparison to Q above and F's singleton heads from
funding. B buys F's singleton heads and H's pair heads from its
marker and inactivity.

If B buys every W head, (9.4) is complete literal EFX. If B
strictly vetoes an actual triple head J of W, use instead

`D:F, B:J, C:H, A:{h}`.                                  (9.5)

All four receipts fund. D buys J even whole from the proved
W-head budget and buys H's cold pair heads. The two inactive
funded rows B,C buy every pair head. Newly bare A buys J's pair
heads because W is globally pairquiet, buys H's globally cold
pair heads, and buys F's singleton heads because every ordinary
singleton is below its actual marker. This is a literal
four-funded partial, with only W-J unassigned.

Both outcomes contradict the standing inlet. The quiet mixed
co-funded source is therefore excluded. Combined with the
strict-old-pair two-cover exclusion, this closes the entire mixed
co-funded new-bank portion of the selected width-(2,3,3) source
after the old-whole-trio branch. No source owner, marker or
physical good is changed between these checks. ∎
