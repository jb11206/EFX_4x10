# Complete EFX for four agents and ten goods: how the proofs fit together

**Verification status:** The four foundations and all 124 terminal cases have been audited. A clean replay of the complete companion distribution remains outstanding. End-to-end Lean verification is pending.

## The statement and its inputs

Let $A$ be four labelled agents and $G$ ten distinct physical goods. Agent $i$ assigns a finite nonnegative real price $p_i(g)$ to each good and values a bundle by $v_i(T)=\sum_{g\in T}p_i(g)$. The assertion is that there exists a complete owner map $a:G\to A$ such that, writing $X_i=a^{-1}(i)$,
$$
v_i(X_i)\ \ge\ v_i(X_j\setminus\{g\})
\qquad\text{for every }i\ne j\text{ and every }g\in X_j.
$$
The observer does not choose which deletion to test: **every** physically present good is tested, including one worth zero to the observer. The assertion is existence, not a count of allocations.

This note proves the implication from the four foundations and 124 terminal results to that statement. Start with the [foundation readers](FOUNDATIONS-READER.md) for the written lemmas, their external theorem inputs and the finite checks they need. W129 is the assembly, not a 129th case. The [scope register check](replay-w129-scope-register/README.md) verifies the 128 original worksheet scopes and their recorded reader links; it does not replay the proofs. The [proof and evidence folders](REVIEW-EVIDENCE.md) distinguish earlier verified calculations from fresh replays and state the scope of each entry.

## From an original failure to a selected failure

1. **Reduce to a common favourite.** First fix a profile with positive prices and distinct subset sums in each row. Each agent has a unique favourite. If two agents' favourites differ, [W1](replay-w1-complete/README.md) gives a complete EFX allocation at these very prices. Its nonconstant multiplicity patterns are $3+1$, $2+2$, $2+1+1$ and $1+1+1+1$. Otherwise let $h$ be the single favourite shared by all four agents.

2. **Exclude a funded partial at the original prices.** A partial allocation assigns disjoint bundles, possibly leaving goods free. It is four-funded at $h$ if it satisfies literal EFX and $v_i(X_i)\ge p_i(h)$ for all four owners. By [W2](replay-w2-neutral-reading/README.md), existence of such a partial implies existence of a complete EFX allocation, possibly with different owners. Hence an original common-favourite counterexample has neither exit. Call a common-favourite profile with these two failures *bad*.

3. **Choose the marker without assuming the original pair graph survives.** Keep the nine ordinary goods $I=G\setminus\{h\}$ and their prices $w_i$ fixed; write $t_i=p_i(h)$. For each $i$, partition $I$ among the other three agents so they are EFX among themselves. Such cuts exist by the three-agent additive theorem. Let $\Gamma_i$ be the minimum, over these cuts, of the greatest value to $i$ of a rival bundle after one physical deletion (take an empty head as zero). The minimum is attained. If $t_i\ge\Gamma_i$, give $i$ the bare $h$ and the other agents a minimising cut: the result is complete EFX. Thus $t_i<\Gamma_i$.

   The [W3 proof and its mixed-favourite input](replay-w3-complete/README.md) choose $t_i<f_i<\Gamma_i$ in the last gap below $\Gamma_i$, avoiding all ordinary subset-sum differences. At the new price vector $f$ of $h$, every ordinary set funds $i$ exactly when its value reaches $\Gamma_i$. Three internally EFX ordinary receipts at three distinct owners, funded at those thresholds, would also be funded at $t$; the bare-holder repair would give a four-funded partial there. Thus no such stock exists at $f$. A four-funded partial, or a complete allocation with a companion to $h$, would give precisely such stock. A complete allocation with $h$ bare at $i$ is excluded instead by $f_i<\Gamma_i$. Therefore the *same* $f$ is positive, subset-generic and bad. This proves the direction needed below: **a bad original generic profile implies a bad selected profile**, not conversely.

4. **Keep the witness attached to the right agent.** At $f$, call a partial eligible for $i$ if it is EFX, $i$ does not hold $h$, and all other agents are funded. W3 obtains a seed by changing only $i$'s marker to its highest ordinary singleton value, applying the weak three-plus-one complete-or-four-funded result, and repairing back at $f$. The finite eligible family therefore has an attained maximum $\eta_i$ of $i$'s receipt. W3 proves that a maximiser may be chosen with exactly one ordinary good free, $h$ alone at another agent, and two funded ordinary bundles at the remaining agents. Its nominated receipt is strictly above every ordinary singleton for $i$ and strictly below $f_i$. **All** eligible partials at $f$, not just one-free ones, give $i$ at most $\eta_i$. The four nominees share the prices; they need not share a spare or a bare holder.

## From the selected witness to an original terminal

