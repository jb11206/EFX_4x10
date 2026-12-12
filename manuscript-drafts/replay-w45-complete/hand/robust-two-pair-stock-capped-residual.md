# Robust two-pair stock and a capped three-agent residual

## Original-price theorem, exactly four agents and ten physical goods

Let additive valuations be nonnegative and let h be a common weak favourite. Let P,Q be disjoint physical ordinary pairs. A sponsor of a pair values it weakly at least as highly as its own h. Assume:

1. After excluding any one row, P and Q still have two **different** sponsors among the other three rows. Equivalently, each pair has at least two sponsors and the union of the two sponsor sets has at least three rows.
2. There is a row B which sponsors Q and values each of its two atoms at least as highly as either atom of P.
3. Two distinct rows A,C other than B can be matched to the two P atoms so that each matched atom covers **both** Q singletons in its recipient's row. They need not individually sponsor P. There is no condition on the remaining row D or on cross-pair prices.

Then there is complete EFX at these original prices. All ties and all actual deletions, including zero-valued goods, are allowed.

In condition 2 the atom requirement may instead be replaced by an exact head budget: at B, the receipt Q pays every literal head of {p} union U for either p in P, where U is the five ordinary goods outside P,Q. This replacement is sufficient even if B's marked maxima lie outside Q. Only the hard part below uses condition 2's atom or head budget.

## Proof

Write f_i=v_i(h). The first two cases use robust stock but no ranking.

- If any row strictly funds any subset of U, take a globally inclusion-minimal physical such set T and give it to a witnessing row i. All other rows cover every head of T from their own h prices (indeed every proper subset of T is covered). Use two distinct surviving sponsors for P,Q and give the last row bare h. This is four-funded EFX partial and the common-favourite completion theorem applies.
- Otherwise U costs at most f_i in every row. If any row i values U at least every marked singleton of P union Q, give it U, put P,Q with two distinct surviving sponsors, and give the fourth row bare h. The U recipient pays all nonempty rival heads, which are marked singletons; the funded peers pay U even whole and all atomic heads. This is complete EFX.

In the hard case U is strictly cheaper than the largest marked atom at every row; thus U costs strictly less than f_i at every row. Keep B on Q. Start A,C with their matched P singletons; this is internally EFX (all literal heads empty). Use two-agent EFX completion retaining both receipts on the seven goods P union U. For zero prices the retaining lemma follows by adding positive epsilon to all singleton prices and passing to a recurring physical allocation: the initial singleton EFX remains exact. Both old receipts of this two-agent division pay both Q singletons in their respective rows.

Apply the capped three-agent eight-good theorem to P union U union {h}, with D as the designated h-floor recipient and A,C as the old two-agent recipients. It gives complete internal EFX and:
- D receives at least f_D;
- A and C each receive at least the minimum of their two-agent receipt and their own f. Since each old receipt and its own f pay the Q singletons, both new receipts still pay the Q singletons.

The P marks must separate in this new three-agent division. If both were together, a different h-free recipient exists (two other rows, at most one with h). Its room is a subset of U. If this recipient is D, that contradicts its preserved h floor since U costs less than f_D. If it is A or C, its largest marked atom in P union Q occurs in P by the matching premise, and costs strictly more than U. The rival room exposes that physical atom by deleting the *other* P mark, contradicting literal EFX. This reasoning does not depend on which initial singleton that particular row received.

As a result, every ordinary room in the capped division contains at most one P mark. At B, the dearer Q atom exceeds U whole, and the other Q atom pays either P singleton. Thus B:Q pays every pure ordinary room even whole. Under the optional literal head cap, instead apply the cap for its single P mark (or either mark, if none): any actual deletion head of a pure room is contained in the head deleting the same physical label of the capped superpacket.

If h is bare, keep the full capped division together with B:Q. This is complete EFX, since A,C,D already pay the Q singleton heads and B pays each ordinary rival room (or all heads) and the empty head of bare h. If h is mounted, all three residual rows are funded: its owner is funded by h, and each other row pays the head retaining h after deletion of any one physical companion. Drop the h-room. The two remaining ordinary rooms and B:Q are three disjoint, mutually EFX funded ordinary receipts; each pays the required heads, using the proved B comparison and residual EFX. Bare-h guard lifting on these three ordinary rooms and the omitted holder yields a four-funded EFX partial; invoke common-favourite four-funded completion. This is a genuine return to the original h/floors, not a surrogate profile.

## Scope and dependencies

- Two-agent completion retaining both receipts: [two-agent retaining completion](common-favorite-top-three.md), exact nonnegative extension above.
- Capped 3x8: [the scoped three-agent theorem](three-agents-eight-goods-with-capped-initial-receipts.md). It preserves D's h floor and capped old A/C receipts and is invoked on exactly eight goods.
- Bare-h guard lifting: [literal guard lifting](common-favorite-matching.md). Starting with three internally EFX funded ordinary rooms, give h bare to the fourth. When its holder rejects a head, give it its most expensive rejecting literal head and h to that room's old owner, releasing the deleted/unused physical goods. The two untouched rooms already paid that head even whole and the newcomer pays their heads by maximisation. Every exchange drops at least one allocated ordinary good and maintains all four floors. It stops at a four-funded EFX partial.
- Common-favourite four-funded completion: [funded completion](common-favourite-four-funded/README.md) (hand plus exact dispatch).

### Contained simpler three-sponsor form

If A and B sponsor their respective disjoint P,Q and each of their native atoms covers both opposite atoms in their row, and a third row C sponsors both pairs, then the robust property holds automatically; the fourth row is entirely unrestricted. Name the split pair P so as to contain a largest marked atom of C (swap pairs and A/B roles if needed), give C that atom and give A the other P atom. The theorem applies. No D cross cap or ranking is required.
