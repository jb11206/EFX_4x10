# Pro prompt 36 — independent audit of the exactly-two-active complement

Status: the exactly-two-active part of the coverage obligation is closed, conditional only on the task's standing genuine marked-source inlet and the specifically cited published terminal theorems. The support census and its dispatch have been independently replayed here. The existing terminal arithmetic archives were not replayed in this audit; their published theorem statements and source hypotheses were checked and are identified below. No Lean was written or run.

Reference snapshot for the published mathematical evidence:
7b1fbeac36f64213a939133eb025a614fc9facd1.
The explicit predicates are those in the prompt manifest and individual prompts 13–25 read from main on 5 December 2026.

## 1. Precise subtheorem and inlet

Let there be four labelled agents, nine physical ordinary goods I, and the physical common strict favourite h. Fix the actual simultaneous marker f_i=v_i(h), positive subset-generic ordinary additive prices, and the actual paid graph

E_i = { {x,y} subset I : v_i(x)+v_i(y) >= f_i },   E = union_i E_i.

Assume |E|=5 and exactly two nonempty personal books, at rows A and B. Assume that the marked profile is a genuine bad profile: no complete literal EFX allocation, and no true four-funded literal EFX partial. A four-funded partial is an exit through the separately proved funded-seed completion theorem; it is never simply called a complete allocation.

For each nominated active row W, use its own genuine attained one-spare source

W:U, J:P, K:Q, D:{h}, spare z,

with W's ordinary receipt eta_W=v_W(U) strictly above every ordinary singleton and strictly below f_W, the two different ordinary continuers genuinely funded at their own current markers, and all literal EFX inequalities true. UpperDesignated bounds W's utility in every eligible comparison partial, without restricting the number of free goods. Where a terminal theorem needs a secondary choice, choose, among the finite nonempty class with this physical U fixed and exactly one spare, the source maximizing the sum of the other actual receipts.

**Subtheorem.** If this market belongs to none of the explicit predicates of prompts 13–25, it yields a complete literal EFX allocation, a genuine four-funded literal EFX partial, or a contradiction to its designated maximum. Thus the exactly-two-active part of the literal prompt-36 complement is empty.

No price witness is inferred from the sign census. No actual source in one row is identified with a source independently chosen for the other row.

## 2. The exhaustive support calculation

The independent script [two_active_coverage.py](two_active_coverage.py) does not import the published census algorithm. It grows every simple five-edge graph on at most nine nonisolated vertices by adjoining one edge at each step. New endpoints can be existing vertices, one new vertex, or two new vertices. Removing the last edge of any desired graph reverses one of those operations, after discarding newly isolated vertices; induction proves exhaustive generation. Graphs are canonicalized by all permutations within invariant degree classes, with degree classes in a fixed order. The result is all 25 unlabelled physical five-edge graphs on at most nine nonisolates.

For each graph, every nonempty subset of its five edges is tested as a possible personal book by isolated/universal-vertex peeling. This is a necessary current-price threshold property: in any induced set of ordinary goods, let x have least and y greatest value in a row. If v(x)+v(y)<f, x is isolated; otherwise y is universal. Deleting an isolated or universal vertex leaves a threshold graph under the same prices. Hence every real personal book passes the deterministic peeling test. It is not necessary to infer a positive simultaneous realization for the books that pass.

For every pair of passing nonempty masks whose union is the full five-edge graph, the script quotients only simultaneous physical graph automorphisms and interchange of the two active rows. Isolates are the remaining physical goods, not deleted goods in EFX. There are exactly 80 resulting books on 13 of the 25 shapes. Full physical-author keys coincide with all 80 keys of the frozen published ledger; equal denominators alone were not used.

The ledger copy here has:

- Git blob SHA-1: 29c078cf665b213369439375e318de7d48e3b1ed.
- SHA-256: d2712ca79b7dfa68c6a0e58d5fbcc3b208cfadfc1d66d76a4999fab145912599.
- Original path: 06-four-agents-ten-goods/frontier-package/exact-five-source-integration/two-active/five-two-active-ledger.jsonl.

