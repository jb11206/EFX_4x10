# Worksheet 11 — checked three-core part of the twenty-pair boundary

> The component below is used at the exact input in [the twenty-edge proof](PROOF.md).

## Scope

This note proves the following **conditional theorem**, including every payer/activity possibility in its scope.

**Theorem.** Let the nine ordinary physical goods be $I$, and let $h$ be a strict common favourite of four agents. Write $f_i=v_i(h)$. Work at the same positive, additive, subset-generic prices throughout. Suppose:

1. There is no complete literal EFX allocation and no literal EFX partial allocation funding all four agents at their own $f_i$.
2. For every nominated agent $i$, there is an actual EFX partial allocation consisting of bare $h$ at another agent, two ordinary rooms funding their respective owners, $i$'s deficient ordinary receipt, and exactly one free ordinary good $g$. The pool $S=X_i\cup\{g\}$ has at least three goods and contains no $i$-paid pair. The other ordinary rooms have at least two goods. All these physical packets partition $I$.
3. Every active row has a true top ordinary pair covering all its paid pairs, and pays at most ten ordinary pairs. The covering premise follows, for example, from the absence of a paid $K_4$ in each additive threshold row.
4. A true four-funded EFX partial completes. The original-price robust two-pair theorem stated in Section 5 below is available.
5. The union of actual paid pairs is a three-core join on core $\{a,b,c\}$ and six leaves $L$, with exactly one edge missing.

Then these assumptions are inconsistent. In particular, the theorem does **not** assume at least three active rows: the necessary sparse actual sponsors are derived from the row caps, physical witness, and twenty-edge graph.

Here “paid” means $v_i(T)>f_i$; “unpaid” means $v_i(T)\le f_i$. At the generic marker no ordinary subset equals $f_i$, so this convention agrees with the worksheet’s weak funding convention. No argument changes a price, asks two independently selected witnesses to share an owner, or treats a structural edge as an actual payer.

## 1. Elementary tools and literal EFX checks

### 1.1 A head-capped stock

If each of three disjoint ordinary packets funds its assigned owner, and each physical one-good deletion head is worth at most every observer's $f_i$, assigning bare $h$ to the fourth agent is a four-funded EFX partial. Ordinary pairs automatically have this head property: each head is a singleton below the common favourite. A pure leaf triple has it because no leaf–leaf pair is in the union. A pure leaf quartet has it once all pure leaf triples have been proved unpaid.

All stock exits below either use this observation or explicitly preserve an observer's old receipt comparison. A stock need not use all ordinary goods: the completion premise applies to the actual four-funded partial.

### 1.2 No three-colour physical matching

Three disjoint paid pairs with three different actual sponsors, plus bare $h$ at the fourth row, give the stock in 1.1. Hence they cannot occur. This is a consequence of no four-funded partial, not a separately selected payer convention.

### 1.3 Additive paw dominance

Fix a paid pair $P$ at row $A$ which covers every edge of $A$'s paid graph (in the applications, $P$ is the true top pair). Thus $A$ pays no edge in $I\setminus P$. In that tail, paid edges at different other rows must intersect, or they give a forbidden three-colour matching with $P$. If the tail union contains a matching of size two, some one row $B$ contains disjoint paid edges $uv,wz$: otherwise every two edges, whether at the same or different rows, intersect.

Choose $u$ largest among these four singleton values at $B$, relabelling its own edge if needed. Then $uw$ and $uz$ are paid as well, because $u\ge w,z$ and $wz$ is paid. Any edge of a different row must meet all four edges $uv,wz,uw,uz$, so must be $uw$ or $uz$. Both already belong to $B$. Thus $B$ pays the entire tail union. This argument is entirely at the actual prices.

### 1.4 What a deficient witness forbids

At a deficient row $A$, any continuing room of width at least three cannot contain an $A$-paid pair: a physical deletion of another good exposes that pair. The pool contains no $A$-paid pair by assumption. A continuing exact pair must be paid by its actual outside owner. As the pool has width at least three and both other ordinary rooms have width at least two, each continuing room has width at most four; an exact continuing pair leaves a pool of width at most five.

