# At most twenty funded physical ordinary pairs

## 1. Precise setting and imported results

Let the four labelled agents be \(N\), and let the ten physical goods be
\[
G=O\mathbin{\dot\cup}\{h\},\qquad |O|=9.
\]
Each agent \(i\) has an additive valuation \(v_i\). The task's selected profile is positive and generic, with the same strict favourite \(h\) for every agent. Write
\[
f_i=v_i(h)>\max_{x\in O}v_i(x).
\]
All prices and labels in this proof are those of this actual profile.

For a bundle \(B\), a **literal head** is \(B\setminus\{x\}\) for an actual good \(x\in B\). An allocation \(X\) is literal EFX when
\[
v_i(X_i)\ \ge\ v_i(X_j\setminus\{x\})
\quad\text{for every }i,j\in N\text{ and every }x\in X_j.
\]
No deletion is omitted because of the price of the deleted good. A receipt for \(i\) is **funded** if its value is at least \(f_i\). A four-funded partial has four funded receipts and may leave goods unallocated.

The standing badness assumptions are:

1. there is no complete literal EFX allocation;
2. there is no four-funded literal EFX partial allocation.

For each row define the actual paid-pair set
\[
E_i=\{\,\{x,y\}\subseteq O:x\ne y,\ v_i(x)+v_i(y)>f_i\,\},
\qquad E=\bigcup_{i\in N}E_i,\qquad q=|E|.
\]
Genericity makes the strict definition above equivalent to funding at least the marker for ordinary pairs. A pair belongs to \(E\) once, regardless of how many agents pay it. An active row is one with \(E_i\ne\varnothing\). A cover is a set of physical ordinary goods meeting every edge of \(E\).

### 1.1 The actual designated source

The common original-marker source theorem supplies, for every nominated row \(i\), its attained eligible maximum at the same marker and a real one-free literal EFX source of the following form:
\[
i:D_i,\qquad j:E_i^{\rm old},\qquad k:W_i^{\rm old},\qquad
\ell:\{h\},\qquad z_i\text{ unassigned}.
\]
Here \(i,j,k,\ell\) are the four distinct actual rows; the three displayed ordinary bundles and \(\{z_i\}\) partition \(O\); and
\[
\max_{x\in O}v_i(x)<v_i(D_i)<f_i,\qquad
v_j(E_i^{\rm old})\ge f_j,\qquad v_k(W_i^{\rm old})\ge f_k.
\]
Consequently \(|D_i|\ge2\), and both continuing ordinary rooms have size at least two. The eligible maximum and its finite Pareto refinement are the real ones at these prices. The canonical attained-source statement also supplies the downward-price characterization used internally by the imported cap theorem.

Only one such source, for one actual rich row, is used in the new allocation argument in Section 6. Its continuing owners are whatever the genuine source supplies. There is no requirement that separately nominated sources share a continuing owner.

### 1.2 The original no-clique and personal-cap gates

At this same genuine selected marker use two separately established facts: no actual agent pays a complete ordinary four-clique, and no actual agent pays more than ten physical ordinary pairs. The first conclusion does not ban four-cliques in the uncoloured union. Neither requires three active agents. The latter is the original cap, not a cap valid only at an independently tightened marker. In the underlying one-coordinate proof, original no-clique applies before any tightening; every old paid pair remains paid on safely lowering that one marker, so a cap proved there bounds the original set by inclusion. No equality of payer books, source labels or padded-room signs is required. These shared gates and the actual nominated source above are the inputs, not conclusions of this local upper-count lemma.

## 2. Elementary paid-pair facts

Call the two most valuable ordinary goods of an active row its **native pair**. Since the actual ordinary singleton prices are generic, these two physical goods are determined.

### Lemma 2.1. Three disjoint pairs cannot have three distinct actual payers

Suppose pairwise disjoint ordinary pairs \(P_1,P_2,P_3\) were paid by distinct rows \(i_1,i_2,i_3\). Give each pair to its payer and give \(\{h\}\) to the fourth row. Every recipient is funded. The heads of the pairs are ordinary singletons, which cost less than every observer's own marker; the head of \(\{h\}\) is empty. Thus the resulting partial allocation is four-funded and literal EFX, contrary to badness. \(\square\)

