# Pro prompt 56 — whole-leaf written proof

**Conclusion.** Pro prompt 56 is closed at its stated genuine marked inlet. The proof is an exhaustive physical graph dispatch, eight direct hand exclusions, and an exact application of thirty published whole-graph exclusions to the same actual prices. No theorem about all seven-pair instances or unrestricted four-agent, ten-good EFX is claimed.

The finite graph dispatch was executed in two independent JavaScript implementations and checked again by the primary author. No Lean was written or run. The thirty older graph proofs are reused by exact citation, as the task permits; this document does not claim a fresh replay of their historical archives.

The pinned reference snapshot is **4338dc5e56544ada3b3bd8ded03838e0b2d7b6aa**. [SOURCES.md](SOURCES.md) and [source-map.json](../dispatch/source-map.json) identify every imported graph statement, its physical key, source blob, archive digest and local replay entry point. [SOURCE_AUDIT.md](SOURCE_AUDIT.md) supplies the detailed price/source and terminal interfaces. [VERIFICATION.md](VERIFICATION.md) distinguishes checks performed here from previously published replays.

## 1. Precise statement and conventions

There are four actual agents \(N\), one physical favourite good \(h\), and nine ordinary physical goods \(I\). Valuations are finite and additive. We work at the positive generic common-favourite marked profile specified in the task:

- Each ordinary atom has positive value. Ordinary subset sums in a row are distinct. The actual marker quotes have the genericity supplied by the shared inlet, in particular no ordinary pair has value exactly equal to its row's marker.
- \(f_i=v_i(\{h\})>v_i(\{g\})\) for every agent \(i\) and ordinary good \(g\).
- There is no complete literal EFX allocation.
- There is no literal EFX partial allocation in which every agent's actual receipt is at least its own \(f_i\).
- Every appointed row has the genuine attained eligible maximum and a genuine one-free source promised by the inlet. This is an actual source at this marker vector, not a padded-room hypothesis.

For a partial allocation \(X\), literal EFX means
\[
v_i(X_i)\ \ge\ v_i(X_j\setminus\{g\})
\qquad(i,j\in N,\ g\in X_j).
\tag{1}
\]
The deletion is of each actual physical good. The definition does not discard a good on account of its value. A four-funded partial additionally satisfies \(v_i(X_i)\ge f_i\) for every \(i\).

For each agent let
\[
 E_i=\bigl\{\{a,b\}\subset I:\ a\ne b,\quad
 v_i(\{a,b\})\ge f_i\bigr\},
 \qquad E=\bigcup_i E_i,\qquad G=(I,E).
\tag{2}
\]
A pair outside \(E\) is **globally cold**: its value is strictly below \(f_i\) at every row. A pair may instead be personally cold at a specified row while funded elsewhere. Genericity makes the weak funding convention in (2) agree with the strict convention of the historical certificates.

**Theorem 56.** The preceding hypotheses are inconsistent with all the following:

1. \(|E|=7\).
2. At least three of the actual \(E_i\) are nonempty.
3. \(G\) contains a triangle and has a vertex cover of size at most three.
4. \(G\) is not isomorphic, on its nine physical vertices, to either
   \[
   \{04,12,13,14,23,24,34\}
   \quad\hbox{or}\quad
   \{05,15,24,25,34,35,45\}.
   \tag{3}
   \]
   The first is the \(K_4\)-tail; the second is the fully nested adjacent \((4,2)\) graph. All unmentioned vertices are isolated.

Here `ab` denotes the ordinary pair \(\{a,b\}\), after a temporary bijective labelling \(I\longleftrightarrow\{0,\ldots,8\}\). It never identifies two physical goods. The alternative nested spelling `01 02 03 04 05 12 13` is removed by isomorphism as well.

The theorem is precisely the contradiction needed for this assigned leaf. The task's separately supplied normalization and funded-seed completion are not being reproved.

## 2. Two actual-price lemmas

### Lemma 2.1 — three differently sponsored disjoint pairs are impossible

There cannot be three pairwise disjoint ordinary pairs \(p,q,r\) and three distinct agents \(A,B,C\) such that \(p\in E_A\), \(q\in E_B\), and \(r\in E_C\).

