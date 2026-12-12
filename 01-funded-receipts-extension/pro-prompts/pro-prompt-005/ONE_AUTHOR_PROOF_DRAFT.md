# Worksheet 5: a common actual payer and matching number at most one

## Scope

This is a complete written proof of one subtheorem of Worksheet 5. It rules out a genuine bad marked profile whose funded-pair graph has matching number at most one and has an actual row funding every physical edge. Consequently it closes count zero, count one, and the two-intersecting-edge case when the two edges have a common actual payer.

It does not by itself close two disjoint edges or two intersecting edges with disjoint payer sets. Those are separate parts of Worksheet 5. No result for three or more edges is needed for the present assignment.

The hand proof below was checked against every actual deletion and every changed physical owner map. No Lean was written or run. Existing source declarations were read only to check the exact source interface.

## 1. Model and exact hypotheses

There are four labelled agents and ten distinct physical goods. The goods are the common strictly favourite good \(h\) and a nine-good ordinary inventory \(I\). Values \(v_i\) are additive and nonnegative; at the appointed-source inlet the ordinary values are positive and subset-generic. Set

\[
f_i=v_i(h),\qquad m_i=\max_{g\in I}v_i(g).
\]

Thus \(m_i<f_i\). A physical ordinary pair is funded at row \(i\) when its value is at least \(f_i\). Write

\[
E_i=\{A\in\binom I2:v_i(A)\ge f_i\},\qquad E=\bigcup_iE_i.
\]

All of these prices are the one actual selected marked profile. They never change in this proof.

A partial allocation is physical: its four assigned bundles are pairwise disjoint subsets of \(I\cup\{h\}\). Literal EFX means

\[
v_i(X_i)\ge v_i(X_j\setminus\{g\})
\]

for every pair of different actual agents \(i,j\) and every actual good \(g\in X_j\). No good is omitted from this quantifier on account of its price.

Assume there is no complete literal EFX allocation and no literal EFX partial allocation funding all four actual agents at their respective \(f_i\).

The source hypothesis used for a designated actual row \(W\) is precisely:

1. There is a number \(\eta_W\) with
   \[
   m_W<\eta_W<f_W.
   \]
2. Every physical literal EFX partial allocation \(Y\) with \(h\notin Y_W\) and all other three actual rows funded satisfies
   \[
   v_W(Y_W)\le\eta_W.
   \]
   There is no restriction on the number of unassigned goods in this maximum.
3. This maximum has an actual one-free witness: \(W\) has an ordinary room \(R\) of value \(\eta_W\), a different row has bare \(h\), the other two rows hold funded ordinary rooms, and exactly one ordinary good \(z\) is unassigned.

These are the parts of the same-marker designated-source theorem needed here. No source is combined with an independently chosen source at a different designated row.

### Theorem 1

Under the hypotheses above, suppose \(E\) has matching number at most one and an actual row \(W\) satisfies \(E\subseteq E_W\). Then the hypotheses are contradictory.

The condition on matching number means that there are no two physically disjoint funded edges. It is a condition on physical pairs, regardless of their payers.

## 2. Fixed-bank seven-good lemma

The only nontrivial width in Theorem 1 is handled by the following lemma. We state the exact fixed-owner secondary maximum used in its proof, rather than a stronger maximum that is unnecessary.

### Lemma 2

Partition the ordinary inventory as \(I=P\sqcup L\), with \(|P|=2\), \(|L|=7\). Assume every physical pair in \(L\) costs at most \(f_i\) at every actual row \(i\). Suppose there is a genuine one-free source

\[
W:U,\qquad J:P,\qquad K:T,\qquad B:\{h\},
\qquad\text{free good }z,
\]

where \(U,T\) are disjoint triples and \(L=U\sqcup T\sqcup\{z\}\). The four displayed agents are distinct. Assume:

- \(J:P\) and \(K:T\) are funded at their actual owners;
- \(v_W(U)=\eta_W<f_W\) and \(\eta_W\ge m_W\);
- \(\eta_W\) is the unrestricted eligible maximum in hypothesis 2 above;
- \(W\) funds the actual physical pair \(P\);
- among genuine one-free sources retaining the physical room \(W:U\), the physical room and actual owner \(J:P\), and the actual bare holder \(B:\{h\}\), the receipt of \(K\) is maximal;
- there is no complete literal EFX allocation and no all-four-funded literal EFX partial.

