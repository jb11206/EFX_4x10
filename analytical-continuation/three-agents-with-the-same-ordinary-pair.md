# Three agents with the same funded ordinary pair

**Theorem.** Four agents with nonnegative additive valuations divide ten goods. Let $h$ be a common weak favorite, write $f_i=v_i(h)$, and call the other nine goods ordinary. Suppose that at three agents every ordinary pair other than the same designated pair $S=\{x,y\}$ costs at most that agent's favorite. At least two of the three agents value $S$ at least as highly as their favorite. The third may price $S$ anywhere and may order all the ordinary singletons arbitrarily.

At the fourth agent $d$, suppose two most valuable ordinary goods $p,a$ can be chosen outside $S$ and their pair $P=\{p,a\}$ is worth at least $f_d$. Then complete EFX exists. Agent $d$ may fund any number of other ordinary pairs, including pairs sharing a good with $S$.

Only the actual positive, generic, common strict favourite case is required here. The four-funded alternative is excluded in the standing input; when a separate completion implication is needed use [Worksheet 2](../manuscript-drafts/replay-w2-neutral-reading/README.md).

## A regular agent with two disjoint funded triples

Call the three agents with these pair budgets regular. First assume all three fund $S$, working with strictly positive prices and distinct subset values in each row, with $h$ strictly highest. Thus $S$ is the only funded ordinary pair in a regular row. Both its members strictly exceed any outsider in that row. For example, $x+y$ funds and $y+t$ does not for $t\notin S$, so $x$ costs more than $t$.

At most one row can have two disjoint funded ordinary pairs. At the standing input, a four-funded EFX partial is already a contradiction. Three internally EFX ordinary packets funding their three distinct owners suffice as well. Put bare $h$ at the fourth agent. If the holder rejects a rival deletion, give it its favorite such head and give $h$ to the displaced owner. The surviving owners paid that head even whole, the new owner pays all surviving heads, and all four remain funded. Each exchange discards a good, so this ends at a four-funded EFX allocation.

Suppose neither completion nor such a funded allocation exists. The four labeled critical-packet theorem allows us to prescribe $d$ as the only deficient agent. Use a one-free EFX allocation maximizing its receipt among those funding all its peers and giving it at least its highest ordinary singleton. Write $L$ for its packet and $z$ for the free good. One regular agent holds bare $h$, and the two others hold funded ordinary packets. The cited theorem supplies this selection at the original favorite prices. See [Worksheet 3](../manuscript-drafts/replay-w3-complete/README.md) for the actual maximum and one-free witness.

Try appending $z$ to $L$. Under failure there is a proper subset of $L+z$ strictly preferred by some agent to its old receipt. Choose an inclusion-minimal such subset $W$. Its physical heads are affordable at every old receipt. The deficient agent cannot strictly prefer $W$, since assigning it $W$ and keeping the other packets would improve its optimum or fund all four. Nor can the bare holder take $W$ at a funded receipt. If it could, give it $W$, give bare $h$ to $d$, and keep the two old funded packets. The bare holder would retain at least its old receipt and $d$ would improve. All heads of $W$ were old-affordable. Thus some regular ordinary owner $c$ strictly wants $W$. Write $X$ for its old packet and $Y$ for the other funded ordinary packet.

The three disjoint ordinary packets $X,W,Y$ each have at least two goods. The two old funded owners needed nonsingletons, and all old receipts, including $d$'s, pay every ordinary singleton in their own row. Since $W$ is a proper subset of $L+z$, the three packets together use at most eight of the nine ordinary goods. At least one is a pair. Each is funded by a regular agent, so this pair must be $S$. The other two are necessarily triples.

It cannot be $W=S$, since the bare regular holder could then take it at a funded receipt. If $X=S$, give $W$ to $c$, keep $Y$ at its owner and give $S$ to the third regular agent. The three receipts are funded. The two triples omit $S$, so every one of their two-good heads is below the favorite in all three regular rows. These internally EFX packets supply the forbidden funded allocation.