There is also a short structural explanation of the shape list. A triangle-free personal threshold graph is a star: if xy and uv were disjoint paid pairs, take the most expensive of their four endpoints, say x. Then xu and xv both pay along with uv, a triangle. Hence a two-active triangle-free graph is a union of two stars. Equal centres give a star. Distinct centres give the adjacent double-stars, the two detached-star shapes, the fork-tail with one common mate, and the square-plus-pendant with two common mates. The possible degree splits at five edges are exactly those in the table below.

If the global graph has a triangle H, the other two edges give only a same-centre triangle, split-leaves triangle, diamond, triangle with a two-edge attached tail, detached paw plus edge, detached triangle plus two-star, or detached triangle plus two independent edges. The last is impossible with two active rows: no personal threshold book can meet two distinct edge-bearing connected components, since the two crossed pairs would be globally absent but their values sum to the values of the two paid pairs. Three such components require three different sponsors. This gives the remaining six physical shapes.

This structural discussion is explanatory; the exact script also grows all other five-edge graphs and verifies that none carries two passing books covering the graph.

## 3. Exact disjoint dispatch

The canonical graph labels in this table are the published ledger's indexing labels. When applying a result, relabel all actual goods and all row prices consistently. Canonicalization does not change a value, marker, source, or owner.

| Published physical key | Physical shape | All books | Explicit prompts 13–25 | Prompt-36 complement |
|---|---|---:|---:|---:|
| 01 14 23 24 34 | Triangle with attached two-edge tail | 3 | 0 | 3 |
| 01 25 34 35 45 | Detached paw and edge | 1 | 0 | 1 |
| 01 26 36 46 56 | Detached four-star and edge | 1 | 0 | 1 |
| 02 03 12 13 23 | Diamond | 22 | 22 | 0 |
| 02 12 34 35 45 | Detached triangle and two-star | 1 | 0 | 1 |
| 03 14 23 24 34 | Split-leaves triangle | 7 | 7 | 0 |
| 03 15 25 34 45 | Fork-tail | 1 | 0 | 1 |
| 04 12 13 24 34 | Square plus pendant | 1 | 0 | 1 |
| 04 14 23 24 34 | Same-centre triangle | 26 | 13 | 13 |
| 04 14 25 35 45 | Balanced adjacent double-star | 2 | 0 | 2 |
| 04 15 25 35 45 | Unbalanced adjacent double-star | 3 | 3 | 0 |
| 05 15 25 35 45 | Five-spoke star | 11 | 6 | 5 |
| 05 15 26 36 46 | Detached three-star and two-star | 1 | 0 | 1 |
| **Total** | | **80** | **51** | **29** |

The counts in individual explicit predicates are:

| Prompt | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 | 21 | 22 | 23 | 24 | 25 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Books | 1 | 1 | 1 | 3 | 3 | 10 | 2 | 5 | 9 | 13 | 1 | 1 | 1 |

Here is the predicate verification.

- On a five-spoke star, the maximum personal height is at least three, since two books cover five keys. At height three the two books either meet or do not meet, exactly prompts 14 and 13. At height four the second payer has one key or at least two, exactly prompts 15 and 16. The complement is precisely height five. Its five orbits are a full author and a second author of sizes one through five.
- On a same-centre triangle, the matched books of heights three and four are exactly prompts 17 and 18. All remaining books have height five: eleven with a distinct-sponsor disjoint matching, and two without. The two no-match books were not silently put into prompts 17–18, which expressly require a genuine matching.
- On a split-leaves triangle the maximum height is three or four. Height five would make the entire non-threshold graph one personal threshold graph, impossible; height at most two cannot cover five edges. Prompts 19–20 therefore cover all seven books.
- Every diamond is in prompt 21 or 22 according as some actual row is a full payer. Those predicates do not exclude no-match books. Thus no diamond remains in this two-active complement.
- In an unbalanced adjacent double-star, the private edges at either centre must all be paid by that centre's row, and by no other row: each personal triangle-free graph is a star, and private edges on opposite sides are physically disjoint. The central edge is paid only by the larger-centre row, by both rows, or only by the smaller-centre row. These are exactly prompts 23–25. No payer status is omitted.

