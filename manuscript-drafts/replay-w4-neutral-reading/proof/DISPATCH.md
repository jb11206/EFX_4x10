# Worksheet 4 — deterministic source and case dispatch

This note proves the logical partition and deterministic choice of marked witnesses. It does not prove any terminal implication.

## 1. Source assumptions actually used

Keep one positive, finite, additive, subset-generic marked valuation profile fixed. Let `h` be its common strict favourite and let `I` be the nine physical ordinary goods. For each row `i`, put `f_i = v_i(h)` and

\[
E_i=\{\{x,y\}\subseteq I:x\ne y,\ v_i(x)+v_i(y)\ge f_i\},\qquad E=\bigcup_iE_i.
\]

All edges, labels, and payers below refer to these same prices. In particular, a singleton ordinary good costs strictly less than every observer's own `f_i`.

The standing source promise is that, for each nominated row `W`, a real attained one-free literal-EFX source exists with physical rooms

\[
W:U,\quad J:P,\quad K:Q,\quad B:\{h\},\quad \text{unassigned }z,
\]

where the four rows are distinct, `U,P,Q,{z}` partition `I`, both ordinary keepers are genuinely funded, and

\[
\max_{x\in I}v_W(x)<v_W(U)=\eta_W<f_W.
\]

The eligible upper bound is a bound over all the promised eligible partial allocations, not just a made-up family of fixed-width sources. We also use that a complete literal-EFX allocation and a genuinely four-funded literal-EFX partial are both forbidden at the obstruction. The latter is the separately justified exit from Worksheet 2.

It follows immediately that `|U|>=2` and `|P|,|Q|>=2`, and because there is exactly one free good,

\[
|U|+|P|+|Q|=8.\tag{1}
\]

## 2. Deterministic selection requires no simultaneous witness theorem

Fix the original orders of the four row labels and nine physical ordinary-good labels. For a five-star, let

\[
d=\max_i |E_i|,
\]

and choose `W` to be the least labelled row attaining `d`. The finite set of physical owner maps gives a finite nonempty set of genuine attained one-free sources for this one `W`.

A concrete deterministic convention is:

1. Among old physical rooms `U` occurring in those attained sources, choose the lexicographically least `U`.
2. Among attained one-free sources with this physical `U` fixed, choose the lexicographically least owner word, including the free-good label.

The rank-spare fixed-bank terminal proved in [the activity and sponsor module](ACTIVITY_AND_SPONSORS.md) needs no secondary maximum, so none is required for this proof. If a later terminal proof specifically uses a separately proved secondary maximisation convention, insert that maximisation before the last lexicographic tie break, and evaluate P/N only after it. For example, one can maximize the actual sum `sum_{i != W} v_i(A_i)` within this fixed-`U` family. If an additional bank or role is held fixed in the corresponding comparison, a maximum over the larger fixed-`U` family is also a maximum over that subfamily. All competitors must actually remain in the stated eligible family. No objective is transported to a differently marked profile.

The physical source selected after these rules is selected once, before testing the paired/no-old-pair predicate. No joint compatibility between separately nominated rows is asserted or needed. In particular, an allocation for another nominee cannot supply the continuing owner or spare for this chosen source.

The proof of existence of these choices is only finiteness: there are at most `5^10` owner words if the fifth symbol is unassigned, and the eligible subset is nonempty by the standing source promise. The maximum of a real-valued objective on a finite nonempty set is attained.

## 3. Literal-head lemmas for the chosen source

Write `S=U union {z}`.

### 3.1 No W-paid pair in S

If a physical pair `e subset S` belonged to `E_W`, replace `W:U` by `W:e`, retaining `J:P`, `K:Q`, and `B:{h}` and leaving the unused ordinary goods unassigned. `W` improves from `eta_W` to at least `f_W`, so all its old comparisons with retained rooms remain valid. Every other row has an unchanged genuinely funded receipt, hence pays the singleton heads of the new physical pair. All unchanged comparisons retain their original literal-EFX justification. This is a four-funded literal-EFX partial, contradiction.

### 3.2 No B-paid pair in S

If `e subset S` belonged to `E_B`, assign

\[
W:\{h\},\quad B:e,\quad J:P,\quad K:Q.
\]

`W` improves from `eta_W` to `f_W`; `B` improves from `f_B` to `v_B(e)>=f_B`; the keepers retain their rooms. New heads are an empty head of `{h}` and singleton heads of `e`, affordable to every genuinely funded recipient. The old heads of `P,Q` were already affordable to `W` at `eta_W` and to `B` at `f_B`. Thus all four actual rows are funded and literal EFX holds, contradiction. This is a legitimate bare-holder swap precisely because the old holder's physical room was exactly `{h}`.