Then this source is impossible.

Only nonnegativity, the stated ordinary-atom bounds, the displayed source, the two maxima, and the cold-pair budgets are used in the hand proof. The positive generic inlet is used upstream to supply that source with \(\eta_W>m_W\).

### 2.1. A prohibition on disjoint outside funded triples

Two different rows in \(\{J,K,B\}\) cannot fund disjoint triples \(A,C\subseteq L\). If they did, give those triples to their actual payers, give the actual pair \(P\) to its payer \(W\), and give bare \(h\) to the remaining row.

This is physical because \(A,C\subseteq L\), \(A\cap C=\varnothing\), and \(P\cap L=\varnothing\). All four receipts are funded. Every deletion of a good from either triple is a pair in \(L\), affordable at every observer from its funded receipt. Every deletion from \(P\) is an ordinary singleton, also affordable from every funded receipt. The sole deletion from bare \(h\) leaves the empty set. Thus the displayed assignment is an all-four-funded literal EFX partial, a contradiction.

We shall use this prohibition only when both the actual recipient identities and the physical disjointness of the triples have been established.

### 2.2. The designated row pays all heads of \(U\cup\{z\}\)

For any \(u\in U\), consider replacing \(W\)'s triple by

\[
(U\setminus\{u\})\cup\{z\},
\]

keeping \(J:P,K:T,B:\{h\}\) fixed. All three outside rows are funded. The new triple has only pair heads in \(L\), so all three can afford every such head. If \(v_W(z)>v_W(u)\), the new receipt is strictly more valuable than \(\eta_W\); it continues to buy all the unchanged rival heads because the old \(W:U\) did. This would be an eligible strict improvement. Therefore

\[
v_W(z)\le v_W(u)\qquad\text{for every }u\in U. \tag{1}
\]

Set \(S=U\cup\{z\}\). Every physical head of this four-good room costs at most \(\eta_W\) to \(W\). Deleting \(z\) leaves \(U\). Deleting \(u\in U\) replaces that atom by a no-dearer \(z\), by (1).

### 2.3. A genuine continuing veto produces a funded triple

Try appending \(z\) to \(W\). No old rival room changes, \(W\)'s receipt weakly increases, and the only new EFX tests are the outside rows' comparisons with the physical heads of \(S\).

Neither \(J\) nor \(B\) can veto a head \(H\) of \(S\) from its current receipt: a strict veto implies that \(H\) is funded at that actual row, and \(H\) is disjoint from the old funded \(K:T\). This contradicts Section 2.1.

If \(K\) also had no veto, the append would be complete literal EFX. Thus \(K\) strictly prefers some actual three-good head of \(S\) to \(T\).

We next prove

\[
v_K(U)<f_K. \tag{2}
\]

Suppose instead that \(K\) funds \(U\), and try appending \(z\) to \(K\). A complete EFX outcome is already contradictory. Otherwise there is a strict veto by \(W,J\), or \(B\) of an actual three-good head \(X\) of \(T\cup\{z\}\).

If \(J\) or \(B\) is the vetoer, it funds \(X\). The funded triples \(K:U\) and that outside row's \(X\) are physically disjoint and have different recipient identities, contradicting Section 2.1.

If \(W\) is the vetoer, use the physical allocation

\[
W:X,\qquad K:U,\qquad J:P,\qquad B:\{h\}. \tag{3}
\]

Here \(W\) strictly improves over \(\eta_W\). In particular, it pays every literal head of its former room \(U\), now held by \(K\), because

\[
v_W(U\setminus\{u\})\le v_W(U)=\eta_W<v_W(X).
\]

This explicitly checks the self-at-old-room comparison; it is not inferred from an old comparison with another owner. Also \(W\) pays both singleton heads of \(P\), since \(\eta_W\ge m_W\), and the bare-marker head is empty. All other rows in (3) are funded, and every new non-singleton rival head is a pair in \(L\). Hence (3) is literal EFX, has all rows except \(W\) funded, and strictly improves \(W\), contrary to the eligible maximum. This proves (2).