We will refer to this forbidden configuration simply as a three-row matching.

### Lemma 2.2. A native pair is paid and covers its own row

The native pair \(P\) of an active row \(i\) is at least as valuable at \(i\) as any ordinary pair, so \(P\in E_i\).

If a paid pair \(\{x,y\}\in E_i\) avoided both labels of \(P\), every other pair on \(P\cup\{x,y\}\) would be at least as expensive as \(\{x,y\}\). All six pairs would therefore pay at \(i\), contradicting original no-\(K_4\). Hence \(P\) meets every edge of \(E_i\). \(\square\)

### Lemma 2.3. Domination of the pairs outside a paid native pair

Fix an active row \(W_0\) and its native pair \(P\). Let \(T=O\setminus P\), a seven-set. Row \(W_0\) pays no pair contained in \(T\), by Lemma 2.2.

For any two distinct outside rows, their paid pairs in \(T\) cross-intersect: a disjoint pair from each, together with \(W_0:P\), would violate Lemma 2.1.

If the union of the paid pairs in \(T\) has a matching of size two, both disjoint pairs must consequently be paid by the same actual outside row \(A\). Write them as \(xy\) and \(uv\), choosing \(x\) to be the most valuable of their four endpoints at \(A\). Then
\[
xy,\ xu,\ xv,\ uv\in E_A.
\]
Indeed \(xu\) and \(xv\) cost at least \(uv\).

Every pair in \(T\) paid by any other outside row must meet all four of these pairs. To meet the three spokes \(xy,xu,xv\), a two-element set must contain \(x\); to meet \(uv\), its other endpoint must be \(u\) or \(v\). It is therefore \(xu\) or \(xv\), and is already paid by \(A\). We have proved that **one actual outside row \(A\) pays the entire global pair union in \(T\)**.

Moreover, both labels of \(A\)'s native pair lie in \(T\). Otherwise that native two-cover would meet \(T\) in at most one label, which cannot cover two disjoint paid pairs in \(T\).

If the union in \(T\) has no two-edge matching, it is pairwise intersecting. A pairwise-intersecting graph is a star or a triangle: starting with \(ab,ac\), an edge avoiding \(a\) must be \(bc\), and any further edge must then lie on \(abc\). Consequently it has at most six edges on seven vertices, and if it has at least six edges it is a star. \(\square\)

## 3. A union of at least twenty-one pairs has a three-good cover

Suppose \(q\ge21\). We first rule out the possibility that \(E\) has no cover of size at most three.

Choose an active row and its actual native pair \(P_0\). Exactly fifteen pairs on nine goods meet a fixed two-set, so at least
\[
q-15\ge6
\]
global paid pairs lie outside \(P_0\). If this outside graph were pairwise intersecting, Lemma 2.3 would make it a star. Its centre together with \(P_0\) would cover every edge of \(E\), contrary to the present assumption.

The outside graph therefore has a two-edge matching. Lemma 2.3 gives an actual row \(A_0\) paying that whole outside graph, with native pair \(Q\) disjoint from \(P_0\). Every global edge meets \(P_0\cup Q\). A four-set meets
\[
\binom42+4\cdot5=26
\]
pairs on nine goods. Thus \(q\le26\), and at most five of those twenty-six possible edges are absent.

### 3.1 Two actual rows covering all present exterior spokes

Anchor the same argument at the actual native pair \(Q\). Its outside graph again cannot be intersecting, for that would produce a three-cover. Hence it is paid in full by some actual row \(W\), whose native pair \(P_1\) is disjoint from \(Q\).

If \(P_1=P_0\), put \(P=P_0\) and \(A=A_0\). Row \(W\) pays every global edge outside \(Q\), while row \(A\), with native \(Q\), pays every global edge outside \(P\).

If \(P_1\ne P_0\), the pair \(P_0\) is present outside \(Q\) and is therefore paid by \(W\). Since \(P_1\) covers \(W\)'s paid pairs, \(P_0\) and \(P_1\) meet. Rename physical labels so that
\[
P_0=\{a,b\},\qquad P_1=\{a,x\},
\]
where \(x\notin P_0\cup Q\).

