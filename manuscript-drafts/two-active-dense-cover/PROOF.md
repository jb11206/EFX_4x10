# Two active rows and a two-vertex cover with at least fourteen paid edges

**Theorem.** At the genuine common-favourite marked source, exactly two active rows, a triangle-bearing physical graph with a two-vertex cover, and at least fourteen paid ordinary pairs are incompatible with the bad-profile hypotheses. The two exact assigned leaves are W110 (fourteen) and W116 (fifteen). A two-vertex cover on nine goods meets at most fifteen pairs, so no higher count occurs. The hypothesis that a triangle exists is automatic at fifteen. This is one local argument; the common source and four-funded completion theorems are separate dependencies.

### Exact standing inlet

There are four labelled rows and ten distinct goods. The actual common favourite is $h$; the nine ordinary goods form $I$. Each $v_i$ is additive, every good has nonnegative value in every row, and

$$
 f_i=v_i(h)>M_i:=\max_{x\in I}v_i(x).
$$

A receipt $X$ is **funded at row $i$** if $v_i(X)\ge f_i$. A physical ordinary pair is **paid at $i$** if it is funded there. A pair that is not paid at $i$ has value strictly below $f_i$. An inactive row pays no ordinary pair. In particular any funded receipt of an inactive row affords every ordinary pair and every ordinary atom.

Literal EFX means

$$
 v_i(X_i)\ge v_i(X_j\setminus\{x\})
 \quad(i\ne j,\ x\in X_j).
$$

Every deletion is of a real physical good. No deletion is suppressed according to its value. The selected global inlet is positive. The local proof also permits zero-valued ordinary goods under the same source and strict singleton-floor hypotheses; it does not extend the source existence theorem to different prices.

Assume for contradiction that there is neither a complete literal EFX allocation nor a literal EFX partial in which all four actual receipts are funded. For each nominated row $W$, the actual attained-source inlet supplies a literal EFX partial

$$
 W:U,\qquad J:P,\qquad K:Q,\qquad R:\{h\};
 \qquad \text{one ordinary good }g\text{ free},
 \tag{1}
$$

where $J:P$ and $K:Q$ are genuinely funded and

$$
 M_W<\eta_W:=v_W(U)<f_W.
 \tag{2}
$$

The value $\eta_W$ is the upper bound for **every eligible partial** with $W$ ordinary, another row bare on $h$, and the other two distinct ordinary owners genuinely funded; the comparison partial may leave arbitrarily many ordinary goods free. Consequently an eligible literal EFX recut with $W$'s value strictly above $\eta_W$ is impossible: below $f_W$ it violates maximality, and at or above $f_W$ it is a forbidden four-funded partial.

The common attained-source theorem is used with exactly this eligibility condition. In particular the proof never assumes $v_W(U\cup\{g\})\ge f_W$, and never identifies the actual upper marker with $\eta_W$.

For distinct goods, $xy$ denotes the unordered physical pair $\{x,y\}$. We write $W(X)$ for $v_W(X)$, and sometimes $X+x$ for the disjoint union $X\cup\{x\}$. All recuts explicitly preserve disjointness. A source may be replaced by another explicitly verified source with the same nominated physical room and value; independently attained sources are never identified with one another.

## 1. Physical graph and elementary source facts

### 1.1 The graph for each count

Let $\{u,v\}$ be a two-good cover, and put $F=I\setminus\{u,v\}$, so $|F|=7$. Every edge is $uv$ or one of the fourteen hub-to-$F$ spokes. If $uv$ were absent, the graph would be bipartite, contrary to its triangle. Thus $uv$ is paid, and at most one of the fourteen spokes is missing. By naming a fully joined hub $u$, there is a set $Z\subseteq F$ of size zero or one for which
$$
 E=\{uv\}\ \cup\ \{ux:x\in F\}
       \cup\ \{vx:x\in F\setminus Z\}.
 \tag{3}
$$
At fourteen $Z$ is a singleton; at fifteen it is empty. Every exterior pair in $F$ is cold in every actual row. The hub $u$ has seven exterior neighbours and $v$ has at least six. The proof proceeds directly from the actual graph; it does not assert that every hypothetical sponsor assignment is realisable.

Denote the two actual active rows by $A,B$. The other two rows are inactive.

### 1.2 Independent parts at a nominated source

