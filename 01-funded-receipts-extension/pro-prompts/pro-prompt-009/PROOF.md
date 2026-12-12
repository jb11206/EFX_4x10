# Worksheet 9 — exclusion of exactly eighteen funded physical pairs

**Scope.** This is the written eighteen-edge argument. The recorded calculations refer to their original editions. The proofs require both the hand hypotheses and the numerical evidence, not a numerical result alone.

This result rules out the genuine bad marked input at exactly eighteen actual funded physical ordinary pairs. It covers both exactly two active rows and at least three active rows. It is a leaf theorem for the funded-receipts programme, not an unrestricted four-agent ten-good EFX existence theorem.

The proof combines a new exhaustive two-active argument, checked by two independent standard-library implementations, with the existing exact-eighteen hand/certificate branches after a source-and-price audit. All source allocations, prices, payers and deletions are physical. No Lean was written or run.

## 1. Statement at the actual inlet

There are four labelled agents and ten distinct goods, written I∪{h} with |I|=9. For each row i, v_i is positive and additive at the selected generic marked profile. Put

\[
f_i=v_i(h),\qquad m_i=\max_{g\in I}v_i(g).
\]

The shared normalization has m_i<f_i, so h is the strict common favourite. Literal EFX requires

\[
v_i(X_i)\ \ge\ v_i(X_j\setminus\{g\})
\]

for every pair of rows i,j and every actual good g∈X_j. A partial allocation has disjoint physical bundles and may leave goods unassigned. It is four-funded if every row i receives value at least f_i.

The standing marked obstruction from Worksheet 3 supplies the following data.

- No complete literal EFX allocation exists.
- No four-funded literal EFX partial allocation exists.
- The prices are the one actual simultaneous upper-marker profile. In the upper-threshold description, f_i lies below the genuine omission threshold Γ_i and above every ordinary subset value strictly below Γ_i. Thus ordinary subset funding at f_i agrees with funding at Γ_i. This identifies the actual price inlet of the older upper-boundary proofs; no new marker is selected in this leaf.
- For each nominated row i there is an actual eligible maximum η_i with m_i<η_i<f_i, attained by a literal EFX one-free source. In that source i has an ordinary packet of value η_i, two other actual rows have funded ordinary rooms, the fourth row has bare h, and one physical ordinary good is free. The eligible maximum bounds i in every eligible partial allocation, including those with more than one spare. The exact one-coordinate downward completion slice is available from the same shared source.
- The shared activity split gives at least two pair-active rows. A required finite secondary maximizer is chosen inside the actual eligible maximizing family, as in the source theorem; it does not identify witnesses appointed for different rows.

Define

\[
E_i=\{\{g,t\}\subset I:g\ne t,\ v_i(g)+v_i(t)\ge f_i\},
\quad E=\bigcup_iE_i,\quad q=|E|,
\]

and let a be the number of rows with E_i nonempty. A cover is a physical subset of I meeting every edge of E.

**Theorem P9.** No standing marked obstruction described above has q=18.

The theorem uses the shared hypotheses of Worksheets 1–4. In particular it does not assume a≥3, a global three-good cover, a padded-pool payment, an η-plus interval at the upper marker, or graph preservation under an arbitrary price change.

## 2. The original-marker graph licences

Two existing results must be licensed before using the old eighteen-edge papers. The detailed readback, exact source identities, price transport and fresh replay evidence are in [the original-marker audit](pro9-source-audit.md), Sections 1–4.

### 2.1 No actual individual paid K4

At the standing marker no row pays all six pairs on any four ordinary goods. Use the [original-price no-K4 theorem](../../../manuscript-drafts/replay-original-no-k4-hand/README.md) with its [current case licences](../../../manuscript-drafts/replay-shared-no-k4/RECEIPT.md).

Its hypotheses are the actual positive/generic common-favourite bad profile and the actual attained sources in Section 1. It does not require three active rows or an individual pair cap. Its cases distinguish repeated cliques in one row, a single clique actor, equal cliques at different rows, distinct cliques on five labels, and the direct hand case with union at least six labels. The current case licences repair the older stronger activity wording: the remote-clique argument itself treats the possible two-active source.

