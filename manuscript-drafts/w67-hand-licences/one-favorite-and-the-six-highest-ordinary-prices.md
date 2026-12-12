# One favorite and the six highest ordinary prices

**Theorem.** Consider four agents with finite nonnegative additive valuations on ten physical goods. Fix one agent $W$, choose a favorite $h$ in its row, and let $D$ contain its six most valuable other goods. Complete EFX exists if
$$
\max_{P\subseteq D}\min\{v_W(P),v_W(D\setminus P)\}\ \le\ v_W(h).
$$
The other three valuations are arbitrary. In particular, it suffices that the favorite cover half the total of those six prices. It also suffices that it cover the three largest ordinary prices, since one part of any six-good partition has size at most three. If $W$ has at most four goods of positive value altogether, each ordinary packet dearer than its favorite must contain two of only three positive ordinary goods, so the same conclusion holds.

In particular, in any counterexample a row whose favorite covers every ordinary pair must be able to divide its six dearest ordinary goods into **two triples** both strictly more valuable than the favorite. These are the only possible sizes once the total size is at most six and neither packet can have fewer than three goods.

The maximum is the two-way maximin share of those six goods. Equivalently, whenever two disjoint ordinary packets are both strictly more valuable than $h$ at $W$, their total size is at least seven. Indeed, one can replace any at most six physical goods by distinct members of $D$ of weakly greater respective prices and distribute the unused members arbitrarily. We use $f_i=v_i(h)$ and $H_i(B)=\max_{g\in B}v_i(B-g)$, with $H_i(\varnothing)=0$.