In (1), put $S=U+g$. Then $|U|\ge2$, $|S|\ge3$, and both ordinary funded keepers have at least two goods.

No $W$-paid pair lies in $S$. Otherwise give that pair to $W$, retaining both funded ordinary keepers and bare $h$. The new $W$-receipt exceeds $\eta_W$, so it preserves every old outgoing comparison. All its new heads are ordinary singletons, affordable to the other funded rows. This is a literal four-funded partial.

Every pair in a continuing keeper of size at least three is also $W$-cold. Delete a third physical good of that keeper: the resulting old head contains the pair, and old EFX bounds it by $\eta_W<f_W$. Thus $S$ and all continuing rooms of size at least three are independent sets in $W$'s actual paid graph.

### 1.3 The other active row is an ordinary keeper

Nominate an active $W$, and call the other active row $V$. If $V$ held bare $h$, both ordinary keepers would be inactive and would need at least three goods each. The exact widths would therefore be (2,3,3) for $U,P,Q$. Append $g$ to $W$. The two inactive funded keepers afford all new pair heads. If $V$ does also, this completes EFX. Otherwise $V$ vetoes an actual pair $e\subseteq U+g$, with $V(e)>f_V$. Use

$$
 W:\{h\},\qquad V:e,\qquad J:P,\qquad K:Q.
 \tag{4}
$$

Both changed rows improve over their old receipts, so afford the old heads of $P,Q$; the unchanged funded keepers afford the new singleton heads. This is four-funded literal EFX. Thus $V$ must be an ordinary keeper.

Write any surviving source of active $W$ as

$$
 W:U,\quad V:P,\quad C:Q,\quad D:\{h\};\quad g\text{ free},
 \tag{5}
$$

where $C,D$ are inactive. Since $|U|\ge2, |P|\ge2, |Q|\ge3$ and the three rooms contain eight ordinary goods, the only widths $(|U|,|P|,|Q|)$ are

$$
 (2,2,4),\qquad (2,3,3),\qquad (3,2,3).
 \tag{6}
$$

### 1.4 Two safe maximality comparisons

If $|U|=2$, replacing either member of $U$ by the free good changes only singleton heads. Hence maximality gives $W(g)\le W(a)$ for every $a\in U$.

The same conclusion holds when $U$ is a pure exterior trio and $g\in F$: replacement exposes only globally cold exterior-pair heads. In this case every three-good head of $U+g$ has $W$-value at most $\eta_W$.

## 2. The pairquiet-seven flexible-bank lemma

The following lemma is proved here, including the source and secondary-choice hypotheses. It does not rely on a fixed lower count.

**Lemma.** Let a physical pair $P$ have a seven-good complement $L$ whose every pair is cold in every row. Suppose an actual source has the form

$$
 W:U,\quad J:P,\quad K:T,\quad R:\{h\};\quad g\text{ free},
 \tag{7}
$$

where $U,T\subseteq L$ are trios, $J:P,K:T$ are genuinely funded, and $W(U)=\eta_W$ has the maximality and singleton floor above. Suppose, for every $x\in L$, $W$ funds some physical pair in $P+x$. It suffices that $W$ funds $P$. Then (7) cannot survive.

**Proof.** Among sources with this same physical $U,P$ and these same row labels, choose one maximizing $K(T)$. The family is finite and nonempty. Only replacements preserving that family will use this secondary choice.

Call two disjoint funded $L$-trios at two distinct rows other than $W$ a *clash*. Exactly one $x\in L$ lies outside their union. Give $W$ its funded pair inside $P+x$, retain those two funded trios, and give the last row bare $h$. Every head is a cold $L$-pair, an ordinary singleton, or empty. Thus a clash is forbidden four-funded literal EFX.

By the same safe-exchange argument as in Section 1.4, using the cold $L$-pair heads of each replacement trio, $W(g)\le W(a)$ for every $a\in U$. Therefore $W$ buys every trio head of $U+g$, even whole, from $\eta_W$.

Append $g$ to $W$. A veto by $J$ or $R$ funds a trio head disjoint from the old funded $K:T$, creating a clash. So $K$ must strictly veto some head from its funded old receipt $T$.

The row $K$ cannot fund $U$. To see this, append $g$ to $K$. Completion is impossible. A veto by $J$ or $R$, together with a hypothetically funded $K:U$, is a clash. A veto by $W$ of a head $X\subseteq T+g$ gives