### 3.3 Pairquiet three-set append

Suppose `|S|=3` and no pair in `S` belongs to `E`. Append `z` to `W`. Its own receipt increases, so its comparisons with the unchanged rooms persist. Each head of its new tripod is an actual pair in `S`, which costs less than every other observer's `f_i`. Those observers retain receipts at least `f_i`. These are all possible new comparisons, and all ten goods have been assigned. Hence append gives complete literal EFX.

These arguments test deletion of each actual physical good, rather than only positively valued heads. Their use of positivity is limited to the standing strict atom/favourite and source conditions; ordinary nonnegativity is enough for own-bundle monotonicity.

## 4. Exhaustive five-star continuing widths

Assume the actual aggregate graph is a five-spoke star with centre `c`.

Two distinct size-two keeper rooms are impossible: every funded physical pair contains `c`, while `P` and `Q` are disjoint.

If neither keeper is a pair, (1) forces `|P|=|Q|=3` and `|U|=2`. This is exactly the no-old-pair case `N`.

If one keeper is a pair, call it `P`; then `c in P`, the other keeper has size at least three, and (1) gives precisely two numerical possibilities:

\[
(|U|,|P|,|Q|)=(2,2,4)\quad\text{or}\quad(3,2,3).
\]

The first possibility cannot remain at a bad source. Its `S` is a three-set outside `P`, hence contains no `c`; every pair in `S` is globally cold because the aggregate graph is a star. Lemma 3.3 gives a complete literal-EFX allocation. Therefore the only surviving paired case `P` has an old funded pair, the other keeper a tripod, and `W` a tripod.

This supplies the missing justification for excluding a funded pair plus a funded quartet. It uses the complete-EFX obstruction, not merely cardinality.

Consequently, at the one selected actual source, exactly one of the predicates holds:

- `P`: the ordinary keepers include a funded physical pair; widths are `(3,2,3)` up to the keeper order.
- `N`: both ordinary keepers are funded tripods; widths are `(2,3,3)`.

The two predicates cannot overlap or leave a surviving star source uncovered. There is no assertion that all possible attained sources for the same `W` have the same predicate.

### 4.1 A pure star cannot have a full payer at this source

The fixed-bank terminal from [the activity and sponsor module](ACTIVITY_AND_SPONSORS.md) yields a useful additional exclusion with no graph enumeration. Suppose `E=E_W` is a nonempty pure star and nominate the actual full payer `W`. Lemma 3.1 makes every pair of `S=U union {z}` globally cold. Since the continuing rooms have size at least two, `3<=|S|<=5`. Width three appends by Lemma 3.3. At width five the two keepers would hold disjoint funded pairs; both would have to contain the star centre, impossible. Therefore `|S|=4` and the old source has keeper widths two and three. Let `P` be the actual paid pair. The full payer `W` funds `P`, as does its actual keeper `J`. The star centre lies in `P`, so all pairs in the seven-good complement `I\P` are globally cold. The source is now exactly the rank-spare fixed-bank inlet: `W` and `J` fund `P`, `W` has the attained deficient trio, the other keeper has a genuinely funded trio, and the fourth row holds `h` bare. That written terminal gives a contradiction.

Thus in a five-star `d<=4`. Since four rows jointly cover five actual edges, `d>=2`; if exactly two rows are active, the union bound further gives `d>=3`. Therefore the surviving star heights are precisely among `2,3,4` for at least three active rows, and among `3,4` for two active rows. This exclusion removes height five directly at the actual source, rather than assuming that a historical full-author scope happens to apply.

## 5. Optional marked refinements of N

For a five-star, four rows jointly sign five edges, so `d>=2`. If the chosen source is `N`, Lemma 3.3 and the badness assumption imply that `S` contains `c` and a paid spoke. By Lemmas 3.1 and 3.2 neither `W` nor the actual bare holder `B` pays any pair of `S`.

For every non-centre ordinary good `x` (including an isolated vertex), choose a different paid mate `m` for which `cm in E_W`; this is possible because `d>=2`. The non-centre pair `xm` is globally cold, whereas `cm` is paid at `W`. Subtracting `v_W(m)` gives

\[
v_W(c)>v_W(x).
\]

Any improving swap of the free good into `W`'s old pair preserves all literal EFX comparisons: `W`'s receipt increases and new heads are ordinary singletons. If the new receipt reaches `f_W`, it yields four funds; if it stays below `f_W`, it contradicts the designated upper maximum. Thus the free good is a least-valued good of `S` at `W`. Since `c` is strictly dearer than every non-centre ordinary good, `c` belongs to the old pair `U`; the free good is one of the two non-centre goods of `S`. These goods need not both be incident to a paid spoke.

