# Pro074 graph0: robust capped residual with a movable private bank

## The actual-price theorem

Keep the exact graph

\[
K=\{a,b,c\},\quad I=K\sqcup\{d\}\sqcup L,\quad |L|=5,
\qquad E=\binom K2\cup\{ad\}\cup\{d\ell:\ell\in L\}.
\]

There are exactly two actual triangle authors (A,B) and exactly two actual private-spoke authors (C,D). Let (L_C,L_D) be their actual private mate sets. Assume

\[
L_C\cup L_D=L,
\qquad L_C\setminus L_D\ne\varnothing,
\qquad L_D\setminus L_C\ne\varnothing.                    \tag{1}
\]

Thus the private mate sets are incomparable; in particular this includes all disjoint nonempty private books.

Let (P\subset K) be a physical pair funded by both (A,B). Choose a private pair (Q=d\ell) genuinely funded by (C). Assume at the actual prices:

* both atoms of (Q), at (C), are at least as valuable as both atoms of (P);
* the two different (P)-atoms can be assigned one each to (A,B) so that each assigned atom buys both (Q)-atoms at its assigned row.

Then complete literal EFX or an all-four-funded literal EFX partial exists. The chosen (Q) need not be funded by (D). All literal heads, bridge payments, and original row labels remain in force.

This extends the stock part of the checked robust-two-pair theorem. The capped residual imports are exactly those already used in [the general robust-pair proof](../imports/robust-pairs.md) and [the separated-pairs proof, Appendix A](../imports/W057.md); no new smaller-agent theorem is postulated.

## 1. A family of cold complements

Write (x) for the unique element of (K\setminus P), and define

\[
\mathcal F=\{W\subseteq\{x\}\cup L:|W\cap L|\le4\}.
\]

Suppose some such packet is funded. Choose a funded member (W) of globally minimum cardinality over this whole family and all four actual rows. Every smaller member of the family is then cold at every actual marker.

If the issuer is (A) or (B), assign (P) to its other actual sponsor. Choose a private atom (ell'\notin W), which exists because (W) contains at most four private atoms, and assign (d\ell') to one of its actual private payers. The issuer, the (P)-payer, and that private payer are different. Give bare (h) to the fourth row.

If the issuer is (C), first try a mate (q\in L_D\setminus W). If such a mate exists, use (D:dq), (A:P), (C:W), and (B:h). If no such mate exists, then (L_D\subseteq W). Choose

\[
q\in L_D\setminus L_C\subseteq W,
\qquad \ell'\in L\setminus W.
\]