$$
 W:X,\quad J:P,\quad K:U,\quad R:\{h\}.
 \tag{8}
$$

Here $W(X)>\eta_W=W(U)$, so $W$ buys $U$ even whole and buys the bank's singleton heads. All remaining new heads are cold $L$-pairs or singletons. This is an eligible improvement or four funds, impossible. Hence $K(U)<f_K$, and $K$'s first veto must be a trio $g+M$, with $M\subset U$ a pair, satisfying

$$
 K(g+M)>K(T)\ge f_K.
 \tag{9}
$$

We next show that $W$ buys every head of $T+g$ from $\eta_W$. If $W(T)>\eta_W$, use $W:T,K:g+M,J:P,R:h$. If $W(g+N)>\eta_W$, with $N\subset T$ a pair, let $a$ be the unique good of $U\setminus M$ and use $W:a+N,K:g+M,J:P,R:h$. The latter improves $W$ because $W(a)\ge W(g)$. In both recuts the goods are disjoint, $K$ is funded by (9), and $W$ affords $K$'s entire new trio from its previous bound on heads of $U+g$. The other changed heads are cold $L$-pairs or bank singletons. Both recuts contradict maximality or no-four-funding. This proves the claimed head bound.

For $b\in T$, replacing $b$ by $g$ at $K$ is therefore a valid source of the same secondary family if it improves $K$: $W$ even affords the new trio whole; $J,R$ afford its cold pair heads; and an improved $K$ retains funding and outgoing comparisons. Hence

$$
 K(b)\ge K(g)\quad\text{for every }b\in T.
 \tag{10}
$$

Finally append $g$ to $K$. The row $W$ cannot veto. A veto by $J$ or $R$ of the head $T$ clashes with $K:g+M$. A veto of $g+N$ clashes with $K:b+M$, where $b$ is the unique member of $T\setminus N$: by (9)–(10),

$$
 K(b+M)\ge K(g+M)>K(T)\ge f_K.
$$

Every literal head has been covered, so all possibilities contradict badness. This proves the lemma. $\square$

## 3. A cofunded actual old pair is impossible

**Lemma.** In an active nominee's source (5), if $|P|=2$, then $W$ cannot also pay the actual old pair $P$.

**Proof.** Suppose $W(P)\ge f_W$. The widths $(|S|,|P|,|Q|)$ are either $(3,2,4)$ or $(4,2,3)$.

If $P=uv$, then $S,Q\subset F$. When $|S|=3$, appending completes because its heads are universally cold exterior pairs. When $|S|=4$, apply Section 2 with complement $F$ and $W$'s cofunding of $P$.

Otherwise $P=\{r,c\}$, where $r\in\{u,v\}$, $c\in F$, and $t$ is the other hub. The hub $t$ lies in $S$ or $Q$.

**Widths $(3,2,4)$.** If $t\in Q$, $S$ is a pure exterior trio and appends. If $t\in S$, $Q$ is a pure exterior four. On appending $S$ to $W$, only $V$ can veto a new pair head, since $C,D$ are inactive and funded. A vetoed pair $e\subset S$ has $V(e)>V(P)$. Use

$$
 W:P,\quad V:e,\quad C:Q,\quad D:h.
 \tag{11}
$$

The row $W$ now exceeds its old $\eta_W$, and $V$ exceeds its old $V(P)$, so both retain their exact old budgets for every three-good head of $Q$. The row $D$ retains its old $Q$-head comparisons. Every other new head is a singleton. This is four-funded literal EFX.

**Widths $(4,2,3)$, with $t\in S$.** Here $Q$ is a pure exterior trio. Of the three $t$-spokes inside $S$, at least two are globally paid, because (3) has at most one missing spoke. They are $W$-cold by Section 1.2, so the other active $V$ pays any such edge $e\subset S$. Allocation (11) is again four-funded: $Q$ now has only globally cold exterior-pair heads, and both banks have singleton heads.

**Widths $(4,2,3)$, with $t\in Q$.** Write $Q=\{t,a,b\}$; $S$ is a pure exterior four. At least one of $ta,tb$ is globally paid, is $W$-cold by old EFX, and hence is paid by $V$. Fix one such actual edge $e\subset Q$.

Append $S$ to $W$. Each newly exposed head $H\subset S$ is a pure exterior trio. If there is a veto, use the appropriate recut:

| Actual vetoer and inequality | Physical recut |
|---|---|
| $V(H)>V(P)$ | $W:P,\ V:H,\ C:Q,\ D:h$ |
| $D(H)>f_D$ | $W:h,\ V:P,\ C:Q,\ D:H$ |
| $C(H)>C(Q)$ | $W:P,\ V:e,\ C:H,\ D:h$ |

In the first row, $W$'s rise above $\eta_W$ and $V$'s rise above its old receipt preserve the unchanged $Q$-head budgets. In the second, $W(h)>\eta_W$ and $D(H)>f_D$ preserve those same old comparisons; $V,C$ afford $H$'s exterior-pair heads. In the third, every ordinary head is a singleton or an exterior pair. Thus each displayed recut is literally EFX and all four rows are funded. If no veto exists, the append itself is complete. This proves the lemma. $\square$

## 4. Every personal paid degree is at most six

**Lemma.** No actual active row has a vertex of paid degree seven or eight.

**Proof.** Suppose $W$ has such a vertex $r$. It is a hub, by (3), and has at most one $W$-cold mate among the other eight ordinary goods. It cannot belong to $S$ or any keeper of size at least three, since each is $W$-independent and would require two cold mates. Thus $r$ lies in an exact old pair $P$ at the other active $V$. If $W$ pays $P$, Section 3 applies.

Otherwise write $P=\{r,c\}$. The good $c$ is the unique cold mate of $r$, so

$$
 W(rx)\ge f_W\quad\text{for every }x\in I\setminus P.
 \tag{12}
$$

If $P=uv$, then (12) supplies $W$-paid $rx$ for every $x\in F$, regardless of which hub is $r$. For $|S|=3$ append; for $|S|=4$ use Section 2's flexible-bank condition with pairs $rx\subseteq P+x$.

If $c\in F$, repeat the physical cases of Section 3. Every recut there using $W:P$ has the following disjoint funded replacement $W:rx$, by (12):

| Source case | New $V$-room | New $C$-room | Unused choice of $x$ |
|---|---|---|---|
| $S$ mixed trio, $Q$ pure four; $V$ vetoes $e\subset S$ | $e$ | old $Q$ | the unique member of $S\setminus e$ |
| $S$ mixed four, $Q$ pure trio | a $V$-paid edge $e\subset S$ | old $Q$ | any member of $S\setminus e$ |
| $S$ pure four, $Q$ mixed trio; $V$ vetoes $H\subset S$ | $H$ | old $Q$ | the unique member of $S\setminus H$ |
| $S$ pure four, $Q$ mixed trio; $C$ vetoes $H\subset S$ | the fixed $V$-paid edge $e\subset Q$ | $H$ | the unique member of $S\setminus H$ |

All choices lie outside $P$ and outside the other new rooms. The replacement bank is genuinely funded and still has only singleton heads. Therefore every old wide-room budget used in Section 3 is preserved: $W$ rises above $\eta_W$, and whenever $V$'s budget is needed for an unchanged wide room, $V$ has improved over its actual old $P$. The bare-row veto recut already assigns $W:h$ and needs no replacement. The pure-trio append cases are unchanged. Hence every case exits. $\square$

## 5. Both active rows pay the hub edge

Suppose $uv$ is cold at $A$. That row cannot pay $ux$ and $vy$ with distinct exterior $x,y$: the sum of those two funded inequalities is at least $2f_A$, whereas the cold $uv$ and the globally cold exterior pair $xy$ have total strictly below $2f_A$, despite involving exactly the same four atom values.

Thus $A$'s spokes are all at one hub, or they are exactly $ut,vt$ for one common leaf $t\in F\setminus Z$. If all are at $v$, $B$ pays all seven $u$-spokes and $uv$, giving personal degree eight at $u$. If all are at $u$, $B$ pays at least six $v$-spokes and $uv$, giving degree at least seven at $v$. In the two-spoke case, $B$ pays $uv$ and the six $u$-spokes with mates other than $t$, again degree at least seven. These contradict Section 4. Therefore $A$ pays $uv$, and the symmetric argument applies to $B$.

In particular, at either hub each active row pays at most five exterior spokes: six such spokes together with its paid $uv$ would have degree seven.

## 6. A reserve lemma for actual sponsors