The original-price archive was independently replayed: 105 physical charts, 54,374 exact integer cancellations and 83,840 RUP additions. The relevant whole-archive SHA-256 is recorded in Section 7.

Consequently an active row's two true dearest ordinary goods meet every pair it pays. If a paid pair avoided both, replacing either endpoint by either of those more expensive native goods would give all six paid edges of a four-set. Its native top-two pair is itself paid.

### 2.2 At most ten pairs in each actual row

Apply the [complete individual-cap-ten package](../../../manuscript-drafts/replay-shared-cap-ten/HAND-LICENCE.md), not the older summary containing unnamed capsule placeholders.

The only internal price change needed for this dependency is legitimate and row-specific. Fix A and its true ordinary top two p,q. The original no-K4 result roots its paid book at p,q. Using A's actual η_A and the exact one-coordinate completion slice, the first-clique licence proves that η_A buys every pair avoiding p,q. The proof may then lower only A's marker to an actually constructed generic quote immediately above η_A. Badness and the eligible maximum are preserved by the one-coordinate transport. In this constructed market, and only there, the η-plus affordability equivalence is valid.

At most fifteen rooted pairs are possible there. The exhaustive hand/exact rooted 11–15 cases rule out every tightened count at least eleven. Every original A-paid pair remains paid when A's marker is lowered. Therefore the **original** A book has at most ten pairs.

This returns an individual original-price bound by set inclusion. It does not infer equality of upper and lower physical pair graphs, does not apply a Γ-last-gap theorem after lowering, and does not assume a third active row. The original-price no-K4 proof is not obtained by circularly applying this cap.

All eight cap-ten archives were independently replayed: 521 necessary charts, plus four redundant historical fragments which were distinguished from new coverage. Necessary totals are 125,478 exact integer cancellations and 207,572 RUP additions. The source/price maps, rather than those numbers alone, justify the application.

### 2.3 No actual three-sponsor disjoint matching

Three disjoint ordinary pairs paid by three different actual rows, together with bare h at the fourth row, would already be a four-funded literal EFX partial. Every nonempty rival deletion head is an ordinary singleton below the observer's marker. Such a matching is therefore impossible.

This elementary prohibition is universal for a **specified three-row matching**. It must not be confused with the shared two-sponsor entrance, which only asserts that some suitable two-row matching exists.

## 3. Exactly two active rows: the new missing bridge

Suppose a=2, with actual active rows A and B. The original-marker results above give no individual K4 and |E_A|,|E_B|≤10. Since their physical union has eighteen edges,

\[
8\le |E_A|,|E_B|\le10.
\]

The actual A-designated and B-designated sources are separately supplied at the same marker by Section 1. They meet all hypotheses of [the complete two-active theorem](TWO-ACTIVE-PROOF.md).

That theorem proves each of the following steps, including every literal head of each recut.

1. In a nominated A source, B must be an ordinary continuer. The other ordinary continuer and the bare h holder are pairless.
2. If S is A's old room plus its actual spare, V the actual B room and T the actual pairless funded room, the only widths are (|S|,|V|,|T|)=(3,3,3),(3,2,4),(4,2,3).
3. S,T and any tripod V are A-independent. An exact V is actually B-paid.
4. Degree comparisons in an additive paid-pair graph give sound actual singleton inequalities. Together with paid-pair versus cold-pair and singleton comparisons, they provide an incomplete but sound packet-comparison menu.
5. Every source-screen rejection is a physical complete EFX allocation or a four-funded literal EFX partial. The width-four argument first eliminates B vetoes before using the resulting old-B budget against the pairless continuing owner's veto.
6. Each no-K4 row book with 8–10 edges is its native edge together with nested larger and smaller native spoke sets. There are exactly eleven possible sizes.
7. One common physical permutation makes A's book canonical. Every labelled nested B book on the same labels is then enumerated. No independent relabelling of the two markets or sources is used.

