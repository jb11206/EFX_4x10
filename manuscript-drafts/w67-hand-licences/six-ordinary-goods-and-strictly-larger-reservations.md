# Strictly increasing reservations in the six-good maximin argument

Let four agents have positive subset-generic additive prices on ten goods with a common favorite $h$. Write $f_i=v_i(h)$, and $H_i(P)=\max_{x\in P}v_i(P-x)$ for physical one-good deletions, with $H_i(\varnothing)=0$. Assume that in a specified row $W$, no two disjoint ordinary sets totaling at most six goods both cost strictly more than $f_W$. This is equivalent to the two-way maximin share on its six dearest ordinary goods being at most $f_W$. A row is *funded* if its receipt is worth at least its original $f_i$.

The initial projected division in the [six-good reduction](working-notes/six-ordinary-goods-and-the-singleton-transfer.md) can price $h$ more highly at outside agents. This paper proves that whenever that division gives a bare $h$ to a row whose price does not need to be raised, complete four-agent EFX follows. It also proves a standalone entry condition for restarting the argument at the true prices. The [separate raised-price argument](working-notes/six-ordinary-goods-and-a-second-reservation.md) handles the complementary initial branch.

## The projected bare singletons

Let $S$ be an inclusion-minimal ordinary packet worth strictly more than $f_W$ at $W$, and write $k=|S|\ge 2$. Suppose the projected three-agent division gives $H:h$, $L:y$, $D:X$, where $y$ is a single ordinary good and $S,X,\{y\}$ partition the nine ordinary goods. The unraised bare-holder case gives
$$
 f_H\ge\max\{v_H(S),H_H(X)\},\quad
 v_L(y)\ge\max\{v_L(S),H_L(X)\},\quad
 v_D(X)\ge v_D(S).
$$
In fact the following argument needs only these inequalities. Try the four packets $W:S,H:h,L:y,D:X$. The only possible failure is at $W$ to some head $T=X-t$ with $v_W(T)>v_W(S)$. The disjoint sets $S,T$ total seven goods. Every proper subset of $T$ is worth at most $f_W$, since its union with $S$ has at most six goods. Thus $T$ is another inclusion-minimal W-packet strictly above $f_W$ and has a **strictly larger price than $S$**. In particular $|T|\ge2$.

Here are three preliminary exchanges; all inequalities in each observer's row are at the original prices.

1. If $v_D(S)\ge H_D(X)$, interchange $W$ and $D$ in the trial. Now $D:S$ pays every head of $X$, and $W:X$ contains the expensive $T$ and pays every proper subset of $S$. The singleton owners retain the same physical comparisons.
2. We can hence assume $H_D(X)>v_D(S)$. Let $x$ be a cheapest member of $X$ at $D$. If $H_D(X)\ge v_D(y)$, give $L:y+x,D:X-x$ and keep $W:S,H:h$. Agent $D$ pays the heads of $S$ and the atoms $x,y$. Agent $L$ improves and paid all heads of $X$ and the whole of $S$. Agent $H$ pays both singleton heads, and the heads of $S$ and $X-x$ by the starting bounds. Every deletion from $X-x$ totals at most six goods with $S$, so $W$ pays those heads, and also the atoms in $y+x$.
3. We can now assume $v_D(y)>H_D(X)>v_D(S)$. If $\max(v_H(S),v_H(T))\ge\max(v_H(y),v_H(t))$, give $D:y+t$, $L:h$, let $H$ choose its preferred of $S,T$ and give $W$ the other. Agent $D$ can pay both $S,T$ even whole: $v_D(y)\ge v_D(T)$ and $v_D(y+t)\ge v_D(X)\ge v_D(S)$. At $L$ its former singleton $y$ already paid $S,T$ even whole. Agent $H$ meets its two atomic comparisons by hypothesis and pays the other packet even whole. In row $W$ both candidate packets exceed $f_W$, and the proper subsets of either are worth at most $f_W$.