For the source join, the pool's no-paid-pair condition itself follows from no four-funded partial: an $A$-paid pair inside its old receipt plus the free good could replace that receipt, retaining the two funded rooms and bare $h$. The changed row improves beyond its marker and retains all old outgoing comparisons; funded outsiders afford the new pair's atomic heads. Likewise pool width at least three follows if the attained deficient receipt strictly exceeds the largest ordinary singleton. Thus these are consequences once the actual one-free witness and its receipt floor have been established.

For a full outer star at $a$, exclusive to $A$, with paid native $ab$, these facts force $a$ into an exact outside core pair. It cannot be in the pool: it can share neither a leaf nor $b$, leaving only $c$, too few companions. It cannot be in a wider continuing room: a leaf would expose a paid $a$-spoke, and the only all-core triple exposes $ab$. An exact $a$-leaf pair cannot fund an outside holder by exclusivity. Thus the outside pair is $ab$ or $ac$.

## 2. All-core colour classification

Assume all actual active top pairs lie in the core. For each row $R$ and core centre $u$, let $M(R,u)$ be its actual set of paid leaf mates. A row supports at most two centres, because its true top pair covers its pair graph. A row supporting two centres has exactly those two centres as its true top pair.

There are at least five present leaf spokes at each centre. Some row $A$ has at least three mates at some centre $a$: otherwise each centre needs at least three supporting rows, giving at least nine positive row–centre incidences, although four rows support at most eight. Choose a centre $c$ absent at $A$. Among the three other rows covering its at least five spokes, choose $B$ with at least two $c$-mates. Denote the remaining centre by $b$.

No row outside $A,B$ can pay a $b$-spoke $bx$. After deleting its physical leaf $x$, $A$ retains at least two $a$-mates and $B$ at least one $c$-mate; distinct choices give a three-colour matching. Thus all $b$-spokes are supplied by $A,B$.

If both support $b$, their actual top pairs are $ab,bc$. One has at least three $b$-mates. Suppose it is $B$. The same matching argument with $A$'s three $a$-mates and $B$'s three $b$-mates makes every $c$-spoke exclusive to $B$. If $A$ has at least two $b$-mates, $B$'s at least five $c$-mates exclude every outside $a$-spoke; $B$ itself cannot pay an $a$-spoke, so all belong exclusively to $A$. If $A$ has just one $b$-mate $x$, $B$ owns all present $b$-spokes except possibly $bx$ and every present $c$-spoke. Together with $bc$, this is at least eleven distinct edges even when the unique missing edge is a spoke, contradicting its ten-edge cap. Interchange $A,B$ for the other orientation.

If only $A$ supports $b$, it owns all present $b$-spokes. Its at least five $b$-mates with $B$'s at least two $c$-mates exclude outside $a$-spokes. If $B$ supports $a$, reorient the shared centre to $a$, obtaining the preceding case. If $B$ does not support $a$, $A$ owns the entire present $a$- and $b$-stars, at least eleven spokes, already impossible. If only $B$ supports $b$, its $b$-star with $A$'s $a$-mates excludes outside $c$-spokes; $A$ has none, so $B$ owns both the $b$- and $c$-stars, likewise impossible.

Consequently there are two actual rich rows, now named $A,B$, with true natives $ab,bc$, respectively. All present $a$-spokes are exclusive to $A$, all present $c$-spokes exclusive to $B$, and they cover all present $b$-spokes. The other two rows are sparse: they pay only core pairs. This conclusion includes any originally proposed two-active input.

## 3. The missing-core-edge cases

### 3.1 Mixed native

Suppose an actual native is $ax$, with $x$ a leaf. Outside $ax$, all ten $b/c$-to-$L\setminus\{x\}$ spokes exist. By 1.3 an actual row $B$ pays this entire tail. Its top two-cover must be $bc$: with five different mates at each centre, no other pair covers those spokes. Thus $bc$ is also paid. If $bc$ is the missing edge this is impossible outright; otherwise $B$ has at least eleven edges, contradicting the ten-edge cap.

### 3.2 All-core natives

By Section 2 the full outer stars belong to $A,B$. Each has six outer spokes and its paid native, so each has at most three $b$-mates. Since all six $b$-spokes exist, both have exactly three, with disjoint mate sets. Both ten-edge budgets are exhausted. Neither pays a foreign core edge, and the unique missing core edge is necessarily $ac$.