This proof is analytical. First use positive subset-generic prices. The [favorite classification](three-shared-completion.md) covers all profiles except a common unique favorite, necessarily $h$. The [analytical four-funded completion](one-favorite-and-two-disjoint-ordinary-packets.md#analytical-completion-from-four-funded-partial-efx) applies: at $W$ a disjoint funded pair and funded pair or triple outside $h$ would use at most five goods, contradicting the hypothesis. Here *funded* means receiving at least one's own price of the true favorite.

## Initial reservation

Assume giving $W$ bare $h$ fails for every complete three-agent EFX division of the other nine goods among its peers. In a rejected physical head select an inclusion-minimal ordinary set $S$ with $v_W(S)>f_W$. Choose its cardinality $k$ as small as possible over **all** these ordinary EFX divisions and all such minimal sets. In a division attaining the choice, each of the two agents outside the room containing $S$ pays $S$ even whole. Their nonempty packets are internally EFX on parts of $Z=G\setminus(\{h\}\cup S)$. Complete their two-agent EFX division of $Z$ while retaining both receipts. [Three-agent EFX existence](../../02-four-agents-nine-goods/03-analytical-bounded-charity/three-agent-lemma.md) · [Two-agent completion](common-favorite-top-three.md)

Raise the outside agents' prices of $h$ to $F_i=\max(f_i,v_i(S))$. Apply the [capped-receipts theorem](three-agents-eight-goods-with-capped-initial-receipts.md) to $h+Z$, which has at most eight goods since $k\ge2$. The third agent enters on the favorite. In the resulting complete outside EFX division all three receipts are at least their respective $v_i(S)$.

If $h$ is mounted, both pure owners are truly funded and have at least two goods each. Each of their physical heads $J$ has $|S|+|J|\le5$, so $W:S$ pays both packets' heads. The three mutually EFX funded ordinary packets give a four-funded partial EFX allocation by the [bare-favorite guard exchange](common-favorite-matching.md). If $h$ is bare but neither pure packet is a singleton, the same size bound is $|S|+|J|\le6$. Give the singleton holder its preferred of $h,S$, and give $W$ the other one. The holder receives its full former virtual price, both pure owners already pay $S$ even whole, and $W$ pays all heads of $S$ by minimality whenever it receives $h$. This is complete EFX.

In the remaining case the outside division is $H:h,L:y,C:X$, with $y$ an ordinary singleton. Thus
$$
\max(f_H,v_H(S))\ge H_H(X),\qquad
v_L(y)\ge\max(v_L(S),H_L(X)),\qquad v_C(X)\ge v_C(S).
$$
Again try giving $H$ its preferred of $h,S$ and $W$ the other. A failure must be a head $T=X-t$ whose price at $W$ exceeds its receipt. Since $|S|+|T|=7$, $T$ is itself inclusion-minimal above $f_W$. Each proper subset together with $S$ uses at most six goods. Thus both $S$ and $T$ have size at least two. The nine ordinary goods are exactly the disjoint union of $S,T,\{y,t\}$.

## The raised singleton holder

If $v_H(S)>f_H$, use the [singleton exchanges](working-notes/six-ordinary-goods-and-the-singleton-transfer.md#moving-the-cheapest-member-of-the-large-packet) and [second reservation](working-notes/six-ordinary-goods-and-a-second-reservation.md). For clarity, the first exchanges leave only $|S|=3$, $|T|=4$ and a pair $J\subset S$ which at $C$ strictly exceeds both $f_C$ and $H_C(X)$. The cardinality reduction uses exactly the initial global minimum of $k$: $H:S,C:X,L:y$ is itself an ordinary EFX division in the raised case, with $T$ as another admissible reservation.

Reserve $T$ and start $C:J,L:y$ on the five goods outside $T,h$. Complete the two-agent split preserving their receipts. Use capped receipts again, pricing $h$ at $F'_i=\max(f_i,H_i(T))$. Every outsider reaches its required $H_i(T)$; $H,C$ reach their entire $F'_i$ and $L$ reaches the price of $y$, its strictly most valuable ordinary good. A second bare singleton other than $h$ would therefore be $L:y$, with $S+t$ at the third owner. Both possible $h$-holders price all of $S$ above $F'_i$, contradicting deletion of $t$. If $h$ is bare without another singleton the pure rooms have sizes two and three, so the size-six test pays their heads at $W$. If $h$ is mounted all three residual rooms are pairs. In either case the [physical assignments and their deletion checks](working-notes/six-ordinary-goods-and-a-second-reservation.md#reserving-the-four-set) give complete EFX.

## The unraised singleton holder and a strictly increasing reservation

The [standalone increasing-reservation proof](six-ordinary-goods-and-strictly-larger-reservations.md) also proves the two-agent floor step directly. Suppose $f_H\ge v_H(S)$. Now $H$ can keep bare $h$ and $W$ has $S$. In particular $v_W(T)>v_W(S)>f_W$. The same analysis applies at any subsequent unraised reservation with a complete true-price outside EFX division paying the reserved set even whole, irrespective of how the reservation arose.

If $v_C(S)\ge H_C(X)$, give $C:S,W:X$ and keep $H:h,L:y$; this is complete EFX. Otherwise, if $H_C(X)\ge v_C(y)$, move a cheapest good of $X$ in row $C$ to $L$. Agent $C$ keeps $H_C(X)>v_C(S)$ and pays the new pair's atomic heads. At $W$ each head of the shrunken $X$ now uses at most six goods together with $S$. The original favorite and singleton holders pay all other heads from their old or improved receipts. Thus only the case
$$
v_C(y)> H_C(X)>v_C(S)
$$
remains. In particular $h$ pays $T$ even whole at all three outsiders, and $y$ pays $T$ even whole at $L,C$.

Try giving $C:y+t$, $L:h$, and letting $H$ choose its preferred of $S,T$, with $W$ receiving the other. Agent $C$ pays both $S,T$ even whole since $v_C(y+t)\ge v_C(T+t)=v_C(X)$. Agent $L$ paid both from $y$ and now owns its favorite. Agent $W$ pays every proper subset of the opposite packet by the two minimalities, and the other two rival heads are atomic or empty. Thus failure implies
$$
\max(v_H(y),v_H(t))>\max(v_H(S),v_H(T)).
$$
All three outside agents now have a singleton in $S+y+t$ worth at least their own $v_i(T)$: $L,C$ have $y$, and $H$ has $y$ or $t$.

If some two outside agents can meet their respective $v_i(T)$ floors on disjoint parts of $S+y+t$, the [two-agent individual-floor exchange](three-valued-goods-at-one-agent-and-a-reserved-pair.md#protecting-individual-floors-in-an-efx-division) gives a complete two-agent EFX cut attaining both floors. Its hypotheses hold for the selected two agents because each has the singleton witness just proved, and there are at least four available goods. Enter the third agent on $h$ using the capped-receipts theorem at **true prices** on $h+S+y+t$. Everybody in the resulting complete outside division pays $T$ even whole since every true $f_i$ pays $T$. We have obtained a new unraised reservation $T$, strictly greater at $W$ than the old $S$.

If no such two outside agents exist, every outsider values $S+t$ strictly below its own $T$. Otherwise give $S+t$ to such an agent and $y$ to a different one of $L,C$, which meets both floors. Give $W:S+t$, one outside agent $T$, and split bare $h,y$ between the other two, giving $h$ to $H$ if it is one of them. The two singleton holders can afford even the whole of $T$ and $S+t$; the $T$ holder also pays $S+t$. Agent $W$ pays every head of $T$ by minimality. This is complete EFX.

There are only finitely many physical ordinary packets. A recurring unraised step strictly increases the value of the reservation at $W$, so repetition must reach a complete allocation or a four-funded partial EFX allocation. This finishes the positive generic proof. The initial minimum-cardinality condition was used only in the raised branch; later steps never raise a favorite.

For arbitrary ties or zeros, add $\varepsilon$ to each ordinary price in row $W$ and $10\varepsilon$ to its chosen favorite, with smaller generic perturbations of order $\varepsilon^2$. For each two disjoint sets of total size at most six, at least one originally cost at most $f_W$; its first-order increase is at most $6\varepsilon$, less than the favorite's. Give the other rows positive generic perturbations converging to their original prices. A fixed labeled complete EFX allocation recurs along a sequence approaching the original valuations. Every weak inequality for an actual deletion passes to the limit.
