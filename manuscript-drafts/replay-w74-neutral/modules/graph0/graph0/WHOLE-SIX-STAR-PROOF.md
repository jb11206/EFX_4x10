# Pro074: whole triangle-plus-six-spoke physical graph

## 1. Statement and dependencies

At the unchanged selected original prices, let (I) be the nine ordinary physical goods and (h) the actual common strict favourite. Put (f_i=v_i(h)). Suppose the physical funded-pair union is exactly

\[
I=\{a,b,c,d\}\sqcup L,\qquad |L|=5,
\qquad
E=\{ab,ac,bc,ad\}\cup\{d\ell:\ell\in L\}.                \tag{1}
\]

Under the original per-row one-free source inlet, there is complete literal EFX or an all-four-funded literal EFX partial. Thus the whole physical graph (1), with every possible actual payer book, is impossible in the selected bad profile.

This is a graph0/M2-1 closure, not a proof of all Pro074 physical shapes. It keeps all original prices, physical goods, actual row identities, and literal deletions.

The following previously written hand results are used within their exact scopes:

* `../SOLE-TRIANGLE-SIX-STAR-PROOF.md`: the sole triangle-author case of (1), with arbitrary private and bridge authors;
* `UNIQUE-PRIVATE-AUTHOR-SOURCE.md`: at least two triangle authors and a unique private-spoke author, using one genuine source;
* `COMPLEMENTARY-NATIVES-SIX-STAR.md`: two triangle authors and two private authors, when each triangle author's actual greatest ordinary atom has its complementary triangle side paid by the other;
* the checked robust-two-pair stock theorem, and `MOVABLE-PRIVATE-BANK-ROBUSTNESS.md` when the two private mate sets are disjoint. The latter invokes exactly the same checked two-agent retention and capped three-agent completion imports as the former.

The new remaining argument below is elementary. Its only auxiliary division is an explicitly proved two-agent cut-and-choose on seven physical goods. It does not import an unproved completion theorem or an appointed source.

Throughout the proof suppose neither of the displayed EFX exits exists.

## 2. Reduction to the hard two-plus-two books

Write (K=\{a,b,c\}). A row cannot fund both a triangle side and a private spoke (d\ell). For any triangle side (uv), at least one of (du,dv) is globally cold; pair that cold pair with the other triangle endpoint and (ell), also globally cold. Their sum equals the sum of the two supposed funded pairs, a contradiction. Thus the triangle-author and private-spoke-author groups are disjoint.

Both groups are nonempty. If there is one triangle author, apply the sole-triangle theorem. If there is one private-spoke author and at least two triangle authors, apply the unique-private-author theorem. Otherwise there are exactly two rows in each group, since there are only four rows. Denote the triangle rows by (A,B) and private rows by (C,D), subject to the actual choices below. Let (L_C,L_D) be their nonempty actual private mate sets; their union is (L). The bridge (ad) can have any actual cosponsors.

A triangle author's greatest ordinary atom lies in (K). Indeed, for any paid triangle side both its endpoints dominate every private atom by subtraction against absent triangle-private pairs. At least one endpoint dominates (d), by subtraction against the globally cold (db,dc). The greatest triangle atom therefore dominates every atom outside (K).

### 2.1 A cofunded (bc) closes

Suppose both triangle rows fund (bc). If the private mate sets overlap, choose a common private pair (Q=d\ell). At each triangle row, both (b,c) dominate both (Q)-atoms, by subtraction against the globally cold crossing pairs. At each private row, both (d,\ell) dominate (b,c), using the same globally cold crossings. The checked separated robust-pair theorem applies.

If the private mate sets are disjoint, use the same endpoint inequalities in the movable-private-bank robustness theorem with (P=bc), choosing any private pair (Q). That theorem requires incomparable private mate sets, which disjoint nonempty sets satisfy. Thus this case also closes.

Consequently (bc) has a sole triangle payer; call it (A). Row (B) funds only (a)-sided internal edges.

### 2.2 Either complementary natives close, or (A) is full

If (A) does not fund all three triangle sides, both triangle books are proper nonempty subgraphs with union the triangle. They are either an exclusive two-edge star and its complementary side, or two different two-edge stars. Their actual greatest ordinary atoms satisfy the complementary-native gate: a two-edge star's centre is its greatest ordinary atom, and the sole-side row's greatest atom is one of that side's endpoints. The paid-edge/cold-edge subtraction proofs, including warm bridge cases, are given in `COMPLEMENTARY-NATIVES-SIX-STAR.md`. Apply that theorem.