The final direct check examines 70,065 distinct labelled B books against those eleven A types. Exactly 82,481 pairs of books have union eighteen. Of these, 78,529 admit no A-designated source; the other 3,952 admit no B-designated source. There are zero survivors.

A second implementation independently uses physical frozensets, explicit injections for the degree test and a direct source-template generator. It reads no bit-mask output or exploratory catalogue and agrees with every per-type count. Both completed successfully. No SAT/LP solver, numerical tolerance, sampled valuations or graph-realisation converse enters either proof.

Therefore a=2 is impossible. This is the additional source-complete bridge missing from a bare citation of the old cap-17 README. It covers every cover size and every actual two-payer authorship possibility at q=18.

## 4. At least three active rows: exhaustive actual-price dispatch

We may now restrict to a≥3. The older exact-eighteen branches were audited at this precise activity inlet; the preceding section is why restricting to it is now legitimate.

A two-good cover meets at most

\[
\binom92-\binom72=15
\]

physical pairs. Thus q=18 precludes a cover of size at most two. There are two exhaustive alternatives: no cover of size at most three, or a physical three-good cover.

### 4.1 No physical three-good cover

See the [original-marker argument](pro9-source-audit.md), §§5–6, for reciprocal natives and the terminal cases. The [separate no-three-cover chapter](../../../manuscript-drafts/replay-upper-no-cover/README.md) gives the hypotheses of the changed-marker route; these two records are not interchangeable.

Its complete inlet is:

- the genuine same-price upper marked obstruction;
- no complete and no four-funded partial;
- no individual paid K4;
- actual individual cap ten;
- at least three actual pair-active rows;
- genuine designated one-free maxima;
- q=18 and no physical three-cover.

All are now available. The structural proof derives its actual reciprocal rich natives; it does not assume a four-cover or arbitrary edge colours. The hand join separates the nontriangle and triangle configurations, including the new eighteen-edge isolated splits (3,1) and (4,0). Where a sparse payer is needed, it exists because a≥3 in this branch.

The final triangle source has three labelled charts after physical relabelling of anonymous goods. Their source map derives the exact old rooms, spare location, paid signs and one-tag tail guards at the same f. It uses neither padded-pool funding nor an η-plus gap. Its regenerated literal denials and exact arithmetic were independently replayed: 43 physical words, 1,122 integer cancellations and 1,371 RUP additions.

The complete source-to-terminal readback is [the original-marker audit](pro9-source-audit.md), Sections 5–6. This excludes the no-three-cover alternative.

### 4.2 A physical three-good cover and all natives inside it

Fix a real cover C={a,b,c}; its six exterior goods have no paid exterior-exterior pair. Every active row's true top-two pair is paid, so at least one of its endpoints lies in C.

If all active rows have both native labels in the cover, use the [colour proof](pro9-covered-audit.md), §§2 and 5, and the all-core archive in [the numerical package](../../../manuscript-drafts/replay-w9-complete/README.md).

The colour proof uses actual row books and the no-three-sponsor matching prohibition. It derives either two rich rows on overlapping native pairs or one saturated row with exclusive banks of sizes (6,3) or (5,4). It also keeps the possible exceptional sparse co-payment at its actual label. The four terminal sectors are:

- ordinary two-rich with a native outer hole;
- exceptional two-rich with a native outer hole;
- full outer stars, with the cross-core pair present or absent;
- saturated one-rich banks, with every actual sparse sponsorship and source ownership position.

The genuine a≥3 inlet supplies real sparse reservations where the old proof needs them. The theorem is not being applied to the formerly omitted two-active case.

Every one of the eight exact component source maps was inspected. Their additional signs are original-price consequences of actual literal heads, actual maximum denials, or guarded free-good replacements in the same source. They do not introduce a padded-room payment or an upper-to-lower gap identity. Source-role changes are actual permissible relabellings; separately appointed continuers are not silently identified.