Failure of append must be a strict veto of a new head of `S` by another row. The vetoing row's old receipt is at least its `f_i`, so that head is a paid edge. Lemmas 3.1 and 3.2 exclude the nominee and bare holder, so it is an actual continuing row `J` or `K` that vetoes a physical spoke. Choose the least `(row, deleted-good)` among all genuine strict vetoes to obtain a deterministic captor and head. This selection leaves the source, prices, and continuing owners fixed.

Further price restrictions in a terminal star proof, such as whether the old bank is cold at `W`, require their own checked argument. They do not follow solely from the P/N source partition.

## 6. Disjoint exact-five predicates

Let `Phi_13,...,Phi_35` be the actual printed leaf predicates, with the source convention above whenever the predicate refers to a source. Include all their stated gates, including genuine matching and any complement of previously certified exact keys. Let

\[
\Phi_{36}=\{q=5\}\setminus\bigcup_{j=13}^{35}\Phi_j.
\]

This is the literal complement assigned by Worksheet 36. It contains every input at the stated five-edge source that satisfies none of the predicates of Worksheets 13–35. Nothing is declared empty merely because no worksheet names it.

The explicit predicates are pairwise disjoint:

- The exactly-two-active and at-least-three-active sectors are disjoint.
- At two active rows, the five-star, same-centre triangle with two leaves, split-leaves triangle, diamond, and unbalanced adjacent double-star are different physical graph types. Their degree multisets are respectively `(5,1,1,1,1,1)`, `(4,2,2,1,1)`, `(3,3,2,1,1)`, `(3,3,2,2)`, and `(4,2,1,1,1,1)`, with isolates padded to nine vertices.
- In a two-active five-star, `d` is 3 or 4 by Section 4.1. Height 3 splits by disjoint versus intersecting actual books (Worksheets 13/14). Height 4 splits by whether the other active row signs one or at least two spokes (15/16); choose the least-labelled maximum-height row if both rows have height four. These predicates exhaust the surviving two-active star.
- The same-centre and split-leaves triangle cards split by exact height 3 versus 4 (17/18 and 19/20). Extra matching gates are retained; omitted heights or gates go to 36.
- The two-active diamond is split by existence versus nonexistence of an actual full payer (21/22).
- In the triangle-free unbalanced adjacent double-star, the actual larger-side and smaller-side row names are unambiguous. A row paying the smaller private edge cannot pay any larger private edge, because those two edges are physically disjoint and a triangle-free additive row cannot fund disjoint edges. With exactly two active rows, all three larger private edges must therefore be paid only by the other row, while the smaller private edge has only the first row. The centre edge has a nonempty payer set among those two: larger only, both, or smaller only, exactly Worksheets 23/24/25.
- At at least three active rows, the star cards split by exact height 2, 3, or 4 and the one-source P/N predicate (26--31). Section 4.1 excludes height five, and the union bound excludes height one. These six predicates exhaust the surviving at-least-three-active star.
- The remaining explicit at-least-three-active cards are diamonds, so they do not meet a star card. They split by actual activity count 3 versus 4 and zero versus one indispensable row, with all their no-full/matched/certified-key gates retained (32--35). All other diamond scopes go to 36.

Here a row is indispensable for two-payer disjoint matching if every actual distinct-sponsor disjoint matching uses it. Once one such matching exists, there are at most two indispensable rows: every indispensable row must belong to the sponsor set of this one matching. No-indispensable and one-indispensable are consequently unambiguous, source-independent author predicates at the fixed marker.

Thus exactly one of 13--36 is assigned to any actual five-pair input surviving the earlier common inlet. This is coverage, not a claim that every assigned leaf is solved.

## 7. Counts six through sixteen

Assume the root proof supplies `a in {2,3,4}`, the star bound `q<=8`, the two-cover bound `q<=15`, and the actual-source triangle-free bound `q<=14`. Set `tau(E)` to the exact minimum cardinality of a physical vertex cover. The tests use finite subsets of the same nine goods.

For `6<=q<=14`, first use activity `a=2` versus `a>=3`, then triangle-free versus triangle-bearing. For a triangle-free graph use star versus nonstar, omitting stars only when `q>8`. For a triangle-bearing graph, `tau>=2`, and exactly one of `tau=2`, `tau=3`, and `tau>=4` holds.

For `q=15`, the actual-source triangle-free exclusion removes the triangle-free alternatives for both activity classes. For `q=16`, it does so again and the two-cover edge bound additionally removes `tau=2` for both activity classes. These are exclusions under the same inlet; no activity-specific coverage result is silently promoted.

