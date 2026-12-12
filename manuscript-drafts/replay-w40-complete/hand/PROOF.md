# Worksheet 40: six pairs, at least three active rows, triangle-free nonstar

The proof uses written reductions and finite certificate checks. [The evidence guide](VERIFICATION.md) distinguishes the original checks from the archive files supplied here.

## Theorem and scope

At the genuine selected positive/generic common-favourite bad profile specified below, it is impossible to have exactly six funded ordinary physical pairs, at least three actual pair-active rows, a triangle-free physical graph, and a graph that is not a star.

This closes this leaf by an exhaustive written reduction to ten already proved physical graph exclusions, with their actual payer and source hypotheses checked. It does not assert the entire six-pair case or the unrestricted four-agent, ten-good theorem.

There are four labelled agents $N$, nine distinct ordinary goods $I$, and the actual common favourite $h$. Values are additive. Write $w_i(g)=v_i(g)$ for $g\in I$ and $f_i=v_i(h)$, so
$$
0<w_i(g)<f_i.
$$
The ordinary data are subset-generic. If the chosen inlet only states ordinary genericity, the fully marked strict genericity used by exact comparison tapes is supplied by the book-preserving finite perturbation proved in [SOURCE-LEMMAS.md, section E](SOURCE-LEMMAS.md#e-a-graph-preserving-one-row-selection). That argument retains every actual row's payer book; it does not presume a nearby marker has the same payers.

A physical ordinary pair $e$ is paid by $i$ if $w_i(e)\ge f_i$. Put
$$
E_i=\{e\in \tbinom I2:w_i(e)\ge f_i\},\qquad
E=\bigcup_{i\in N}E_i.
$$
An agent is active precisely when $E_i\ne\varnothing$. Every count below is a count of distinct physical pairs, not of authors, sources or certificates.

The badness assumptions are absence of complete literal EFX and absence of a literal EFX partial with all four receipts funded at their own $f_i$. Literal EFX means
$$
v_i(A_i)\ \ge\ v_i(A_j\setminus\{g\})
\quad\text{for every }i\ne j\text{ and every actual }g\in A_j.
$$
No deletion is omitted because a good has zero value. The positive inlet is used for strict comparisons; the underlying set operations retain all physical labels.

The shared inlet supplies, for **each actually nominated row $d$**, its eligible maximum $\eta_d$, strictly between its largest ordinary singleton and $f_d$, and an actual one-free attaining source
$$
d:R,\qquad c:P,\qquad e:T,\qquad b:\{h\},
$$
where $R$ is ordinary with value $\eta_d$, the two actual continuing rooms $P,T$ fund their owners, and exactly one ordinary good is free. Here “eligible maximum” is an upper bound over **all** literal EFX partials with $d$ ordinary and the other three agents funded, not only over one-free witnesses. Its attainment by a one-free source is an additional property. We use the [common source theorem of Worksheet 3](../../replay-w3-complete/W3.tar.xz); proving that interface from a completely arbitrary counterexample is outside this leaf.

The following proof preserves the actual prices for the structural argument. Internal marker changes in two cited terminal proofs have explicit safe-lowering licences, described in section 6.

## 1. A row's native belongs to every pair it pays

Fix a row $i$ and an ordinary good $n_i$ of greatest $i$-value. Suppose $xy\in E_i$ and $n_i\notin\{x,y\}$. Since $w_i(n_i)\ge w_i(x),w_i(y)$, both
$$
w_i(n_i)+w_i(x)\ge w_i(y)+w_i(x)\ge f_i,\qquad
w_i(n_i)+w_i(y)\ge f_i .
$$
Thus $xy,n_ix,n_iy$ form a physical triangle in $E$, a contradiction. Therefore every edge of $E_i$ contains $n_i$. Every nonempty actual payer book is a star.

Consequently the actual sponsor sets of two disjoint physical paid edges are disjoint. This is stronger than merely finding two convenient sponsor labels.

## 2. The physical matching number is exactly two

A triangle-free pairwise-intersecting nonempty family of edges is a star: choose two distinct edges $xa,xb$; any edge not containing $x$ would have to be $ab$, creating a triangle. (If there is only one edge it is already a star.) Since $E$ is not a star it contains two disjoint edges. Their sponsors are distinct by section 1.

If $E$ contained three disjoint edges, choose any actual sponsor of each. Section 1 makes these sponsors distinct. Give those three agents their respective paid pairs and give the fourth agent bare $h$. This is a physical partial allocation. Every receipt is funded. Every deletion head of a pair is a single actual ordinary good, which costs every observer strictly less than its marker and hence no more than its funded receipt; the only head of bare $h$ is empty. These are all literal heads. We obtain a forbidden all-four-funded EFX partial.

Hence the physical matching number is exactly two. In particular the census's real disjoint two-sponsor condition and absence of a three-sponsor rainbow hold at the original prices, without an additional payer assumption.

## 3. At six edges the graph is bipartite and has a two-good cover

A nonbipartite graph contains an odd cycle. Triangle-freeness excludes a 3-cycle, and six edges exclude cycles of length seven or more. So the only possibility is a 5-cycle $C$, using five of the six edges. Its remaining edge cannot be a chord of $C$, since every chord of a 5-cycle creates a triangle. If it joins a cycle vertex to an outside vertex, it and two disjoint edges of the four-vertex path left after deleting that cycle vertex form a matching of size three. If both endpoints lie outside the cycle, take it and any size-two matching of $C$. Both cases contradict section 2. Thus $G$ is bipartite.

For completeness, the required matching-cover fact has the following elementary proof. In a bipartition $L,R$, fix a maximum matching $M$. Starting at unmatched vertices of $L$, follow alternating paths using nonmatching edges from $L$ to $R$ and matching edges back. Let $Z$ be the reachable vertices. No unmatched $R$-vertex is reachable, since an alternating path to it would augment $M$. Then
$$
(L\setminus Z)\cup(R\cap Z)
$$
covers every edge: if an $L$-endpoint is reachable, its $R$-endpoint is reachable too, by the alternating traversal, including the matching-edge case. Each edge of $M$ contributes exactly one vertex to this cover; unmatched vertices contribute none. Thus the cover has $|M|=2$ vertices. The nonstar hypothesis prevents a cover of size one.

This proves the precise physical cover needed by the six-pair catalogue, independently of every global no-three-cover result.

## 4. Exhaustive hand classification

Take a two-good cover $\{u,v\}$. Every remaining edge joins one of these goods to a good outside the cover, except possibly $uv$. Retain all isolated goods as physical labels.

If $uv\notin E$, let $a,b$ count private neighbours of $u,v$, and let $c$ count common neighbours. Interchange the cover labels to arrange $a\le b$. Then
$$
a+b+2c=6,\qquad a+c>0,\quad b+c>0.
$$
For $c=0$, both $a,b$ are positive, and the possibilities are $(a,b)=(1,5),(2,4),(3,3)$.
For $c=1$, they are $(0,4),(1,3),(2,2)$.
For $c=2$, they are $(0,2),(1,1)$.
For $c=3$, the sole possibility is $(0,0)$.

If $uv\in E$, a common neighbour would create a triangle. Let $a,b$ be the two private-leaf counts. Then $a+b=5$, and neither can vanish, since otherwise all edges share a single vertex. Up to interchanging $u,v$, they are $(1,4)$ or $(2,3)$. The former is already the nonadjacent-cover case $(0,4,1)$, using the degree-one end of the short arm and the degree-five centre as a different cover.

These cases give exactly the following ten physical types. The displayed keys are those in the supplied census, not new price identifications.

| Key | Physical edge set | Cover description |
|---|---|---|
| G05 | $03,04,13,14,23,24$ | nonadjacent $(a,b,c)=(0,0,3)$ |
| G17 | $04,15,24,25,34,35$ | nonadjacent $(1,1,2)$ |
| G20 | $05,15,23,24,35,45$ | nonadjacent $(0,2,2)$ |
| G37 | $04,16,26,36,45,56$ | nonadjacent $(1,3,1)$ |
| G38 | $05,15,26,36,45,46$ | nonadjacent $(2,2,1)$ |
| G39 | $05,15,26,36,46,56$ | adjacent $(a,b)=(2,3)$ |
| G40 | $05,16,26,36,46,56$ | adjacent $(1,4)$, also nonadjacent $(0,4,1)$ |
| G50 | $01,27,37,47,57,67$ | nonadjacent $(1,5,0)$ |
| G53 | $02,12,37,47,57,67$ | nonadjacent $(2,4,0)$ |
| G56 | $03,13,23,47,57,67$ | nonadjacent $(3,3,0)$ |

All omitted ordinary labels are distinct isolates; no good is deleted or merged by this notation. A physical relabelling carries each entire row of prices, each complete actual payer book and each source allocation with it.

## 5. Why the combinatorial catalogue applies

Each actual $E_i$ is a star, hence a threshold graph and individually contains no $K_4$. The union is exactly the displayed six keys. At least three actual books are nonempty by the leaf's hypothesis. Section 2 gives a genuine distinct-sponsor two-matching and excludes every three-sponsor matching. Section 3 supplies a physical two-cover, stronger than the catalogue's cover-at-most-three premise.

Thus every real source in this leaf enters the actual payer-support census; no numerical witness is inferred from a merely possible book. Section 4 independently exhausts the graph names, so the leaf reduction does not depend on trusting a graph-count total.


## 6. The actual source and price licences

The structural dispatch must be joined to the genuine allocative inlet. Merely quoting “25 shapes checked” would not do so. The relevant source facts are proved in full in [SOURCE-LEMMAS.md](SOURCE-LEMMAS.md); their applications here are as follows.

**No ordinary three-room stock.** Three disjoint ordinary receipts that fund three distinct recipients and are mutually literal EFX would give a four-funded partial. The proof is a finite minimum-size argument: if the missing agent on bare $h$ vetoes, replace one old room by that agent's most valuable literal head, retaining the other two rooms. The replacement is still funded and mutually EFX and uses one fewer physical good. At a minimum, the missing agent cannot veto. This proves the no-stock premise used in the archived words; it does not rely on an unverified whole-room swap.

**Actual widths and pair refunds.** In every attained source, $R,P,T$ each have at least two goods and their sizes sum to eight. If $S=R\cup\{x\}$ for the real spare $x$, the widths $(|S|,|P|,|T|)$, up to interchanging the two real continuing roles, are exactly
$$
(3,2,4),\quad (3,3,3),\quad (4,2,3),\quad (5,2,2).
$$
An actual $d$-paid pair cannot lie in $S$, and an actual pair paid by the bare holder cannot lie in $S$: either gives an explicitly checked four-funded pair replacement. A $d$-paid pair cannot lie in any old continuing room of width at least three, since it survives a literal deletion of some other good and would already be bought by $\eta_d<f_d$. These are actual source restrictions, not a claim that every graph supports a price witness.

If $|S|=3$ and its pairs are globally cold, appending the spare completes EFX. The deficient row's receipt need not become funded. If $|S|=3$, or $|S|=4$ with globally cold pairs, the highest literal $d$-head of $S$ is at most $\eta_d$, by a genuine eligible improvement argument. In particular the free atom is the cheapest atom of $S$ at $d$ in the generic source. The written proofs of all these recuts check every new literal head.

**Finite source priorities.** If a terminal proof needs a secondary maximum while keeping the exact designated packet fixed, choose it among the finite family of genuine one-free sources attaining that packet. All original funding and EFX conditions remain part of the feasible set. A priority on a named continuing receipt, or on the sum of other receipts in positive marker units, can therefore be imposed when the archived proof calls for it. This does not impose simultaneous custody on two independently nominated sources. The G05, G17, G37, G38 and G39 reciprocal joins explicitly retain the possible relative physical embeddings of their separately attained witnesses.

**Conditional quiet-source lemmas.** The archived quiet-pair and native arguments are used only after identifying an actual funded old pair, its actual co-sponsor(s), the actual other continuing room, and the required cold complement. In a triangle-free graph a row paying a pair is cold on every disjoint pair. Thus a genuinely shared old pair has exactly the individual disjoint-pair coldness required by those arguments. The notes in the exact archives prove the further whole-room and native consequences at that source; a bare favourite is not substituted for a wider funded receipt. The actual value of a continuing room is kept whenever it is the observer's budget.

**Safe movement of one marker.** Some G39 and G40 limbs lower one real marker. This is not an application of an upper-$\Gamma$ or lower-$\eta$ equivalence that has not been proved. Sections B–E of SOURCE-LEMMAS prove the precise permitted move.

For a designated row $d$, ordinary three-room eta-stock means either $d$ receives more than $\eta_d$ with two other genuinely funded owners, or $d$ is absent and all three owners are genuinely funded. A minimum-size argument, allowing the missing agent to replace a room by its most valuable actual head, rules out both forms. It follows that lowering only $f_d$ to any $t$ with
$$
\eta_d<t\le f_d
$$
preserves absence of complete EFX and four-funded partials. The difficult case of a mounted favourite yields forbidden eta-stock among its three ordinary observers; simply shrinking that mounted room to bare $h$ would not be a valid argument.

At either bad profile an eligible source for $d$ cannot mount $h$ with a companion, since the corresponding deletion would also fund $d$. With $h$ absent or bare, the entire $d$-eligible family is independent of its own marker value. Hence the same $\eta_d$, exact designated packet and fixed-packet secondary can be preserved.

For G40 put $Q_d=\max_{e\notin E}w_d(e)$ and $L_d=\max(\eta_d,Q_d)$. A marker in the finite gap immediately above $L_d$ leaves the physical graph unchanged and makes $d$-funding equivalent to ordinary value $>L_d$. It may add $d$ as a payer of an already global key. G40 handles each such addition by the independent earlier height or explicit successor proof; it never assumes the old individual book survives. G39 has its separately justified analogous same-shape moves and one explicitly inherited seven-key source panel. That panel is a single proved successor with actual inherited inequalities, not an appeal to a theorem for all seven-key instances. None of these moves identifies another row's independently selected source with the old source.

## 7. The ten reused graph exclusions and their exhaustive roles

We now apply the **whole graph results**, including their completed joins. The words “maximum two”, “maximum three” and so on refer to the largest actual cardinality $\max_i|E_i|$. Because six keys cannot be covered by four books of size at most one, this maximum is at least two. The personal-star result of section 1 bounds it by the displayed graph's maximum degree.

The archived results are specified by immutable archive digests and internal source documents in [VERIFICATION.md](VERIFICATION.md). The following table explains the actual role partitions and the price/source conditions used; no favourable role is added as a hypothesis.

| Graph | Complete role partition used by the cited exclusion | Actual source join |
|---|---|---|
| G05 | A largest book is a three-spoke anchor, a two-spoke anchor, or the two-spoke book centred on a shared leaf. | Of the 29 full-anchor sources, 28 are disposed of before the reciprocal. The final physical frame has one actual short-payer leaf and eight possible embeddings of a separately attained full-anchor source. The quiet 5+2+2 and 4+3+2 inequalities use its real paid pairs and real observers. The two height-two roles are independently covered. |
| G17 | Maximum three is a full anchor. At maximum two the book is centred on a shared leaf, or at an anchor with two shared spokes, or with its private spoke and one shared spoke. | These are exactly its four physical role orbits. The full-anchor proof first checks its base sources, then uses two hand reciprocal leaves and 54 exact leaves covering the remaining four source frames. It does not assume a common continuing owner in the two sources. |
| G20 | Maximum two, three or four. Maximum four is the degree-four centre's entire book. At maximum three there are exactly the two possible mixtures of private and shared spokes at that centre. | The real opposite two-book reciprocal is proved before it is imposed as an exclusion in either height-three limb. The maximum-two and maximum-four proofs are independent; the height-three reciprocal uses only prior maximum-two exits in its explicitly stricter inputs and is proved before the two height-three limbs impose the missing-opposite-book condition. All budgets are original receipts; the expanded deficient room has no funding premise. |
| G37 | Maximum two, three or four; the maximum-three centre has two possible actual three-books. | The maximum-two and maximum-three branches precede full height four. The last full-height join keeps the two actual named source positions and all compatible relative native/source placements on the same price vector. Its 32 combined charts are not obtained by identifying their continuing owners. |
| G38 | Maximum three is a full anchor. At maximum two the book consists of two private spokes, a private and the shared spoke, or the two edges centred at the shared leaf. | The sole nonnumeric full-anchor frame is handled by the real reciprocal native argument after the other 198 full-anchor frames have been checked. All four role families use the genuine designated source and actual shared-old-pair bounds. |
| G39 | Maximum two, three or four. At maximum three first take a pure private three-book on the larger centre if one exists; otherwise take a full book on the smaller centre if one exists; otherwise the mixed three-book is forced. | The pure larger-centre limb uses the independently completed maximum-four proof only after a licensed own-marker change. Its final inherited seven-key panel is checked with its actual extra sole payer and source inequalities. The other height-three limbs impose their missing-book predicates only after this ordered dispatch. |
| G40 | Maximum two or five, or maximum three/four with a pure private or mixed book at the degree-five centre. | The acyclic order is max-five and max-two; pure-four and pure-three; mixed-four; mixed-three. The pure-three exceptional cross-height source uses its separate raw successor. Mixed-three has the complete earlier mixed-four result for both possible newly paid keys. All 524 physical one-key successor entries are independently checked in each of its three source tables. |
| G50 | A five-spoke star and a detached edge. Every actual row's book lies in one component. | The whole proof includes the sole large-star author hand exit and all remaining actual payer modes. Its shared-bank and retained-pair bounds are applied at the true disjoint components and the actual one-free source. |
| G53 | Detached stars with four and two spokes. Every actual row's book lies in one component. | The both-shared hand case and five remaining actual author/source modes cover the graph. Each source uses its true designated maximum and retains the actual prices of both continuing rooms. |
| G56 | Two detached three-spoke stars. Every actual row's book lies in one component. | The both-shared hand exit, single-author branch and 2+2 author split exhaust the actual supports. The separate components give the genuine disjoint sponsorship used by each reserve argument. |

For the last three rows, confinement of a real payer to one component follows directly from section 1. With at least three active rows, the numbers of actual payers in the two edge-bearing components have positive sum three or four; the component proofs partition those actual assignments, including their cofunding cases. No two-active result is used to dispose of this three-or-four-active leaf.

**Where the external hypotheses are discharged.** Positivity, genericity, strict common favourite, original badness and the per-row attained eligible maxima are the shared hypotheses. Absence of ordinary three-room stock follows from section 6. The actual three-or-four-active condition is the leaf assumption. Individual threshold/no-$K_4$ requirements follow from section 1; a real disjoint two-sponsor matching and absence of a rainbow three-matching follow from section 2; the needed physical cover follows from section 3. Each source priority is a finite selection within the actual eligible family. All source-specific quiet, coauthor, native, rank or reciprocal conditions occur inside the exhaustive role proofs, with their own physical recuts; none is silently imposed on the initial leaf.

Thus every bad input under consideration satisfies the inlet of the whole exclusion for its unique physical graph type.

## 8. Exact evidence: why it proves exclusion rather than sampling

The conclusion uses the ten graph theorems with written source joins and exact certificates. It does not infer a theorem from numerical success rates or from the mere count of graph names.

For each graph, the actual role and its actual one-free source are mapped by a physical relabelling to a canonical chart generated by the package. Every good remains a separate label, and each actual owner is carried along. The support generators use necessary threshold/native and source consequences; a surviving support is not asserted to possess a real price witness. Finite rank or role branches cover the true comparison alternatives. Hand residuals either produce a literal exit or derive a separately attained source whose possible physical embeddings are all included in the next independent stage. In particular no pair of witnesses is joined by assuming an unproved identity of continuing owners.

For a chart, signed comparison forms are integer coefficient vectors in the forty real singleton prices. A positive literal asserts a weak nonnegative comparison and its negative asserts the strict complementary comparison. Source clauses express only the admitted actual price signs, original literal EFX, real peer funding, actual designated maximality and the individually proved conditional source lemmas.

A physical allocation word is decoded as disjoint sets of the ten labelled goods. The routines enumerate actual deletions from each rival set. Complete words are denied by noComplete; funded ordinary triples are denied by section 6's no-stock lemma; designated improvement words are denied by the true eligible maximum; eta-stock words have the licence proved in SOURCE-LEMMAS. Inequalities omitted by a shortcut are covered by the actual paid floor, singleton bound, subset monotonicity or proved native comparison, not by treating a wide receipt as bare $h$.

The arithmetic checker verifies positive integer combinations whose signed coefficient vectors sum to zero and which contain at least one strict term. Such simultaneous comparisons are impossible, so their negations are valid clauses. The Boolean checker verifies each positive-hint reverse-unit-propagation inference and requires a final empty clause. These are exact integer and finite Boolean checks; no floating-point solver or exploratory model is trusted.

Consequently a real bad source would satisfy the regenerated input clauses, while its completed hand/exact branch proves them inconsistent. The written source-to-chart and branch joins are therefore indispensable alongside arithmetic replay. The source review checked those joins and their real price assumptions, not only the final proof bytes.

## 9. Original checks and the reading edition

The structural proof was independently read, and its eleven cover descriptions were checked to give precisely ten distinct isomorphism types. Their exact physical keys agree with the triangle-free matching-two entries in the 63-row census. This computation checks labels and exhaustiveness bookkeeping; sections 1–4 are the written proof.

The original review of 5 December 2026 checked all ten complete graph archives against their recorded SHA-256 values. All included manifests were checked before running the original standard-library replay entries. The complete G05, G17, G20, G37, G38, G39, G40, G50, G53 and G56 packages passed their stated exact replay and source-domain checks. G40's separate successor-map comparison also passed. The [local verification guide](VERIFICATION.md) supplies the commands and archive hashes for this edition. For G40 it distinguishes the original file from the supplied mathematical archive.

The new no-stock, eta-stock, safe-lowering, fixed-designated-source preservation and elementary frame lemmas were independently checked as written mathematics. This is a checked written proof by exact citation and exhaustive source dispatch, with Python exact replay of the reused certificates. It is not an end-to-end Lean formalisation.

## 10. Conclusion and exact residual

Suppose an input of Worksheet 40 existed. Sections 1–5 put its **actual** physical graph and actual payer books in one of the ten rows of the table. Section 6 supplies precisely the actual no-stock and source licences used there. Section 7 applies that graph's completed exclusion, whose source-to-terminal implication and exact evidence are explained in section 8. This is a contradiction.

Therefore **every input in Worksheet 40 is excluded under the stated shared inlet. There is no residual subcase within this leaf.** In the programme's contradiction argument, the available exits are a complete literal EFX allocation or a true four-funded literal EFX partial; completion of the latter is the [four-funded theorem of Worksheet 2](../../replay-w2-neutral-reading/W2-NEUTRAL-READING.tar.xz). This result adds no claim about the two-active triangle-free leaf, stars, triangle-bearing graphs, other pair counts, the normalisation itself, or the final unrestricted assembly.

## Reading the sources

* [Source lemmas](SOURCE-LEMMAS.md) justify the stock exclusions, single-row marker changes and elementary frame restrictions.
* [The detached cases](DIRECT-SOURCE-READBACK.md) identify the actual payer and source hypotheses in G50, G53 and G56.
* [The ten graph archives](VERIFICATION.md) contain the remaining written arguments and numerical certificates. The [source map](LOCAL-SOURCE-MAP.md) explains their connection to the shared results.