In $A$'s actual deficient witness, 1.4 forces an exact outside paid pair containing $a$. It must be $ab$, since $ac$ is globally absent. It is not at $B$, whose ten-edge budget contains no $a$-edge. Hence a genuine sparse $ab$ sponsor exists. Symmetrically, a genuine sparse $bc$ sponsor exists; they need not be different agents.

No row pays a pure leaf triple. For an $A$ issuer, use the sparse $ab$ sponsor, $B:c+\ell$ with any unused leaf, and bare $h$. For a $B$ issuer use sparse $bc$ and an unused $A:a+\ell$. For a sparse issuer use two distinct unused leaves for $A:a+\ell_1$ and $B:c+\ell_2$. Every head is either an unpaid pure pair or an ordinary singleton. The same stocks exclude a paid pure quartet once pure triples have been excluded; two unused leaves suffice.

Return to $A$'s witness. Its outside pair is $ab$. The other funded continuing room has width at most four and cannot be pure by the preceding exclusions. It therefore contains $c$. The actual pool is pure, of width at most five. Append the actual free good. Its every physical head is a pure set of width at most four and is affordable at every funded outsider's old receipt. $A$'s own receipt increases, retaining its outgoing old comparisons. This is complete literal EFX.

## 4. The missing-spoke case with all-core natives

Apply Section 2. Put $k_A=|M(A,b)|$, $k_B=|M(B,b)|$.

### 4.1 A sparse actual core sponsor exists; no activity inlet is borrowed

If the hole is a $b$-spoke, both outer stars are full, $k_A,k_B\le3$, and $k_A+k_B\ge5$. The possibilities, up to order, are $(2,3)$ and $(3,3)$. In the latter both budgets are full, so the present third core edge $ac$ must have a sparse sponsor. In $(2,3)$, $B$'s budget is full and has no $a$-edge; the full-star argument 1.4 for $A$ forces an outside exact $ab/ac$, which is therefore sparse.

If the hole is $a y$, then $k_A\le4$, $k_B\le3$, and $k_A+k_B\ge6$, so the possibilities are $(3,3),(4,2),(4,3)$. In $(4,3)$ both budgets are full and $ac$ must be sparse. In $(4,2)$, $A$'s full budget has neither $bc$ nor $ac$, whereas $B$'s full $c$-star forces an outside exact $bc/ac$, hence a sparse sponsor. In $(3,3)$, $B$'s budget is full. If $A$ does not pay $ac$, its global payer is sparse. If $A$ does pay $ac$, then $A$ pays both $ab,ac$ as well as every $a$-spoke except $ay$. Thus $a$ can share neither a pool nor a wider continuing room with enough compatible goods: only $y$ is compatible with $a$. It must lie in an outside exact $ab/ac$, whose holder cannot be $B$, again sparse. The $c$-hole is symmetric.

This proves an actual third active row. It does not infer activity from a separately selected lower marker.

### 4.2 Outer-deficit lemma with one hole

For a rich outer centre $r$, let $s$ be the shared centre and $z$ the other outer centre. Suppose no outsider to that rich row pays a pure leaf triple. Then either there is already a complete/four-funded exit, or $r$ lies in an exact actually paid outside core pair in its designated witness.

For a full star this is 1.4. If the unique hole is $r y$, any pool or wider continuing room containing $r$ must be exactly $\{r,z,y\}$, by the paid native $rs$, five paid $r$-spokes, and the forbidden exposed paid pairs.

If it is the pool, the continuing rooms partition $s$ and five leaves. One is a pure funded room, hence has width at least four: no outsider pays a pure pair or triple. It must be exactly a quartet $W$, with the other room an exact $s$-spoke. That spoke is at the other rich row, so $W$ is at a sparse row. Its triple heads are cheap at the outsiders by hypothesis and at the deficient target by old EFX. Keep $W$, give the target its outer spoke with the other unused leaf, give the full opposite outer star the unused $y$, and give the remaining row bare $h$. This is a head-capped four-funded stock.