Let \(L_0=O\setminus(P_0\cup Q)\). For every \(y\in L_0\setminus\{x\}\), the edge \(by\) is absent globally: it lies outside \(Q\), where \(W\) owns the entire global union, and avoids \(W\)'s native pair \(\{a,x\}\). The edge \(bx\) must be present; otherwise all global edges outside \(Q\) would meet \(a\), making \(Q\cup\{a\}\) a three-cover.

Now take \(P=P_1\) and use the four-core \(P\cup Q\), with exterior five-set
\[
L=(L_0\setminus\{x\})\cup\{b\}.
\]
There is no global edge wholly in \(L\): the old exterior pairs are absent, as are the pairs from \(b\) just proved absent. The four pairs \(xy\), for \(y\in L_0\setminus\{x\}\), are also absent, because they were old exterior-exterior pairs.

Of the fifteen possible pairs meeting \(P\), at least those four are absent. Therefore at most eleven global edges meet \(P\), and at least
\[
q-11\ge10
\]
lie outside \(P\). By Lemma 2.3 their whole union is paid by an actual row \(A\). That tail graph is covered by \(Q\), and has at least ten of the eleven possible \(Q\)-incident pairs on \(Q\cup L\). Each label of \(Q\) consequently has at least four exterior neighbours.

Any two-cover of this tail graph must contain each label of \(Q\): omitting one would require including its at least four distinct exterior neighbours. Since \(A\)'s actual native pair is a two-cover, it is exactly \(Q\). Retain the previously found row \(W\), with actual native pair \(P\).

In either case, we have obtained **distinct actual rows** \(W,A\), disjoint actual natives \(P,Q\), and an exterior five-set \(L\), with these properties:

- every global edge meets \(P\cup Q\);
- \(W\) pays \(P\) and every globally present \(P\)-to-\(L\) spoke;
- \(A\) pays \(Q\) and every globally present \(Q\)-to-\(L\) spoke;
- at most five of the twenty-six possible edges meeting \(P\cup Q\) are absent.

The two rows are distinct because their actual native pairs differ. Every core label has a neighbour in \(L\). Otherwise deleting that label from the four-core would leave a three-cover: all its remaining neighbours would lie in the other three core labels.

### 3.2 No edge can require a third payer

Every global exterior spoke and each native pair is already in \(E_W\cup E_A\). There are no exterior-exterior pairs. Thus any edge of \(E\setminus(E_W\cup E_A)\) would have one endpoint in \(P\) and one in \(Q\), and would be paid by a row distinct from \(W,A\).

Suppose \(F\) is such an edge. Let \(p\) be the unused label of \(P\), and \(r\) the unused label of \(Q\). Both have nonempty exterior neighbour sets. If those two sets admit distinct representatives \(u,v\), the paid pairs
\[
W:\{p,u\},\qquad A:\{r,v\},\qquad\text{the actual payer of }F:F
\]
are pairwise disjoint and have three distinct payers, forbidden by Lemma 2.1.

Two nonempty sets fail to admit distinct representatives only when both are the same singleton. But for both \(p\) and \(r\) to have just that one neighbour in the five-set \(L\) would require four absent spokes at each label, eight absent edges in total. At most five are absent. This is impossible.

Hence
\[
E=E_W\cup E_A,\qquad
q\le |E_W|+|E_A|\le10+10=20,
\]
a contradiction. We have proved that a union with \(q\ge21\) must have a physical three-cover.

## 4. Classifying the only remaining twenty-one-edge graph

A three-set in a nine-vertex graph meets at most
\[
\binom32+3\cdot6=21
\]
pairs. By Section 3, a union with \(q\ge21\) therefore has exactly twenty-one edges and consists of **all** pairs meeting a physical three-core
\[
K=\{a,b,c\}.
\]
Write \(L=O\setminus K\), so \(|L|=6\). The graph has all three core pairs, all eighteen core-leaf spokes, and no leaf-leaf pair.