The first choice is licensed by (1). The second exists by the four-private-label cap, and then (ell'\in L_C) because all (D)-mates lie in (W) and the two mate sets cover (L). At (C), the funded (d\ell') and cold (dq) prove (v_C(\ell')>v_C(q)). Replace (q) in (W) by (ell'). This preserves the family and cardinality and strictly improves the actual issuer. Give the freed (dq) to (D), (P) to (A), and bare (h) to (B). The issuer-(D) case is symmetric.

Every resulting tested packet has all its literal heads in the family with smaller cardinality, hence globally cold. The other heads are ordinary singletons or empty. Every construction is an all-four-funded literal EFX partial. Under the bad inlet we conclude

\[
v_i(W)<f_i\quad\text{for every }W\in\mathcal F
\text{ and every actual }i.                              \tag{2}
\]

## 2. A native-rich complement also exits

Fix the displayed (Q=d\ell), paid by (C), and put

\[
U=I\setminus(P\cup Q)=\{x\}\cup(L\setminus\{\ell\}).
\]

If some row (i) values (U) at least as much as every atom in (P\cup Q), then it buys every ordinary singleton: every atom in (U) is at most (U) by nonnegativity. If (i\ne C), assign (U) to (i), (Q) to (C), (P) to a different surviving actual sponsor among (A,B), and bare (h) to the fourth row. This is possible whether (i) is a triangle row or (D). Equation (2) makes the whole (U)-packet cold at all other rows, so this is complete EFX.

If (i=C) and (D) also funds (Q), use (D:Q) instead. Otherwise choose a mate (q\in L_D\setminus L_C). It differs from (ell\in L_C) and is inside (U). At (C), the funded (d\ell) and cold (dq) give (v_C(\ell)>v_C(q)). Replace (q) in (U) by (ell), obtaining

\[
U'=I\setminus(P\cup\{d,q\}).
\]

This new packet improves (C), still buys every ordinary singleton, and belongs to (mathcal F). Give it to (C), (dq) to (D), (P) to (A), and bare (h) to (B). Again (2) buys even the whole wide packet at every other row, giving complete EFX.

Consequently, if no exit has occurred, the original fixed (U,P,Q) satisfy the same strict hard-complement inequalities as the checked robust-pair proof:

\[
v_i(U)<\max_{p\in P\cup Q}v_i(p)
\qquad\text{for all four actual rows }i.                 \tag{3}
\]

This step explains why it is legitimate to fix the singly sponsored (Q) for the subsequent capped residual. No fictitious cosponsor has been introduced.

## 3. The exact seven-to-eight-good capped residual

Keep (C) on its actual funded (Q). Give the two different (P)-atoms to (A,B), one each, as permitted by the endpoint assumptions. These singleton receipts are internally EFX. Apply the established two-agent receipt-retention completion on the exact seven goods (P\cup U). Both completed receipts still buy both singleton heads of (Q) at their own actual rows.

Apply the established capped three-agent theorem to (A,B,D) on the exact eight goods (P\cup U\cup\{h\}). The (D)-receipt reaches (f_D). Each (A/B)-receipt reaches the minimum of its own marker and its retained two-agent cash. Both terms in that minimum buy both (Q)-atoms, so these rows continue to buy the heads of the frozen bank.

The two (P)-atoms are in different capped receipts. Otherwise, among the other two rows there is one whose receipt omits (h), hence is a subset of (U). If it is (D), (2) contradicts its genuine marker floor. If it is (A) or (B), that row's assigned (P)-atom buys both (Q)-atoms, so its greatest singleton in (P\cup Q) is a (P)-atom. By (3), its own subset of (U) is cheaper than that atom. Deleting the other actual (P)-atom from the rival receipt leaves the dearer one and violates literal EFX. This is a real physical deletion.

At frozen row (C), both (Q)-atoms cover both (P)-atoms. Thus the greater (Q)-atom is the greatest atom in (P\cup Q), and by (3) it covers (U) whole. The other (Q)-atom covers the possible single (P)-atom in any pure ordinary capped receipt. Therefore (C:Q) buys every such receipt even whole.

If (h) is bare, these observations give a complete four-agent literal EFX allocation after restoring (C:Q).

If (h) has any actual companion in the capped division, all three capped rows are funded: the holder has (h), and every other row buys a literal head retaining (h) after deletion of that companion. Retain the two pure ordinary capped receipts and the frozen funded (Q)-receipt. They are three disjoint internally EFX ordinary receipts at three actual funded owners. Give bare (h) to the omitted actual row. If its guard fails, repeatedly give that bare holder its greatest-valued offending actual ordinary head, move bare (h) to that head's former owner, and release the deleted good. The unchanged ordinary owners buy the new receipt even whole by their previous internal EFX; the incoming owner buys all their heads by its maximizing choice and has strictly more than its marker. Each exchange removes at least one allocated ordinary good. The finite repair terminates with all four marker floors and every literal head guarded. This is all-four-funded literal EFX.

Thus all cases exit, proving the theorem.

## Useful graph0 admissions

If (P=bc), both private-bank atoms at any actual payer dominate both (b,c), using the globally cold (db,dc,b\ell,c\ell). At either triangle payer of (bc), both (b,c) dominate both private-bank atoms, using the same globally cold crossings. Hence every graph0 book with incomparable private mate sets and a cofunded (bc) closes without any additional ranking premise.

If (P=ab) (or symmetrically (ac)) and one of its sponsors funds the full triangle, the two triangle sponsors can match to its endpoints so as to cover every private (Q): give the endpoint (b) to the full-triangle row and (a) to the other sponsor. Paid (bc) versus cold (dc) gives (b>d) at the full row; paid (ab) versus cold (db) gives (a>d) at the other row; paid triangle sides versus absent triangle-private crossings give both required comparisons with (ell). The private payer already has (d>a,b) and (ell>b). It remains only to check (v_C(\ell)\ge v_C(a)). This holds by strict subtraction whenever that private payer does not fund (ad).

The last comparison may also be checked directly at the actual prices. It must not be presumed merely because both (ad,d\ell) are funded. In particular the theorem does not claim that every warm-bridge signed book satisfies this gate.
