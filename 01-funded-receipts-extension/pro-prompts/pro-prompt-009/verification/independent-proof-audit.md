# Worksheet 9 — checked finite exclusion of every two-active 18-pair input

## Theorem and exact inlet

Let four labelled agents value ten physical goods additively and
nonnegatively. Nine goods are ordinary; the tenth is the actual common
strict favourite h. Write f_i=v_i(h). Every ordinary singleton is
strictly cheaper than f_i in row i. A physical ordinary pair is paid
in row i if its value reaches f_i. At the selected positive generic
source all these comparisons are strict.

Assume at these same prices:

1. There is no complete literal EFX allocation and no literal EFX
   partial allocation funding all four rows at their own f_i.
2. Exactly two rows A,B pay any ordinary pair.
3. Each row's paid-pair graph is K4-free and has at most ten edges.
4. Each of A,B separately has its actual one-free appointed source:
   a literal EFX partial allocation with one physical good unassigned,
   bare h at a different row, two other truly funded ordinary rooms,
   and the designated row's old ordinary receipt strictly above every
   ordinary singleton and strictly below its own f_i.

Then the union of the two actual pair books cannot have exactly
eighteen edges.

The source maximality provided by the standing programme is stronger
than condition 4; this finite exclusion does not use it. It never
relowers a favourite price, assumes a padded room is funded, or equates
the continuing owners in independently chosen sources. Every packet in
the proof is a physical set; every deletion head is obtained by
deleting one actual good.

The proof combines the count-free source deductions below with a
small, exhaustive standard-library calculation. The calculation uses
only finite sets, graph degrees, and comparisons proved sound below.
It contains no numerical price search or solver.

## 1. Exhaustive paid-book family

An active row's two highest-priced ordinary labels form a paid pair.
They meet every paid pair in that row. Indeed, a paid pair disjoint
from both native labels, together with those two more expensive
labels, would give all six paid pairs of a K4.

Call the higher native label a and the second b. Let R be the
outside mates paid at a, and S the outside mates paid at b.
Additivity gives S⊆R. The book is exactly

    {ab} ∪ {ax:x∈R} ∪ {bx:x∈S}.

There are seven outside labels. If its two bank sizes are r,s,
then 0≤s≤r≤7 and the book contains 1+r+s edges.

At a union of eighteen edges, the ten-edge cap at the other row
forces each book to have at least eight edges. Thus the only types
are

    (4,3), (4,4), (5,2), (5,3), (5,4), (6,1),
    (6,2), (6,3), (7,0), (7,1), (7,2).

One common physical permutation of the nine ordinary labels puts A's
native labels at 0,1, R at {2,...,r+1}, and S at {2,...,s+1}.
The same permutation is applied to every price row and source.
This is a change of notation, not a change of prices.

After that common relabelling, B is allowed every ordered choice
of two distinct native labels and every nested pair of outside
mate sets of these eleven sizes. The checker generates all of
them and deduplicates only literally identical physical edge
sets. It performs no further graph-isomorphism quotient. Thus
every actual two-active profile maps to an input in the finite
family.

The independent set implementation generates 70,065 distinct
labelled B books. Of the eleven canonical A books crossed with
this family, 82,481 pairs have union size exactly eighteen.
The enumeration is an over-approximation of price-realizable
profiles; treating any unrealizable support too is harmless.

## 2. Necessary shape of one actual designated source

Fix A's appointed source, without using B's independently
appointed source. Let its old receipt be P and its actual spare
be g.

B must be one of the two ordinary funded continuers. Otherwise
both ordinary continuers are pairless. Their funded rooms each
have at least three goods, P has at least two goods, and there
is one bare h and one spare. The total of ten forces widths
2,3,3,1 plus the spare. Append g to P. The two pairless funded
ordinary rows cannot veto any new pair head, so the append
either completes or bare B strictly vetoes a pair E. In the
second case assign B:E and A:h, retaining both old paid
tripods. B improves from h and keeps its old guards on those
tripods; A increases above its old deficient receipt; all
new E-heads are atomic. This is four-funded, a contradiction.

Hence write

    S=P∪{g}, V=the old funded B room,
    T=the old funded room at a pairless row K,
    D=the other pairless row, on bare h.

The ordinary pieces S,V,T partition all nine labels. Their
possible widths, in that order, are exactly

    (3,3,3), (3,2,4), (4,2,3).

S and T are A-independent. A paid pair Q⊂S could be assigned
to A while retaining V,T,h; A would fund, its old outward
head guards would persist, and Q's incoming heads would be
atomic. This would give four funds. A paid pair inside T
survives deletion of a third physical good of T, contrary
to the old A guard from a receipt below f_A. If V has
width three, V is also A-independent by the same argument.
If V has width two, it must be a genuinely B-paid pair.

