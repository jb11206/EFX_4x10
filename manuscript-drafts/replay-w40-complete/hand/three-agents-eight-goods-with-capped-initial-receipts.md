# Three agents on eight goods with capped initial receipts

**Theorem.** Let $A,B,C$ have nonnegative additive valuations on eight physical goods, and let $h$ be a weak favorite at all three agents. Let $U,V$ be a complete EFX allocation of the seven goods other than $h$ to $B,C$, respectively. There exists a complete EFX allocation of all eight goods satisfying

$$
v_A(X_A)\ge v_A(h),\qquad
v_B(X_B)\ge\min\{v_B(h),v_B(U)\},\qquad
v_C(X_C)\ge\min\{v_C(h),v_C(V)\}.
$$

We use the [three-agent eight-good funded completion theorem](../../01-three-agents-eight-goods/02-independent-funded-cut-proof/funded-seed-completion.md). It gives complete EFX with everyone receiving at least its own highest singleton price whenever some partial EFX allocation already reaches those three prices. Such a completion meets the displayed bounds. Hereafter call a row *funded* if it receives at least its own $f_r=v_r(h)$. A head of a packet is the set remaining after deletion of any one of its physical goods.

## Starting from the two-agent cut

Try $A:h$, $B:U$, $C:V$. If $A$ pays all ordinary heads, this is the desired allocation. Otherwise let it take a most expensive ordinary head in its row and give $h$ to the former owner. Interchange the names $B,C$ and $U,V$ if necessary so that $A$ takes a head $D$ of $U$. Its receipt exceeds $f_A$ and pays all heads of $V$ by choice. The continuing owner $C$ already paid $D$ even whole by the original EFX comparison with $U$. Thus the two ordinary owners are internally EFX. Moreover $U$ has at least two goods, so every atom of $U$ lies in some physical head of $U$. It follows that $C$'s old receipt $v_C(V)$ pays **every ordinary atom**, including its own atoms. Its capped floor $b=\min(f_C,v_C(V))$ does also, since $h$ is a favorite.

Give $B$ bare $h$ and keep these two ordinary packets. Whenever the bare holder strictly rejects an ordinary head, give it the most expensive one in its own row, give bare $h$ to the displaced owner, and release the unused goods of that owner's packet. The incoming ordinary owner strictly exceeds its favorite and pays all heads of the other ordinary packet by choice. The continuing ordinary owner paid the new packet even whole by its preceding EFX comparison. The two ordinary packets therefore remain internally EFX, and each exchange uses at least one fewer ordinary good. When the exchanges stop, this is a partial EFX allocation. Agents $A,B$ remain funded throughout. Agent $C$ either kept $V$, or received $h$, after which it stays funded too. Thus either the funded completion theorem applies, or we have a partial EFX allocation with $A,B$ funded and $C$ at or above $b$, where $b$ pays every ordinary atom at $C$.

## Two funded rows and a third floor

We prove the following stronger intermediate statement. Given any partial EFX allocation on these eight goods with two specified funded rows and a third row $C$ reaching some $b$ between its largest ordinary singleton price and $f_C$, there is a complete EFX allocation retaining these floors. Assume that no such completion has yet been obtained. An all-funded partial EFX allocation would finish by the cited theorem, so we can also exclude that state.

Among partial EFX allocations preserving the two specified funded rows and $b$ at $C$, maximize $C$'s receipt first, the sum of all receipts second, and the number of assigned goods third. This finite maximum exists. Row $C$ is strictly below $f_C$. The good $h$ must be allocated: otherwise $C$ can take it as a singleton, paying its former rivals' heads from a strictly larger receipt and making all three agents funded. It must be bare, since a companion would expose $h$ to $C$ if $C$ were outside that packet, and owning $h$ itself would already fund $C$. Name the bare holder $H$ and the other funded row $J$. Write $X$ for $J$'s ordinary packet and $Y$ for $C$'s. An incomplete maximum has at least one free ordinary good. All old receipts pay every **ordinary** atom, by the indicated floors.

Draw an arrow from any agent to another whose whole packet it strictly prefers to its own. Rotating whole packets on a directed cycle would improve all participants without changing the family of rival heads, so the graph is acyclic. A source is a vertex with no incoming arrow. Every old receipt pays a source packet even whole. A source with an empty or singleton packet can take a free ordinary good directly, as the new heads are atomic or empty. This preserves every required floor and improves total receipt or assigned cardinality.

For any source packet $S$ and any free ordinary $g$, appending $g$ either gives that same improvement or exposes an unaffordable head. In the latter case select, inside $S+g$, a subset of smallest cardinality strictly preferred by **some** agent to its old receipt. An offending proper head qualified, so the chosen set is proper. Every head of this chosen set is affordable at every old receipt. Since the old source was affordable even whole and the free atom is affordable, the chosen set is $T+g$ for a nonempty proper subset $T$ of $S$. A claimant of $T+g$ cannot be reachable from its source, even on a path of length zero. Otherwise give the claimant this set and give each predecessor on such a path its successor's old whole packet. Release the unused part of the source. The changed recipients strictly improve and every new head is affordable. This contradicts the maximum.