The other eight physical rows of the table have no explicit predicate among 13–25 and are genuine prompt-36 scope.

**Important overlap correction.** The historic “30 of 80 excluded” is not the denominator of this complement. It includes one no-match diamond book, which is already inside prompt 21. The actual complement is 29, not 30. No closure of prompts 13–25 is used in proving the complement.

## 4. The 29 complement books and their genuine exits

### 4.1 Five full-author stars

Nominate the row W paying all five keys. Let S=U union {z}. A W-paid pair inside S would replace U while keeping both genuinely funded continuers and bare h, giving four funded literal EFX rooms. So S is globally pairquiet.

Its width is at least three. Width three appends to complete EFX: every new literal head is a globally cold pair. Width five would leave two physically disjoint funded old pair rooms at different continuing rows, impossible in a star. Thus the width is four, and the continuing rooms are an actual paid pair P and an actual funded trio T. P is a star spoke and meets every global key; hence its seven-good complement L is globally pairquiet. W cofunds P. Choose the fixed-U secondary source and apply the general flexible-bank hand lemma, not its separately stated exact-eight applications.

Every inlet of that lemma is now literal: the actual P is held by its real funded owner; T is actually funded; W's eta bound applies to arbitrary eligible spare counts; the secondary choice is finite and available; and W really pays P. Reference [Flexible-bank hand theorem](../../../../manuscript-drafts/w36-reading-sources/analytical-continuation/exact-eight-flexible-bank-pair-cold-hand.md), section “General hand lemma”.

### 4.2 Thirteen full-author same-centre books

Two have no distinct-sponsor disjoint matching. The count-free common-payer theorem supplies a full payer W and an outsider-held paid pair meeting every global key; the same genuine-source width reduction enters the flexible-bank hand theorem. This is the hand argument in [INTEGRATION.md](../../../../manuscript-drafts/w36-reading-sources/frontier-package/exact-five-source-integration/INTEGRATION.md), section “Common-payer interface”.

The other eleven are exactly the theorem in [TWO-ACTIVE-H5.md](../../../../manuscript-drafts/w36-reading-sources/frontier-package/exact-five-source-integration/two-active-same-centre/TWO-ACTIVE-H5.md). Its input is precisely two active rows, same-centre graph, a distinct-sponsor matching, and a full payer W; it is not the older greater-activity theorem.

In the edge order 01,02,03,04,12, the full payer has mask 31 and the other active row has one of

4, 5, 7, 12, 13, 15, 16, 17, 19, 23, 31,

modulo actual graph automorphisms. The two unmatched masks are 1 and 3, outside these eleven.

Source entry is checked as follows. W-full makes S globally pairquiet; width three appends, and width five would need two pair-active ordinary continuers outside W, unavailable at exactly two active rows. Thus S has width four, the other active row D holds the true paid pair P, a pairless row holds the funded T, and the remaining pairless row is bare h. Both S and T contain no W-paid pair, and hence no global key. The fixed-U secondary is available from the finite source class.

The theorem independently enumerates 480 physical tuples (P,T,spare), reducing to 22 historical cards without their old greater-activity selector. Thirteen universal-bank cards use the general flexible-bank hand theorem. For the other nine, the proof removes the three explicit outside-activity clauses from the old initial database and replays the transitive final-proof dependency closure with those clauses absent. The published checked stream has 4,001 room/source words, 2,440 integer cancellations in the nine input streams, 1,744 of them used by the pruned empty-clause proofs, and 2,207 retained positive-hint RUP steps. The current audit invokes this explicitly two-active published result, not the unweakened old archive.