These are necessary source conditions only. No source is
declared to exist merely because these finite tests pass.

### A genuine pair veto at width three

When |S|=3, appending g gives only pair heads. The funded
pairless K and bare pairless D cannot veto them. Failure of
completion therefore supplies an actual B-veto pair E⊂S,
strictly above B's own old funded V.

Every A-paid pair Q disjoint from E and T is now forbidden:
A:Q, B:E, K:T, D:h are four-funded and literal EFX.
A rises from its old deficit and covers every retained
T-head. B strictly improves from V and still covers every
T-head. D remains on its old h and retains every old
T-head guard, even when T has width four. All new Q/E
heads are atomic. Therefore the checker may keep only
E for which there is no A-paid pair in the complement
of E∪T.

## 3. Universally valid comparisons obtained from a paid graph

The checker does not know numerical prices. It asserts
v_i(X)≥v_i(Y) only by the following sufficient rules.

First cancel the actual common goods of X and Y. The
following tests then concern disjoint residual sets.

**Degree order.** If deg_i(u)>deg_i(v), then v_i(u)>v_i(v).
If instead v_i(u)≤v_i(v), every paid neighbour of u
outside {u,v} would be a paid neighbour of v. The edge
uv contributes equally to both degrees, so the degree
inequality would be reversed. This proves the claim.

Consequently an injection from Y into X sending each
target to a strictly higher-degree good proves the
required sum comparison; unused X goods have nonnegative
prices. The set implementation checks an explicit
injective matching, not an order assigned to tied
degrees.

**A paid pair as a bound.** A packet containing a paid
pair exceeds every singleton and is at least as
valuable as any unpaid pair at that row. This follows
by comparing both with the row's same real f_i.

**A triple against a pair.** If X is a triple, one of
its two-good subsets pays, and its remaining good has
strictly larger degree than one of the two goods of Y,
the paid two-good subset covers the other Y singleton
and the remaining good covers the selected Y good.

These rules are deliberately incomplete. A failed
comparison test means only “not established”; it
never inserts an opposite price inequality.

## 4. Two literal exit tests

### 4.1 Two paid pairs beside a truly funded pairless tripod

Suppose a real pairless row K funds a physical tripod Z,
whose pair heads are A-cold. If there exist disjoint
A-paid and B-paid pairs Q,E avoiding Z, and E at B
covers every B-paid pair head of Z by one of §3's
certified comparisons, then

    A:Q, B:E, K:Z, D:h

is a four-funded literal EFX partial. An unpaid B pair
head is covered just by B's funding. A covers Z heads
from their A-coldness. D is pairless and covers all
Z pairs. The two paid pairs have only atomic heads.
This is the check named two_paid_reserves.

When Z=T, its A-coldness comes from the actual source.
When Z is a later actual K-veto head inside S, it is
a subset of the A-independent S and is truly funded
because K strictly prefers it to its old funded T.
No unproved arbitrary trio-funding premise is used.

### 4.2 Completing with two new tripods

Suppose K retains its actual paid tripod T, and U is
a genuinely funded B basis covering all T-heads.
Such U can be the actual old V, an actual strict
B-veto pair E, or an actual strict B-veto triple X.

Partition the six labels outside T into tripods X,Y.
If X contains an A-paid pair, Y at B certifiably
covers U, and each of X,Y covers all of the other's
paid pair heads by §3's comparisons, then

    A:X, B:Y, K:T, D:h

is complete literal EFX. A and B fund. A covers the
old T-heads because T is A-independent. B covers
T-heads through Y≥U. Any other cold pair head is
covered by funding; K and D are pairless and cover
every pair head. The only favourite head is empty.
This is the check named complete_two_triples.

## 5. Exhaustive treatment of each candidate source

Every partition admitted in §2 is inspected.

If |T|=3 and §4.1 succeeds on T, the source is
excluded immediately.

If |S|=3, the actual B veto must be among the
B-paid E⊂S that pass the complement condition in §2.
If this list is empty, the source is impossible.
When |T|=3, either a completion using the actual
old V, or a completion using every remaining
possible E, excludes the source. In the latter
case the genuinely priced strict veto E is one
of that finite list. Width-four T is otherwise
left conservatively unexcluded.

It remains |S|=4, |V|=2, |T|=3. First use §4.2
with the actual old B basis V.

Now append the spare to A's old room. A's own
outward comparisons are preserved by its increase,
and the only new rival heads are the four actual
triples inside S.