### 4.1 Every active native is entirely in the core

A native cannot consist of two leaves, since every active native is paid and no leaf pair is in \(E\).

If an active row had native \(\{a,x\}\) with \(x\in L\), the global tail outside this pair would consist of the pair \(bc\) and the ten spokes from \(b,c\) to \(L\setminus\{x\}\). It has eleven edges and a two-edge matching. Lemma 2.3 would put all eleven in one actual row, contradicting its cap ten. Thus every active native lies in \(K\).

For a row \(R\) and a centre \(u\in K\), let
\[
L_R(u)=\{\,x\in L:\{u,x\}\in E_R\,\}.
\]
A row has nonempty sets \(L_R(u)\) at at most two centres, since its core-native pair covers its own paid graph.

### 4.2 A physical spoke obstruction

Suppose two distinct rows \(A,B\) have at least three leaf mates at one centre \(u\) and at least two at another centre \(v\). No third row can pay a spoke at the remaining centre \(w\).

Indeed, if that third spoke is \(wx\), remove \(x\) from the two mate sets. The first retains at least two leaves and the second at least one, so distinct remaining leaves can be chosen. The two corresponding paid spokes and \(wx\) would be a forbidden three-row matching.

### 4.3 The exact two-rich-row pattern

Some row \(A\) has at least three mates at a centre, say \(a\). If all row-centre mate sets had size at most two, covering each of the three centres' six spokes would require at least three nonempty row-centre incidences per centre, at least nine in total. Four rows can have at most eight such incidences. This is a contradiction.

Choose a centre \(c\) at which \(A\) has no mates. Among the other three rows, some row \(B\) has at least two \(c\)-mates. Call the third centre \(b\). The obstruction in Section 4.2 shows that all \(b\)-spokes are supplied by \(A\) or \(B\). Set
\[
k_A=|L_A(b)|,\qquad k_B=|L_B(b)|.
\]
Their union covers all six leaves.

**Case 1: both \(k_A,k_B\) are positive.**  
The actual natives of \(A,B\) are respectively \(ab,bc\); in particular \(B\) has no \(a\)-mates. At least one of \(k_A,k_B\) is at least three.

If \(k_A\ge3\), apply Section 4.2 to \(A\) at \(b\) and \(B\) at \(c\). No third row pays an \(a\)-spoke, and \(B\) has none, so \(A\) pays all six \(a\)-spokes. Its native \(ab\), these six spokes and its \(k_A\) shared spokes are distinct, giving \(7+k_A\le10\). Hence \(k_A=3\) and \(k_B\ge3\).

Now use \(A\)'s full \(a\)-star and \(B\)'s at least three \(b\)-mates. The \(c\)-star is exclusive to \(B\), and the same count gives \(k_B=3\).

If \(k_B\ge3\) was known first, use \(A\)'s at least three \(a\)-mates and \(B\)'s \(b\)-mates to obtain the full exclusive \(c\)-star. The cap gives \(k_B=3\), hence \(k_A\ge3\), and the preceding argument obtains the full exclusive \(a\)-star.

**Case 2: \(k_A=0\).**  
Then \(k_B=6\). Applying Section 4.2 to \(A\)'s \(a\)-mates and \(B\)'s full \(b\)-star makes all \(c\)-spokes exclusive to \(B\), because \(A\) has none there. Row \(B\) pays twelve spokes and its native \(bc\), contradicting the cap ten.

**Case 3: \(k_B=0\).**  
Then \(k_A=6\). Section 4.2, applied to \(A\) at \(b\) and \(B\) at \(c\), says that only \(A,B\) can pay \(a\)-spokes. Row \(A\)'s six \(b\)-spokes and its native \(ab\) leave room for at most three \(a\)-spokes; the original choice of \(A\) gives exactly three. Row \(B\) therefore pays at least the other three \(a\)-spokes. Applying Section 4.2 to \(A\) at \(b\) and \(B\) at \(a\) makes the whole \(c\)-star exclusive to \(B\). Its cap gives exactly three \(a\)-mates. Exchange the names of the shared centre and \(A\)'s outer centre to obtain the pattern from Case 1.