A unique source in an acyclic graph reaches every vertex, so there are at least two sources. There is an edge $C\to H$ since $C$ is deficient. Thus $J$ and $C$, which own $X,Y$, are precisely the two sources. There are no arrows into either of them. There is no edge $J\to H$ since $J$ is funded. In particular $C\to H$ is the only strict whole-packet edge. Every row pays each of $X,Y$ even whole, and they each have at least two goods.

For each $g$, a chosen offer from $Y+g$ can be claimed only by $J$, since $C,H$ are reachable from $Y$'s owner. From $X+g$ a chosen offer can be claimed only by $C$ or $H$. There cannot be two different free goods. Otherwise choose an offer using one at $Y$ and another at $X$. Give $J$ the offer from $Y$. If $C$ claims the offer from $X$, give it to $C$ and retain $H:h$. If $H$ claims it, give it to $H$ and move $C$ to $h$. The two offers are disjoint and have universally affordable heads at the old receipts. All moved agents strictly improve. This contradicts the maximum in either case. Therefore there is exactly one free good $g$ and $|X|+|Y|=6$.

## The two offers with the same free good

Write $U'+g$ for a chosen offer from $Y$ and $T+g$ for one from $X$. Put $V'=X-T$ and $W=U'\cup V'$. In row $J$,

$$
v_J(U'+g)>v_J(X),\qquad v_J(T+g)\le v_J(X)=v_J(T)+v_J(V').
$$

The second inequality holds because $J$ cannot claim its own source's offer. Thus $v_J(V')\ge v_J(g)$ and $W$ strictly improves on $X$ at $J$. At any claimant $r$ of $T+g$ the old receipt pays $X=T+V'$ even whole, so $v_r(g)>v_r(V')$. The same row pays $U'+g$ even whole because that offer can be claimed only by $J$. Consequently $r$ pays **all of $W$** from its old receipt.

If $H$ claims $T+g$, give $J:W$ and $H:T+g$. Both are funded ordinary owners. Their packets are disjoint and internally EFX. Agent $H$ paid $W$ whole before improving, and the heads of $T+g$ were affordable to $J$ even before its improvement. Give $C$ bare $h$ and perform the bare-holder exchanges of the first section if necessary. Both ordinary owners remain funded or take bare $h$, so this yields an all-funded partial EFX allocation and the funded completion theorem applies.

Otherwise $C$ claims $T+g$ and $H$ pays that offer even whole. Try $C:T+g$, $J:W$, $H:h$. Agent $C$ strictly improves and already paid $W$ whole. Agent $J$ improves and pays the heads of $T+g$. The only potential obstruction is a head $R$ of $W$ strictly exceeding $f_H$ in row $H$. If none exists the trial contradicts the choice of $C$'s receipt.

Given such an $R$, try $C:T+g$, $H:R$, $J:h$. Both original funded rows are funded, and $C$ strictly improves. Agent $H$ pays $T+g$ even whole from its old $h$, while $C$ paid $R$ even whole as a subset of $W$. Unless $J$ rejects a head, this is again a contradiction.

Both $R$ and $T+g$ have at least two goods. The first exceeds a true favorite, and $T$ is nonempty. They are disjoint and together have at most **five** goods. Indeed $Y-U'$ is nonempty, and $R$ omits a further good from $W$. Of the seven ordinary goods at least those two are absent. Thus a head unaffordable to $J$ from its favorite is necessarily a pair $P$ inside a triple. It funds $J$ strictly.

* If $P\subset R$, then $T+g$ is a pair. Give $J:P$, $C:T+g$ and $H:h$. The two pure packets expose only ordinary atoms, affordable at all three receipts. Both funded rows retain funding, and $C$ strictly improves.
* If $P\subset T+g$, then $R$ is a pair. Give $J:P$, $H:R$ and $C:h$. The two funded ordinary pairs and the bare favorite form an all-funded partial EFX allocation.

The first case contradicts the maximum and the second invokes funded completion. This proves the intermediate statement and the theorem. The proof uses weak comparisons for every head including deletions of zero-priced physical goods. Strict comparisons enter only to identify genuine improvements or an actual failed EFX test.

**Fewer than eight goods.** Both statements hold for any inventory with at most eight goods, including $h$. For the funded completion theorem on a smaller inventory, add enough zero-priced new goods to reach eight, leaving them unassigned in the starting funded state. They change no valuations or favorite prices. Removing them from a funded complete allocation on eight keeps every real deletion comparison. The source proof uses only an upper bound of seven on the number of ordinary goods. Its final two disjoint packets omit two of them, so their combined size is still at most five. All other steps are unchanged.