Its local replay command, with the documented immutable archive extracted, is:

~~~sh
python3 -B verify_h5.py path/to/exact-five-TSL-complete-actual-height5/height5-book31
~~~

### 4.3 Three immediate retained-bank triangle exits

These three exact books are:

| Physical active A book | Physical active B book |
|---|---|
| 58,67,68,78 | 45 |
| 58,67,68,78 | 34 |
| 67,68,78 | 35,45 |

A funds triangle 678 and every B-paid pair avoids that triangle. The true two-active retained-bank lemma contradicts this immediately.

For completeness, nominate A. If both ordinary continuers were pairless, counting forces two funded tripods and A's old pair; appending its spare either completes or lets the actual bare B strictly veto a pair. In the latter case, B takes that actual pair, A takes bare h, and both tripods remain: four genuine funds with all literal heads paid. Thus B is an ordinary continuer and a pairless row K holds an actual funded room T.

Every pair of T is A-cold, because it survives an old literal deletion and A's cash is below its marker. There is one genuine B-paid pair E, disjoint from T and paying all of T's old heads: use B's actual old pair if B has width two, or use its actual strict veto of an appended A pairhead if B has width three. No A-paid pair Q can be disjoint from E and T, since A:Q, B:E, K:T, D:{h} is a literal four-funded partial. If E misses A's triangle, T can contain at most one triangle vertex, leaving a triangle edge disjoint from E and T, contradiction.

This is the count-free theorem [Opposite-author pair meets every designated triangle](../../../../manuscript-drafts/w36-reading-sources/analytical-continuation/exact-eight-two-active-triangle-gate/README.md), not its old exact-eight census. It needs no greater-activity assumption.

### 4.4 Two attached-tail books with a triangle-incident opposite key

The remaining two attached-tail books are

A={58,67,68,78}, B={45,58},
or
A={67,68,78}, B={45,58}.

They are outside the preceding triangle-disjoint gate and require the separate hand proof [FIVE-TWO-ACTIVE-TAIL-HAND.md](../../../../manuscript-drafts/w36-reading-sources/frontier-package/exact-five-source-integration/two-active/FIVE-TWO-ACTIVE-TAIL-HAND.md). Its proof can be checked directly.

Nominate A. The retained genuine B bank meeting triangle 678 must be E=58. A T of size four would force B's old pair and a separate appended B veto pair to be disjoint, impossible since both B keys contain 5. Thus T is a true trio, contains exactly one k of 6,7, and avoids 5,8. If it avoided 4, the four-funded word A:8r, B:45, K:T, D:h (r the other member of {6,7}) would be legal: T's heads are B-cold as they avoid 5, and A and D paid T's old heads already. Therefore T={4,k,i}, with i one of the four physical isolates I={0,1,2,3}.

At padded width three, S={5,8,s} for an isolate s distinct from i; S cannot contain r because 8r is A-paid. B's old trio is {r,j,l}, where j,l are the other two isolates. Use the complete allocation

A:{8,r,s},  B:{5,j,l},  K:{4,k,i},  D:{h}.

B strictly improves because its true degree-two native 5 outprices r. A funds 8r and every B-room head is A-cold. B buys old T from its improved cash; all A-room heads avoid 5 and are B-cold. Pairless K,D fund and buy every ordinary pairhead.

At padded width four, S={r,j,l,s}, B's old pair is 58. No pairless row can fund any trio X contained in S: give that row X, A the paid pair 8k, B the paid pair 45, and the remaining pairless row h. These are disjoint, every X-head is globally cold, and all four fund. Consequently appending to A must elicit a genuine B veto of a trio X in S. X contains two isolates j,l; replacing its third member by 5 makes B:{5,j,l} worth more than X and hence its actual old 58. Give A:{8,r,s}, retain K:T and D:h. The same literal-head checks apply. This exhausts both source widths and both books at unchanged prices.

