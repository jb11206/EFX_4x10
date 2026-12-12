# Pro074: the whole sole-triangle, six-spoke signed subfamily

## Theorem and exact scope

Let the nine ordinary physical goods be

\[
I=\{a,b,c,d\}\sqcup L,\qquad |L|=5,
\]

and let the tenth good be the common strict favourite \(h\). At each actual row \(i\), put \(f_i=v_i(h)\), with

\[
f_i>\max_{x\in I}v_i(x).
\]

Valuations are additive and nonnegative. Funding means value at least the same actual \(f_i\). Suppose the full union of funded ordinary physical pairs is exactly

\[
E=\{ab,ac,bc,ad\}\cup\{d\ell:\ell\in L\}.            \tag{1}
\]

One actual row \(A\) funds all three sides of \(K=\{a,b,c\}\), and no row other than \(A\) funds a side of \(K\). The pair \(ad\) may or may not be funded by \(A\); all its actual outside sponsors and all actual cosponsors of the private spokes \(d\ell\) remain unrestricted.

Use the genuine source supplied for this row \(A\) by the standing inlet. It is an actual literal EFX partial allocation, at these same prices,

\[
A:R,\qquad B:T,\qquad C:U,\qquad D:\{h\},
\qquad\text{sole free good }g\in I,                    \tag{2}
\]

where \(A,B,C,D\) are four different actual rows, the displayed ordinary rooms and \(g\) partition \(I\), and

\[
\max_{x\in I}v_A(x)<v_A(R)<f_A,
\qquad v_B(T)\ge f_B,
\qquad v_C(U)\ge f_C.                                \tag{3}
\]

**Conclusion.** There is either a complete literal EFX allocation or an all-four-funded literal EFX partial at these unchanged prices. Consequently no original bad profile in this signed subfamily exists.

This closes every actual price and source instance satisfying (1)–(3) and the stated sole-triangle authorship. It is a whole signed subfamily of Pro074, **not the whole Pro074 worksheet**. Its proof does not require an activity lower bound, a no-individual-K4 theorem, Pareto saturation, or maximality beyond the explicit source interface (2)–(3). It never assumes that \(R\cup\{g\}\) funds \(A\).

## 1. Elementary actual-price facts

Write \(S=R\cup\{g\}\). Suppose for contradiction that there is neither a complete literal EFX allocation nor an all-four-funded literal EFX partial.

### A pays no private spoke

For every \(\ell\in L\), row \(A\) cannot fund \(d\ell\). Indeed, \(bc\) is funded at \(A\), whereas \(b\ell\) and \(cd\) are absent from (1), hence cold at every row. If \(A\) funded \(d\ell\), additivity would give

\[
2f_A\le v_A(bc)+v_A(d\ell)
      =v_A(b\ell)+v_A(cd)<2f_A,
\]

a contradiction. Each actual payer of \(d\ell\) therefore differs from \(A\). Each such spoke has at least one actual payer because it belongs to the exact union (1).

### Globally cold heads of a triangle-free trio of the needed form

Every trio \(W\subseteq I\) that avoids \(d\) and contains at most one label of \(K\) has all its physical pair heads cold at every row. Such a pair neither lies within \(K\) nor contains \(d\), so it is absent from (1). Thus

\[
v_i(W\setminus\{w\})<f_i
\quad\text{for every actual row }i\text{ and every }w\in W. \tag{4}
\]

This fact will also be used for a pure trio contained in \(L\).

## 2. Exhaustive source-width reduction

The pool \(S\) contains no \(A\)-funded pair. Otherwise give that pair to \(A\), retain the other three actual rooms in (2), and release unused ordinary goods. The new \(A\) receipt is at least \(f_A>v_A(R)\), so it buys all unchanged rival heads. Each other row is funded and buys the new pair's singleton heads. This is a forbidden all-four-funded literal EFX partial.

A continuing room of width at least three cannot contain an \(A\)-funded pair either: delete an actual third good of that room. Its remaining literal head still contains the paid pair and costs at least \(f_A>v_A(R)\) to \(A\), contradicting the original EFX comparison.

Each of \(S,T,U\) therefore contains at most one label of \(K\). For \(S\) and wide continuing rooms this follows because every two labels of \(K\) form an \(A\)-paid pair. An exact two-good continuing room cannot contain two \(K\)-labels because its actual owner differs from \(A\) and is funded, whereas no such row pays a triangle side. Since \(S,T,U\) partition all three \(K\)-labels, **each contains exactly one**.

The strict native bound in (3) implies \(|R|\ge2\), hence \(|S|\ge3\). Every funded ordinary continuer has width at least two because \(h\) strictly exceeds every ordinary singleton at its actual owner. An exact pair continuer must contain one \(K\)-label and be funded by a row other than \(A\). The only such physical paid pair allowed by (1) is \(ad\). Thus there is at most one exact pair continuer.

If neither continuer is exact, the nine ordinary goods force

\[
|S|=|T|=|U|=3.                                      \tag{5}
\]

If there is an exact continuer, name its actual owner \(B\), so \(T=\{a,d\}\). The other continuer has width at least three. The only possible widths are

\[
(|S|,|U|)=(3,4)\quad\text{or}\quad(4,3).            \tag{6}
\]