If none of these completes, each of the three outside rows can pay **the whole of $T$** from its true favorite. Indeed $f_H\ge H_H(X)\ge v_H(T)$, while each of $L,D$ values $y$ at least $H_i(X)\ge v_i(T)$. Moreover every outside row has a physical singleton worth at least its own price for $T$ among
$$
 B = S\cup\{t,y\}.
$$
At $D,L$ that singleton is $y$. At $H$ either $y$ or $t$ works by the failure of the third exchange.

## A new reservation or a complete allocation

If some outside row $i$ values $S+t$ at least $v_i(T)$, it can take $S+t$ while a different row $j\in\{D,L\}$ takes $y$. This meets both $T$-price floors on $B$. These two rows can also divide $B$ at **two-agent EFX** meeting both floors, since each has a singleton witness in $B$ and a simultaneous feasible assignment was just given.

For the last assertion, take an arbitrary complete two-agent EFX allocation. If an agent is below its floor, its singleton witness must be bare at the other agent, since otherwise a companion deletion exposes it. The entire complement of that singleton is then below the deficient agent's floor. Simultaneous feasibility forces the *other* agent to value this complement at its own floor or above. Swap the packets. The new singleton holder pays its former packet even whole, and the complement holder faces only an empty head. This proves the two-agent assertion, also at zero prices. [General individual-floor lemma](three-valued-goods-at-one-agent-and-a-reserved-pair.md#protecting-individual-floors-in-an-efx-division)

If instead all three outside rows value $S+t$ strictly below $T$, give $W$ the packet $S+t$, give $T$ to $D$, give $L$ bare $y$ and $H$ bare $h$. The last two both pay $T$ and $S+t$ even whole. Agent $D$ likewise pays $S+t$ from $T$. At $W$, $S$ alone pays every proper subset of $T$ by the six-good condition. This allocation is complete EFX.

Thus any failure of the current singleton layout supplies a new reservation $T$ with three properties. It is inclusion-minimal above $f_W$, all outside rows pay $T$ even whole from their **true** favorites, and two outside rows have a complete two-agent EFX cut on the ordinary goods outside $T$ meeting their own $v_i(T)$ floors. Its price at $W$ strictly increases.

## Completing any reservation with the three properties

Let $P$ be such a reservation. The [capped-receipts theorem](three-agents-eight-goods-with-capped-initial-receipts.md) applies to the three outsiders on $G\setminus P$ with at most eight physical goods. It uses their **original** valuations. Let the outside agent absent from the two-person cut enter on $h$. In the complete projected allocation the entering row receives at least its true favorite, and the other two receive at least the smaller of their former receipt and true favorite price. All three therefore pay $P$ even whole.

If $h$ has a companion, both pure owners are truly funded and each holds at least two goods because $h$ is a strict favorite. The mounted packet also contains at least two. Any head of either pure packet thus has at most $10-|P|-2-2-1=5-|P|$ goods, so its union with $P$ has at most five. Agent $W:P$ pays both pure packets' heads by the six-good condition. These three funded ordinary owners are internally EFX. The [bare-favorite exchanges](common-favorite-matching.md) produce a four-funded partial EFX allocation. This gives complete EFX by the analytical [four-funded last-priority argument](one-favorite-and-two-disjoint-ordinary-packets.md#analytical-completion-from-four-funded-partial-efx), whose test in row $W$ needs only the exclusion of disjoint ordinary funded packets of combined size at most five.

If $h$ is bare and both pure packets have at least two goods, a pure physical deletion has at most $9-|P|-2-1=6-|P|$ goods. Thus $W:P$ pays both pure packets' heads, the three outside participants pay $P$ and all comparisons hold.

Otherwise the bare holder and an ordinary singleton give exactly the first section's state with $P$ playing the role of $S$. The true bare price pays every pure head, and each outside receipt covers the whole of $P$. Either that section's exchanges complete, or there is another reservation with all three properties and strictly larger value at $W$. There are finitely many ordinary subsets. Iteration must therefore produce complete EFX.

