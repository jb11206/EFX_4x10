# Pro 087: exact support census and physical-source narrowing

**Status: a partial original-leaf exclusion, not a proof of the whole worksheet.**
The computation proves that both personal paid-pair families must contain
two disjoint pairs, and reduces the original leaf to 513 indexed necessary
support books. It retains 39,431 labelled source/spare candidates across
their two independently designated orientations. A remaining book is not
asserted to have any genuine prices, attainable source or EFX obstruction.

Everything below is at the one original marked profile. No price is
perturbed, relowered or identified with another row's price. Relabellings
index entire physical inputs; they do not identify two goods or combine
incompatible actual sources.

## 1. Exact input and upstream results

There are four actual rows, nine distinct ordinary goods I, and the separate
strict common favourite h. Write f_i=v_i(h). The assigned positive generic
inlet has neither complete literal EFX nor a literal EFX partial funding
all four rows. Exactly two rows A,B have nonempty ordinary paid-pair graphs
E_A,E_B; the other rows are inactive. The union has eleven edges, contains
a triangle, and has minimum physical vertex cover three.

For each active nominee independently the real attained source supplies

    nominee:U, other active:V, actual inactive K:T, other inactive D:{h}; g free.

The rooms and g partition I; U has actual value eta strictly above every
ordinary singleton and strictly below its own favourite price. V and T
genuinely fund their owners, and all old literal heads are bought. The
attained maximum excludes every eligible improvement, with no restriction
to the same rooms, owners or spare. The fact that the other active row
continues, and that the padded widths (S=U+g,V,T) are (3,3,3), (3,2,4),
(4,2,3), is proved in the audited original Pro087 draft, Lemmas 1--3.

The following original-price results are reused. Blob identifiers refer to the
historical source texts, not the reader pages linked here:

* [Original no-row-paid K4](../../replay-original-no-k4-hand/README.md),
  README blob `100977b6a2674f40a173e0f9b26545f56d8e1d80`, with
  [case licences](../../../frontier-package/original-no-k4/CASE-LICENCES.md),
  blob `184476ed7d0743a96ac1026c851f0284255cfcc7`.
* [Actual per-row cap ten](../../replay-shared-cap-ten/HAND-LICENCE.md),
  blob `3648395c964632832704a032b8c816ab33af4337`.

Both concern the original positive generic bad profile with its genuine
attained sources. No-K4 precedes cap ten and does not assume three active
rows. They are previously checked hand-plus-exact results, not new Lean
claims. Their assumptions are supplied by the assigned inlet. They are
not asserted for arbitrary valuations or a newly moved marker.

## 2. Exhaustive signed-support generation

At an active row choose its two largest ordinary goods p,q with p dearer.
Their pair is paid. A paid pair avoiding them would, by monotone
replacement, make their four physical labels a paid K4. Thus every paid
edge meets {p,q}. The q-neighbours outside {p,q} are also p-neighbours.
Consequently every personal graph has exactly the form

    pq, pD, qD, pL,

where D,L are disjoint subsets of the other seven goods. If d=|D| and
s=|L|, its size is 1+2d+s, with d+s<=7 and 1+2d+s<=10.
Conversely the generator includes every such labelled graph; it need not
assert price or source feasibility. There are exactly 111,207 distinct
nonempty labelled graphs in this family.

For a signed pair of active books, choose the first by decreasing
(edge count,d,s), swapping the two actual active row names when necessary.
Its count is at least six, since a union of eleven cannot come from two
books of size at most five. A simultaneous physical relabelling puts this
first graph in the generator's fixed p=0,q=1,D,L representative. The
second graph runs over every distinct labelled possibility of size no
larger than the first. Only union size eleven and minimum cover three are
kept. Every resulting union is checked to have a triangle.

The canonical signature is exact, not a heuristic collision test. Each
physical vertex is first classified by the triple of its degrees in A,
B and A-intersection-B. Every signed graph isomorphism preserves these
classes. The code sorts the classes and tries all permutations within
each; taking the lexicographically least pair of edge masks therefore
identifies exactly the signed isomorphism classes. When both row types
agree it also allows interchanging the two active row names.

`catalogue.py` finds 3,119 signed support books. Of these, 1 has both
personal families pairwise intersecting, 542 have exactly one such
family, and 2,576 have disjoint edges in each personal family. The support
file uses these canonical indices, beginning at zero. No diagnostic
source-width label is used to delete a support.

## 3. Soundness of the structural value comparisons

The base source checker uses only the actual paid/cold pair signs and
the following sufficient rules for v_r(X)>=v_r(Y). Common physical goods
are cancelled first.

1. The empty Y is bought by nonnegativity.
2. An injection from Y into X whose matched vertices all have strictly
   larger degree in E_r proves the comparison. A strictly larger degree
   forces strictly larger value: if one value were no larger, replacing
   it by the other would include its neighbour set and prevent the
   asserted degree inequality.
3. A paid pair contained in X buys any ordinary singleton or any cold
   pair Y, using X>=f_r and Y<f_r.
