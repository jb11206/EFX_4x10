# A singleton exchange just beyond the seven-good maximin condition

Use the [seven-good maximin proof](../one-favorite-and-two-disjoint-ordinary-packets.md), but suppose only that row $W$ has no disjoint ordinary packets $U,V$ with $|U|+|V|\le6$ and both prices strictly above its favorite $h$. Equivalently the two-way maximin share on its six greatest ordinary prices is at most $v_W(h)$. The following is a reduction of this weaker domain, at positive subset-generic common-favorite prices.

Choose an ordinary set $S$ of cardinality $k\ge2$ inclusion-minimal above the favorite in a failed head, and use the projected capped-receipt construction in the linked proof. A mounted $h$ still gives a four-funded partial EFX allocation and complete EFX. Indeed two pure owners must have at least two goods each to exceed the very largest genuine ordinary price, and the mounted packet consumes at least two: every head $K$ of a pure packet satisfies $|S|+|K|\le5$. The funded terminal argument only requires the analogous exclusion up to five goods. If $h$ is bare but neither pure packet is a singleton, its largest pure head has joint size at most six with $S$. This again completes as in that proof.

The only new case thus has a projected holder $H$ of bare $h$, a holder $L$ of an ordinary singleton $y$, and a holder $D$ of the entire remaining packet $X$. In each of these outside rows let $f_i=v_i(h)$ and let $H_i(P)=\max_{g\in P}v_i(P-g)$. For these particular physical packets the projected allocation gives

$$
\max(f_H,v_H(S))\ge H_H(X),\quad
v_L(y)\ge\max\big(v_L(S),H_L(X)\big),\quad
v_D(X)\ge v_D(S).
$$

First assign $H$ its preferred packet from $h,S$ by original prices, assign $W$ the other one, and keep $L:y,D:X$. The only possible failure is at $W$ to a head $T=X-t$ with $v_W(T)>f_W$. Fix such a head when it occurs. Since $|X|=8-k$, the disjoint expensive sets $S,T$ together have seven goods. Both are inclusion-minimal above $f_W$: this is the choice of $S$, and any proper subset of $T$ has joint size at most six with $S$. Both sides have at least two goods, so $k$ can only be $2,3,4,5$.

## Moving the cheapest member of the large packet

Keep $H$ and $W$ on their preferred and remaining packets as above. Let $x$ minimize $v_D(x)$ on $X$. Give $L$ the pair $y+x$ and give $D$ the packet $X-x$. This is complete EFX whenever

$$
 H_D(X)\ge \max\big(H_D(S),v_D(y)\big).
$$

Indeed $W$ pays all heads of $X-x$ because they have joint size at most six with $S$, and it pays the singleton heads $y,x$ from its funded receipt. When $W$ owns $h$, every head of $S$ is affordable by the original minimality. Agent $H$ pays all heads of $X-x$ by its old projected singleton bound and pays $y,x$ from its genuine funded receipt. It pays the other one of $S,h$ even whole, by its choice. Agent $L$ now has at least its old receipt, which paid the whole of $S$ and every head of $X$. The only remaining observer $D$ receives $H_D(X)$, pays $y$ and all heads of $S$ by the displayed condition, and pays $x$ because $x$ was cheapest in a packet of at least three goods.

If $f_H\ge v_H(S)$ and $v_D(S)\ge H_D(X)$, another complete allocation is $H:h,L:y,D:S,W:X$. The first two receivers pay both nonsingleton packets' heads. Agent $D$ pays the heads of $X$ by the condition. Agent $W$ pays every proper subset of $S$ because $X$ contains the expensive head $T$. Consequently failure of both displayed reassignments in this unraised case requires

$$
v_D(y)>H_D(X)>v_D(S).
$$

Thus $y$ is an ordinary favorite in both rows $D$ and $L$: it pays their entire $S$ and their largest deletion of $X$, and each atom of $X$ lies in such a head or is bounded by its price.

## Putting the spare good with that singleton

Assume $v_D(y)\ge H_D(X)$. Give $D$ the pair $y+t$ and give $L$ bare $h$. Let $H$ take its preferred of $S,T$, and give $W$ the other. This is complete whenever

$$
\max\{v_H(S),v_H(T)\}\ge\max\{v_H(y),v_H(t)\}.
$$