Hence assume (A) funds the full triangle and (B) funds a nonempty subset of ({ab,ac}). If the complement of an actual greatest ordinary atom of (A) is funded by (B), the complementary-native theorem again closes: the other complementary condition holds automatically because (A) funds every triangle side.

Only the following actual-native cases remain, after the physical symmetry (b\leftrightarrow c):

1. (a) is an actual greatest ordinary atom of (A);
2. (b) is an actual greatest ordinary atom of (A), and (B)'s internal triangle book is exactly ({ab}).

In Case 1 choose a side funded by (B) and name it (ab), using that same physical symmetry if necessary. Thus in both cases

\[
P=ab\text{ is genuinely cofunded by }A,B.                 \tag{2}
\]

At (A), all three triangle atoms strictly dominate all private atoms, because every triangle side is funded and every triangle-private crossing pair is globally cold.

### 2.3 A private row cold on the bridge closes

If a private row (C') does not fund (ad), every private pair (d\ell) which it funds has both endpoints above both endpoints of (P=ab) at (C'). The comparisons are obtained from paid (d\ell) against cold (ad,bd,a\ell,b\ell).

At (A), the endpoint (b) of (P) dominates (d,\ell), using paid (bc) against cold (dc,c\ell). At (B), the endpoint (a) dominates (d,\ell), using paid (ab) against cold (db,b\ell). These are the two distinct matched endpoint comparisons required by the robust capped residual.

If the private books overlap, select a common private pair and apply the checked robust-pair theorem with (C') as frozen bank payer. If they are disjoint, select a pair paid by (C') and apply movable-private-bank robustness. Both yield an exit.

We may therefore suppose both private rows fund (ad). This implies

\[
d\text{ is the true greatest ordinary atom at both private rows}.
                                                               \tag{3}
\]

For example, paid (d\ell) against cold (a\ell,b\ell,c\ell) gives (d>a,b,c); paid (ad) against cold (ar) gives (d>r) for every private atom (r).

## 3. Fixing a genuine private bank and the cold complement

If the private books overlap, choose any common mate (ell_0). If they are disjoint, choose an actual private atom (ell_0) of minimum value at (A), and let (C) be its actual private-spoke payer. In the overlap case choose either actual payer as (C). In both cases let (D) be the other private row, and put

\[
Q=d\ell_0,
\qquad J=L\setminus\{\ell_0\},\quad |J|=4,
\qquad U=\{c\}\cup J=I\setminus(P\cup Q).                \tag{4}
\]

The bank is genuinely funded by (C). In the overlap case it is also genuinely funded by (D).

The following facts hold under the no-exit supposition:

\[
v_i(U)<f_i\quad\text{for all actual rows }i,              \tag{5}
\]

\[
v_i(U)<\max_{x\in P\cup Q}v_i(x)
\quad\text{for all actual rows }i.                       \tag{6}
\]

For overlapping private books, these are exactly the elementary stock and native-rich-complement steps for two cofunded disjoint pairs. To spell them out, a minimum-cardinality funded subset of (U), at its actual issuer, leaves distinct actual sponsors for (P,Q); its smaller heads are globally cold, giving an all-funded partial. Hence (U) is globally cold. If (U) buys all four atoms of (P\cup Q) at some row, assign it to that row, (P,Q) to distinct surviving actual sponsors, and bare (h) to the fourth. This is complete EFX, proving (6).

For disjoint private books, Sections 1–2 of `MOVABLE-PRIVATE-BANK-ROBUSTNESS.md` prove the stronger global cold family

\[
\mathcal F_c={W\subseteq\{c\}\cup L:|W\cap L|\le4\},   \tag{7}
\]

and the same native-rich-complement exit for the chosen singly sponsored (Q). Its concrete private-issuer repair replaces a cold mate (q) of the other private row by an outside paid mate (ell) of the issuer, strictly improving the issuer and freeing (dq) for the other actual payer. This preserves cardinality and the whole downward-closed family, so every literal head retains its global cap. If the chosen (U) is native-rich at its own (Q)-payer (C), replace any other-row mate (q\in U) by (ell_0), improving (C) and freeing the actual (D)-bank (dq). Thus (5)–(6) hold without fictitious cofunding.

By (3), the maximum on the right of (6) is (d) at either private row. Therefore every packet avoiding (a,d,\ell_0) is cold even whole at both private rows:

\[
Z\subseteq\{b,c\}\cup J,quad i\in\{C,D\}
\quad\Longrightarrow\quad
v_i(Z)\le v_i(b)+v_i(U)<v_i(b)+v_i(d)<f_i.                \tag{8}
\]