A fresh replay verified the 67-file manifest and all eight archives: 41 charts, 599 physical denial words, 21,230 integer cancellations and 27,654 RUP additions. The detailed written reduction and source audit are [the covered-graph audit](pro9-covered-audit.md). Hence the all-core alternative is impossible.

### 4.3 A mixed actual native under the three-cover

Otherwise select an actual row R0 whose true native is {a,x}, with a in C and x exterior. Let L=I\{a,b,c,x}, so |L|=5.

The present b/c-to-L tail has at least seven edges, with at least two in each bank. No such edge pays at R0, by its native cover. Two disjoint tail edges with different actual payers would combine with R0:{a,x} into a forbidden three-row matching. For precision, make a bipartite graph whose vertices are the present b-spokes and c-spokes, joining two when their leaf labels differ. Each vertex misses at most one vertex of the opposite bank. This graph is connected: if it had two components, both would meet both banks, and each vertex's at-most-one non-neighbour would force both banks to have size two, contrary to their combined size at least seven. Along each of its edges the two physical pairs must have the same unique actual payer, or a three-row matching could be chosen. Connectivity gives one actual row B exclusively paying the entire tail. One tail bank has at least four leaves and the other at least two, so their only two-good cover is {b,c}; B's true native cover is therefore {b,c}. See also [the covered-graph proof](pro9-covered-audit.md), §3.

There are exactly three absent edges among the 21 possible cover edges. At least one non-x tail edge is absent: otherwise B would pay all ten such spokes and its native bc, contradicting cap ten. Thus the number of non-x tail holes is one, two or three. A present b+x or c+x either has an actual payer outside B or it does not. This gives the exhaustive anchored/unanchored split.

#### Anchored mixed

If a present x-spoke has an outside payer, use the [anchored mixed proofs](anchored/README.md).

Its colour reduction keeps the real outside payer and its atom inequalities. One or two holes in the b/c-to-L tail are excluded by the shallow-tail proof. With three tail holes, additive nesting leaves exactly the (3,4) and (2,5) banks. Their separate hand proofs use one actual B-deficit source and force the required real outside native sponsorship before invoking the robust-stock theorem. They do not assume an independent η head budget.

For the exact activity, ownership and sponsor requirements see [the covered-graph proof](pro9-covered-audit.md), §6, and [the robust stock argument](../../../analytical-continuation/robust-two-pair-stock-capped-residual.md).

#### Unanchored mixed, with a missing x-spoke

Suppose every present x-spoke has B as its sole payer. If k of the ten non-x tail spokes and v of the two x-spokes are absent, B pays at least 13−k−v pairs, including its native bc. Cap ten forces k+v≥3. Since only three edges are absent altogether, equality holds. All a-spokes and the a-core edges are present, and B's exact ten keys are bc plus nine exterior spokes.

The nested B exterior degrees are therefore (5,4) or (6,3). If at least one x-spoke is absent, use the missing-x hand join in [the numerical package](../../../manuscript-drafts/replay-w9-complete/README.md) **together with** the separate exact-old-x-room argument in [the mixed proof](pro9-mixed-audit.md), §6.

The addendum is necessary: an old sentence saying that B's x-containing room automatically has width three omits the possible exact room q+x. The addendum handles that actual room by two genuine fixed-price maximum tests, proving that the designated receipt buys q+x and x+g. Native order then pays q+g. Appending g to B's exact q+x exposes precisely those three physical heads, completes EFX, and justifies passing to the remaining wide-room cases.

All missing-x hand modules were inspected and their fourteen file digests checked. The full price/source account, including safe versus unsafe reserve guards, is [the mixed audit](pro9-mixed-audit.md), Section 6. No unpaid pure-quartet bound is promoted outside the actual branch which proves it.

#### Unanchored mixed, with both x-spokes present

