# Worksheet 5 — join for disjoint pairs with at least three active rows

**Status:** checked reuse of two original-price hand theorems, with an exhaustive verification of their source and price hypotheses. The sole-payer/sole-payer complement is proved separately in [DISJOINT_SINGLETON_PROOF_DRAFT.md](DISJOINT_SINGLETON_PROOF_DRAFT.md), whose inlet is discharged by [PROTECTED_BANK_SOURCE_AND_JOIN.md](PROTECTED_BANK_SOURCE_AND_JOIN.md).

No Lean was written or run. No price is changed in this join.

## 1. Exact input and actual payer sets

Work at the standing genuine positive generic common-favourite bad marked profile of Worksheet 5. Write I for the nine ordinary goods, h for the actual common favourite, and f_i=v_i(h). Suppose the union of funded physical pairs is exactly two disjoint pairs P and S. Define their actual nonempty payer sets by

\[
A_P=\{i:v_i(P)\ge f_i\},\qquad
A_S=\{i:v_i(S)\ge f_i\}.
\]

Every other ordinary physical pair is strictly below every actual favourite floor.

The two payer sets are disjoint. Indeed, if one actual row paid both P={p_1,p_2} and S={s_1,s_2}, additivity would give

\[
v_i(p_1+s_1)+v_i(p_2+s_2)
=v_i(P)+v_i(S)\ge2f_i.
\]

Both cross pairs are different from P,S and so each costs strictly less than f_i, contradicting that inequality. No external graph-realizability assertion is needed.

There are at most four active rows. If at least three are active, then, up to exchanging P and S, the only payer-cardinality pairs are

\[
(|A_P|,|A_S|)=(1,2),(1,3),(2,2).
\]

In particular it is not legitimate to choose just one of two P sponsors and then pretend that the other three rows have no P payment. The (2,2) case is kept separate.

## 2. A pair's two atoms are top-ranked at each of its true payers

Fix a real P payer i. That row does not pay S by Section 1, so P is its only paid pair. For either p∈P, let p' be the other member. If an ordinary outsider t∉P had v_i(t)≥v_i(p), then

\[
v_i(p'+t)\ge v_i(p'+p)\ge f_i.
\]

The pair p'+t differs from P and cannot equal the disjoint S. This contradicts the exact two-pair union. Therefore both members of P are strictly more valuable than every outsider in each actual P-payer row. The analogous assertion holds at every S payer.

This proves all native-atom comparisons required below at their actual recipient prices.

## 3. P has one payer, and S has two or three

Let d be the unique P payer. The other three actual rows are the regular rows of the theorem in

[Three agents with the same funded ordinary pair](../../../analytical-continuation/three-agents-with-the-same-ordinary-pair.md),
original source blob 11620ce859decd9f7c17389ae75d3d303c50a95e.

Use its main theorem together with the section **Two sponsors suffice with unrestricted rankings at their peer**. Its hypotheses are:

1. All four agents have finite nonnegative additive prices and a common weak favourite h.
2. At three regular rows, every ordinary pair other than one common S costs at most their actual favourite prices.
3. At least two of those regular rows fund S.
4. The fourth row d has a funded pair P of its two most valuable ordinary goods, with P disjoint from S.

Hypothesis 1 follows from the actual positive common-strict-favourite inlet. Hypothesis 2 holds because P's only payer is d and there are no other funded physical pairs. Hypothesis 3 is the actual sponsor count in this case. Hypothesis 4 is Section 2 and the physical disjointness of the two edges. Hence this theorem gives complete literal EFX, contrary to badness.

### Source and head audit of this reuse

The theorem's proof at positive generic prices uses the actual prescribed-deficit source at d. That is supplied by Worksheet 3 at these same prices. It selects an inclusion-minimal strictly desired subset of an actual head of the deficient room plus the spare. Every proper head of this minimal offer is affordable from every old receipt. The deficient row cannot strictly desire it by its actual eligible maximum; the bare holder cannot fund it without giving a four-funded recut. Thus the captor is an actual ordinary continuer. The two old funded rooms and the captured offer are physically disjoint, have total width at most eight, and every funded pair among their actual regular payers must be S. This is the exact source used to obtain S and two funded ordinary triples. No padded-room funding sign or no-intermediate-price interval is used.

The proof handles both distinct actual triple owners and a repeated actual triple owner. Where a fresh S owner is needed, it chooses a real spare sponsor among the at least two. In the repeated nonsponsor case, the other two regular rows are the actual S sponsors, and the former nonsponsor makes a scalar 3/4 cut on the seven goods outside S. The spare is chosen cheapest at that actual cutter; its price comparison is proved before the quartet heads are used. The fourth row chooses a whole side and pays both S atoms because P is its top pair. If a funded trio is used as an exit, all actual ordinary mutual heads are checked and the bare-marker guard exchange gives four funding.

For this join the four-funded alternative is already excluded by the genuine inlet. Its separate completion theorem is not needed to justify any inference from an unverified seed. The weak-price perturbation at the end of the reused theorem is also unnecessary: our actual input is already positive and generic. The later extension allowing a marked good to outrank the cheaper reserve is not used.

## 4. Both P and S have two payers

Now the four rows divide into the two disjoint groups A_P and A_S of size two. Apply

[Two disjoint ordinary pairs with two sponsors each](../../../analytical-continuation/two-disjoint-paid-pairs-at-two-agents-each.md),
original source blob c44b571447e14abff224ae73d75345453de0ace2.

Its theorem assumes that each row funds its group's native pair, each native atom covers each atom of the opposite pair at that row, and at least one actual row covers every cross pair from its favourite.

The actual sponsorship supplies the first condition. Section 2 supplies the second. Every cross pair is distinct from P,S, so the third condition holds at all four rows, not merely one. The inventory has ten goods, exceeding the theorem's minimum of five.

The theorem gives either a complete EFX allocation or an all-four-funded literal EFX partial. Both outcomes contradict the actual bad-profile inlet.

For clarity, its proof has three exhaustive hand branches. On the ordinary goods outside P and S, a globally minimal funded subset can be assigned with the two reserve pairs at distinct unused real sponsors and h at the fourth row; minimality checks all its heads. If this residual inventory is under every marker but pays all four marked atoms at some row, the whole residual room can be assigned with the same reserves to complete EFX. Otherwise each row's native top atom exceeds the whole residual inventory. A two-agent EFX cut between one native group separates its two marks and gives both recipients their native singleton budgets. The other group's actual h and funded native pair pay both cut packets even whole, using their native-atom comparisons and cross-pair budgets. The proof checks every physical head and permits weak prices; its final funded-to-complete corollary is not needed here.

## 5. Exhaustive conclusion and scope

Sections 3 and 4 exhaust every two-disjoint-edge input with at least three active rows. No third-active-row theorem was assumed: the exactly-two-active complement remains present and has its own written proof in the linked disjoint-singleton manuscript and source join.

Together these arguments close all two-disjoint-edge inputs of Worksheet 5 at the actual marked source. The two adjacent private edges are a separate case.