**Proof.** Give \(p,q,r\) to \(A,B,C\), respectively, and give the actual singleton \(\{h\}\) to the fourth agent \(D\). Leave the other three ordinary goods unallocated. These four bundles are physically disjoint.

Every own receipt reaches its own marker. Every actual deletion from any rival pair leaves an ordinary singleton; every observer's value of that singleton is less than its own marker and hence at most its own funded receipt. Deletion of \(h\) from the bare favourite leaves the empty set. These checks include all possible rival heads; self comparisons follow from nonnegativity. Thus (1) holds and all four rows are funded, contrary to the inlet. \(\square\)

This proves the no-rainbow-three-matching condition from the actual profile. It does not assert matching number at most two or distinct sponsorship of an arbitrary two-pair bank.

### Lemma 2.2 — a cold crossed matching separates payers

Let \(ab\) and \(cd\) be disjoint paid pairs. If \(ac\) and \(bd\) are both globally cold, no actual agent pays both \(ab\) and \(cd\). The same holds for the alternative cross \(ad,bc\).

**Proof.** A common payer \(i\) would give
\[
 v_i(ab)+v_i(cd)\ge 2f_i
 \quad\hbox{but}\quad
 v_i(ac)+v_i(bd)<2f_i.
\]
Additivity makes these two sums equal to
\(v_i(a)+v_i(b)+v_i(c)+v_i(d)\), a contradiction. \(\square\)

Both lemmas hold at unchanged prices. They do not require the designated source or an individual-clique theorem.

## 3. Exact physical graph partition

### Lemma 3.1 — finite graph list

Up to isomorphism on nine vertices, every graph in the geometry of Theorem 56 is exactly one of:

- the thirty graphs G01–G30 in Section 5; or
- the eight graphs H1–H8 in Section 4.

No two of these thirty-eight keys are isomorphic.

**Proof and finite verification.** The complete check is [census.js](../dispatch/census.js), with its literal output [census-output.json](../dispatch/census-output.json). It does not generate valuations, select sources, impose payer masks, or assume feasibility of any graph.

Start with the edgeless graph on nine vertices. To obtain the representatives with \(k+1\) edges, add every possible missing edge to every retained \(k\)-edge representative. Remove a repeated candidate only when a complete adjacency-preserving bijection to a retained representative has been found.

This enumerates all isomorphism types by induction on \(k\). For any \((k+1)\)-edge graph, delete one edge. Its predecessor is isomorphic to a retained \(k\)-edge representative by induction. Adding the image of the deleted edge is one of the operations in the next loop. Removing an isomorphic duplicate therefore never removes its isomorphism type.

The isomorphism search enumerates injective partial vertex maps and accepts only after all nine vertices have been mapped, with every adjacency and nonadjacency preserved. Degree and colour invariants only reject impossible matches or shorten this search. The colour refinement is invariant under every relabelling at every iteration, so it cannot reject isomorphic graphs.

A triangle is detected by an edge whose endpoints have a common neighbour. The cover test checks all \(2^9=512\) vertex subsets and their actual incident edges. The two keys (3) are removed by isomorphism, rather than by comparing strings.

Finally the program verifies **set equality**, not just numerical counts: every remaining generated graph is isomorphic to exactly one of the thirty-eight displayed keys, every displayed key is in the remaining generated set, and the keys are pairwise nonisomorphic. The seven cold-cross tables below are also checked against their actual edge sets. Every number and bitmask used in this computation is an exactly represented integer.

The outputs are:

| Finite family | Number of isomorphism types |
|---|---:|
| Nine-vertex graphs with \(0,1,\ldots,7\) edges | \(1,1,2,5,11,25,63,148\) |
| Seven-edge graphs containing a triangle | 69 |
| Those with a cover of size at most three | 40 |
| Those remaining after (3) | 38 |
| Published graph keys G01–G30 | 30 |
| Additional keys H1–H8 | 8 |

An independently implemented degree-only isomorphism search, [census-independent.js](../dispatch/census-independent.js), gives the same raw family of thirty-eight. It uses a separate necessary author-mask test based on Lemma 2.2 and Lemma 2.1 and finds exactly the same thirty published keys. Its output is [census-independent-output.json](../dispatch/census-independent-output.json). This second support test is an independent audit, not a premise of the proof: the eight removals are proved by hand next.