Consequently $Y=S$. The two disjoint triples $U=X$ and $V=W$ both fund the same regular agent $c$, and both avoid $S$. Each must meet $P$. If either avoided $P$, give that triple to $c$, give $P$ to $d$, and give $S$ to another regular agent. The regular agents pay all rival heads since the triple avoids $S$. Agent $d$ pays every ordinary pair from its top pair $P$. This is again a funded internally EFX triple.

## Cutting the seven goods outside the fourth agent's pair

Interchange the names of $p,a$ if necessary and write

$$
U=\{p\}\cup I,\qquad V=\{a\}\cup J,
$$

where $I,J$ are disjoint pairs outside $P,S$. One more ordinary good $\ell$ remains. We can take $\ell$ cheapest at $c$ among the five goods outside $P,S$. If a cheaper one occurs in $I$ or $J$, exchange a cheapest such good with the spare. Both triples still fund $c$. We will use only their funding and their disjointness in what follows.

Put $B=\{x\}\cup I$ and $C=\{y\}\cup J$. Both triples fund $c$, since $x,y$ outrank $p,a$ there. Form two packets by appending $\ell$ to whichever of $B,C$ costs less at $c$, allowing either choice at equality.

Agent $c$ can take either side of this cut at EFX. If it takes the unpadded triple, the dearest head of the padded side drops $\ell$ and costs exactly the cheaper base, which the unpadded triple pays. If it takes the padded side, it remains funded and all pair heads of the unpadded triple avoid $S$.

Every other regular agent pays the heads of both sides from its bare favorite. If such an agent strictly preferred a head $H$ to its favorite, give it $H$, give $c$ the unpadded **base of the opposite side**, and give $P$ to $d$. All three packets are funded and each has at most three goods. At the regular agents no rival pair head can be $S$, since each side contains just one of $x,y$. Agent $d$ pays every pair from $P$. This would give a funded internally EFX triple.

Agent $d$ pays both sides' heads from $P$. Suppose first it strictly preferred a head $H$ from the side with $x$. If $x\in H$, replace $x$ by $p$. Otherwise keep $H$ as it is. The resulting packet $H'$ still strictly exceeds $P$ at $d$, since $p$ is one of that agent's two most valuable ordinary goods. It contains at most three goods, avoids $S$, and is disjoint from $V=\{a\}\cup J$. Give $H'$ to $d$, $V$ to $c$, and $S$ to another regular agent. Both regulars pay every opposing pair head since neither $H'$ nor $V$ contains $S$. Agent $d$ receives more than its top pair and pays every head too. A rejected head on the side with $y$ works the same way, replacing $y$ by $a$ if present and giving $U=\{p\}\cup I$ to $c$. Either rejection would give three funded internally EFX packets.

Finally give $P$ to $d$, give bare $h$ to one of the two regulars other than $c$, and let the other choose its preferred side of the cut. Give the remaining side to $c$. Each side contains one of $x,y$, so in the choosing regular agent's row it pays both singleton heads of $P$. Agent $c$ is funded and accepts either side. The bare holder and $d$ pay all cut heads by the preceding arguments. These packets use all ten goods and satisfy every physical EFX comparison.

For weak or zero prices, perturb each row by adding $4\varepsilon$ to each of its designated pair's two goods, $\varepsilon$ to each other ordinary good and $6\varepsilon$ to $h$. The designated pair gains $8\varepsilon$ and any other pair gains at most $5\varepsilon$. Thus each regular row has just the designated funded pair, and $P$ becomes funded at $d$. The two designated ordinary goods at $d$ strictly outrank its remaining ordinary goods, and $h$ becomes the strict favorite in every row. Distinct binary increments of order $\varepsilon^2$ break remaining subset ties for sufficiently small choices of $\varepsilon$. A fixed complete allocation recurs along a sequence tending to zero. All physical deletion comparisons pass to the original prices.

## Two sponsors suffice with unrestricted rankings at their peer

Suppose only two regulars fund $S$ and call them its sponsors. At the third regular row $j$ every pair different from $S$ still costs at most $h$. Repeat the receipt and width argument. The three disjoint packets $X,W,Y$ again consist of the pair $S$ and two triples assigned to actual regular agents they fund. Each triple must meet $P$. Otherwise give it to the regular it funds, give $P$ to $d$, and give $S$ to a sponsor different from that regular. All three pay the rival heads as before. Write the triples as $p+I$ and $a+J$.

