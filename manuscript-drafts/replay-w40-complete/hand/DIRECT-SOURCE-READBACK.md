# Worksheet 40: the original prices in G50, G53 and G56

The three disconnected graphs in this note form part of the [ten-graph argument](PROOF.md). The numerical figures below record earlier exact integer checks, not a new run. See the [verification guide](VERIFICATION.md) for local commands and file identities.

## 1. The three archives

| Graph | File restored by `replay.py --extract` | SHA-256 |
|---|---|---|
| G50 | `exact-six-G50-complete.tgz` | `4bfc25c846f6d8ce91b80bf35d2582909b08d2936c9c6e4ea22c6b0d6627e38e` |
| G53 | `exact-six-G53-complete.tgz` | `8a2a056072b1d409ca3912aceedfd326d4fc751e1e3bb5567ab44c7eac5375f9` |
| G56 | `exact-six-G56-complete.tgz` | `95e80be01db9fc30436b5574c3e8d2c0217441b8bcf57ac8bf789d13042c4d7b` |

The respective internal manifests checked 520, 2,691 and 951 files.
The recorded results are:

| Graph and lane | Physical charts | Literal allocation words | Integer cancellations | Positive-hint RUP steps |
|---|---:|---:|---:|---:|
| G50, `G50-solepair` | 16 | 6,453 | 13,256 | 32,154 |
| G50, `G50-share4` | 42 | 1,242 | 374 | 7,554 |
| G50, `G50-share3` | 106 | 2,513 | 391 | 15,935 |
| **G50 total** | **164** | **10,208** | **14,021** | **55,643** |
| G53, `G53-sole2s0` | 32 | 6,116 | 7,649 | 26,718 |
| G53, `G53-sole4s0` | 10 | 0 | 28 | 4,375 |
| G53, `G53-split2s1` | 258 | 22,237 | 10,616 | 88,674 |
| G53, `G53-split4s3` | 210 | 5,240 | 2,770 | 53,062 |
| G53, `G53-split4s2` | 373 | 12,957 | 13,313 | 111,493 |
| **G53 total** | **883** | **46,550** | **34,376** | **284,322** |
| G56, `G56-sole3s0` | 27 | 3,008 | 2,828 | 19,615 |
| G56, `G56-split3s2` | 283 | 12,645 | 7,883 | 96,535 |
| **G56 total** | **310** | **15,653** | **10,711** | **116,150** |

For each lane, change into its directory in a clean extraction and run
`python3 -B replay-all.py N`, where `N` is its chart count in the table.
The entire output must equal its committed `replay.audit`, including the
independent geometry census printed first. The physical charts and then the counts must match; the counts alone do not establish the theorem.

## 2. Actual-payer partition: why the three archives exhaust their graphs

The three physical graphs are two detached stars with spoke counts
`5+1`, `4+2`, and `3+3`; the ninth ordinary good is isolated. Let the
two components be A and B.

An actual row cannot pay an edge in each component. If it did, summing
the two paid disjoint pairs and comparing the two alternative crossed
pairings would force a paid cross, absent from the physical graph. Thus
the two components' sets of active sponsors are disjoint. All edges
are paid by at least one actual sponsor, and at least three rows are
active by the stated hypotheses.

If each component has a shared physical edge, there are at least two
actual sponsors on each side, and the robust two-pair hand theorem applies
as checked in Section 3. Otherwise there are two possibilities.

* One component has a sole actual author D. D pays all its spokes; the
  opposite side has at least two actual authors. The genuine attained
  source is selected separately at this actual D. G53 has designated
  sole sides of sizes two or four, and G56 has a designated sole side of
  size three. These are the `sole` lanes. In G50, a sole five-star author
  has the hand exit in `G50-INLET.md`; a sole detached-pair author is the
  `solepair` lane.
* Both components have two actual authors, so all four rows are active.
  At least one component has no shared edge: its spokes split into two
  nonempty, exclusive books. Designate its larger actual book, relabelling
  physical leaves within the appropriate sets. For G53 the possible
  designated sides/book sizes are `(2,1)`, `(4,2)`, `(4,3)`; for G56 they
  are `(3,2)`. For G50 the five-star split is `4+1` or `3+2`, because the
  detached pair with two authors is necessarily shared. These are exactly
  the archived `split`/`share` lanes.