These are all physical source possibilities. Naming an actual continuing owner in a case does not select a different source or identify owners across nominations.

## 3. One safe-trio stock construction

Suppose an actual continuing trio \(W\) is funded at its actual owner \(C\), avoids \(d\), and contains exactly one label of \(K\). Suppose \(\ell\in L\setminus W\) and a real payer \(V\) of \(d\ell\) differs from \(C\). It also differs from \(A\), by Section 1.

The following is a physical partial allocation to four different owners:

\[
A:K\setminus W,\qquad V:\{d,\ell\},\qquad C:W,
\qquad\text{remaining row}:\{h\}.                   \tag{7}
\]

The first packet is a funded triangle side. It is disjoint from \(W\), and it is disjoint from \(\{d,\ell\}\) because both latter labels lie outside \(K\). The trio avoids \(d,\ell\). All four owners fund their own original marker. Every deletion from either pair exposes one ordinary singleton, every deletion from \(W\) exposes a globally cold pair by (4), and deletion from bare \(h\) exposes the empty set. These are all the literal heads. Hence (7) is an all-four-funded literal EFX partial.

The new bare holder may differ from the old bare holder. Global coldness of the trio heads, rather than a transferred old receipt, buys every needed comparison for that new holder.

## 4. Every three-good pool with d outside it appends

Suppose \(|S|=3\) and \(d\notin S\). Since \(S\) has exactly one \(K\)-label, it consists of that label and two members of \(L\). All three of its literal pair heads are globally cold by (4).

Append the actual free good \(g\) to \(A\)'s old room \(R\), obtaining

\[
A:S,\qquad B:T,\qquad C:U,\qquad D:\{h\}.            \tag{8}
\]

This allocation is complete. \(A\)'s own receipt weakly increases and all its rival rooms are unchanged, so all of its old outgoing comparisons persist. Every other row remains genuinely funded and buys every new head of \(S\) by (4). All other comparisons are unchanged from the actual source. Thus (8) is complete literal EFX.

This disposes of **all** all-trio sources with \(d\) in a continuing room, and of the exact-\(ad\)/quartet source in (6). No special payer subdivision is needed in those cases.

## 5. A three-good pool containing d gives safe stock

Suppose \(|S|=3\) and \(d\in S\). Then

\[
S=\{z,d,\ell\},\qquad z\in K,\quad\ell\in L.
\]

Neither continuer can be the exact pair \(ad\), because \(d\) is in \(S\). Hence both continuers are trios by (5); both avoid \(d\) and each has one \(K\)-label.

Choose any real payer \(V\) of the physical edge \(d\ell\). This row differs from \(A\). Of the two different actual continuing owners, choose one different from \(V\), and retain its trio \(W\). Since \(\ell\in S\), it is outside \(W\). Apply (7). This is the forbidden all-four-funded partial.

## 6. The four-good pool and exact ad bank

The only remaining widths are \(|S|=4\), \(T=\{a,d\}\) at actual owner \(B\), and a funded trio at actual owner \(C\), say

\[
U=\{x,u,v\},\qquad x\in\{b,c\},\quad u,v\in L.
\]

Choose any private label \(\ell\in L\setminus\{u,v\}\). There are three such physical labels. If any real payer \(V\) of \(d\ell\) differs from \(C\), apply (7) with \(W=U\).

Otherwise \(C\) itself funds \(d\ell\). The physical pair \(dx\) is absent from (1), because \(x\) is \(b\) or \(c\). Consequently

\[
v_C(d)+v_C(\ell)\ge f_C>v_C(d)+v_C(x),
\quad\text{so}\quad v_C(\ell)>v_C(x).
\]

The pure trio

\[
U'=\{u,v,\ell\}
\]

therefore satisfies \(v_C(U')>v_C(U)\ge f_C\). Use the actual physical allocation

\[
A:\{b,c\},\qquad B:\{a,d\},\qquad C:U',\qquad D:\{h\}. \tag{9}
\]

Its packets are disjoint. \(A\) funds \(bc\), \(B\) retains its true funded bank \(ad\), \(C\) funds the improved pure trio, and \(D\) holds bare \(h\). The trio's three heads are globally cold private pairs; every pair head is an ordinary singleton, and the bare head is empty. Thus (9) is an all-four-funded literal EFX partial.

Sections 4–6 exhaust (5)–(6) and contradict badness in every case. This proves the theorem.

## Mapping to Pro074 and verification boundary

The union in (1) has exactly nine distinct edges. It contains the physical triangle \(abc\). The set \(\{a,b,d\}\) is a vertex cover. A two-vertex cover would need two \(K\)-labels to cover the triangle, leaving every private edge \(d\ell\) uncovered. Thus its minimum physical cover is exactly three. Any instance of this signed family with at least three actual active rows lies in the assigned Pro074 leaf and is now excluded.

The conclusion requires the genuine source (2)–(3), supplied by the standing Pro003 inlet at the same actual prices. It uses no source for any other nominee, no price movement, no new funding sign, no structural-to-price realizability assumption, and no numerical enumeration. A four-funded partial is the authorized bad-inlet contradiction and has complete EFX only through the separately established funded-seed completion theorem.

No Lean was written or run. Every allocation word and every literal deletion is checked directly above. There is no finite replay dependency for this hand subfamily theorem.