If these triples fund **different** assigned regulars and one is $j$, give them to their owners and give $S$ to the unused sponsor. The triples avoid $S$, so all three regular rows pay their pair heads. If the distinct owners are the two sponsors, replace $p$ by $x$ in the first triple and $a$ by $y$ in the second. Both sponsored receipts stay funded, and giving $P$ to $d$ produces three funded internally EFX packets.

If the triples both fund one of the sponsors, the earlier cut proof applies with that sponsor as $c$. Whenever $S$ needs an owner other than $c$, the other true sponsor is available. At the final cut let that other sponsor choose its preferred side, so either of its two marks pays the singleton heads of $P$. The third regular's role in this cut is the bare favorite guard. Its pair budgets are sufficient in every proposed three-funded comparison.

It remains that both triples fund $j$. Keep them in their **original** form $p+I,a+J$ outside $S$. As before choose the spare $\ell$ cheapest at $j$ among the five goods outside $P,S$ by replacing a cheaper member of $I$ or $J$ if needed. The spare must also be cheaper than $p$ and $a$ in that row. For example, if $v_j(\ell)\ge v_j(p)$, the triple $I+\ell$ funds $j$ and avoids $P,S$. Give it to $j$, give $P$ to $d$ and give $S$ to a sponsor. All rival heads are paid. The same argument with $J+\ell$ works for $a$.

Thus $\ell$ can be added to the cheaper original triple, and $j$ can take either side. Its unpadded triple pays the cheaper base, the largest head of the padded side. Its funded padded side pays the other triple's heads since that triple avoids $S$. Either sponsor pays every head of both sides from its bare favorite. If one rejected a head, give it that head, give the opposite funded base to $j$, and give $S$ to the other sponsor. Both ordinary packets besides $S$ use at most three goods and avoid $S$, so the three regulars are funded at internal EFX.

Give bare $h$ and $S$ to the two sponsors. Have $d$ choose its preferred side of the cut and give the other side to $j$. There is a side containing $d$'s more valuable member of $P$, so its favorite side pays both singleton heads of $S$. The guards and cutter pay their rival heads by the preceding argument. This completes EFX for arbitrary singleton rankings at $j$. The same perturbation as before preserves the two actual sponsors, and keeps every undesignated ordinary pair strictly below $h$ in the third regular row.

## A marked good may outrank the fourth agent's cheaper reserve

With either two or three sponsors of $S$ it suffices that $P$ is the fourth row's top pair **among ordinary goods outside $S$**, that $P$ funds it, and that some bijection $\mu:P\to S$ satisfies

$$
v_d(t)\ge v_d(\mu(t))\qquad(t\in P).
$$

To check the proof, let $p_+$ and $p_-$ be the larger and smaller prices of the two members of $P$ at $d$. Every ordinary good outside $P\cup S$ costs at most $p_-$ there, and each mark of $S$ costs at most $p_+$. Thus $P$ pays all heads of a mixed triple having just one member of $S$ and two goods outside $P\cup S$. It also pays every ordinary pair avoiding $S$, since it is the top pair on that inventory. These observations establish all the required payments when $d$ receives $P$ in a three-funded-packet construction. They include any singleton head of $S$.

In the cut for a repeated triple sponsor use $\mu(p)$ with $I$ and $\mu(a)$ with $J$. This preserves both funded receipts at the sponsor since it ranks both members of $S$ above all outsiders. If the repeated triple owner is the nonsponsor $j$, the cut retains $p,a$ and $d$ chooses its favorite side, which pays every mark from $p_+$. If $d$ rejects a head, replacing the mark $\mu(t)$ by $t$ keeps the resulting packet above $P$. The other triple in that construction avoids $S$ altogether, so its heads are paid from $P$. This verifies the only exchange that needs an individual reserve-to-mark comparison in row $d$. The earlier perturbation adds $4\varepsilon$ to the two members of $P$ at $d$ and only $\varepsilon$ to each mark of $S$, making its side of the matching strict.