At $D$, $v_D(y+t)\ge v_D(T+t)=v_D(X)$ pays both $S$ and $T$ even whole. At $L$, bare $h$ covers $y,t$ and its old receipt $v_L(y)$ already covered the whole of $S$ and $T$. Row $W$ receives a funded packet and pays all heads of the other funded packet by their two minimalities. Agent $H$ pays the other one of $S,T$ even whole by choice and pays $y,t$ by the displayed condition. This proves the claim. In particular it applies automatically if $v_H(S)>f_H$, since no single good exceeds $f_H$ at $H$.

One can exchange $D$ and $L$ in this last construction if $f_D\ge\max(H_D(S),H_D(T))$. Now $D:h$ pays all heads of $S,T$ and the two atomic heads at $L$. Row $L:y+t$ pays both $S,T$ even whole from $y$. The payments at $W,H$ use precisely the preceding argument and its condition at $H$.

## Choosing a smallest possible initial reservation

Minimize $k$ over all inclusion-minimal sets above $f_W$ that occur inside a head of a complete three-agent EFX division of the ordinary goods to the three outside agents. Whenever $v_H(S)\ge H_H(X)$, the packets $H:S,D:X,L:y$ are themselves such an ordinary EFX division. The old receiver $D$ pays $S$ whole and $L$ pays both $S$ and the heads of $X$. In this division $T$ is a minimal expensive set in a head of $X$. Thus $k\le|T|=7-k$ and $k\le3$. In particular a raised $H$, for which $v_H(S)>f_H$ and $v_H(S)\ge H_H(X)$, must have $k\le3$ under this choice.

If $H$ is raised and the constructions here all fail, then $v_D(y)<H_D(X)$ (else give $D$ the pair $y+t$) and $H_D(S)>H_D(X)$ (else make the cheapest transfer). The symmetric exchange putting $D$ on bare $h$ then forces $H_D(S)>f_D$, since $H_D(T)\le H_D(X)<H_D(S)$. For $k=2$ this is impossible: the heads of $S$ are singletons and all are affordable from the favorite. Consequently every raised case with the smallest possible $k$ either completes or has $k=3$ and a two-good subset of $S$ priced strictly above both $f_D$ and every head of $X$ at $D$.

These exchanges form the first step of the [complete six-good maximin-share proof](../one-favorite-and-the-six-highest-ordinary-prices.md).

## The common cut in the unraised singleton case

Assume $f_H\ge v_H(S)$ and that the preceding exchanges all fail. Then in every outside row $i\in\{H,D,L\}$,
$$
v_i(S)\le f_i,\qquad H_i(X)\le f_i .
$$
Both quantities are paid by bare $h$ at $H$ by the projected allocation. At $D,L$ both are paid even by $y$. In fact **every outside row strictly prefers a deletion of $X$ to the whole of $S$**. To see this, give $W$ the entire $X$; it pays all heads of $S$ by minimality since $X$ contains $T$. If an outside agent pays $H_i(X)$ from $S$, give it $S$ and split $h,y$ between the other two, giving $h$ to $H$ if $H$ is one of those two. The singleton recipients pay every head of $S$ and $X$ by the just established bounds. This would be complete EFX.

In an outside row, every funded ordinary pair not using $y$ has one endpoint in $S$ and one in $X$. Indeed all pairs within $S$ cost at most its total, and all pairs within $X$ are contained in a physical head of $X$, since $|X|\ge3$. At generic prices these internal pairs are strictly below the favorite. Moreover the funded pairs avoiding $y$ **in each particular outside row have a common endpoint**, if any exist. Two disjoint cross-pairs would together cost more than $2f_i$, whereas their same four goods split into a pair in $S$ and a pair in $X$, each cheaper than $f_i$. Pairwise intersecting edges of a bipartite graph share an endpoint: two distinct edges determine that common vertex, since a third edge avoiding it would have to join their other endpoints on the same side. The common endpoint may differ between rows. This gives the same bipartition for all three outside rows, with an individual star or empty graph in each row when $y$ is deleted.

The [second reservation](six-ordinary-goods-and-a-second-reservation.md) closes the raised case. The [strictly increasing reservation](../six-ordinary-goods-and-strictly-larger-reservations.md) closes the unraised case.