This last argument also closes an initial projected singleton state in the first section, even if it was obtained by temporarily raising the price of $h$ at agents other than its holder. The proof relies only on the displayed inequalities there and then uses exclusively true-price projections.

## Starting above the six-good maximin share

Let $b$ be the two-way maximin share of the six dearest ordinary goods in row $W$. Suppose only that no funded ordinary pair is disjoint from a funded ordinary pair or triple in that row. Under the same positive subset-generic assumptions, either of the following conditions suffices for complete EFX.

- There is an ordinary packet $P$ with $v_W(P)>\max(f_W,b)$. Every outside favorite pays $P$ even whole, and some two outside agents have a complete two-agent EFX division of the ordinary goods outside $P$ in which each receives at least its own price for $P$.
- There is a singleton configuration satisfying the inequalities in the first section with $v_W(S)>\max(f_W,b)$. This includes projections in which only the price at the bare holder has to equal its original price.

For any disjoint ordinary sets $P,Q$ with $|P|+|Q|\le6$, if $v_W(P)>b$ then $v_W(Q)\le b$. Otherwise their goods could be replaced by distinct goods at least as valuable from the six dearest, and assigned to two packets each above $b$. This bound pays every short head used in the proof. In the first exchange $W:X$ pays $S$ even whole because $X$ contains $T$ with $v_W(T)>v_W(S)$. In the third exchange, if $W$ takes $T$ it again pays $S$ even whole. If it takes $S$, each proper subset of $T$ totals at most six goods with $S$ and costs at most $b$. The same bound pays heads of $T$ in the assignment giving $W$ the larger packet $S+t$. Thus no exchange needs minimality of the initial $S$ in this extension.

Any replacement satisfies $v_W(T)>v_W(S)>\max(f_W,b)$. The outside price-floor and two-agent arguments are unchanged, so the same strict increase continues. In a projected state without two bare singletons, every pure head tested at $W$ totals at most six goods with the current reservation, as counted above. If $h$ is mounted, analytical four-funded completion uses precisely the assumed exclusion of a disjoint funded pair and funded pair or triple. This proves both entry conditions.

## The common singleton exchange without a maximin bound

There is a shorter replacement argument after the first two exchanges. It also permits $T$ to occupy only part of a physical head. Suppose $W:S,H:h,L:y,D:X$ is the proposed division with $h,y$ singletons and $v_W(S)>f_W$. Suppose $H$ can pay all heads of $X$ from its true favorite, and both $D$ and $L$ can pay all heads of $X$ from their prices of $y$. If $W:S$ rejects a head of $X$, choose an inclusion-minimal subset $T$ of that head satisfying $v_W(T)>v_W(S)$. Then either there is a complete EFX allocation or $T$ is payable even whole from all three true outside favorites and two outsiders can divide the ordinary goods outside $T$ at EFX paying $T$ even whole. This statement imposes no bound on any maximin share.

Indeed, both $y$-prices and the price of $h$ at $H$ already cover $T$. Put $B=O\setminus(T\cup\{y\})$, where $O$ is the ordinary inventory. If one of $D,L$ can afford its $T$ from $B$, allocating it $B$ and giving the other row $y$ meets both floors. Both have the singleton witness $y$ for their individual floor. The two-agent floor lemma in the second section gives the required complete EFX cut on $B+y$.

Otherwise at $D,L$ even the whole of $B$ is cheaper than $T$ and hence cheaper than $y$. If $v_H(B)\ge v_H(T)$, give $H:B$ and $D:y$. This is itself a complete EFX cut covering both floors. In the remaining case every outside row values $B$ below $T$. Give $W:B$, $D:T$, $L:y$ and $H:h$. At $W$ every proper subset of $T$ costs at most $v_W(S)\le v_W(B)$ by minimality. All outsiders pay both $T$ and $B$ even whole from their assigned receipts. This is a complete allocation.

In particular, in the six-good proof the third preliminary exchange and the singleton witness at $H$ can both be dropped by using this last argument immediately after the first two exchanges.