For each agent form its actual set of unordered paid pairs
$$
E_i=\{\{x,y\}\subseteq I:x\ne y,\ w_i(x)+w_i(y)\ge f_i\}.
$$
Let $q=|\bigcup_i E_i|$. A pair paid by several agents counts once, but all its payers remain part of the data. There are at most $\binom92=36$ pairs. [W4](replay-w4-neutral-reading/SOLUTION.md) proves that at least two rows are active and gives the required structural implications. For example, when disjoint paid edges exist there is *some* disjoint pair with distinct sponsors, not necessarily the first pair considered.

The [dispatch proof](replay-w4-neutral-reading/proof/DISPATCH.md) applies at that same selected profile. The [exact scopes](replay-w4-neutral-reading/case-scopes.json) give the further tests within each band:

| Paid pairs | Worksheets | Paid pairs | Worksheets |
|---|---|---|---|
| 0–2 | W5 | 11 | W84–91 |
| 3 | W6 | 12 | W92–99 |
| 4 | W7 | 13 | W100–107 |
| 5 | W13–36 | 14 | W108–115 |
| 6 | W37–46 | 15 | W116–121 |
| 7 | W47–57 | 16 | W122–128 |
| 8 | W58–67 | 17, 18, 19, 20 | W8, W9, W10, W11 respectively |
| 9 | W68–75 | 21–36 | W12 |
| 10 | W76–83 | | |

The band is only the first test. W4 proves the omitted cells impossible; in particular a triangle-free paid graph has at most fourteen edges at the actual source, and a two-vertex cover on nine vertices meets at most fifteen possible edges. At five edges, predicates referring to a maximum-height row and its one-free source are tested on the chosen physical witness; W36 receives the complement of the explicit W13–35 predicates. At sixteen, in the relevant three-cover sector, the ordered tests range over actual covers and their paid native pairs. The [W127 cover argument](reader-case-register/EXACT-SIXTEEN.md) proves that the residual is empty; it does not supply the separate W124–126 price exclusions. A relabelling is valid only if it carries prices, goods, payer identities, free goods and appointed rooms together: removing the image of $g$ must give the image of the bundle with $g$ removed.

For the dispatched case one still needs a **universal terminal implication**. Every actual input satisfying its full hypotheses must reach a covered case, and its hand proof or certificates must justify the exit there. An implication may give a complete allocation, a genuine four-funded partial, an eligible receipt strictly greater than its own nominee's attained maximum, or a contradiction to a defining hypothesis of that terminal. The last exit includes proving that the same original input satisfies an earlier named predicate that its residual terminal excludes, as in W36 and W127. Each exit contradicts the stated bad input or its membership in the dispatched terminal. If an inner argument changes a marker, it must establish badness or prove an appropriate transfer, re-establish the witnesses it uses, and cover every resulting case. Neither the old count nor the old sponsors can simply be carried across.

In a numerical terminal, the source argument licences inequalities about actual labelled bundles. Physical bundle comparisons are homogeneous, but a branch with a justified normalisation may use affine comparisons. Write each as $c_t\cdot p+d_t\ge 0$ or $c_t\cdot p+d_t>0$. For weights $\lambda_t\ge 0$ with $\sum_t\lambda_t c_t=0$, the comparisons are inconsistent if $\sum_t\lambda_t d_t<0$, or if that constant is zero and some strict comparison has positive weight. For homogeneous comparisons only the latter test applies. Where signs branch, valid Boolean inferences must exclude all remaining alternatives. A menu of physical allocations may suffice if denial of every menu entry is contradictory; a catalogue of *inputs* must, in contrast, cover every input that can occur. Checking the worksheet numbers, sizes, hashes or equality of support lists does not by itself replay a price proof or establish its hypotheses.

**Contradiction at the right profile.** Grant the 124 terminal implications at these inlets. W4 gives an applicable case for every selected bad profile, and its terminal implication excludes that profile. An original bad generic profile would have produced one by W3. Hence no original generic counterexample exists, including in the common-favourite branch. This conclusion does not transport an allocation found at a changed marker back to the original prices.

## Returning to arbitrary nonnegative prices

Label the goods $g_0,\ldots,g_9$. For $s>0$ put $p_i^{(s)}(g_k)=p_i(g_k)+s2^k$. Every previously unequal pair of subset sums keeps its order for sufficiently small $s$: take a common bound across the finitely many rows and comparisons. Distinct tied subsets have different sums of the binary weights, so become unequal. All singleton values become positive. No favourite or chosen partial allocation needs to survive this perturbation.

Choose a sequence of such $s$ tending to zero. Generic existence gives a complete EFX owner map at each perturbed profile. There are only $4^{10}$ labelled owner maps, so one and the same map recurs on an infinite subsequence. Fix it. For each $i\ne j$ and each physical $g\in X_j$, its deletion inequality along that subsequence is a weak linear inequality in the singleton prices. Taking limits gives exactly $v_i(X_i)\ge v_i(X_j\setminus\{g\})$ at the original profile. The bundles still partition the same ten goods; a good becoming worthless has not been removed from the test. This completes the assembly from the stated inputs.
