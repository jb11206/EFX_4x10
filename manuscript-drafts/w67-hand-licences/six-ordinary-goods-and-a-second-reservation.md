# A second reservation closes the raised-favorite case for six ordinary goods

Suppose $W$ values its common favorite $h$ at least as highly as its two-way maximin share of its six dearest ordinary goods. Thus two disjoint sets strictly more valuable to $W$ than $h$ together use at least seven ordinary goods. Write $f_i=v_i(h)$ and $H_i(A)=\max_{g\in A}v_i(A-g)$, with $H_i(\varnothing)=0$. Use positive subset-generic prices as in the [six-good reduction](six-ordinary-goods-and-the-singleton-transfer.md).

**Proposition.** Choose a smallest possible initial reservation in that reduction. Every branch where the bare residual holder's virtual favorite was priced strictly above its original favorite gives a complete EFX allocation. The surviving branch in the six-good argument has an unraised bare favorite and another singleton.

The earlier exchanges already complete the raised case except in the following arrangement. The nine ordinary goods are a triple $S$, a four-set $T$, and two goods $y,t$. Both $S,T$ are inclusion-minimal sets strictly above $f_W$ in row $W$. The original projected allocation gave $H$ bare virtual $h$, $L$ bare $y$ and $D$ the five goods $X=T+t$. Its comparisons, together with the previous exchanges, give

$$
v_H(S)> f_H,\quad v_H(S)\ge H_H(X)\ge v_H(T),\qquad
v_L(y)\ge\max\{v_L(S),H_L(X)\}.
$$

There is a pair $J\subset S$ with
$$
v_D(J)>\max\{f_D,H_D(X)\}\ge\max\{f_D,v_D(T)\}.
$$
In particular $y$ is strictly above every other ordinary singleton in row $L$. Every atom of $S$ is cheaper there than $S$, and every atom of the five-set $X$ is contained in a proper physical head of $X$ of greater price.

## Reserving the four-set

Reserve $T$ and project the three outside agents to the six goods $\{h\}\cup S\cup\{y,t\}$. Temporarily give $h$ price
$$
F_i=\max\{f_i,H_i(T)\}
$$
in each of these three rows. The smaller term $H_i(T)$ is exactly the receipt an outside observer will need when $W$ receives $T$.

On the ordinary five goods $S+y+t$, begin with $D:J,L:y$. These packets are internally EFX. The pair's observer $L$ can pay even the whole of $S$ from $y$, and a singleton has an empty head. Complete a two-agent EFX division of the five goods, weakly preserving both receipts. Now enter $H$ on the favorite and apply the three-agent capped-receipts theorem on all six goods. [Two-agent completion](../common-favorite-top-three.md) · [Capped completion for at most eight goods](../three-agents-eight-goods-with-capped-initial-receipts.md)

Every row now receives at least $H_i(T)$. More specifically, $H$ receives at least $F_H$ and $D$ receives at least $F_D$, since $J$ already pays that entire price. Row $L$ receives at least $v_L(y)$, since $v_L(y)\ge v_L(T)$ and $f_L>v_L(y)$. Consequently neither $H$ nor $D$ could hold an ordinary singleton, whose price is strictly less than its true favorite. If $L$ holds an ordinary singleton it must be the physical good $y$.

Suppose first that $h$ is bare and there is another singleton. This other singleton must be $L:y$, so the remaining room is exactly $S+t$. Its deletion of $t$ exposes all of $S$. Yet the only two possible holders of $h$ both price $S$ strictly above their temporary favorite. In row $H$ we have $f_H<v_H(S)$ and $H_H(T)<v_H(T)\le v_H(S)$. In row $D$ we have $f_D<v_D(J)\le v_D(S)$ and $H_D(T)<v_D(J)$. Neither could pay the displayed deletion from the virtual favorite, contrary to projected EFX.

It remains to read the complete allocation from either of the other two possible layouts.

* If $h$ is bare, the two other rooms now contain two and three goods. Every pure head $U$ of either costs at most $f_W$. Indeed it is disjoint from the strictly dearer four-set $T$ and $|U|+|T|\le6$. If the bare holder's favorite was unraised in the second projection, keep the outside assignment and give $T$ to $W$. All three outside receipts pay its heads. If the bare holder's favorite was raised, give that agent $T$ and give $W$ bare $h$. Its new receipt pays at least its full former virtual price $F_i=H_i(T)$, so its payments to both pure packets survive. The pure owners still pay all heads of $T$, and $W$ pays its proper subsets by minimality as well as every pure head by the size argument.
* If $h$ has a companion, the two owners without $h$ pay their virtual favorite and so need at least two goods each. All three residual rooms are therefore pairs. If the favorite's owner was unraised, keep every outside packet and assign $T$ to $W$. It pays each incoming atomic head from its funded receipt. If the favorite's owner was raised, give it $T$ and give $W$ its former pair consisting of $h$ and one companion. The new holder of $T$ prices it above its original favorite because $H_i(T)=F_i>f_i$, and therefore pays all rival atoms. The two pure owners pay every head of $T$ by the capped floors and cover both new atoms at $W$ from their true funded receipts. Agent $W$ pays all heads of $T$ by its minimality and pays the two pure pairs' atomic heads from $h$.

Every case assigns the ten physical goods and checks each deletion. This establishes the raised case. The [increasing-reservation proof](../six-ordinary-goods-and-strictly-larger-reservations.md) settles the unraised case and completes the [six-good theorem](../one-favorite-and-the-six-highest-ordinary-prices.md).