If $\{r,z,y\}$ is a continuing room, the other continuing room has width at most three. It cannot be pure, so contains $s$. The pool is then pure of width at most four. Its heads have at most three leaves and are unpaid at every outsider; appending completes. Finally an exact $r$-leaf pair cannot fund an outsider: it is either the globally absent hole or an exclusive spoke. This proves the lemma.

### 4.3 No pure leaf triple

A sparse paid pure triple gives a four-funded stock with both rich outer spokes on two distinct unused leaves. There are three unused leaves and at most one outer hole, so valid distinct choices exist. A triple jointly paid by $A,B$ also gives such a stock: choose the actual sparse core pair supplied by 4.1. If it is $ab$, use the triple at $A$ and a $c$-spoke at $B$; for $bc$, reverse. If it is $ac$, choose a present $b$-spoke on an unused leaf (at most one of three choices is globally absent), use it at a true rich payer, and give the triple to the other rich row. Thus sparse and jointly rich paid triples are impossible.

Suppose $B$ pays a pure triple and $k_B\ge3$. Its three dearest leaves $T_B$ form a paid triple and all are actual $b$-mates. If a sparse row pays $bc$, use $B:T_B$, that sparse $bc$, an unused $A$-outer spoke, and $h$. Otherwise the sparse pair from 4.1 is $ab$ or $ac$. Any pure triple $T_A$ at $A$ would now win: for sparse $ab$, use $B$'s outer $c$-spoke; for sparse $ac$, use $B:b+t$ with $t\in T_B\setminus T_A$. This difference is nonempty, because equality would be a jointly paid triple. Hence no outsider to $B$ pays a pure triple.

Apply 4.2 to $B$, obtaining an outside exact $c$-core pair $E$, another continuing room $W$, and pool $S$, unless it has already exited.

* If $E=ac$ and $b\in S$, every member of $T_B$ must be outside $S$, since each makes a $B$-paid pair with $b$. Thus $T_B\subseteq W\subseteq L$. If $W$ has width three, it cannot fund its outsider; if it has width four, a head exposes $T_B$ to deficient $B$. Both are impossible. So $S$ is pure in this case.
* If $E=bc$, its owner is $A$, because sparse $bc$ already exited. If $a\in S$, $W$ is a pure funded packet at a sparse row, of width at most four. Its heads are marker-cheap at $B$ by old EFX and at all outsiders by the no-pure-triple result. Use $W$, both outer spokes on the two unused leaves, and bare $h$. The one-hole geometry permits distinct paid choices. Thus $S$ is pure here too.

If $|S|\le4$, appending passes all outsider head tests, since no outsider pays a pure triple. If $|S|=5$, $W$ is exact. The case $E=bc$ at $A$ would leave a paid $a$-spoke at a sparse row, impossible. Hence $E=ac$ is at a sparse row and $W$ is a $b$-spoke at $A$.

Append the free good. An actual veto head $N$ has four pure leaves. If it contains a $B$-paid triple, give that triple to $B$ and retain the two old exact paid pairs and bare $h$; all heads are cheap. Otherwise every head of $N$ is unpaid at every row: at $B$ by the current case, at outsiders by the no-triple conclusion. A sparse vetoer can take $N$ beside the two rich outer spokes on the omitted leaves. If the vetoer is $A$, give it $N$, retain sparse $ac$, and give $B:b+t$ for $t\in T_B\setminus N$. Such a $t$ exists, or $N$ contains the paid triple $T_B$. These are four-funded stocks. This excludes every pure triple at a row with at least three shared mates.

At least one rich row has at least three shared mates. If the other, say $A$, has only two, its outsiders now pay no pure triples. Apply 4.2 at $A$. A sparse actual $a$-core sponsor must exist: otherwise the exact outside $a$-core pair is at $B$, and the remaining continuing $W$ is sparse. If $W$ is pure, its heads are cheap at $A$ by old EFX and at outsiders by no pure triples, so retain it beside both outer spokes. If $W$ is not pure, it contains the remaining core and has width at least three (sparse rows pay no leaf spoke). The pool is then pure of width at most four and appends. Both alternatives exit.