The remaining case is the [both-present hand and exact package](../../../manuscript-drafts/replay-w9-complete/README.md). It first separates the actual outside-bc sponsor sets, derives its original-price pure-compartment guards, then treats all physical marked-room ownerships and widths. Two final widths, (3,2,4) and (3,3,3), close by independent hand arguments; (4,2,3) has six exact charts.

One auxiliary sentence in the two-bc hand chapter needs a qualification: the a-only tray inequality for E_exterior\{n} is proved only when n≠x. The final coverage map and exact emitter already impose that restriction. To check the universal pure-quartet consequence actually used later, let T be a pure quartet.

- If x∈T, the two omitted exterior labels are non-x. The high centre has at most one hole, so one omitted n is a true high mate. The valid n≠x tray bound gives v_R0(T)<v_R0(a).
- If x∉T, replace a member of T by the actual native exterior good x. The value does not decrease, because x dominates every other exterior good in that row. The new quartet contains x and again omits a true high non-x mate. Apply the preceding argument.

Thus the needed quartet guard is valid without the unsupported n=x inference. The lower-marker shortcut is never used. The old E_exterior\{x} tray by itself yields only a bound using max(a,x), and is used only in that form.

The six final modes are the two actual B centre orders times the three possible nonempty outside-bc sponsorship sets. Their actual inlet is mapped to positive/common-favourite prices, old literal EFX, real funding signs, actual maxima, guarded re-seatings and the locally proved cash. In particular the unique-sponsor modes contain no unlicensed global pure-quartet premise.

The archive's 48 digests and all six original-price charts were independently replayed: 5,537 physical denial words, 12,094 exact integer cancellations and 23,269 RUP additions. The detailed source-to-clause and word audit is [the mixed audit](pro9-mixed-audit.md), Sections 7–8.

This excludes the last mixed alternative.

## 5. Robust-stock and funded-stock dependencies

The previous section uses a robust two-pair theorem in its actual stated scope. It is not an extra assumption on the input.

The [original-price robust theorem](../../../analytical-continuation/robust-two-pair-stock-capped-residual.md) takes two disjoint physical paid pairs P,Q such that each has at least two actual sponsors and their sponsor union has at least three rows. It additionally requires a Q sponsor whose Q atoms dominate the two P atoms, and two other distinct rows which can take the P singletons while each assigned singleton buys both Q atoms. An explicitly proved literal-head cap can replace the Q-atom premise. The local branch proofs verify those actual sponsor and atom hypotheses before invoking it.

The robust theorem's proof is at the original prices. It uses two-agent EFX completion retaining the original receipts and the scoped capped three-agent eight-good theorem. The [capped proof](../../../analytical-continuation/three-agents-eight-goods-with-capped-initial-receipts.md) uses the [three-agent eight-good funded-seed theorem](../../../manuscript-drafts/w67-hand-licences/funded-seed-completion.md). The four-agent funded-seed completion is the separate [Worksheet 2 result](../../../manuscript-drafts/replay-w2-neutral-reading/README.md). None of these steps assumes the present eighteen-edge conclusion.

For clarity, the frequently used ordinary-stock implication also has a direct physical proof. Start with three mutually EFX funded ordinary rooms at three different rows. Put bare h at the fourth. If its holder rejects a head, give it a most expensive actual head and give h to the displaced owner. The new ordinary owner funds because it rejected h's budget. It buys every kept head by maximisation. Each continuing owner already bought that same head even whole as a deletion head of the displaced owner's former room and therefore buys every head of its subset. At least one assigned ordinary good is discarded. Repeat. The finite assigned inventory strictly decreases, so this ends with a four-funded literal EFX partial.

This explains why exact denial words with three internally EFX funded ordinary recipients are valid exits even if the initially omitted marker holder has a veto. A three-room stock is not silently identified with an already EFX four-room allocation.

## 6. Why the exact certificates prove the stated conditional exits

The archived exact blocks have two separate proof obligations, both checked here.

First, the hand source maps prove that a genuine actual source satisfies each encoded base clause at the same marker. They identify every physical room and spare, every real payer, every funding/cold sign, and each auxiliary head or maximum inequality. Sections 2–5 and the linked audits provide those licences.