The last strict inequality uses the globally cold pair (bd). Also every pure-private subset of (J) is globally cold by (5); in the disjoint case every pure-private subset of (L) of size at most four is globally cold by (7).

## 4. Private and (B)-row caps for one-(a) triples

For overlapping private books, every triple (a+r+s), with distinct (r,s\in J), is cold at (B,C,D). Its three pair heads are globally cold. If its issuer is private, use the other real sponsor of (Q), the genuine (A)-bank (bc), and bare (h) at (B). If its issuer is (B), use (A:bc,C:Q,D:h). These are disjoint actual all-funded stocks.

For disjoint private books, the same statement holds for every distinct (r,s\in L), even if one of them is (ell_0). A (B)-issuer has the stock using (A:bc) and any actually paid private spoke avoiding (r,s). For a private issuer, say (C), use a (D)-mate outside ({r,s}) if one exists. If all (D)-mates lie inside ({r,s}), choose one such mate (q) and an outside private atom (ell). The two disjoint books cover all five private atoms, so (ell) is a (C)-mate while (q) is cold at (C). Paid (d\ell) versus cold (dq) gives (v_C(\ell)>v_C(q)). Replace (q) in the funded triple by (ell), use (D:dq,A:bc,B:h), and obtain all-four-funded EFX. All pair heads of the replacement are still globally cold.

We have thus proved the exact caps

\[
v_i(a+r+s)<f_i\qquad(i=B,C,D),                           \tag{9}
\]

for (r,s\in J) in the overlap case and for (r,s\in L) in the disjoint case.

## 5. An elementary constrained cut-and-choose

Let (t\in K) be the actual greatest ordinary atom of (A) selected in Section 2.2. Divide the four physical private atoms (J) between the two fixed bases ({t}) and (K\setminus\{t\}). Among the sixteen divisions choose one minimizing the absolute difference of the two packet values at (A). Call its packets (X,Y), with (t\in X).

This cut is literal EFX at (A). If a dearer packet has a private atom, its least-valued atom is private because every triangle atom is strictly greater than every private atom at (A). If deleting that least atom still left more than the other packet, moving this one private atom would strictly reduce the absolute difference, contrary to minimality. If a packet consists only of its fixed two-atom base, each of its singleton deletion heads is at most (t), which is in the other packet. A fixed singleton base creates no positive deletion head. These observations cover all literal heads of both packets.

Both packets have value at least (v_A(t)) at (A): one contains (t), and the other contains a funded triangle pair. Give (B) its preferred one of (X,Y), and give (A) the other. The division is internally literal EFX: (B) is envy-free even for the other whole receipt, and (A) guarded every head of either possible rival receipt when cutting.

Both actual owners now buy every ordinary singleton. This is immediate at (A) from its true greatest atom (t). At (B), its greatest ordinary atom lies in (K), and its preferred packet is at least as valuable as every singleton in either packet, which together contain all three labels of (K). Thus it buys that greatest atom, regardless of which packet it selected.

Freeze (C:Q) and give (D) bare (h). This uses all ten physical goods. The two cut-and-choose rows already buy the bank's singleton heads. The private rows are genuinely funded and buy all atomic heads. It remains only to verify that both private rows buy every literal head of the two cut packets. Equation (8) buys even the whole packet which does not contain (a). We check the packet containing (a) separately in the two remaining native cases.

## 6. The native of (A) is (a)

The packet containing (a) is (X=\{a\}\cup S), for some (S\subseteq J); the other is (Y=\{b,c\}\cup(J\setminus S)).

If (|S|\le3), every head of (X) is a globally cold pair, a pure-private triple, or a triple covered by (9), or a subset of one of these. Both private rows buy every such head from their marker floors. Equation (8) buys (Y) even whole, so the complete allocation of Section 5 is literal EFX.

The only remaining possibility is (X=\{a\}\cup J) and (Y=bc). Because the cut is EFX at (A),

\[
v_A(bc)\ge v_A(a)+
\text{the sum of the three greatest private values in }J. \tag{10}
\]

The head (J) obtained by deleting (a) is globally cold by (5). Consider another actual head (H=a+r+s+t\subset X), and suppose a private row funds it.

In the overlap case, assign (H) to its actual private issuer, (Q) to the other real private sponsor, (bc) to (A), and bare (h) to (B). At (A), (10) buys even (H) whole. At (B) and the other private row, all its literal heads are cold by (9) or (5). All pair heads are atomic. This is all-four-funded literal EFX.