An $A$-paid pure triple now wins immediately with sparse $ab$ and $B$'s outer spoke. With sparse $ac$, it wins using a surviving $B$-paid $b$-mate whenever $k_B\ge4$. The only remaining regime is $k_A=2,k_B=3$. The hole is in the shared star and the two actual mate sets are disjoint, because their union has size five. If a paid triple $T$ at $A$ leaves a $B$-mate unused, use it with sparse $ac$. Otherwise $T$ is exactly the three $B$-mates. Choose an $A$-mate $u$ and $t\in T$. At $A$, $b+u$ is paid and $b+t$ is unpaid, so $u$ is strictly dearer than $t$. Replacing $t$ by $u$ keeps the triple paid at $A$ and frees the actual $B$-mate $t$. Use the new triple at $A$, sparse $ac$, $B:b+t$, and bare $h$. Thus no row pays any pure triple.

### 4.4 No pure quartet, and completion

A sparse paid pure quartet has universally cheap heads and leaves two leaves for distinct rich outer spokes, so gives a four-funded stock.

Each rich outer centre now has a sparse core sponsor. Indeed apply 4.2. If its exact outside core pair were available only at the other rich row, the remaining funded continuing room would be sparse. It cannot be pure (no sparse paid pair, triple, or quartet), so contains the remaining core and has width at least three. The pool is pure of width at most four and appends. This contradiction proves the sparse sponsor.

If $B$ pays a pure quartet, its four dearest leaves $Q_B$ do so and contain all its shared $b$-mates: $k_B\le4$ and the mate set is an upper segment in $B$'s leaf order. Choose a sparse $c$-core sponsor. For $bc$, give $A$ an outer $a$-spoke on an omitted leaf; one of the two choices is present. For $ac$, both omitted leaves are $B$-unpaid $b$-mates, at most one is the global hole, and any present one is paid by $A$. Use that $A$-spoke, the sparse pair, $B:Q_B$, and bare $h$. All heads are cheap by the triple exclusion. The symmetric argument excludes an $A$-paid quartet.

In an $A$-deficit witness, 4.2 now gives an exact outside $a$-core pair. The other continuing room is funded, has width at most four, and cannot be pure, so contains the remaining core. Its pool is pure of width at most five. Appending the actual free good passes every literal outsider head test by the pair/triple/quartet exclusions. The target only improves. This completes the all-core missing-spoke case.

## 5. Robust two-pair theorem used in the mixed case

The exact reused result is [robust-two-pair-stock-capped-residual.md](../../../analytical-continuation/robust-two-pair-stock-capped-residual.md), at the pinned commit indicated in the link.

At the original actual prices, let $P,Q$ be disjoint physical ordinary pairs. Suppose $i$ each has at least two actual sponsors and their sponsor union has at least three rows; $ii$ one $Q$-sponsor $B$ values each $Q$-atom at least either $P$-atom; and (iii) two different rows other than $B$ can be matched to the two $P$-atoms so that each matched atom covers both $Q$-atoms at its assigned row. Then complete EFX exists.

Put $U=I\setminus(P\cup Q)$, of size five. A globally minimal funded subset of $U$, if any, is head-capped and leaves distinct surviving sponsors for $P,Q$. If $U$ is everywhere marker-cheap and at some row covers every marked singleton, giving it to that row with surviving sponsors and bare $h$ is complete EFX. Otherwise $U$ is below a marked atom, hence below $h$, at every row. Split $P$ according to (iii), use two-agent retaining completion on $P\cup U$, and then the capped three-agent eight-good theorem with $h$ as the third row's floor. The two $P$-marks must separate: otherwise a different $h$-free recipient is confined to $U$, contradicting either its retained $h$-floor or its EFX comparison with an exposed $P$-atom. At $B$, one $Q$-atom covers $U$ and the other covers any $P$-atom, so $B$ pays every ordinary residual room even whole. If $h$ is bare this is complete; if mounted, the two remaining residual rooms are funded by the exposed physical $h$, and bare-$h$ guard lifting plus funded completion finishes.

Its additional dependencies, not hidden premises of the present source, are:

* two-agent EFX completion retaining the two initial singleton receipts;
* [three-agents-eight-goods-with-capped-initial-receipts.md](../../../analytical-continuation/three-agents-eight-goods-with-capped-initial-receipts.md), whose written proof starts from an EFX split of the seven non-$h$ goods, preserves the designated $h$-floor and the two capped receipts, and uses the separately proved three-agent funded-seed completion;
* bare-$h$ guard lifting and four-agent common-favourite funded-seed completion.

The capped-three-agent proof uses a finite receipt maximum and literal proper heads. Its final exchange has two disjoint packets using at most five of the seven ordinary goods; hence any unaffordable head is a paid pair inside a triple, giving the stated final recut. This is a written dependency audit, not a claim of formal verification. There is no upper/lower-marker transfer in this theorem.

## 6. The missing-spoke case with a mixed native

### 6.1 Ten-edge saturation fixes both rich books

Let $ax$ be an actual native, where $x$ is one of the six leaves. Write $L_0=L\setminus\{x\}$, of size five. By 1.3 one row $B$ pays the entire tail outside $ax$, and its top pair is $bc$. If the global spoke hole is outside that tail, the tail has eleven paid edges, contradicting the cap. Thus the hole is $by$, for some $y\in L_0$, after interchanging $b,c$. Put $N_0=L_0\setminus\{y\}$, of size four.

The ten-edge cap is saturated at $B$: its exact book is

$$
E_B=\{bc\}\cup\{c\ell:\ell\in L_0\}\cup\{b\ell:\ell\in N_0\}.
$$

Every tail spoke is exclusive to $B$. Indeed, an outside tail edge must meet all of $B$'s tail edges, or it makes a three-colour matching with the original mixed native $ax$. Meeting all five $c$-spokes forces its endpoint $c$, and meeting all four $b$-spokes forces its endpoint $b$, so its only possible form is $bc$. The original native row has no tail edge at all by its top-pair cover.

In particular $B$ pays no $a$-edge and neither $bx$ nor $cx$. Both latter edges are globally present. Choose an outside payer $R$ of $bx$. Every $a\ell$, $\ell\in L_0$, must be paid by $R$ alone: a different outside payer, $R:bx$, and $B:c m$ for $m\ne\ell$ would be a three-colour matching. A different payer of $cx$ likewise conflicts with $R:a\ell$ and $B:b m$, choosing $m\in N_0\setminus\{\ell\}$. Thus $R$ alone pays $bx,cx$ and all five $a\ell$.

The true top cover of $R$ must be $ax$: five $a$-spokes force $a$, and the two edges $bx,cx$ force $x$. Since $a\ell$ is paid and the pure pair $x\ell$ is unpaid, $a$ is dearer than $x$ at $R$. Therefore $ab,ac$ are paid from $bx,cx$. Its ten-edge budget is also saturated:

$$
E_R=\{az:z\in I\setminus\{a\}\}\cup\{bx,cx\}.
$$

Thus $R$ owns the complete eight-edge $a$-star and two further $x$-spokes. The only possibly outside-sponsored leaf edge still unclassified is $ax$. The sparse rows may also pay core edges. At $R$, $x$ is dearer than every member of $N_0$ (compare paid $bx$ with unpaid $b\ell$); at $B$, it is cheaper than every member of $N_0$ (the reverse comparison).

### 6.2 The $B$-deficit witness forces an outside $bc$ sponsor

Take an actual $B$-deficit witness. If $b,c$ lie together outside the pool, their room is exactly $bc$, because a wider room would expose the paid pair. They cannot lie together in the pool. We show every other position exits.

The pool cannot contain $c$: its width would force it to be exactly $\{c,a,x\}$, since $bc$ and all $cL_0$ pairs are $B$-paid. This strands $b$ with leaves only; $by$ is globally unpaid, exact $bN_0$ pairs have no outside payer, and wider rooms expose those $B$-paid pairs. Likewise, a continuing room containing $c$ cannot contain a leaf of $L_0$. If it had width three, it would be $\{c,a,x\}$ and strand $b$ in the same way. Thus, unless there is an outside exact $bc$, the $c$-room is an exact cross $E=ct$, $t\in\{a,x\}$.