Second, each checker regenerates its selected physical denial words. A word is one of:

- a complete disjoint allocation of all ten goods satisfying every literal EFX inequality;
- a disjoint literal EFX partial giving each of the four rows at least its own marker, denied directly by the standing no-four-funded condition;
- a disjoint three-recipient ordinary funded stock satisfying every internal literal EFX inequality, handled by the finite marker lift;
- a real eligible partial with the designated row strictly above its actual maximum and its three peers funded.

The genuine obstruction denies each such word for a real head, funding or strict-improvement reason. The selected word list need not contain every conceivable allocation; every listed word must be a valid exit, and denying the listed exits must contradict the actual inlet.

The remaining arithmetic is exact. Signed comparisons are integer linear forms in the actual singleton prices. Each Farkas cancellation uses positive integer multipliers, cancels every coordinate to zero and contains a strict signed premise. Its forbidden conjunction would imply a strict contradiction at zero. The resulting blocking clause is therefore valid over the original real prices. The final positive-hint reverse-unit-propagation checks derive the empty clause from those valid clauses and regenerated base denials. Floating-point feasibility, solver trust and sampled instances are not part of this argument.

The new two-active proof uses only exact combinatorial operations and sound symbolic price comparisons; it needs no SAT tape at all. Its complete soundness proof is separately written in [TWO-ACTIVE-PROOF.md](TWO-ACTIVE-PROOF.md).

## 7. Verification receipts and exact source identities

The following archives were independently obtained, hash-checked, extracted and replayed locally. These are original-price conditional results with the source licences stated above.

| Reused package | Verified archive SHA-256 | Checked scope |
|---|---|---|
| Original no-K4 | 3c1f3c29497150c2e746fd6ece7e2039be51440fef36cd8eb9ef3f892bed3fc2 | 105 charts and current hand licence |
| Individual cap ten | 046736e7ff63c36765ebcdba3ca36e07e7d79f3ed8442ef84ee1aa2cecd5e79b | 521 necessary charts; four redundant fragments also replayed |
| Exact-18 no-three-cover terminal | 7a0549af7a8865f65b2babe56d05eac449451e2dd989d379bb08c3415658c54e | Three original-price charts |
| Exact-18 all-core | 47848ea467ba123b22bb16efb546dc398b54c2892abf303ac70c3691779fbde2 | Eight archives, 41 charts |
| Exact-18 missing-x hand package | c75e8c56c9596ad8eaaa7651417456bcbf00c5637d2e872297838c8b0486d99f | Fourteen hand-source digests plus separately checked addendum |
| Exact-18 both-present | 99e6582acac23aa17d7187643b71a20a049bc627061bfcc2a47c09b6756f8dd7 | Six (4,2,3) charts and accompanying hand join |

These are historical archive identities. The current [reader instructions](../../../manuscript-drafts/replay-w9-complete/README.md) identify the supplied files. For the original attained-source result see [Worksheet 3](../../../manuscript-drafts/replay-w3-complete/README.md). No formal replay is claimed.

## 8. Exhaustive conclusion and scope

Every q=18 standing input has a≥2. If a=2, Section 3 excludes it. If a≥3, it either has no three-cover or has a real three-cover. The former is excluded by Section 4.1. In the latter every active native meets the cover; either all natives lie inside it or a mixed actual native exists. Section 4.2 excludes all-core natives. Section 4.3 excludes both anchored and unanchored mixed natives, with the latter split by actual missing/present x-spokes. These are complements at the same physical marked source.

All imported price/source premises have been accounted for. Every terminal is a complete literal EFX map, an actual four-funded literal partial, or an eligible maximum contradiction. None is promoted from an independently lowered market merely because its graph has a similar form.

Therefore a genuine bad marked input cannot have exactly eighteen distinct funded physical pairs. This proves Worksheet 9. ∎

This argument concerns the eighteen-edge case only.