The primary output also records an explicit nine-label bijection from each generated representative to its cited published key. Thus the physical isomorphisms used in the dispatch are inspectable. \(\square\)

The ledger's historical denominator 47 is not needed for this argument. We start from **all** graphs in the task's geometry, before imposing any feasibility, author, clique, or source filter.

## 4. Hand exclusion of the eight additional graphs

Write \(P_e=\{i:e\in E_i\}\) for the nonempty actual payer set of a paid pair \(e\).

### Seven immediate cases

For H1–H7, the following table gives three disjoint paid pairs \(e,f,g\). The last three columns give two globally cold crossed pairs for each pair of matching edges.

| Key | Entire seven-edge graph | \(e,f,g\) | Cold cross of \(e,f\) | Cold cross of \(e,g\) | Cold cross of \(f,g\) |
|---|---|---|---|---|---|
| H1 | `01 02 03 04 12 15 26` | `03,15,26` | `05,13` | `06,23` | `16,25` |
| H2 | `01 02 03 04 12 15 36` | `04,15,36` | `05,14` | `06,34` | `13,56` |
| H3 | `01 02 03 04 12 15 67` | `03,15,67` | `05,13` | `06,37` | `16,57` |
| H4 | `01 02 03 12 14 25 34` | `03,14,25` | `04,13` | `05,23` | `15,24` |
| H5 | `01 02 03 12 14 25 36` | `03,14,25` | `04,13` | `05,23` | `15,24` |
| H6 | `01 02 03 12 14 35 56` | `03,14,56` | `04,13` | `05,36` | `15,46` |
| H7 | `01 02 03 12 14 56 57` | `03,14,56` | `04,13` | `05,36` | `15,46` |

For example, the first cold cross in H1 has the same four distinct endpoints as `03` and `15`, and neither `05` nor `13` belongs to H1's displayed entire edge set. The same facts hold for every table entry.

By Lemma 2.2 the three nonempty payer sets \(P_e,P_f,P_g\) are pairwise disjoint. Selecting any agent from each gives three different actual payers of three disjoint physical pairs. Lemma 2.1 contradicts the inlet. This excludes H1–H7.

### The remaining case H8

Let
\[
E=\{01,02,03,12,14,35,45\}.
\tag{4}
\]

The three pairs \(02,14,35\) are disjoint. The crossed pairs \(05,23\) are globally cold, so
\(P_{35}\cap P_{02}=\varnothing\).
The crossed pairs \(15,34\) are globally cold, so
\(P_{35}\cap P_{14}=\varnothing\).

If some \(A\in P_{02}\) differed from some \(B\in P_{14}\), any \(C\in P_{35}\) would be distinct from both. This would contradict Lemma 2.1. Since the first two sets are nonempty, every such choice must coincide, which forces
\[
P_{02}=P_{14}=\{A\}
\tag{5}
\]
for one actual agent \(A\).

The pair \(04\) is globally cold. Consequently
\[
v_A(12)
=v_A(02)+v_A(14)-v_A(04)
>2f_A-f_A=f_A.
\tag{6}
\]
In particular \(A\in P_{12}\).

Now consider the disjoint pairs \(03,12,45\). The cold crosses \(05,34\) and \(15,24\) show, respectively, that \(P_{45}\) is disjoint from \(P_{03}\) and from \(P_{12}\). The identical no-rainbow argument forces
\[
P_{03}=P_{12}=\{B\}.
\tag{7}
\]
By (6), \(B=A\).

Thus the same actual agent \(A\) pays \(03\) and \(14\). But
\[
v_A(03)+v_A(14)=v_A(04)+v_A(13)<2f_A,
\]
because both \(04\) and \(13\) are globally cold in (4). This contradicts funding of both pairs. H8 is impossible.

This completes all eight hand exclusions, without assumptions on the number of active rows or on designated-source room widths.

## 5. The thirty precise whole-graph citations

Each row below is a previously proved **whole physical graph exclusion at the original-price inlet**. It covers all its actual payer books and all its source roles required by that theorem. It is not merely a feasible structural key, a maximum-height subcase, or an arithmetic board.