For an active row $i\in\{A,B\}$, define its exterior support

$$
 L_i=\{x\in F:\ i\text{ pays }ux\text{ or }vx\}.
 \tag{13}
$$

For any $R\subseteq F$ of size at least three, form the graph whose vertices are the globally paid spokes with mates in $R$, and whose adjacency means physical disjointness. This graph is connected. If $Z\cap R=\varnothing$, any three mates give the connected six-cycle from $K_{2,3}$, and every additional spoke attaches to it. Otherwise name the single member of $Z\cap R$ as $z$ and choose two other mates $a,b$; the five spokes lie in the connected path

$$
 ua,\ vb,\ uz,\ va,\ ub,
$$

with consecutive spokes disjoint, and again every additional spoke attaches.

If no adjacent pair had distinct actual sponsors, the endpoints of every adjacency would have the same sole payer: two different payers, or a co-payer on either endpoint, would supply distinct sponsors. Connectivity would force the same sole payer on every spoke of $R$. Consequently:

> If both $L_A$ and $L_B$ meet $R$, there are two physically disjoint spokes using mates in $R$, genuinely paid by $A$ and $B$, respectively.

This is an existence argument for the actual complement in use. It does not assert that every prescribed disjoint pair has distinct sponsors.

It follows that an inactive row cannot fund a pure exterior trio $T$ if both active supports meet $F\setminus T$. Assign to $A,B$ the distinct sponsored spokes supplied above, assign $T$ to its inactive funder, and give the other inactive row bare $h$. All pair heads are singletons and all trio heads are globally cold exterior pairs. This is a literal four-funded partial.

Since every $u$-spoke is globally paid, $L_A\cup L_B=F$. Fix an active nominee, now called $A$, with

$$
 |L_A|\ge4.
 \tag{14}
$$

Use its actual attained source, with $\eta=A(U)$. We will exhaust the three widths in (6). None of the following arguments needs the support census in the working files.

## 7. Widths $(2,2,4)$: a five-good cutter–chooser

The source is $A:U,B:P,C:Q,D:h$, spare $g$, with $|U|=|P|=2, |Q|=4$. Put $q=B(P)$.

Appending $g$ to either active pair exposes only ordinary pair heads. The funded inactive rows $C,D$ afford all of them. No-completion therefore forces the other active row to veto, and in particular

$$
 B(U+g)>q,\qquad A(P+g)>\eta.
 \tag{15}
$$

Partition the five physical goods $R=U\cup P\cup\{g\}$ into two parts to maximise the smaller $A$-value. If the two values differ, among tied maximisers minimise the number of goods in the more valuable part; a cut with equal values is already EFX. The comparison cut $U\mid P+g$ shows that the maximising minimum is at least $\eta$. Because $\eta>M_A$, each part has at least two goods, so their sizes are two and three.

The chosen cut is literal EFX from either side at $A$. If a head of the more valuable part exceeded the less valuable part, move the deleted good to the less valuable part. For a strictly positive good, both resulting values strictly exceed the old minimum, a contradiction. For a zero-valued good the values stay the same, but the more valuable part loses one good, contrary to the tie-break. The more valuable part automatically affords every head of the less valuable part. This covers all physical deletions.

Let $B$ choose its preferred part and give the other to $A$. The row $A$ gets at least $\eta$, and $B$ gets at least $B(R)/2>q$, since $B(R)=B(U+g)+q>2q$. Thus both preserve their old budgets for every actual three-good head of $Q$. Mutual EFX holds by the cutter property and $B$'s choice. The inactive rows afford every new head, since both new active rooms have size at most three. The old $Q$ and bare $h$ stay unchanged. All ten goods are allocated, giving complete literal EFX.

The ordinary singleton floor forces the cut sizes two and three. The tie-break ensures that no deletion of a zero-valued physical good has been discarded.

## 8. Widths $(2,3,3)$: the inactive-trio recut

### 8.1 A funded inactive pure trio is impossible in this source width

Suppose $A:U$ has two goods, $B:T$ has three, and $C:H$ is a funded pure exterior trio, with $D:h$ and one free good $g$. Append $g$ to $A$. Inactive $C,D$ afford every new pair head, so $B$ must strictly veto an actual pair in $S=U+g$.