### 4.5 The two detached-star shapes

The unique detached four-star-plus-edge book has one row A paying all spokes, and another B paying the detached edge. A row cannot pay across edge-bearing components: the two crossed pairs would be globally cold but their sum equals the sum of two paid pairs. Thus the graph itself supplies the exact two-author hypothesis of the published proof.

The theorem [Detached four-star and edge](../../../../manuscript-drafts/w36-reading-sources/analytical-continuation/exact-five-detached-four-star-and-edge/README.md) uses the genuine A source and the retained-bank argument. With centre a, four mates M, detached paid edge E, and two isolates z,w, it forces the actual pairless funded tripod T={a,z,w}. If p is A's cheapest mate, the complete physical word is

A:M minus {p},  B:E union {p},  K:{a,z,w},  D:{h}.

A's three goods dominate every possible old U (old width two or three and a lies in T) and every B pairhead. B retains its actual E value, so pays T; the mate-only A trio is B-cold. Pairless funded rows buy all pairheads. No greater-activity proof is needed.

The unique detached three-star-plus-two-star book similarly has one actual author per component. [Detached three-star and two-star](../../../../manuscript-drafts/w36-reading-sources/analytical-continuation/exact-five-detached-three-and-two-stars/README.md) is a full original-price hand theorem at this exact two-active input. Nominate the three-star author A. The retained genuine opposite bank E and pairless T force either the actual A centre into T or T equal to A's three mates. Its three explicit physical completions cover these alternatives and padded widths three/four. In the second alternative old EFX says the deficient U truly buys every pair of the three mates, and hence every outsider pair by strict singleton domination. The proof never substitutes the marker for deficient U. No simultaneous designation or common choice of pairless continuer is used.

Optional small physical checks (not needed to make these hand proofs valid):

~~~sh
python3 -IB five-detached-41-check.py
python3 -IB verify_physical.py
~~~

### 4.6 The square-plus-pendant, fork-tail, and balanced double-star

These comprise respectively one, one, and two necessary books. All have separately published whole-source theorems at exactly two active rows; importing the old greater-activity detached or covered-family menus would be invalid.

**Square plus pendant.** [Whole two-active square-plus-pendant theorem](../../../../manuscript-drafts/w36-reading-sources/analytical-continuation/exact-five-two-active-square-plus-pendant/README.md) assumes exactly the actual fixed-price marked inlet with A paying pr,ps,pt and B paying qr,qs, and only the genuine A-designated source. The 46 necessary geometric layouts are obtained from actual retained T and bank E, not assigned numerical witnesses. Its hand cases leave the displayed source with actual K veto X. The exact tail uses true old heads, the veto, legitimate eta comparisons obtained by swapping the physical spare, and explicit complete owner words. Every terminal clause is checked by positive-integer cancellation and RUP, without an artificial funding assertion for the padded deficient room.

The two spare orbits have respectively 150 and 162 complete-word incidences, 2,360 and 4,220 exact cancellation bills, and 3,290 and 6,232 positive-hint RUP steps. Local replay after extracting square5two-whole.tgz, SHA-256 c16d373883f9eba59156cfbb1bf07d311e8621564470b177dca682e279551576:

~~~sh
sha256sum -c SHA256SUMS
python3 -IB five-square-pendant-check.py
python3 -IB five-square-proof-replay.py
~~~

**Fork-tail.** [Two-active fork-tail theorem](../../../../manuscript-drafts/w36-reading-sources/analytical-continuation/exact-five-two-active-fork-tail/README.md) treats exactly A={58,68,78}, B={34,47}. Its hand restrictions and original-price finite entrance are specialized to these two actual personal books. It takes genuine sources separately designated for A and B, not a single fictional simultaneous rack.