No price witness is inferred from this combinatorics. Every genuine
support book enters one of these modes, while the numerical source may
also include unrealizable books without weakening the implication.
The quotient permutations rename all physical labels and actual row
valuations together; they do not identify unequal prices or independent
sources.

## 3. Precise shared-pair dependencies and all singleton guards

The archived `SHARED-OPPOSITE-EXITS.md` refers to the original-price
`robust-two-pair-stock-capped-residual.md` hand theorem. The full text
was checked in the `foundation/` directory of the canonical archive
`exact-five-detached-four-star-and-pair-all-supports.tgz`, whose published
SHA-256 is
`0374fe754c07e769e857a11d8824539dabc4cec8b732ad5fa7d6df3fcf499d20`.
For this argument use the [local robust-stock proof](robust-two-pair-stock-capped-residual.md). The preceding digest identifies the historical source, not a file needed to run this reader.

Only this count-free handwritten dependency is reused; none of its older
padded exact-five numerical tapes is a premise of this note.

The robust theorem requires disjoint pairs P,Q; after excluding any one
row the two pairs must still have distinct actual sponsors; a Q sponsor
B must value each Q atom at least each P atom; and two other rows must
receive different P atoms, each paying both Q atoms in its recipient row.

At detached components with a shared pair on each side, each sponsor
set has size at least two and the sets are disjoint. Removing any one
row leaves one actual sponsor on each side, necessarily distinct.
If a row i funds `{p1,p2}` in one component, and q is any atom in the
other component, then

`v_i(p1)+v_i(p2) >= f_i > v_i(q)+v_i(p2)`,

so `v_i(p1)>v_i(q)`; the same calculation with the other partner gives
`v_i(p2)>v_i(q)`. All crossed pairs really are absent at that same marker.
Consequently both dominance directions required by the theorem hold,
and either bijection of the two P atoms to its two actual sponsors is
valid. No extra rank comparison, shared source or marker movement is
assumed.

The only additional G50 hand dependency appears in
`G50-SOLEPAIR-REPAIR.md`: the theorem
`shared-pair-indispensable-freeze-head-budget.md`. Its complete text was
checked inside the nested tape
`tapes/detached-four-star-and-pair-sole-pair-two-star-actors-sharing.tgz`
of the same immutable archive, and independently also occurs in its
`detached-four-star-sole-pair-three-filtered-triples.tgz` tape.
A copy of the [head-budget proof](shared-pair-indispensable-freeze-head-budget.md) is included here.

Its exact assumptions are: B actually funds Q; distinct other rows X,Y
actually fund P; the two P atoms can be matched to X,Y so that each pays
both Q atoms; and the *actual Q receipt at B* pays every literal head of
`{p} union U` for both p in P, where U is the five ordinary goods outside
P and Q. It concludes complete EFX. It needs no second Q sponsor.

In G50's `solepair` mode, B is exactly the nominated unique detached-pair
author, so Q is genuinely funded at that row. For each proposed shared
star pair P, the two proposed outside payers are kept as actual Boolean
conditions. If both pay, the preceding cold-cross comparison supplies
the entire matching premise. Thus the contrapositive is precisely:
either one proposed payer is cold on P, or at least one literal head of
one of the two six-good superpackets exceeds B's actual Q receipt. This
is exactly the additional clause in `boards.py` for cards 6 and 10.
The budget is Q, never h or the padded deficient room.

Both count-free shared-pair theorems use the previously established
two-agent retaining completion, capped three-agent eight-good theorem,
ordinary funded-stock lifting, and common-favourite funded completion.
They are original-price theorems. Their full written proofs check that
the two P marks separate in the capped division and that B pays every
actual head afterwards; they do not assume an unfounded whole-room swap.

## 4. The other G50 repair clause

Let the actual old funded outside trio T exclude the five-star centre
a and contain exactly one detached-pair mark u. Suppose its actual owner
i pays `a+x` with x outside T. Since the cross `a+u` is globally cold,
`v_i(x)>v_i(u)`. Replacing u by x gives a genuinely funded trio
`T'=(T minus {u}) union {x}` with no a and no Q mark, so every physical
pair inside T' is globally cold.