That pair is a spoke. It is not exterior, since exterior pairs are cold at $B$; it is not $uv$, since $A$ pays $uv$ and $S$ is $A$-independent. Hence $L_B$ meets $F\setminus H$. The set $L_A$ also meets this complement by (14). Section 6 now gives forbidden four-funded stock with $C:H$.

This argument applies to every actual one-free source of the indicated form at the same $\eta$, including sources explicitly constructed below.

### 8.2 The remaining physical source

By Section 8.1, the inactive triple $Q$ contains a hub. It cannot contain both hubs, because $uv$ would be a head unaffordable at $A$ from $\eta<f_A$. Call its hub $d$, and the other hub $c$. If $c$ belonged to $B$'s triple, $S$ would be a pure exterior trio and would append. Therefore $c\in S$, and $B$'s triple $T$ is pure exterior.

The free good cannot be $c$. If it were, the safe two-good exchanges of Section 1.4 would give $A(c)\le A(r),A(s)$ for the two exterior goods $r,s\in U$. Any $A$-paid $c$-spoke could then replace $c$ by one of $r,s$ distinct from its mate, producing a paid exterior pair. Thus $A$ would pay no $c$-spoke, so $B$ would pay all at least six actual $c$-spokes, contrary to Section 5.

Consequently the source has the exact physical form

$$
 A:\{c,r\},\quad B:T,\quad C:Q=\{d,x,y\},\quad D:\{h\};
 \quad g\in F\text{ free},
 \tag{16}
$$

where $T\subset F$ is a trio, all displayed goods are distinct, and $A(g)\le A(r)$.

Appending $g$ to $A$ forces a strict veto by $B$ of

$$
 P=\{c,t\},\qquad t\in\{r,g\},\qquad B(P)>B(T).
 \tag{17}
$$

The third possible head $rg$ is a cold exterior pair, so cannot be the veto.

### 8.3 The nominee affords every head of the enlarged active triple

We claim $A(H)\le\eta$ for every actual head $H$ of $T+g$.

If $A(T)>\eta$, use $A:T,B:P,C:Q,D:h$. If $A(g+N)>\eta$, where $N\subset T$ is a pair, use

$$
 \begin{cases}
 A:g+N,\ B:\{c,r\},\ C:Q,\ D:h,&t=r,\\
 A:r+N,\ B:\{c,g\},\ C:Q,\ D:h,&t=g.
 \end{cases}
 \tag{18}
$$

In the second row $A(r+N)\ge A(g+N)>\eta$. Every recut is physically disjoint. Both $A$ and $B$ improve over their respective old receipts, so preserve every old $Q$-head budget. The new $A$-room is a pure exterior trio, whose heads are globally cold pairs; the new $B$-room is the funded pair (17), whose heads are atoms. The inactive rows retain funding and afford these heads, and $A$'s strict singleton floor affords the bank heads. Thus each is an eligible improvement or four funds, impossible. This proves the claim for all four heads of $T+g$.

### 8.4 The last veto gives an already excluded source

Append $g$ to $B$. The row $A$ cannot veto by Section 8.3. If this is not complete EFX, an inactive row $C$ or $D$ strictly vetoes a pure exterior trio $H\subset T+g$, so genuinely funds $H$.

The row $B$ also funds the old mixed triple $Q=\{d,x,y\}$. At least one of $dx,dy$ is globally paid, since (3) has at most one missing spoke. Both are $A$-cold, because they are old $Q$-heads bounded by $\eta<f_A$. Only $B$ can pay a globally paid one. Thus $B$ funds a pair inside $Q$, and hence $Q$.

Make the following actual partial:

$$
 A:U,\quad B:Q,\quad \text{inactive vetoer}:H,
 \quad \text{other inactive row}:\{h\}.
 \tag{19}
$$

The unique spare is the unique member of $(T+g)\setminus H$; the rooms are disjoint. The physical $A$-room and its value $\eta$ have not changed. The row $A$ affords the old $Q$-heads and affords $H$ even whole by Section 8.3. The funded $B:Q$ affords $U$'s singleton heads and $H$'s exterior-pair heads. Each inactive owner is funded and affords every ordinary pair. In particular, if the former owner $C$ of $Q$ is now bare, it really does afford every head of its former mixed trio from $h$: those heads are ordinary pairs. This checks the change of bare owner directly.

Therefore (19) is an actual literal EFX one-free source at the same $\eta$, with a funded pure inactive trio. Section 8.1 excludes it. The width $(2,3,3)$ cannot survive.