4. For X of size three and Y of size two, a paid pair in X buys one
   singleton of Y, and X's remaining atom can buy the other by the
   strict-degree comparison.

These are only sufficient tests. A failed test means that the comparison
has not been certified; it never supplies its reverse. Every nontrivial
successful test is strict when X and Y differ at the positive inlet.
This also licences the later rejection of a source when a physical old
head is certified strictly more valuable than its old receipt.

## 4. The base finite source proof

For the nominee A, S=U+g and T are A-independent. If V has size three it
is A-independent too, since every pair is an old deletion head. If V is
a pair it is actually B-paid and meets every A-paid triangle, by the
audited retained-bank lemma. These necessary predicates are applied to
all three labelled width patterns; the (3,2,4) pattern is not omitted.

At width |S|=3, appending g exposes only pair heads. Inactive K,D cannot
reject them from funded receipts, so B actually rejects some E in S.
It satisfies v_B(E)>v_B(V)>=f_B and buys the old T-heads. No A-paid pair
can avoid both E and T, or the physical word

    A:that pair, B:E, K:T, D:h

would be four-funded literal EFX. E must also meet every A triangle.
The code considers every possible such E existentially; it does not
assert that every candidate is the real veto.

The following two physical exits are used whenever T is a tripod.

**Two reserves.** Take disjoint paid pairs e at A and f at B, both
avoiding T. Require that B:f buys every T-head, either because that head
is B-cold or by a sufficient comparison from section 3. Then
(A:e,B:f,K:T,D:h) is four-funded. A buys T-heads from its funded floor,
since T is A-independent. K,D are inactive and funded, so buy every
pair head; all newly exposed pair-room heads are singletons and h's
only head is empty.

**A complete three-triple word.** Let b be B's actual funded basis,
either V or a true veto E, with its T-head guards. Partition I minus T
into triples X,Y. Require that X contains an A-paid pair, that B:Y buys
b, and that each active receipt buys the other triple's non-cold pair
heads by the sufficient tests. Then
(A:X,B:Y,K:T,D:h) is complete literal EFX. Both active owners fund;
their cold rival heads are therefore affordable. A buys T-heads by
A-independence; B buys them by its preserved basis. The inactive rows
buy all pair heads. The code tests every physical partition X,Y.

At |S|=4, a B-veto is an actual triple X in S with value greater than
old V. It must escape both the complete-word test with basis X and the
A-paid-pair exit outside X and T. If none can escape, B cannot veto any
S-head. Therefore old B:V buys every S-triple and its pair subsets. A
bare-D veto X would give (A:h,B:V,K:T,D:X), four-funded with all literal
heads checked by the old guards, A-independence and inactivity. Thus
the real veto must be at K. Its triple X must escape both the two-reserve
test retaining K:X and the word with old B:V and an A-paid pair outside
V and X. All possible literal heads X are considered.

If an orientation has no surviving placement, its genuine designated
source is impossible. A support must survive separately in both
orientations; no source owners or rooms are identified on reversal.
This base test leaves 649 books and excludes all 543 books with at
least one pairwise-intersecting personal family. The other exclusions
are proper both-repeating subcases, not the entire both-repeating case.

## 5. The count-free retaining and shared-bank refinements

The [Pro122 original-price complete proof](../../replay-w122-complete/README.md),
blob `7ed27e90dadf9513ef505aeeec6a060ee373a2b3`, proves the following
count-free facts in sections 3 and 4. Neither its sixteen-edge counting
argument nor a maximum-height choice is used here.

**Width (3,2,4) is impossible.** Apply positive two-agent retaining EFX
completion to the five actual goods U,V,g, keeping K:T and D:h. A and B
retain their original floors above every own singleton. Both new rooms
therefore have at least two goods and have widths two and three. Their
internal EFX is retained; their old T-head guards are retained; K,D
buy every new head because those heads have at most two goods. The full
word is complete literal EFX. This alone reduces 649 books to 523.

**A shared actual old bank.** If the physical pair V is paid by both
A and B, minimal physical demand at the actual budgets proves

    A(T)<=eta_A<f_A, B(T)<f_B, D(T)<f_D.

The argument uses A's actual eligible maximum and, for B, the lowered
demand budget min(B(V),B(T)); it never replaces B's actual old receipt
by an arbitrary funded budget. The surviving widths are (4,2,3).
S and T are globally pair-cold. There is an actual K-funded strict veto
H=S minus x, with K(H)>K(T). No pair matching with different active
sponsors lies inside V+S or inside V+T+x. In particular every x-to-T
pair is globally cold. Every displayed reserve retains the actual
inactive owner of its actual T or H.

The shared-bank refinements proved in this continuation further give:

* g is A-cheapest in S: replacing a cheaper old atom by g would improve
  eta while all new heads remain globally cold pairs.