The veto of \(S\) obtained above therefore cannot be \(U\), since \(v_K(U)<f_K\le v_K(T)\). It has the form

\[
F=\{z\}\cup M,\qquad M\in\binom U2,
\qquad v_K(F)>v_K(T)\ge f_K. \tag{4}
\]

### 2.4. The designated row pays every head of \(T\cup\{z\}\)

There are exactly four physical heads to consider.

First, deleting \(z\) leaves \(T\). If \(v_W(T)>\eta_W\), assign

\[
W:T,\qquad K:F,\qquad J:P,\qquad B:\{h\}. \tag{5}
\]

The triples \(T,F\) are disjoint. Section 2.2 shows that \(W\) pays \(F\) even whole from \(\eta_W\), because \(F\) is a head of \(S\). Thus \(W\)'s larger receipt in (5) pays all heads of \(F\), as well as the singleton heads of \(P\). The three other rows are funded; all triple heads are pairs in \(L\), and all pair heads are ordinary singletons. Therefore (5) is an eligible strict improvement, a contradiction.

Next, deleting any \(y\in T\) leaves \(\{z\}\cup N\), where \(N=T\setminus\{y\}\). Suppose its price at \(W\) exceeds \(\eta_W\). Let \(x\) be the unique actual good in \(U\setminus M\). By (1), \(v_W(x)\ge v_W(z)\). Assign

\[
W:\{x\}\cup N,\qquad K:F,\qquad J:P,\qquad B:\{h\}. \tag{6}
\]

The two triples are physically disjoint: \(x\notin M\), \(N\subseteq T\), and \(F=\{z\}\cup M\). The new receipt at \(W\) has value at least \(v_W(\{z\}\cup N)>\eta_W\). Again it buys \(F\) even whole from its old \(\eta_W\), and buys the singleton bank heads. The other three funded rows pay all triple heads from the cold-pair budgets. This is another eligible strict improvement.

These two cases prove, for every actual \(g\in T\cup\{z\}\),

\[
v_W\big((T\cup\{z\})\setminus\{g\}\big)\le\eta_W. \tag{7}
\]

### 2.5. The fixed-owner secondary maximum

For any \(y\in T\), replace \(y\) in \(K\)'s old room by \(z\), leaving \(W:U,J:P,B:\{h\}\) unchanged. Row \(W\) pays the entire new triple by (7). The other observers \(J,B\) pay every new pair head from their old funded receipts.

If \(v_K(z)>v_K(y)\), row \(K\) strictly improves, remains funded, and continues to pay all unchanged rival heads. Thus this is a genuine one-free source with every fixed room and fixed owner preserved, and a larger secondary receipt. Its unique free good is now \(y\). The secondary maximum excludes this, giving

\[
v_K(z)\le v_K(y)\qquad(y\in T). \tag{8}
\]

No alteration of marker, pair-payer labels, or ownership of the fixed bank has occurred.

### 2.6. The final append

Append \(z\) to \(K\). Complete EFX is impossible by hypothesis. Row \(W\) cannot veto any physical head by (7), so a strict veto comes from an actual row \(O\in\{J,B\}\). Every vetoed head is a funded triple at that actual row.

If the vetoed head is \(T\), then \(O:T\) and \(K:F\) are disjoint funded triples at different outside rows, contradicting Section 2.1.

Otherwise the vetoed head is \(\{z\}\cup N\), with \(N\in\binom T2\). Let \(y\) be the unique good in \(T\setminus N\). Equations (4) and (8) imply

\[
v_K(\{y\}\cup M)\ge v_K(\{z\}\cup M)
=v_K(F)>v_K(T)\ge f_K.
\]

The funded triples

\[
O:\{z\}\cup N,\qquad K:\{y\}\cup M
\]

are physically disjoint, lie in \(L\), and have distinct outside recipients. Section 2.1 again gives a contradiction. This exhausts all physical heads of the quartet and proves Lemma 2.

## 3. Proof of Theorem 1