## 9. Widths $(3,2,3)$: a complete three-trio allocation

The source is $A:U,B:P,C:Q,D:h$, spare $g$, with $|U|=|Q|=3, |P|=2$.

If $P=uv$, both active rows pay it by Section 5, so Section 2 applies with pairquiet complement $F$. Its secondary choice fixes $U,P$ and the keeper labels. It does not require the separate source exchange used in the next branch.

Otherwise $P=\{c,p\}$ is a spoke. The inactive funded trio $Q$ cannot be pure exterior: $L_A$ meets its complement by (14), and $L_B$ does so because $B$'s actual old spoke has mate $p\notin Q$. Section 6 would give four-funded stock. Thus $Q=\{d,x,y\}$ contains the other hub. All of $U$ and the spare $g$ are exterior, and $S=U+g$ is a pure exterior four.

If necessary, exchange the free good and $B$'s pair mate to arrange

$$
 B(g)\le B(p).
 \tag{20}
$$

This is an actual permitted source change. If $B(g)>B(p)$, replace $B:\{c,p\}$ by $B:\{c,g\}$, making $p$ free. The row $B$ strictly improves, retains funding, and preserves every old outgoing comparison. The row $A$ affords the new pair's singleton heads from its strict singleton floor; $C,D$ also afford them. All other rooms, including the same physical maximal $U$, remain unchanged. After this one exchange, relabel the pair mate as $p$ and the spare as $g$. Equivalently, one could maximize $B$'s receipt within this two-choice finite family. No independent source or marker is substituted.

Section 1.4 applied to the resulting actual source gives $A(g)\le A(a)$ for every $a\in U$. Therefore $A$ affords every trio head of $S$, even whole, from $\eta$.

Append $g$ to $B$. Inactive $C,D$ afford every new pair head, so $A$ must veto one; in particular

$$
 A(P+g)>\eta.
 \tag{21}
$$

Append $g$ to $A$ instead. An inactive vetoer would fund a pure $S$-trio $H$. Both active supports meet its complement: $A$ by (14), and $B$ through its actual pair mate $p\notin S$. Section 6 excludes such a veto. Thus $B$ must veto a trio of $S$.

Let $H\subset S$ be a $B$-most-valuable trio, and let $a$ be the unique member of $S\setminus H$. Then

$$
 B(H)>B(P),\qquad B(a)\le B(g)\le B(p),
 \tag{22}
$$

because a most valuable trio omits a least valuable good. Since $g$ is an $A$-least-valued good of $S$, we also have

$$
 A(a)\ge A(g),\qquad A(H)\le\eta,
 \qquad A(P+a)\ge A(P+g)>\eta.
 \tag{23}
$$

Use the complete physical allocation

$$
 \boxed{\quad A:P+a,\qquad B:H,\qquad C:Q,\qquad D:\{h\}.\quad}
 \tag{24}
$$

The disjoint rooms have sizes (3,3,3,1) and exhaust all ten goods. The row $A$ improves above $\eta$, retains its exact old $Q$-head budgets, and even affords $H$ whole by (23). The row $B$ improves above $B(P)$, so retains its old $Q$-head budgets. Its three comparisons to $A$'s mixed trio are precisely:

$$
 B(P)\le B(H),\qquad
 B(c+a)\le B(c+p)=B(P)<B(H),\qquad
 B(p+a)<f_B\le B(P)<B(H).
 \tag{25}
$$

The last comparison uses that $p,a\in F$ are distinct. These are all three physical heads of $P+a$. The inactive funded $C,D$ afford every new pair head. The room $Q$ and bare $h$ remain unchanged. Hence (24) is complete literal EFX, contradicting badness.

## 10. Exhaustion, dependencies, and closure

Section 1 forces the physical graph at each of the two edge counts. Sections 2–5, using only actual appointed-source comparisons and genuine funding, give personal degree at most six and payment of $uv$ by both active rows. Section 6 chooses an actual active nominee with at least four exterior mates. Its actual source has exactly one of the three widths (6), and Sections 7–9 exclude all three.

Therefore no input to either assigned leaf survives at its stated genuine bad-profile inlet. All reductions use the same prices; the second leaf has one more spoke, and the only density assumption in the proof is precisely (3). This proves the theorem.