Thus in every remaining case there are two actual rows, denoted \(A,B\), with exact paid sets
\[
\begin{aligned}
E_A&=\{ab\}\ \cup\ \{ax:x\in L\}\ \cup\ \{bs:s\in S\},\\
E_B&=\{bc\}\ \cup\ \{cx:x\in L\}\ \cup\ \{bt:t\in T\},
\end{aligned}
\]
where
\[
L=S\mathbin{\dot\cup}T,\qquad |S|=|T|=3.
\]
Each displayed set already has ten edges, so neither row pays any additional pair. The outside two rows pay no leaf spoke. In particular the globally present core pair \(ac\), paid by neither \(A\) nor \(B\), has a genuine payer among the other two rows. Name one such payer \(C\), and name the fourth row \(D\).

Finally, \(S\) is the set of the three dearest leaves at \(A\), and \(T\) the three dearest leaves at \(B\). For example,
\[
v_A(b)+v_A(s)>f_A>v_A(b)+v_A(t)
\quad(s\in S,\ t\in T)
\]
implies \(v_A(s)>v_A(t)\). This uses the actual prices, not a structural relabelling of their order.

## 5. All pure-leaf triples and quartets are below every marker

The following allocations are physical partial allocations. Every pair displayed has its stated actual payer. We check all heads using the observers' own markers.

### 5.1 Triples

Suppose \(A\) funds any triple of leaves. Its three dearest leaves \(S\) then fund \(A\). Choose any \(t\in T\) and assign
\[
(A:S,\quad B:\{b,t\},\quad C:\{a,c\},\quad D:\{h\}).
\tag{T-A}
\]
The four bundles are disjoint and every receipt is funded. Each head of \(S\) is a leaf pair, below every marker because no leaf pair is globally paid. Heads of the two pairs are ordinary singletons, and the head of \(\{h\}\) is empty. Thus every literal EFX comparison holds. This contradicts badness.

Symmetrically, if \(B\) funds a leaf triple, use its top triple \(T\), any \(s\in S\), and
\[
(A:\{b,s\},\quad B:T,\quad C:\{a,c\},\quad D:\{h\}).
\tag{T-B}
\]

If either outside row \(J\in\{C,D\}\) funds a leaf triple \(R\), choose distinct \(x,y\in L\setminus R\). Give \(A:\{a,x\}\), \(B:\{c,y\}\), \(J:R\), and the other outside row bare \(h\). Disjointness and funding are immediate. All triple heads are globally unpaid leaf pairs; all other heads are singletons or empty. This is again forbidden.

Consequently no agent funds any leaf triple.

### 5.2 Quartets

Suppose \(A\) funds a leaf quartet. Its four dearest leaves form a funded quartet \(Q_A\), which contains all of \(S\) and one member of \(T\). Choose \(t\in T\setminus Q_A\), and assign
\[
(A:Q_A,\quad B:\{b,t\},\quad C:\{a,c\},\quad D:\{h\}).
\tag{Q-A}
\]
These bundles are disjoint and funded. Every head of \(Q_A\) is a pure-leaf triple and is below every marker by Section 5.1. The remaining heads are singletons or empty. The allocation is four-funded and literal EFX, a contradiction.

The symmetric allocation, giving \(B\) its top quartet containing \(T\), uses a remaining \(s\in S\) in \(A:\{b,s\}\) and rules out any \(B\)-funded leaf quartet.

If an outside row \(J\) funds a leaf quartet \(Q\), its two unused leaves \(x,y\) allow
\[
A:\{a,x\},\qquad B:\{c,y\},\qquad J:Q,
\qquad\text{the other outside row}:\{h\}.
\tag{Q-out}
\]
Again all literal heads are below their observers' markers.

Therefore **every pure-leaf subset of size at most four is below every actual marker**. For sizes three and four this follows from the exclusions just proved and genericity; for pairs it follows from the graph, for singletons from strict common favouriteness, and for the empty set from nonnegativity and \(f_i>0\).

## 6. The real appointed source completes by an actual append