In the disjoint case, use a mate of the other private row outside (H) if one exists. Otherwise all of that other row's mates are among the three private labels of (H); replace one of them by an outside paid mate of the issuer exactly as in Section 4. The resulting funded packet (H') is still (a) plus three distinct private labels, and its freed private mate supplies a genuine disjoint bank at the other private row. Assign (A:bc) and (B:h).

At (B) and the other private row every head of (H') is cold by the global disjoint-book version of (9) or (7). At (A), a pure-private triple head is cold by (7). Any other head is (a) plus two private labels. The chosen (ell_0) is a least-valued private atom at (A), so the sum of any two private values in all of (L) is at most the sum of the three greatest private values in (J). Equation (10) therefore buys every such head. Hence this is again all-four-funded literal EFX.

Thus no private row funds any of the quartet heads (H). Both private rows buy every literal head of (X). The complete allocation in Section 5 is EFX, closing this native case.

## 7. The native of (A) is (b), and (B) funds only (ab) internally

Now the cut packets are

\[
X=\{b\}\cup(J\setminus S),\qquad Y=\{a,c\}\cup S.
\]

The set (S) has at most two labels. Otherwise (X) has at most two labels and is cold at (A): it is the singleton (b) or a globally cold (b)-private pair. Yet deleting one private atom from (Y) leaves the (A)-funded pair (ac) in the head, violating the literal EFX of the cut.

If (|S|\le1), every head of the (a)-packet (Y) is an ordinary pair or singleton. All pairs in this packet are cold at both private rows, since no private row funds a triangle side or a triangle-private crossing. Equation (8) buys (X) even whole. The complete allocation therefore works.

It remains that (S=\{r,s\}), while (J\setminus S=\{q,t\}). The cut's literal EFX at (A) gives

\[
v_A(X)=v_A(b+q+t)\ge v_A(a+c+r)\ge v_A(ac)\ge f_A.      \tag{11}
\]

Thus the physical triple (X=b+q+t) genuinely funds (A), and all its pair heads are globally cold.

The (Y)-head (c+r+s) is cold even whole at both private rows by (8). Its head (a+r+s) is cold there by (9). Only (ac+r) and (ac+s) remain. Let (H=ac+r), the other case being identical, and suppose a private row funds (H).

In the overlap case, assign (H) to that private issuer, (Q) to the other real private sponsor, (X) to (A), and bare (h) to (B). These packets are disjoint. Equation (11) makes (A)'s actual cash buy the head (ac); the other heads (ar,cr) are globally cold. At (B), (ac) is cold because its internal triangle book is exactly ({ab}). At the other private row, every triangle pair is cold. All heads of (X) are globally cold. This is all-four-funded literal EFX.

In the disjoint case, first suppose the actual issuer has a private paid mate (p\ne r). This physical atom lies outside (H). Paid (dp) against the globally cold (dc) gives (v_i(p)>v_i(c)). Replacing (c) in (H) by (p) gives a funded (a+r+p), contrary to the global disjoint-book cap (9).

Otherwise the issuer's nonempty private mate set is exactly ({r}). It cannot be (C), because (C) funds the fixed (d\ell_0) and (ell_0\ne r\in J). Hence the issuer is (D), while (C) pays every private mate other than (r), including the actual fixed bank (Q). Use

\[
A:X,\qquad D:H,\qquad C:Q,\qquad B:h.
\]

All literal comparisons are precisely the checked ones in the overlap stock above: (A) buys (ac) by (11), (B) is cold on (ac), the private bank owner is cold on triangle pairs, and all other triple heads are globally cold. This is all-four-funded EFX.

Thus neither (ac+r) nor (ac+s) funds either private row. Every literal head of (Y) is cold there. Together with (8), the complete allocation of Section 5 is EFX. This closes the last native case.

## 8. Scope and verification boundary

The sole-author cases and the two-plus-two cases exhaust all actual payer books on the exact graph (1). Sections 2–7 therefore close the whole triangle-plus-six-spoke physical graph at the original selected prices, conditional only on the already assigned source inlet and the explicitly stated checked robust/capped smaller-agent imports.

The new constrained cut-and-choose proof keeps the four leftover private goods physical; it does not replace them by pads. The preferred cut receipt remains at its actual choosing row. In every contradictory stock, actual funded receipts are reassigned only where their actual funding is proved, and every literal head is checked at each other actual row. The arguments using (11) rely on (A)'s genuine value of the opposite physical trio; they never pretend that its funding transfers to (B) merely because (B) may choose that trio in the prospective complete allocation.

No Lean has been written or run, no GitHub Actions have been invoked, and this result does not purport to close the other Pro074 graph shapes.