**First possibility: $b$ is in the pool.** It is exactly $\{b,y,t'\}$, where $t'$ is the other member of $\{a,x\}$, and the other continuing room is $N_0$.

* If $E=cx$, its holder is $R$. Replace it by $R:ax$, give $B:cy$, and retain $N_0$ and bare $h$. $R$ weakly improves, and $B$'s funded new receipt covers its former outgoing heads. All new pair heads are atomic.
* If $E=ca$, the pool is $\{b,x,y\}$. Appending can be vetoed only through head $bx$, and only by $R$; $by$ and $xy$ are globally unpaid. If $R$ holds $ca$, an actual veto means it strictly prefers $bx$ to $ca$. Give it $bx$, give $B:cy$, and retain the other continuing room and $h$. If $R$ holds bare $h$, give it $bx$, give $B:h$, and retain both continuing rooms. In each case the changed observer improves and the new funded $B$ covers the old heads.
* The remaining case has $R:N_0$, another row $J:ac$, and $R$ vetoing through $bx$. Use the replacement motif immediately below.

**Replacement motif.** Suppose $R$ funds $N_0$, $J\ne B,R$ funds $ac$, and every triple in $N_0$ is unpaid at $B$. In the current source the last condition follows from $B$'s old EFX guards on the continuing quartet $N_0$. Choose any $\ell\in N_0$, and put $K=\{x\}\cup(N_0\setminus\{\ell\})$. It funds $R$, since replacing $\ell$ by $x$ raises its value. Every head of $K$ is unpaid at $B$: if it includes $x$, replace $x$ by the omitted $\ell$ to increase its value into a triple of $N_0$; the other head already is such a triple.

If a head of $K$ is paid by either row outside $B,R$, give that pure triple to its payer, $R$ an $a$-spoke on an unused leaf, $B:bc$, and the last row $h$. All triple heads are unpaid pure pairs. Otherwise use

$$
R:K,\quad B:b\ell,\quad J:ac,\quad H:h.
$$

Every head of $K$ is covered at each outside row; the other heads are atomic or empty. This is four-funded.

**Second possibility: $b$ is in the other continuing room.** It has the unused cross atom $t'$, and is either the exact pair $bt'$ or the triple $bt'y$; no $N_0$ leaf can occur there without an exclusive exact pair or an exposed $B$-paid pair.

If this room is the triple, the pool is $N_0$. Append. An actual rejected head $T\subset N_0$ has three leaves and strictly exceeds some outside owner's **old receipt**. Its heads are pure pairs, cheap everywhere. If $B$ funds $T$, give it to $B$, keeping both old rooms and $h$. Otherwise give $T$ to its strict claimant. A bare-$h$ claimant releases $h$ to $B$; a continuing claimant releases its $b/c$ centre, which $B$ pairs with the unique leaf in $N_0\setminus T$. All changed receipts are funded; the claimant strictly improves and $B$ improves from its deficient receipt. Hence every retained old wide-room head remains covered. This explicitly uses an actual strict old-receipt veto, not mere marker funding.

If both crosses are exact, the pool is all five $L_0$. A vetoed four-leaf head contains a globally inclusion-minimal paid subset $T$, of size three or four. Every head of $T$ is universally marker-cheap. If $B$ pays $T$, retain the old exact pairs and $h$, giving $T$ to $B$. Otherwise assign it to an actual outside payer. A bare holder releases $h$ to $B$; the $c$-cross holder releases $c$, which $B$ pairs with any unused $L_0$ leaf. The $b$-cross holder releases $b$, which $B$ pairs with an unused $N_0$ leaf if one exists.

The only remaining situation is $T=N_0$. If the $b$-cross is $ba$, the $c$-cross is $cx$ at $R$; use the $T$-claimant on $N_0$, $R:ax$, $B:bc$, and bare $h$. If the $b$-cross is $bx$, it is at $R$, while another row holds $ac$. Now $R$ funds $N_0$, and every triple in $N_0$ is unpaid at $B$ by global minimality. This is precisely the replacement motif.

All alternatives have exited. Therefore $bc$ has a true outside sponsor. It is sparse, since $R$'s exact ten-edge book excludes $bc$. This already proves three actual active rows in this branch without a separate activity theorem.

### 6.3 $ax$ is exclusive, and an outside $a$-core sponsor exists

If some outside row $C$ pays $ax$, apply Section 5 with $P=ax,Q=bc$. Both pairs have two sponsors: $R,C$ for $P$, and $B$ plus the outside sponsor from 6.2 for $Q$. Their sponsor union contains at least the three distinct rows $R,B,C$. At $B$, $bc$ is the true top pair and dominates the $P$-atoms. Match $x$ to its native row $R$, and $a$ to $C$. At $C$, $ax$ is paid while $bx,cx$ are unpaid (the latter are exclusive to $R$), so $a$ strictly exceeds both $b,c$. Every hypothesis of the original-price robust theorem holds, giving complete EFX. Hence $ax$ is exclusive to $R$.

In $R$'s deficient witness, its full $a$-star prevents $a$ from appearing in the pool or a continuing room of width at least three. Every exact $a$-leaf pair is exclusive to $R$. Thus an exact outside $ab$ or $ac$ is present. Its owner is sparse: $B$'s saturated tail book has no $a$-edge. This conclusion uses only this one actual $R$-witness, not any identification of continuing owners with $B$'s witness.

### 6.4 No pure packet of width at most four; final append

Let the six pure leaves be $Z=\{x\}\cup L_0$. If any pure set of width at most four is paid anywhere, choose a globally inclusion-minimal such $T$. Its heads are marker-cheap everywhere and it has width three or four.

* If its issuer is sparse, give it $T$, give $R$ an $a$-spoke and $B$ a $c$-spoke on distinct omitted leaves, and give the remaining row $h$. There are at least two omitted leaves, at most one of which is $x$, so the $c$-spoke can use $L_0$.
* If its issuer is $B$, give it $T$, assign $bc$ to its actual outside sparse sponsor, give $R$ an $a$-spoke on an omitted leaf, and use $h$ last.
* If its issuer is $R$, use the sparse $a$-core pair from 6.3. For $ab$, $B$ takes $c\ell$ on any omitted $L_0$ leaf. For $ac$, $B$ takes $b\ell$ for an omitted $\ell\in N_0$. Such a leaf exists unless $T=N_0$. In that exceptional case the replacement motif from 6.2 applies verbatim: global minimality caps the $N_0$ triple heads at $B$, and $J:ac$ is the actual sparse pair just obtained.

Thus no such paid $T$ exists. In $R$'s witness, one continuing room is the exact outside $a$-core pair. The other has width at most four, is funded, and cannot be pure; hence it contains the remaining core. The actual pool is pure of width at most five. Appending its free good exposes only pure heads of width at most four, all unpaid at every observer. All outsiders remain funded and $R$ improves. This is complete literal EFX.

## 7. Source conditions

The four branches use the ten-edge cap directly. Neither the graph nor the prices are altered.

The essential repairs and avoided shortcuts are:

1. The old eleven-edge cap does not exclude the sparse-co-sponsor exception. This note genuinely uses ten, notably to saturate both mixed rich books and to force the all-core activity bridge.
2. A hole-side outer centre need not automatically lie in an exact outside pair. Section 4.2 proves the required lemma using the explicit outsider pure-triple exclusion; Section 4.1 uses the stronger two-paid-core-edge situation only where it has been established.
3. Replacing $ca$ by $ax$ at its old owner would replace $c$ by $x$, with no justified improvement. Section 6.2 instead appends first; an actual $bx$ veto gives the correct strict-improvement recut.
4. A merely marker-paid offer does not preserve an old owner's comparison with a retained wide room. The only such branch in Section 6.2 uses an actual rejected literal head strictly exceeding the old receipt. Other offer recuts retain only exact pairs, whose heads are atomic.
5. At least three activity is proved inside the three-core branch. No activity statement at a lower favourite price is imported.
6. Independently selected $A$, $B$, and $R$ witnesses are used separately. A sponsor existence conclusion persists at the same prices; no continuing-room owner is silently identified across witnesses.

This three-core result uses the prescribed designated witnesses and the individual ten-edge cap at the same actual marker; it is not a proof of the proper-four-core alternative.

No Lean has been written or run. No numerical enumeration is used in this proof; its finite alternatives are the explicit physical cases above. Accordingly no replay command is needed for the mathematical argument.