Take the one-free source for the actual row \(A\) from Section 1.1. Let its old deficient bundle be \(D_A\), its unassigned good \(z\), and put
\[
U=D_A\cup\{z\}.
\]
Thus \(|U|\ge3\). The other three receipts are genuinely funded; two are ordinary continuing rooms and one is bare \(h\).

### 6.1 The pool contains no \(A\)-paid pair

If a pair \(P\subseteq U\) paid \(A\), replace \(D_A\) by \(P\), leaving every other receipt unchanged and leaving the rest of \(U\) unallocated. Row \(A\) would strictly improve from below \(f_A\) to above it, so its old outgoing comparisons remain valid. The new target heads are ordinary singletons, affordable to every other funded row. All four rows would therefore be funded and literal EFX, contrary to badness.

Hence \(U\) is independent in the actual graph \(E_A\).

### 6.2 An outer centre occupies an actual outside core pair

The centre \(a\) cannot lie in \(U\). At \(A\), it forms a paid pair with every leaf and with \(b\). If \(a\in U\), independence permits only \(c\) as any further label, giving \(|U|\le2\), a contradiction.

Thus \(a\) lies in one of the two actual continuing ordinary rooms. That room has size exactly two. Indeed, if its size were at least three and it contained a leaf \(x\), deleting a different actual good would leave the \(A\)-paid pair \(ax\) in a literal head. By nonnegativity that head costs more than \(f_A\), whereas \(A\)'s old receipt costs less than \(f_A\), contradicting the source's literal EFX comparison. If the room had no leaf, its only possible size-at-least-three form would be \(abc\), and deleting \(c\) would expose the \(A\)-paid pair \(ab\), with the same contradiction.

An exact \(a\)-leaf room cannot fund its outside owner, because all \(a\)-leaf spokes have the unique payer \(A\). Consequently the continuing room containing \(a\) is an exact, actually funded core pair, either \(ab\) or \(ac\). Call it \(F\), keeping its actual owner unchanged.

### 6.3 The other continuing room contains the remaining core label

Let \(W\) be the other genuinely funded continuing ordinary room. The three physical sets \(F,W,U\) partition \(O\). Since \(|F|=2\), \(|W|\ge2\), and \(|U|\ge3\), we have
\[
2\le |W|\le4,\qquad 3\le |U|\le5.
\]
Room \(W\) cannot be wholly in \(L\): every leaf subset of sizes two through four is below its actual holder's marker by Section 5, whereas \(W\) funds that holder. It therefore contains the sole core label outside \(F\). All three core labels are in the continuing rooms, so
\[
U\subseteq L.
\]

### 6.4 Every literal comparison survives the append

Append the actual unassigned good \(z\) to \(A\)'s old bundle, so that \(A\) receives \(U\). Keep all three other actual receipts unchanged.

- Row \(A\)'s receipt weakly increases. Every rival bundle is unchanged, so all of \(A\)'s old outgoing literal EFX comparisons still hold.
- Every other row retains a funded receipt. Every actual head \(U\setminus\{x\}\) is a leaf subset of size at most four, so Section 5 puts its value strictly below that observer's own marker and hence below its retained receipt.
- Comparisons between the three unchanged rows are exactly the old source comparisons.
- If self-comparisons are included in the definition, they hold by nonnegativity.

The source had exactly one free good, and that good has now been assigned. All ten physical goods are allocated exactly once. This is a complete literal EFX allocation, contradicting badness.

Therefore the full twenty-one-edge three-core graph is impossible.

## 7. Conclusion and verification boundary

If \(q\ge21\), Section 3 produces a three-cover; Section 4 then forces exactly the full twenty-one-edge three-core graph; Sections 5–6 contradict the genuine source. Hence
\[
\boxed{\left|\bigcup_{i\in N} E_i\right|\le20.}
\]

This excludes every count twenty-one through thirty-six in this upper-count case, including every actual payer configuration. Every price comparison and every allocation in Sections 2–6 is at the task's unchanged actual marker. No assumption that \(D_A\cup\{z\}\) funds \(A\) is used; the final append succeeds solely because the other funded rows afford all of its literal heads.