If a different outside row j pays `a+y` with y outside T', then
`B:Q`, `i:T'`, `j:{a,y}` are three disjoint genuinely funded ordinary
rooms. Their heads are cold pairs or singletons, so they form forbidden
stock. This proves the second additional clause of `G50-solepair`.
The program tests the actual old owner, the exact physical replacements,
and distinct i,j; it does not grant a true budget to a hypothetical trio.

## 5. Genuine source to each exact chart

Fix the selected actual designated row D. Its attained one-free source
has own room R of value eta, above every ordinary singleton and below
its marker, two genuinely funded ordinary continuing rooms, and bare h
at the fourth row. Write `S=R union {f}` for its old room plus spare.

Counting physical goods gives `3 <= |S| <= 5`, and each continuing room
has width two, three or four. The following restrictions are valid at
the original source and are exactly those in the chart enumeration.

1. A D-paid pair cannot lie in S: replacing R by that exact pair keeps
   D's old outgoing comparisons (D improves), gives only atomic new
   heads to the other genuinely funded rows, and yields four funds.
2. A D-paid pair cannot lie in a continuing room of width at least
   three: deleting a physical label outside that pair exposes a head
   which D's below-marker receipt cannot afford.
3. Every exact old continuing pair is paid at its actual owner; its
   real owner is retained in the generated chart.
4. The actual bare-h owner cannot pay a pair inside S. Give that pair
   to this owner and h to D. Both improve weakly, old continuing rooms
   remain unchanged, and all newly exposed heads are atomic. This
   would be a four-funded partial.
5. A three-good S with no physical paid edge safely appends to D:
   all its new heads are globally cold pairs. These charts are omitted
   for a valid explicit completion, not on price-feasibility grounds.
6. If `|S|=3`, or `|S|=4` and S is globally pair-cold, the spare is
   D's cheapest S atom. Otherwise replacing a cheaper owned atom by
   the spare strictly improves D; the newly created heads are atoms
   in the first case and cold pairs in the second. The other three
   genuine floors buy them, contradicting eta-maximality. Subset
   genericity makes the atom comparisons strict where used.

In all modes the two actual continuer widths, exact bare owner, all
possible spare positions and all physical placements are independently
regenerated by `check_geometry.py`, and compared as sets with `CARDS`.
The other clauses are actual old literal EFX; positivity and the strict
favourite; true paid/unpaid pair signs; actual funding of old continuers;
the append veto (otherwise complete); and ordinary stock/exact eligible
improvement denials. A complement triple disjoint from one pair of each
component has only globally cold pair heads, so the reserve stock clauses
are valid for any actual three distinct sponsors.

There is no source clause saying that S reaches D's marker. There is no
clause saying that an ordinary packet either reaches the marker or costs
at most eta. The three disconnected proofs require no transfer between
eta and Gamma normalizations and no change of physical payers.

## 6. Soundness of the finite check

`Forms.ge` creates the exact forty-coordinate linear form for an actual
row's subset-price comparison. A positive literal means that form is
nonnegative; its negative means it is strictly negative. Every forbidden
literal allocation word is regenerated from its physical disjoint rooms,
with every actual one-good deletion enumerated. The `stock` words use the
funded-stock lifting lemma, and `improve` words use the genuine designated
maximum over eligible partial maps, with no assumption of one remaining
spare in a comparison map.

Each integer bill checked by `kernel.validate` is a positive integer
combination of signed forty-coordinate forms which cancels to zero and
has at least one strict contribution. Hence its negation is a valid
clause at every real valuation vector. The RUP checker checks each
positive hint against existing clauses and must derive the empty clause.
Extra variables add exact linear forms, not arbitrary assertions. Thus
successful replay proves the numerical contradiction from each emitted
source, and the preceding geometry/source argument puts every actual
remaining source into one of those emitted charts.

## 7. Scope and excluded shortcuts

The three results cover G50, G53 and G56 completely within Worksheet 40's actual >=3-active positive generic marked inlet. They establish
neither the split-star leaf nor any exactly-two-active leaf. In
particular, the robust theorem was not inferred from edge count: its
four actual sponsors and every singleton guard were proved above.

Rejected shortcuts were to call S funded, to import the historical
exact-five numerical archives wholesale, or to use a bare-marker
replacement for the actual Q receipt in G50's head veto. None is used.

The [main argument](PROOF.md) joins these three exclusions to the seven connected cases using the physical ten-graph reduction.