| Count | Cards | Refinement |
|---:|---|---|
| 6 | 37--46 | Two activity classes; star/nonstar triangle-free; triangle covers 2, 3, >=4. |
| 7 | 47--57 | Same base split; the at-least-three-active covered triangle sector has the refinement below. |
| 8 | 58--67 | Same as six. |
| 9 | 68--75 | No star; each activity class has triangle-free nonstar or triangle cover 2, 3, >=4. |
| 10 | 76--83 | Same as nine. |
| 11 | 84--91 | Same as nine. |
| 12 | 92--99 | Same as nine. |
| 13 | 100--107 | Same as nine. |
| 14 | 108--115 | Same as nine. |
| 15 | 116--121 | Triangle-bearing only; each activity class has cover 2, 3, >=4. |
| 16 | 122--128 | Triangle-bearing only; each activity class has cover 3 or >=4, and the >=3-active cover-three class is refined into four cards. |

### Seven's named types

The K4-tail has canonical edge set `04 12 13 14 23 24 34`, contains a triangle, and has minimum cover three: its K4 requires three, and `{2,3,4}` covers the tail too. The nested adjacent graph `05 15 24 25 34 35 45` contains triangle `245` and has minimum cover two, witnessed by `{4,5}`. They are not isomorphic, already because their nonisolated-vertex counts differ (five versus six). Consequently the named type 54, named type 55, and every other triangle-bearing graph with a cover of at most three (56) are disjoint and exhaustive in that sector. Worksheet 57 handles cover at least four.

### Sixteen's actual marked rosters

The word "bank" here must not be interpreted as a monetary receipt of price zero. In the linked mixed ledger, fix a physical cover `C={a,b,c}`, an actual mixed native pair `ax` at its real row with `x outside C`, and `L=I\(C union {x})`. Positive-bank means both b-to-L and c-to-L *paid-spoke sets* are nonempty. A zero lower bank means one of those spoke sets is empty. All prices in the standing profile remain positive.

A safe disjoint convention, explicitly permitted by cards 124--127, is recognition priority on actual marked rosters. Let `A`, `P`, and `Z` mean respectively that there exists a physical marked roster satisfying the documented all-core, mixed-positive, or mixed-zero scope predicate, including its actual source/price gates. These are predicates on the one fixed profile; they are not proof-success predicates and are not assertions that every roster is admissible. The label choices, covers, native pairs, and physical source maps range over finite sets.

These are the **full category** predicates printed on those cards. In particular, mixed-positive includes both anchored and unanchored orientations, and mixed-zero includes every genuine sponsor and rank subcase. Do not add the extra hypotheses of an already closed terminal subcase to a whole category's admission test. An actual source/price gate is included here only when it is part of that category's genuine documented inlet, not merely convenient for one proposed proof. Missing admission is sent to 127; an open terminal subcase within an admitted category stays in its assigned card. Route by

\[
124:A;\qquad125:\neg A\land P;\qquad126:\neg A\land\neg P\land Z;\qquad127:\neg A\land\neg P\land\neg Z.
\]

Within the first true recognised class, select the lexicographically least actual admissible roster, using the previously fixed physical orders. This does not require that a profile have only one cover or only one orientation, nor that a roster from one nominal branch also satisfy another branch's hypotheses. The displayed Boolean cases are pairwise disjoint and their union is the whole >=3-active exact-16 triangle three-cover sector. Missing genuine admission premises automatically send the profile to 127 rather than licensing an old terminal proof.

This convention proves the logical dispatch only. Whether a recognised category's terminal proof is complete, and whether the residual 127 is empty, belong to those cards. Worksheet 4 does not acquire their terminal tasks by defining this partition.

## 8. Scope of the dispatch

The [scope register](../case-scopes.json) identifies each numbered inlet. Rows 13–36, 54–56 and 124–127 are the relevant scope labels here. The original witness selection and source predicates are proved or specified in §§1–7 above, not inferred from the number of labels.

The Worksheet 4 result is assembled in [SOLUTION.md](../SOLUTION.md), using the complete [activity/sponsor](ACTIVITY_AND_SPONSORS.md) and [geometry](GEOMETRY.md) modules. In particular the general sponsor conclusion must be stated with its correct quantifier: existence somewhere in the graph of a genuinely distinct-sponsored disjoint matching when a nonstar graph has disjoint edges. A contradiction to the absence of a global matching does not by itself prove distinct sponsors for every arbitrarily preselected disjoint pair. In the triangle-free sector the stronger fixed-pair statement does hold, because one row cannot fund two disjoint edges.