The final possibilities imply a pairless K1 funds 018 and 356 in the A witness, while a pairless K2 funds 356 and either 014 or 024 in the B witness. If K1 differs from K2, the word K1:018, K2:356, B:47, A:h is a genuine four-funded partial. If K1=K2, the chooser uses that one row's simultaneously true funded tripods, all 9! singleton orders, and only verified physical cancellation comparisons to choose a complete owner map. The two identities are handled separately, so the shared normalisation inlet suffices. Local replay:

~~~sh
python3 -IB fork_entrance.py
python3 -IB fork_chooser.py
~~~

**Balanced adjacent double-star.** [Both two-active balanced double-star books](../../../../manuscript-drafts/w36-reading-sources/analytical-continuation/exact-five-two-active-balanced-double-star/README.md) treats A={58,68,78}, B={37,47}, with the central key 78 optionally also at B. These are all possible books: private edges are forced to their own centre's author, and the central edge is paid by one or both, with a unique payer labelled A when needed.

The proof uses actual eta-maximal sources, genuine B-veto or K-veto cases (a second K cash is assumed only in the latter), and explicit width-three hand swaps. Its width-four exact replay closes 131 of 136 marked cells; all five survivors are shared-central-key K-veto cells. It then treats the two actual continuing pairless owners from the two designations separately. Same-owner cases enter the three genuine cash signatures and a finite 9! chooser. Different-owner cases enter 17 simultaneous physical marked cones, all closed by literal-board failure trees and exact cancellations. No equality of independently selected sources or owners is presumed.

Local replay after extracting balanced-double-star-evidence.tgz, SHA-256 122444fce8b725c4fa7b8b01f91786a1170b6738bd110a4d4598be70e491955c:

~~~sh
python3 -IB balanced_scope.py
python3 -IB balanced_replay.py
python3 -IB balanced_chooser.py
python3 -IB balanced_pair_replay.py
~~~

The fork and balanced statements require both active nominated sources at the same actual marker. That is precisely the standing “for every nominee” inlet, and all published cross-source uses retain the physical row identity.

## 5. Verification actually performed for this audit

The following command was run successfully, using only the Python standard library and no external process from the program:

~~~sh
python3 -IB pro-prompt-036/workings/two_active_coverage.py
~~~

Output is saved in [two-active-coverage-output.txt](two-active-coverage-output.txt). It verifies the 25 physical shapes, 13 shapes surviving the necessary support test, all 80 exact keys, and the disjoint 51+29 dispatch. It does not assert that every passing book has a simultaneous price realization or genuine source.

The hand proofs in sections 4.1, 4.3, 4.4, and 4.5 were checked directly for physical disjointness, funding, literal heads, and true deficient-cash comparisons. The common-payer hand argument is supplied by the root integration. For the matched same-centre H5, square, fork, and balanced cases, this audit checked the published precisely-two-active theorem statements, every needed source hypothesis, the source-to-terminal structure, and the stated local replay interface. This audit did not rerun those pre-existing terminal arithmetic archives and must not be described as having done so.

## 6. Failed or insufficient shortcuts, and next step

The initial possible shortcut “the 30 closed books are the complement” is false: one of those 30 is a diamond inside prompt 21. Correcting this overlap yields the exact 29-book complement above.

The alternative shortcut “the at-least-three-active detached menus prove the two-active detached graphs” is invalid because those menus have a different input. The separate original-price two-active hand proofs and whole-source theorems are used instead.

No triangle-disjoint theorem covers the two attached-tail books where B pays 58; they need the explicit section 4.4 hand argument.

The sign census alone proves no EFX theorem. It is used solely to prove coverage and to attach every possible real two-active input to a theorem whose actual source and price hypotheses have been justified.

**Exact next step for integration:** combine this two-active complement theorem with the independently audited at-least-three-active complement and the shared activity/cover entrance. Preserve the explicit 51/29 distinction and do not claim any of the numbered leaves 13–25 newly solved by this audit. There is no unresolved two-active residue under the stated inlet and cited terminal theorems.
