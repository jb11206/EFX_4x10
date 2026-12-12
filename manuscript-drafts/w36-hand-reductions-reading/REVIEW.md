# Independent review of the shared hand reductions

The historical review below examined the [same-price hand reductions](HAND.md). The original and selected proofs have the same mathematical text; two reading destinations differ. [Source identities](IDENTITIES.json) distinguish the reviewed text, the selected text and this reading copy.

**Verdict:** no mathematical error or missing price/source premise found in the reviewed argument. The check was a direct written proof audit. No Lean or numerical solver was used. This review does not certify the separate historical finite terminal archives.

## 1. Fixed-bank lemma: secondary maximum and eligibility

The secondary maximum is taken over a nonempty finite family: the source in the premise belongs to it, and the physical goods are finite. It fixes U, P, their owners W,J, and the bare owner B; hence the remaining ordinary owner K is fixed as well. Its objective is v_K(T). Every secondary comparison later in the proof keeps W:U, J:P, B:{h}, replaces one item of K:T by the unique spare, and has exactly one new spare. Thus it remains in exactly this family.

The primary eta bound remains the original global bound for W because W's physical U and its price are fixed, all prices stay fixed, and the hypotheses supply the bound over every eligible partial with arbitrary spare count. No separately selected nominee or secondary-optimal source is imported.

The funded trio clash is literal: the two trios are in L, hence disjoint from P; their two actual payers are distinct and outside W; W receives its funded P; the fourth actual row receives h alone. Every observer has a marker-funded receipt. Every trio head is an actual pair in L, every P head is an ordinary singleton, and the bare-h head is empty. All are affordable from that observer's own marker floor. Changes of the bare owner in this clash do not invoke eta or any source maximality.

## 2. Fixed-bank lemma: all strict improvements checked

In every candidate below the physical ordinary rooms are pairwise disjoint. The unchanged J bank is P and the unchanged bare owner is B. Both outside ordinary recipients genuinely fund. All heads exposed to funded outsiders are either actual pairs in L or singleton bank heads.

| Candidate at W | Candidate at K | Why W improves | W's comparison with K |
|---|---|---|---|
| U-u+z | old T | Assumed W(z)>W(u) | Old outgoing comparisons are preserved by improvement. |
| X, a physical trio head of T+z | U | Assumed veto W(X)>eta and temporary K(U)>=f_K | Every head of U costs at most W(U)=eta by nonnegativity. |
| T | z+M | Assumed W(T)>eta | Whole z+M costs at most eta by the first exchange inequality. |
| u_0+N, u_0 in U minus M, N a pair in T | z+M | W(u_0)>=W(z) and assumed W(z+N)>eta | Whole z+M costs at most eta. |

All these W receipts exceed eta, hence exceed every W ordinary singleton and pay the heads of P. They pay the empty head of h. Thus the proposed maps really are literal eligible W improvements when still deficient, or literal four-funded partials if W reaches its marker. There is no unsupported inference from funding alone to an observer's outgoing comparisons.

The temporary assumption K(U)>=f_K is used precisely in the second row. If a veto after appending z to K instead occurs at J or B, that observer truly funds its vetoed X, since its old receipt was funded; X is disjoint from U. The funded-trio clash then applies. This fully justifies K(U)<f_K and the selection F=z+M from K's earlier veto.

The second exchange inequality v_K(y)>=v_K(z) follows from a valid one-free source: K strictly improves if it fails, so K preserves old outgoing comparisons and its funding; W can pay the whole new K trio by (3.4); J and B pay its actual pair heads from their floors. Every other room stays fixed. No secondary objective from another proof is used.

For the final veto, (3.4) excludes W on **every** physical trio head of T+z, including T itself. A veto by D in {J,B} makes that trio D-funded. In the z+N case, the complementary good y in T minus N is distinct from every good in M, and
v_K(y+M)>=v_K(z+M)>v_K(T)>=f_K.
Thus the two final clashing trios z+N and y+M are physically disjoint. This checks all possible final heads.

## 3. Common-payer argument

The initial two disjoint globally paid edges e,f have nonempty sponsor sets. The absence of different sponsors on disjoint edges forces both sets to the same singleton {W}.

If a global key k is disjoint from e or f, every sponsor of k equals W. If it meets both e and f, its two endpoints are one from each, so it is genuinely a cross pair on their four physical endpoints. Let l be the complementary cross pair. The equality
v_W(k)+v_W(l)=v_W(e)+v_W(f)
is exact by additivity and physical disjointness. If W(k)<f_W, then W(l)>f_W. Since l is disjoint from the globally paid k, all sponsors of k would be W, contradicting the assumed strict coldness at W. Hence W funds every global key.

An outside-funded key must then intersect every global key, since any disjoint global key has W as an actual sponsor. This uses no graph-component, clique, activity or genericity premise.

At W's attained source, no pair in S can be W-paid. Since W pays every global key, S is globally pair-cold. Width three appends; width five exposes two real continuing paid pairs at different actual rows; width four gives a real continuing pair P and trio T. The outside-funded P meets every global key, so its seven-good complement is pair-cold, while W funds P. Thus the fixed-bank lemma's physical and price premises all hold.

## 4. Fixed-witness star width dispatch

The proof never changes the chosen source in Section 6. A funded continuing pair contains the star centre. Two continuing pairs would intersect, so width |S|=5 is impossible.

At |S|=4 the two continuing widths are 2 and 3. At |S|=3 they sum to six and can only be 2+4, 3+3 or 4+2. In the 2+4 case the continuing pair contains the centre, so S does not. All new pair heads when appending the unique spare to W are therefore globally cold; all outside old receipts genuinely fund, and W's outgoing comparisons survive its increased receipt. This really gives a complete EFX allocation despite the unchanged other continuer having four goods. Its old trio heads were already paid by W in the source and remain paid after W's value increases. Therefore only 3+3 remains.

The task predicates were independently checked against the actual README wording:

- Prompt 26: the continuers include a funded physical pair.
- Prompt 27: both continuers hold funded tripods.

The analogous height-three and height-four pairs use the same size predicates. The reviewed dichotomy therefore matches the literal worksheet split. “Old pair” here means an actual two-good continuing receipt, not merely a paid pair contained inside a larger receipt.

At two active rows, five distinct union keys force maximum personal height at least three. Maximum height three is partitioned by whether the two books are disjoint or intersect; height four is partitioned by whether the second active payer has one or at least two paid keys. Maximum height five is the separate full-author hand exit. These are genuine actual-book distinctions, not an assumption that a sign pattern has a price witness.

## 5. Minor presentation suggestions, not proof defects

1. If integrating the lemma into the final theorem, make explicit once that it is permissible to reselect the restricted secondary optimum **for a contradiction proof**. Section 6's worksheet dispatch itself continues to use the prescribed original witness.
2. Retain the explicit complete-or-four-funded/primary-improvement distinction. The fixed-bank proof does not rely on treating an unfunded improved W receipt as already funded.
3. Retain the physical-width definition of the paid-old-pair predicate. The current proof is correct, but “contains a paid pair” could otherwise be read as a statement about a subset of a larger continuing room.

No correction is required for the checked mathematical argument.