All source links are pinned to 4338dc5e56544ada3b3bd8ded03838e0b2d7b6aa. Section 6 verifies that the current profile satisfies their common actual-price hypotheses. Additional archive and source details, including caption corrections and complete local replay references, are in [SOURCES.md](SOURCES.md).

| Citation | Entire physical edge set | Minimum cover | Whole-graph source |
|---|---|---:|---|
| G01 | `06 16 26 36 45 46 56` | 2 | [Star–triangle](upstream-3e3011201ceb23aee40de66bf2a7fa0ffb6d6ab9.md#complete-original-physical-startriangle-graph) |
| G02 | `01 02 03 04 05 12 16` | 2 | [Adjacent centres, one common leaf, private sides (3,1)](upstream-fb803b0241ebec63a45bbb5551206d9350ed79ef.md) |
| G03 | `05 12 15 25 34 35 45` | 3 | [Bowtie with centre pendant](upstream-e5b38ce5425dac55348efd105005fd2713ff3186.md) |
| G04 | `03 16 26 36 45 46 56` | 3 | [Triangle with two-leaf tail](upstream-e5b38ce5425dac55348efd105005fd2713ff3186.md) |
| G05 | `01 27 37 47 56 57 67` | 3 | [Detached five-spoke triangle](upstream-5bcdfeaddc5f61691f5983d26399103d29ff4963.md#four-more-whole-scopes-at-the-same-original-price-inlet) |
| G06 | `03 04 13 14 23 24 34` | 2 | [Adjacent centres with three common leaves](upstream-d818673d8fa1addec263064fcd82acbb0e98a2c4.md) |
| G07 | `01 02 03 04 12 13 15` | 2 | [Adjacent centres with two common leaves](upstream-5d7c95982150389b2b52ebfa77263a10ed9c9e03.md) |
| G08 | `02 04 13 14 23 24 34` | 3 | [Square core](upstream-747b05cd66ec3a66b02e9361622b4b927a261220.md) |
| G09 | `03 15 24 25 34 35 45` | 3 | [Diamond with wing and centre pendants](upstream-a5b2c809f353abe8f1f7f7691f94bcf598872dab.md) |
| G10 | `01 15 24 25 34 35 45` | 3 | [Diamond with a two-edge tail](upstream-5bcdfeaddc5f61691f5983d26399103d29ff4963.md#twelfth-whole-graph-and-pure-star-height-three) |
| G11 | `01 26 35 36 45 46 56` | 3 | [Detached-centre graph](upstream-5bcdfeaddc5f61691f5983d26399103d29ff4963.md) |
| G12 | `27 37 48 58 67 68 78` | 2 | [Adjacent centres, one common leaf, balanced private sides](upstream-1e426e23adae1a85c30b9de0d20f2cf73f081c7a.md) |
| G13 | `05 15 23 24 34 35 45` | 3 | [Low-corner pendant diamond](upstream-5bcdfeaddc5f61691f5983d26399103d29ff4963.md#seventeenth-whole-graph-low-corner-pendant-diamond) |
| G14 | `04 12 15 25 34 35 45` | 3 | [Bowtie with peripheral pendant](upstream-5884a74b56aa78a7097f2efaa8711ba950d44e59.md) |
| G15 | `05 12 14 25 34 35 45` | 3 | [Square and triangle sharing a side, with pendant](upstream-bdc907a9d723bc8926f7a689c52a3b490ce64962.md#triangle-and-square-sharing-a-side-with-a-pendant) |
| G16 | `03 16 26 35 45 46 56` | 3 | [Left pendant](upstream-5bcdfeaddc5f61691f5983d26399103d29ff4963.md#two-more-complete-original-price-graphs) |
| G17 | `05 15 26 34 36 46 56` | 3 | [Unique-triangle root contact](upstream-bdc907a9d723bc8926f7a689c52a3b490ce64962.md#unique-triangle-root-contact) |
| G18 | `01 02 15 25 34 35 45` | 3 | [Square–triangle root](upstream-5bcdfeaddc5f61691f5983d26399103d29ff4963.md#four-more-whole-scopes-at-the-same-original-price-inlet) |
| G19 | `02 16 23 36 45 46 56` | 3 | [Long-tail triangle](upstream-5bcdfeaddc5f61691f5983d26399103d29ff4963.md#long-tail-triangle-and-one-stage-of-the-star) |
| G20 | `02 12 37 47 56 57 67` | 3 | [Path plus same-centre triangle](upstream-5bcdfeaddc5f61691f5983d26399103d29ff4963.md#four-more-whole-scopes-at-the-same-original-price-inlet) |
| G21 | `06 16 26 34 35 45 56` | 3 | [Triangle joined to a star by a bridge](upstream-5884a74b56aa78a7097f2efaa8711ba950d44e59.md) |
| G22 | `01 02 12 37 47 57 67` | 3 | [Triangle plus a four-spoke star](upstream-5bcdfeaddc5f61691f5983d26399103d29ff4963.md#complete-original-price-pure-star-and-triangle-plus-four-spoke-star) |
| G23 | `01 02 13 14 23 24 34` | 3 | [Five-vertex two-triangle fan](upstream-71b6a535973c15454505f64ee126d1d60826f7dd.md) |
| G24 | `02 13 24 25 34 35 45` | 3 | [Diamond with two pendants](upstream-e5b38ce5425dac55348efd105005fd2713ff3186.md) |
| G25 | `02 14 15 23 34 35 45` | 3 | [Connected tail](upstream-5bcdfeaddc5f61691f5983d26399103d29ff4963.md) |
| G26 | `02 12 35 36 45 46 56` | 3 | [Path plus diamond](upstream-5bcdfeaddc5f61691f5983d26399103d29ff4963.md#four-more-whole-scopes-at-the-same-original-price-inlet) |
| G27 | `03 13 14 24 25 35 45` | 3 | [Square-side pendant of shared-edge square–triangle](upstream-5884a74b56aa78a7097f2efaa8711ba950d44e59.md) |
| G28 | `04 14 25 35 36 46 56` | 3 | [Paw bridged to a wedge](upstream-5bcdfeaddc5f61691f5983d26399103d29ff4963.md#eleventh-whole-original-price-graph) |
| G29 | `05 15 23 26 36 45 46` | 3 | [Paw bridged to star-three](upstream-5bcdfeaddc5f61691f5983d26399103d29ff4963.md#two-more-complete-original-price-graphs) |
| G30 | `03 13 23 47 56 57 67` | 3 | [Detached paw and three-spoke star](upstream-5bcdfeaddc5f61691f5983d26399103d29ff4963.md#eighth-whole-graph-and-pure-star-height-two) |

For G01 the cited result is the **final** “Complete original physical star–triangle graph” join, which covers heights two through seven and includes the actual-source corrections. Its earlier height-seven paragraph is not the invoked theorem. For G14, G24 and G27, the corrected actual edge keys in the recovered original-price source govern; the stale inner captions do not.

Only five of these graphs have minimum cover two; the other twenty-five have minimum cover three. Both subfamilies belong to the assigned leaf.

## 6. Matching every source hypothesis at the actual marker

The current selected profile is itself a legitimate input profile to an original-price theorem. The word “original” in those theorems names the input of the theorem; it does not require the profile to precede the programme's normalization. Set the input marker of each cited theorem to the current \(f_i=v_i(h)\) and retain every ordinary price.

The matching is as follows.

| Imported hypothesis or source gate | Why it holds here |
|---|---|
| Four labelled rows, nine ordinary physical goods and one physical favourite | Exactly the task's model. |
| Positive subset-generic ordinary additive values and generic marker quotes | The standing selected inlet. |
| Strict common favourite | \(f_i>v_i(g)\) for all ordinary atoms by Section 1. |
| At least three actual pair-active rows | The assigned leaf; activation is defined by the actual \(E_i\), not a structural proxy. |
| No complete literal EFX and no actual four-funded literal partial | The genuine obstruction hypotheses in Section 1. |
| Exact physical edge set | Lemma 3.1 and the explicit isomorphisms; each table entry has exactly seven edges. |
| Actual threshold row graphs | Each \(E_i\) is defined by the additive threshold (2), at the current marker. |
| No rainbow three-matching | Lemma 2.1, with physical bundles and all heads checked. |
| No individual paid \(K_4\), if used in a support census | The elementary aggregate argument below. |
| Actual attained designated maximum and one-free representative | Supplied by the standing inlet at this very marker; the published actual-source theorem also has precisely this original-price domain. |
| Local secondary choice among eligible sources | Taken within the finite admissible source family of the one appointed row, with an invariant ordinary/own-receipt and label-order rule (or the cited source's separate invariance proof), and with that choice's physical owner map retained. No simultaneous choice of unrelated witnesses is asserted. |
| Guarded one-row interval, if used internally | The genuine lowering and cold-floor lemmas in SOURCE_AUDIT.md; the cold-pair alternative is retained. There is no extra upper-marker or padded-room premise. |
| A stock or improved-source terminal used by a certificate | The literal bare-\(h\) repair and attained-maximality implication in SOURCE_AUDIT.md. |

For the clique row of this table, suppose \(G\) contained a \(K_4\). Its six clique edges leave only one further edge. If the extra edge meets the clique it is exactly the excluded \(K_4\)-tail; if it is disjoint, the graph is \(K_4\sqcup K_2\) plus isolates and has minimum cover \(3+1=4\). Both are outside Theorem 56. Thus \(G\), and therefore each actual subgraph \(E_i\), is \(K_4\)-free. No separate no-\(K_4\) portfolio is needed.

For the source row, the source theorem is [actual attained eta](foundation-designated-eta-complete.md). Its input is any actual strict common marker above every ordinary atom with positive subset-generic data and the genuine no-complete/no-funded obstruction. Its designated maximum is over all eligible partials, not only over the one-free witnesses. The source selected for one appointed row remains that row's actual source; a different row may have a different witness and different continuing owners.

For a physical isomorphism \(\phi:I\to\{0,\ldots,8\}\), transport values by
\[
\widetilde v_i(S)=v_i\!\left(\phi^{-1}(S)\right),
\qquad \widetilde v_i(h)=f_i.
\]
Transport each actual room, spare, and head by the same bijection. This preserves additivity, all inequalities, every payer flag, EFX, funding, one-free status, and attainment. It therefore matches the theorem's displayed graph spelling without changing any mathematical input.

The older proofs' internal one-row moves do not become new hypotheses of this application. Where a proof uses a same-label placement, its safe threshold is above both the actual attained maximum and all personally cold pair prices. The exact packet guard has the cold-pair alternative; it does not assert that the current marker is immediately above eta or that the old room plus the spare funds its original marker. SOURCE_AUDIT.md proves these facts and explains the terminal implication. The final joins in G01, G02, G07, G08 and G12 explicitly include their documented causal source/height orders. No seven-to-eight successor theorem is invoked by this dispatch.

This checks the source, price, author and physical-label requirements of all thirty invoked whole-graph statements.

## 7. Conclusion of the proof

Assume a profile satisfies the hypotheses of Theorem 56. Lemma 3.1 places its physical graph in the disjoint list of thirty-eight types.

If its type is H1–H8, Section 4 gives a contradiction directly at the current prices.

Otherwise its type is G01–G30. Relabel the physical ordinary goods by the bijection from Lemma 3.1 and apply the corresponding whole-graph theorem in Section 5. Every required input is supplied or proved in Section 6. That theorem contradicts the simultaneous absence of complete literal EFX and a genuine four-funded literal partial.

Both alternatives are impossible. This proves Theorem 56 for every input in its stated leaf. \(\square\)

There is no residual graph, activity regime, payer book, marker-transfer requirement, or source role left within Pro prompt 56. The excluded K4-tail and nested adjacent graph, exactly-two-active inputs, and graphs with no three-good cover remain assigned to their own prompts. The logical use of the shared normalization and funded-seed results is exactly the one specified by the task inlet.

## 8. Local replay of the new finite part

From the root of this worksheet reader, with a local JavaScript runtime:

```sh
node dispatch/census.js
node dispatch/census-independent.js
```

The first command checks the complete physical partition and the hand table and prints all thirty explicit bijections. The second supplies an independently implemented cross-check with a weaker necessary author-mask condition. Their saved exact outputs are included beside the scripts. Neither command calls a solver, a network service, GitHub Actions, or Lean.

The retained numerical roles and their source identities are listed in SOURCES.md. This reading projection does not establish a fresh replay. Their previously published successful replays are the cited evidence reused here, not newly claimed runs. The finite source-to-terminal argument is written in SOURCE_AUDIT.md so an arithmetic contradiction is not being mistaken for a missing source theorem.
