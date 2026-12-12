# Count-free source lemmas from Worksheet 80

This is a reading extract from the source proof (original Git blob `af49181377b716666b7a7c5e339bd9340cb9b6b0`). The common argument below needs no count or cover assumption on the pair graph. No enumeration or ten-edge conclusion is imported. For Worksheet 71 combine the [actual-source selection](../../../manuscript-drafts/replay-w74-neutral/modules/graph0/source/PROOF.md#exactly-what-the-later-graph-split-receives) with the [nine-edge argument](../pro-prompt-071/PROOF-READING.md).

## 1. Setting and actual sources

Let $G$ be a set of nine distinct ordinary goods, and let $h\notin G$ be a tenth good. There are four labelled agents with finite nonnegative additive valuations $v_i$. Put $f_i=v_i(h)$ and assume

$$
f_i>v_i(g)\qquad(i\text{ an agent},\ g\in G).
$$

Thus $h$ is a strict common favourite. A physical pair $P\in\binom G2$ is **paid by $i$** if $v_i(P)\ge f_i$. Write $E_i$ for the set of pairs paid by $i$ and $E=\bigcup_i E_i$. An agent is active when $E_i$ is nonempty.

For a physical bundle $X$, its literal heads are all sets $X\setminus\{g\}$ with $g\in X$. A partial allocation is EFX when

$$
v_i(X_i)\ge v_i(X_j\setminus\{g\})
$$

for every pair of distinct agents $i,j$ and every actual good $g\in X_j$. This includes deletion of a zero-valued good. A receipt at $i$ is funded when its value is at least $f_i$. A four-funded partial allocation is an EFX partial allocation funding all four recipients.

Assume the following hypotheses at the same prices:

1. Exactly two agents, denoted $A$ and $B$, are active.
2. For each of the two active agents separately, there is a one-free partial literal EFX source at these same prices with the nominated agent holding a deficient ordinary room of at least two goods, two other agents holding funded ordinary rooms, and the remaining agent holding bare $h$. The nominated agent's receipt has value strictly below its own $f_i$. Exactly one ordinary good is free.

Assume also that neither a complete EFX allocation nor a four-funded EFX partial exists. The two sources need not have the same rooms, spare good, bare owner, or continuing owner. In applying this argument, use the [four-funded implication](../../../manuscript-drafts/replay-w2-neutral-reading/README.md) for existence, not for a claim that the seed allocation itself extends.

## 2. Elementary payment and order facts

Call an ordinary pair cold at a row if it is not paid there. It then has value strictly below that row's marker, by the definition of paid. A funded receipt buys every ordinary singleton and every cold pair. A pairless funded row therefore buys every ordinary pair. These statements use the actual marker, not a surrogate receipt.

For the personal paid graph of row $i$, let $d_i(g)$ be the degree of good $g$.

**Degree lemma.** If $d_i(g)>d_i(k)$, then $v_i(g)>v_i(k)$.

Indeed, if $v_i(g)\le v_i(k)$, every paid neighbour of $g$ other than $k$ is a paid neighbour of $k$ other than $g$. Their mutual edge, if present, contributes equally to their degrees. Hence $d_i(g)\le d_i(k)$, a contradiction.

Equal degrees do not imply equal prices. No subsequent price comparison uses that converse.

We use a conservative sufficient test, denoted $\operatorname{GE}_i(X,Y)$, for the inequality $v_i(X)\ge v_i(Y)$. First cancel common physical goods. With the remaining disjoint sets still named $X,Y$, the test accepts only the following situations:

- $Y$ is empty.
- There is an injection of the goods of $Y$ into distinct goods of $X$, each image having strictly larger personal degree than its preimage.
- $X$ contains an $i$-paid pair, and $Y$ is either one ordinary good or an $i$-cold pair.
- $|X|=3$, $|Y|=2$, and there is $g\in X$ such that $X\setminus\{g\}$ is $i$-paid and $d_i(g)>d_i(k)$ for some $k\in Y$.

Each accepted comparison is valid. Cancellation follows from additivity. The injection follows from the degree lemma and nonnegativity of any surplus goods. A paid pair reaches $f_i$, which exceeds every ordinary singleton and every cold pair. In the last rule, the paid pair buys the other target atom in $Y\setminus\{k\}$, while $g$ buys $k$.

The implementation also refuses a comparison after cancellation when $|X|<|Y|$. This can miss true comparisons but cannot make a false comparison true. A failed test is always treated as unknown. Thus the finite calculation uses only inequalities justified at every actual price realization of a support record.

## 3. The complete list of actual source widths

Fix the genuine source with $A$ designated. Let $U$ be its deficient room, $z$ its sole spare, and $S=U\cup\{z\}$.

We first prove that the other active row $B$ is an ordinary continuer. Suppose instead that $B$ holds bare $h$. The two ordinary funded continuers are then pairless, so each has at least three goods. Since $|U|\ge2$ and one good is free, the nine-good inventory forces widths $2,3,3$ for the three old ordinary rooms.

Append $z$ to $U$. The designated owner's value cannot decrease. Every new rival head is an ordinary pair. The two pairless funded continuers buy all such pairs. If the bare row $B$ also buys them, the allocation is complete EFX. Otherwise $B$ strictly vetoes some actual pair $P\subseteq S$ from $h$. Give $B:P$ and $A:h$, keeping the two funded tripods. Both changed recipients improve their own old receipts, so they retain all old outgoing head comparisons. Every new nonempty head of $P$ is an ordinary singleton. All four receipts fund. This is a forbidden four-funded EFX partial.

Consequently the source can be written

$$
A:U,\qquad B:V,\qquad K:T,\qquad D:\{h\},
\qquad z\text{ free},
$$

where $K,D$ are the two pairless agents and $K$ is the actual ordinary continuing owner in this source. The sets $S,V,T$ partition $G$. Funding and the strict favourite give $|V|\ge2$ and $|T|\ge3$. Thus the only possible physical widths are:

| $|S|$ | $|V|$ | $|T|$ |
|---:|---:|---:|
| 3 | 3 | 3 |
| 3 | 2 | 4 |
| 4 | 2 | 3 |

The same conclusion holds for a separately nominated $B$ source, with its own actual inactive owners and physical rooms.

There are three necessary cold-pair conditions.

**(a) $S$ is $A$-independent.** If $P\subseteq S$ were $A$-paid, replace $A:U$ by the exact pair $A:P$, keeping $B:V,K:T,D:h$. The new receipt strictly improves on the deficient $U$ and hence retains all its old outgoing head comparisons. The other funded observers buy the singleton heads of $P$. All four fund, a contradiction.

**(b) $T$ is $A$-independent.** Any pair inside $T$ is contained in an actual deletion head of $T$, since $|T|\ge3$. Row $A$ bought that head from $U$, whose value is below $f_A$. Therefore that pair is cold at $A$.

**(c) When $|V|=3$, $V$ is $A$-independent.** The same literal-head argument applies.

No assertion that $S$ itself funds $A$ has been made. Appending the spare is used as a test for complete EFX, for which the designated receipt need not reach its marker.

## 4. A genuine bank and its necessary triangle condition

For the actual continuing room $T$, call a pair $Q$ a $B$-bank if it is disjoint from $T$, is paid by $B$, and buys all actual heads of $T$ at $B$.

If $|V|=2$, the actual old pair $V$ is such a bank.

If $|S|=3$, append the spare to $A$. The pairless funded rows $K,D$ buy every new pair-head. Thus no-completion forces a strict veto by $B$ of some actual pair $Q\subseteq S$. This pair improves on the old funded $V$, and therefore is a $B$-bank for the unchanged $T$. This argument applies whether $V$ is a pair or a tripod.

For any genuine bank $Q$, there cannot be an $A$-paid pair $P$ outside $Q\cup T$. Such a pair would give the allocation

$$
A:P,\qquad B:Q,\qquad K:T,\qquad D:\{h\}.
\tag{1}
$$

All four fund. Row $A$ improves on $U$, so it buys every unchanged head of $T$; row $B$ buys them by the bank condition; row $D$ already bought them in the source. Every other new nonempty head is a singleton. Thus (1) is literal EFX.

It follows that every genuine $B$-bank meets every $A$-paid triangle. If a triangle avoided $Q$, its intersection with the $A$-independent $T$ would have at most one vertex. The other two vertices would be a paid pair outside $Q\cup T$, which is impossible.

This is a necessary condition on an actual bank, not a claim that every structural bank candidate has an actual source. The finite program lists all $B$-paid pairs meeting every $A$ triangle; whenever an actual bank is needed, it is one of those candidates. The independent implementation omits this triangle condition and obtains exactly the same surviving source lists.

## 5. All physical terminal constructions used by the check

Every constructed room below is a subset of the same physical inventory. There are no virtual goods or marker substitutions.

### 5.1 Retaining the actual continuing room, including a quartet

Suppose there are disjoint paid pairs $P\in E_A$, $Q\in E_B$, both avoiding the actual $T$, and

$$
v_B(Q)\ge v_B(V).
$$

Then the physical word (1) is four-funded literal EFX.

The complete head check is as follows. Row $A$'s paid pair has value at least $f_A>v_A(U)$, so it buys every actual head of the unchanged $T$ using its old source comparison. Row $B$'s new pair is at least its actual old receipt $V$, so it buys every actual head of $T$ as well. Row $D$ retains its actual old bare $h$ and its same comparisons to $T$. Row $K$ retains its own genuinely funded $T$. The heads of $P$ and $Q$ are ordinary singletons, bought by every funded observer; bare $h$ has only its empty head.

In particular this proof is valid when $|T|=4$. The triple heads of that quartet are paid by inherited source inequalities. Pairlessness alone is never used to buy an arbitrary triple.

This test is called retained_basis. It certifies the displayed cash comparison by $\operatorname{GE}_B(Q,V)$.

### 5.2 Two active pairs around a funded pairless tripod

Let $Z$ be a genuinely funded tripod belonging to either pairless row. Suppose $Z$ is $A$-independent. If disjoint paid pairs $P\in E_A$, $Q\in E_B$ avoid $Z$, and $Q$ buys each $B$-paid head of $Z$, then give $P,Q,Z,h$ to $A,B$, the owner of $Z$, and the other pairless row, respectively.

This is four-funded EFX. The heads of $Z$ are pairs. At $A$ they are cold, so the funded $P$ buys them. At $B$ the paid heads are explicitly checked and the cold heads are bought from funding. The pairless owner of bare $h$ buys every pair head. The heads of $P,Q$ are singletons and the head of bare $h$ is empty.

This is the test two_reserves. Its premise is always a genuinely funded $Z$: either the actual old tripod $T$, or an actually vetoed and therefore funded tripod inside $S$. It is not applied merely because a structural triple happens to exist.

### 5.3 Completion by three physical tripods

Let $T$ be the actual funded pairless tripod. Let $W$ be a genuinely funded $B$-basis, disjoint from $T$, which buys every actual head of $T$. The basis can be the old $V$, a genuine pair veto in $S$, or a genuine triple veto in $S$.

Partition $G\setminus T$ into physical tripods $X,Y$. Suppose:

1. $X$ contains an $A$-paid pair;
2. $v_B(Y)\ge v_B(W)$;
3. $X$ buys every $A$-paid pair-head of $Y$;
4. $Y$ buys every $B$-paid pair-head of $X$.

Then

$$
A:X,\qquad B:Y,\qquad K:T,\qquad D:\{h\}
\tag{2}
$$

is complete literal EFX. Both active receipts fund. Row $A$ buys the $A$-cold heads of $T$, and row $B$ buys those heads by its actual basis comparison. The two explicit cross-head tests cover all paid heads between $X,Y$; every remaining cross-head is cold and is bought from funding. The two pairless rows fund and buy every pair-head of all three tripods. Bare $h$ has its empty head. The rooms are disjoint and use all ten goods.

The implementation calls this complete. Every asserted comparison in conditions 2–4 is certified by the sufficient $\operatorname{GE}$ test.

### 5.4 A genuine active triple veto

In the width $(4,2,3)$ case, suppose $B$ strictly vetoes a triple $X\subset S$ from its actual old pair $V$. Then $B:X$ is funded and improves on $B:V$, so it buys all actual heads of $T$.

If there is an $A$-paid pair $P$ outside $X\cup T$, use

$$
A:P,\qquad B:X,\qquad K:T,\qquad D:\{h\}.
\tag{3}
$$

Row $A$ buys the pair-heads of $X$ because $S$ is $A$-independent, and buys the heads of $T$ by its source improvement. Row $B$ buys $T$ by its improvement over $V$. The two pairless funded observers buy all pair-heads. Every other head is a singleton or empty. Thus (3) is a four-funded EFX partial.

If there is no such pair, the complete-three-tripod construction can still be tried with $W=X$.

These terminals are the entire mathematical basis of the finite source dispatch. Every deleted candidate source is rejected only by a necessary source condition or by one of the displayed literal exits.

## 6. Exhausting the possible append vetoes

### 6.1 $|S|=3$

The actual source supplies a genuine $B$ veto pair $Q\subseteq S$ as in Section 4. The candidate list consists of all pairs that:

- belong to $E_B$ and lie in $S$;
- meet every $A$ triangle;
- leave $G\setminus(Q\cup T)$ $A$-independent.

The actual veto is in this list. The last property is necessary by the four-funded bank recut.

An empty candidate list therefore excludes the source. If $|T|=3$, the source is also excluded whenever the completion test works with the actual old basis $V$, or whenever it works for every candidate $Q$ as basis. The universal quantifier is deliberate: the actual existential veto is one of the candidates and then has its own terminal. We do not choose a convenient candidate without proving it is actual.

When $|T|=4$, the retained-basis construction of Section 5.1 remains valid and is the additional tool needed for the historical residual slots.

### 6.2 $|S|=4$

Here $V$ is an actual funded pair and $T$ an actual funded pairless tripod. First apply the three-tripod completion test with basis $V$ if possible.

For each triple head $X$ of $S$, consider whether it could be a genuine strict $B$ veto. Section 5.4 shows that such a veto must satisfy both:

- $G\setminus(X\cup T)$ is $A$-independent;
- the completion test with basis $X$ fails to give a terminal.

If no $X$ satisfies both, there can be no genuine $B$ veto. Hence the actual $B:V$ buys every triple head of $S$, and consequently every smaller subset contained in such a head.

Under that conclusion, $D$ cannot fund any triple $Y\subset S$. Otherwise use the physical word

$$
A:\{h\},\qquad B:V,\qquad K:T,\qquad D:Y.
\tag{4}
$$

All four receipts fund. At $A$, the pair-heads of $T$ and $Y$ are cold because both sets are $A$-independent. At $B$, the heads of $T$ are paid from the old source and the heads of $Y$ from the just-proved cap on all $S$ triples. Both pairless rows are funded and buy every pair-head. The remaining heads are singleton or empty. This verifies (4) without the invalid unrestricted bare-holder swap warned about in the source-premise audit.

Appending $z$ to $A$ must still fail, since it would be a complete allocation and only creates the triple heads of $S$. Row $A$'s own outgoing comparisons remain valid by nonnegativity. Neither $B$ nor $D$ can veto. Thus the actual ordinary pairless continuer $K$ strictly vetoes some triple $X\subset S$ from its old funded $T$. This $X$ is a genuine funded pairless tripod and is $A$-independent.

Such a veto must escape Section 5.2. Moreover $G\setminus(V\cup X)$ must be $A$-independent. Otherwise an $A$-paid pair $P$ there gives

$$
A:P,\qquad B:V,\qquad K:X,\qquad D:\{h\},
\tag{5}
$$

which four-funds: $A$ buys the $A$-cold heads of $X$, $B$ buys them from the cap already proved, and the pairless rows buy all pair-heads. Other heads are singleton or empty.

Thus a source can survive only if either some possible $B$ veto escapes its two terminals or some possible funded pairless veto escapes its two terminals. These are exactly the predicates b_possible and k_possible in the producer.

The independent implementation uses a slightly broader argument: after the same $B$ cap, it permits the funded veto tripod to belong to either pairless row and applies Section 5.2 or (5) with that actual owner. It omits the intermediate exclusion (4) and still obtains the same surviving physical source lists. Neither argument identifies custody across two independently chosen sources.