Choose the genuine appointed source for the actual row \(W\) that funds every edge. Write its deficient room as \(R\), its spare as \(z\), and put \(S=R\cup\{z\}\).

### 3.1. The set \(S\) contains no globally funded pair

Suppose an actual pair \(A\subseteq S\) belongs to \(E\). Since \(W\) funds every physical edge, \(v_W(A)\ge f_W>\eta_W\). Assign \(A\) to \(W\) and retain the other three old rooms.

This is physical because \(A\subseteq R\cup\{z\}\), disjoint from the other old rooms. Row \(W\) improves and pays all its unchanged rival heads. Every other row is already funded and pays all literal heads of the new pair \(A\), which are ordinary singletons. This gives a forbidden four-funded EFX partial. Therefore every pair in \(S\) is globally unpaid.

### 3.2. Exhaust the three physical widths

The deficient room \(R\) has at least two goods because \(\eta_W>m_W\). Each of the two funded ordinary continuing rooms has at least two goods because ordinary singleton prices are strictly below their actual markers. There are exactly eight allocated ordinary goods. Thus

\[
2\le |R|\le4,\qquad |S|\in\{3,4,5\}.
\]

If \(|S|=3\), append \(z\) to \(W\). Its receipt increases, the old rival rooms do not change, and every new literal head is a globally unpaid pair. Each outside observer has its actual funded receipt and pays every new head. This is complete literal EFX.

If \(|S|=5\), both funded ordinary continuing rooms are exact pairs. They are physically disjoint funded edges, contradicting the matching-number assumption.

If \(|S|=4\), the continuing ordinary rooms have sizes two and three. Name the actual pair owner \(J\) and its actual pair \(P\); name the actual triple owner \(K\) and the actual bare holder \(B\). The designated room is a triple \(U=R\). The pair \(P\) belongs to \(E\) and hence is genuinely funded at \(W\) as well as at \(J\).

Every pair in \(L=I\setminus P\) is globally unpaid. Otherwise it and \(P\) would be two disjoint paid edges. Therefore \(L\) satisfies the cold-pair budget of Lemma 2.

### 3.3. Justify the secondary source selection

Fix the physical triple \(W:U\), the actual owner and physical pair \(J:P\), and the actual bare holder \(B:\{h\}\). Among genuine one-free EFX sources retaining all of these choices and all their required funding properties, maximize \(v_K(T)\). The family is finite and nonempty, because it includes the source just obtained.

In every member, the remaining owner \(K\) has exactly three ordinary goods: eight ordinary goods are allocated, five are in the fixed \(U,P\), and \(h\) is bare at \(B\). There is exactly one ordinary spare. All these sources still give \(W\) the same attained value \(\eta_W\); its unrestricted eligible maximum remains valid. No price or actual payer changes.

This selection gives precisely Lemma 2's fixed-owner secondary premise. Lemma 2 contradicts the resulting width-four source. All three widths are impossible, proving Theorem 1.

## 4. Exact contribution to Worksheet 5

| Physical funded-pair count and payer condition | Application |
|---|---|
| \(q=0\) | Choose any \(W\); the common-payer condition is vacuous and matching number is zero. Alternatively, the source widths force \(2,3,3\) and direct append. |
| \(q=1\) | Choose any actual payer of the unique edge. It funds every edge and the matching number is one. |
| \(q=2\), edges intersect, some row funds both | Choose that actual common payer. The matching number is one. |
| \(q=2\), edges intersect, payer sets are disjoint | Not supplied by this theorem. |
| \(q=2\), edges disjoint | Not supplied by this theorem. |

The proof does not infer a third active row, select artificial edge sponsors, assert that a nearby marker has the same payer sets, or identify independently selected continuing owners.

## Sources

The full argument specialises [the one-author theorem](../../../analytical-continuation/one-author-matching-one.md) and [the fixed-bank lemma](../../../analytical-continuation/exact-eight-flexible-bank-pair-cold-hand.md). For the common marker, the eligible maximum over all partial maps and its one-free representative, see [Worksheet 3](../../../manuscript-drafts/replay-w3-complete/README.md).