**Possible B veto.** For every such triple X,
if B strictly vetoes X then B:X is a funded basis
covering the retained T-heads. If an A-paid pair
exists outside X∪T, it forms a four-funded stock
with B:X,K:T,D:h: A sees only A-cold pair heads of
X and its old T-heads, while B improves its old
T guard and both pairless rows cover pair heads.
Alternatively §4.2 may complete using basis X.
A source can retain a possible B veto only if
at least one of the four X escapes both tests.

**No B veto.** Then B's actual V covers every
S-triple, hence every pair head of each S-triple.
A D-veto triple X would give four funds through
A:h, B:V, K:T, D:X. At A the old T-heads and the
new X pair heads are below its favourite floor;
B retains its old T guard and the no-veto X guard;
K is pairless; D improves from h. Thus D cannot
veto either.

Failure of completion must therefore be an
actual K-veto triple X⊂S, truly funded at K.
Test §4.1 on this X. Also test whether A has a
paid pair Q outside V∪X. In that case
A:Q,B:V,K:X,D:h are four-funded: B covers X
by its no-veto comparison, A covers X's A-cold
pair heads, and the remaining checks are atomic
or pairless. Thus a possible K veto must escape
both tests.

If neither a possible B veto nor a possible
K veto survives, the source is impossible.
The checker does not assume the no-B-veto
comparison in the B-veto branch.

This accounts for every physical append outcome,
without selecting a synthetic vetoer or silently
using a marker-funded replacement in place of a
true strict improvement.

## 6. Independent exact computation and result

The set implementation in this edition is
[verify_two_active_independent.py](verify_two_active_independent.py). It uses frozensets for
all physical packets and pair books and explicit
matching for degree comparisons. It reconstructs
source partitions itself and uses no bit-mask
logic or graph-isomorphism quotient. Its standard
library replay command, from a writable copy of this directory, is

    python3 -I -B -S verify_two_active_independent.py

The historical set-based check on 5 December 2026 returned:

|A outside-bank sizes|Union-18 B books|Excluded at A's source|Remaining excluded at B's source|
|---|---:|---:|---:|
|4,3|2,926|1,924|1,002|
|4,4|7,160|6,128|1,032|
|5,2|2,480|2,068|412|
|5,3|7,413|6,483|930|
|5,4|13,305|12,729|576|
|6,1|2,340|2,340|0|
|6,2|7,480|7,480|0|
|6,3|13,762|13,762|0|
|7,0|2,800|2,800|0|
|7,1|7,555|7,555|0|
|7,2|15,260|15,260|0|
|Total|82,481|78,529|3,952|

No pair of books survived both independently
designated orientations. The independently
written bit implementation reached the same
zero-survivor conclusion after a different
canonical reduction; the raw set enumeration
does not rely on that reduction or its outputs.

Identities:

- Set script supplied here (SHA-256):
  6299f5ee4eeeb12b801f75baae79d18ea516131432185899eb47c87d8db766fd
- Source version before the docstring change (SHA-256):
  1b57d62172540d76e4f079ef63b42085c7f70a663056455a2c345ed11e8d1134
- The earlier calculation identified a separate script by SHA-256
  1066b3fd36bbbbcd90191885a336fbe6e15a843fe971b0d51b562066ffd5641a.
  Compare the counts and the following two data digests, not the historical script name or its running time.
- Sorted list of all 70,065 labelled B books:
  b5e10e4754e475573861a471780520905746a471c4e03994d5ed022ce7c0f29f
- Raw input and first-discharge orientation aggregate:
  8bcdff51f3ab96419e91f179b27c37b2a078d52ae324cf3590d22c7f362eb8a8

The aggregate hashes newline-separated records
r,s|A-code|B-code|orientation. Each book code is
the lexicographically sorted list of its physical
two-digit edge labels, separated by dots.
Orientation is A if A's source has no survivor,
otherwise B. The program records the convention
and exact counts in [the independent summary](two_active_independent_summary.json).

## 7. Logical conclusion

Suppose a genuine bad two-active input with
eighteen union pairs existed. Section 1 maps its
actual books, under a common physical relabelling,
to one of the 82,481 inspected inputs. For that
input the check proves that in at least one
designated orientation every candidate source
is excluded by a literal exit whose price
comparisons follow from the actual paid books.
But the standing interface supplies a real
appointed source in that orientation. Sections
2–5 show that such a real source must survive
all the necessary tests. This contradiction
proves the theorem.

No graph-realization converse, joint appointed
source, moved-marker price sign, or numerical
optimization claim enters this implication.