* K(U)<f_K, so the real veto complement x differs from g. If K(U)
  funded, any paid g-to-T edge together with shared V and K:U would
  give a forbidden funded word. Thus T+g would be globally pair-cold.
  Appending g to K either completes or gives an A/B/D-veto triple whose
  physical recut uses K:U and shared V, again impossible.
* Consequently A(g)<=A(x) and globally cold x-to-T imply all g-to-T
  pairs are A-cold.
* A buys every head of T+g from eta. For a pair N in T, otherwise
  A(g+N)>eta and hence A(x+N)>=A(g+N)>eta. The physical word
  (A:x+N,B:V,K:H,D:h) improves the actual eligible maximum. Its new
  ordinary heads are globally cold, A buys H even whole because
  A(H)<=A(U), and A still buys V's singletons by its atom floor.
  The remaining head T is bought by the escrow bound.

The scripts enumerate the actual spare g in S and every allowed x
existentially. They reject only contradictions certified by the strict
comparisons in section 3 or the displayed pair signs. They also test
every old A/B literal head at U,V,T. At width |S|=3, g is A-cheapest
for the simpler reason that a replacement at A's old pair exposes only
singleton heads to the funded peers. These tests leave 517 books.

## 6. Count-free cross-edge reciprocity

Use only the pre-count arguments in sections 6.1--6.2 and 7.2 of
[Pro122 COMPLETE-PROOF.md](../../replay-w122-complete/README.md),
blob `7ed27e90dadf9513ef505aeeec6a060ee373a2b3`.

At width (3,3,3), every A-paid S-to-V edge is B-paid. To see the
original-price mechanism, let A's old pair be {p,c}, with pq paid and
q in V. Then A(q)>A(c)>=A(g). Replacing q in B's actual old tripod
by c or g would preserve B's funded bill if B valued that replacement
at least q, while making every changed head cheaper at A. The paired
A:pq recut would four-fund. Hence B(q) exceeds both B(c),B(g).
The real B-veto pair in S contains p, and replacing its other atom
by q makes pq B-paid. The actual spare has no A-neighbour in V:
otherwise A-cheapest g would make the excluded leftover x incident
as well. The code enforces both statements at each actual g.

At a private-bank (4,2,3) source, any real B-veto triple H in S forces
the same cross-edge reciprocity. For A-paid pq, p in H and q in V,
write V={q,q'} and H={p,y,z}. Since V is A-cold, A(q')<A(p).
If B(y+z)>=B(q), the word

    A:{p,q}, B:{q',y,z}, K:T, D:h

four-funds: B retains its old bill; A buys every new B-head using the
actual cold pairs in S and A(q')<A(p); inactive rows buy pair heads.
Thus B(q)>B(y+z), and pq is dearer than the actual B-veto H, hence
B-paid. Therefore an A-only S-to-V edge rules out every B-veto.
The real K-veto must then survive the already licensed K-veto branch
of section 4. This further reduces 517 to 513 books.

## 7. Exact saved residual and local replay

The scripts use only Python's standard library, finite set enumeration,
integer edge/room masks and the explicitly proved sufficient comparisons.
There is no floating-point arithmetic, search solver, proof assistant,
workflow dispatch, or trusted externally produced list of case outcomes.

From a directory containing this bundle, run:

```sh
python3 -IB replay.py
```

The driver copies the scripts into a fresh local temporary directory,
regenerates all supports and all intermediate source lists, checks the
complete summary and the saved compact output hashes, and removes the
large regenerated intermediate files. The expected last line is:

```text
PASS supports 3119 -> 649 -> 523 -> 517 -> 513; actual-source-spare candidates 39431
```

The compact catalogue contains all 3,119 signed books, encoded by bit
positions in the explicitly printed lexicographic list of 36 physical
pairs. `remaining-sources.json.gz` contains exactly the final 513
catalogue indices and both independent nominated-source lists. A source
row is [U,V,T,g,shared-voucher-x-mask,forced-K-veto-x-mask]. Room masks
use bit k for physical good k, 0<=k<=8. U,V,T and the actual spare g
partition those nine goods; h remains separate and bare. The source
roles are (nominee:U, other active:V, actual inactive K:T, other inactive
D:h). The nominee's original room is U, not its padded S=U+g.

The two lists do not assert common inactive owners or compatible source
prices. They are necessary possibilities for each real source separately.
Every remaining shared-bank source records its allowed physical veto
complements for that particular spare. Zero masks in the optional
columns mean that no corresponding refinement is asserted.

For readable physical labels of one remaining index, use:

```sh
python3 -IB read_residual.py 188
```

Run the same command without an index to list all remaining indices.
`SUMMARY.json` records the exact output digests and counts. Final source
counts are 5,747 at width (3,3,3), 24,372 at a private (4,2,3) bank,
and 9,312 at a shared (4,2,3) bank.

**Remaining mathematical gap.** Prove that none of these 513 support
books can have its actual nominated sources at one original profile,
or give complete/four-funded physical recuts or eligible improvements
for every surviving real source. The enumeration does not supply that
last proof. No whole Pro087 or unrestricted four-agent theorem is
claimed by this bundle.
