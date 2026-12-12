# Worksheet 102: a sound finite dispatch of the actual one-free sources

**Finite reduction to five isolated-support records.** This note proves the source-to-terminal implication of the finite dispatch. Together with the stated hand reductions, the dispatch excludes every thirteen-edge support with private exterior neighbours. It leaves five signed support records on the graph with six common neighbours and one isolated exterior good. A retained support or source chart is not asserted to have a price realization, and is not an EFX counterexample.

The associated code uses only finite sets, integer degrees, injections and exact equality checks. It does not solve a numerical relaxation.

## 1. Precise inlet and conclusion

There are four labelled agents and ten physical goods. The actual common strict favourite is $h$, with $f_i=v_i(h)$ in row $i$; its nine ordinary companions form $I$. Values are positive, additive and subset-generic at the stipulated selected bad profile. Funding means weak comparison with the **unchanged actual** $f_i$. A physical ordinary pair $e$ belongs to $E_i$ exactly when $v_i(e)\ge f_i$. Thus a pair absent from $E_i$ costs strictly less than $f_i$.

Exactly two rows, called A and B, have nonempty pair books. The other rows are pairless: every ordinary pair is below their own favourite price. The aggregate book $E=E_A\cup E_B$ has thirteen edges, contains a triangle and has a two-good vertex cover $\{a,b\}$. Let $F=I\setminus\{a,b\}$, so $|F|=7$. Every exterior pair is cold in every row. There are exactly twelve physical spokes, together with the edge $ab$.

Assume for contradiction that there is neither complete literal EFX nor four-funded literal EFX partial stock. Use the genuine per-row attained source supplied by the worksheet inlet. For each nominated active row A **separately**, its actual source has the form

$$
 A:U,\qquad B:V,\qquad K:T,\qquad D:\{h\},
 \qquad z\text{ free},
$$

where K and D are the two inactive rows, possibly in different physical roles in the reverse nominated source. The price of $U$ at A is its eligible maximum $\eta_A$, with

$$
 \max_{g\in I}v_A(g)<\eta_A=v_A(U)<f_A.
$$

B and K really fund their old rooms. The maximum is over eligible literal-EFX partial allocations, including comparison allocations with more than one free good. It is not restricted to the one-free representatives.

Before doing the source dispatch, fix the old physical $U$ and choose a one-free source maximizing the sum of the other actual recipients' utilities among the eligible sources with that same $U$. This finite secondary choice licenses the flexible-bank lemma below. It does not fix a bank, a spare, or the inactive continuing owner in advance. All source-position arguments are applied **after** this choice.

Write $S=U\cup\{z\}$. The hand source lemmas in [Sections 1–9 of the proof](PROOF.md) establish:

1. The other active row B is an ordinary continuer, and K is an inactive funded continuer.
2. The only possible padded widths are
   $$
   (|S|,|V|,|T|)=(3,3,3)\quad\text{or}\quad(4,2,3).
   $$
   The former possibility $(3,2,4)$ is excluded by two-agent Pareto completion of the old A/B pairs and the spare.
3. $S,T$ contain no A-paid pair. If $V$ is a tripod, it also contains no A-paid pair.
4. An actual B pair retained or obtained by the width-three append-veto argument buys T's old literal heads. Every A-paid pair outside T meets that bank; consequently the bank meets every A-paid triangle.

These are real-source facts, not hypotheses inferred from a possible combinatorial chart. In particular no claim that $S$ funds A is made.

**Finite conclusion.** After the hand support reductions described next, every genuine bad profile has one of the 41 signed support records in `residual_supports.json`. For each such record, its actual secondary-selected source in each nominated orientation must survive the corresponding source dispatch. The exact dispatch leaves only the five isolated-support records in Section 10. Consequently every other input record is excluded by complete literal EFX or a true four-funded literal EFX partial, at the same prices.

## 2. Why the support input is exhaustive

### 2.1 The three physical graphs

A triangle covered by $\{a,b\}$ uses the edge $ab$. The other twelve edges are spokes to F. If $n_2,n_1,n_0$ count exterior goods with two, one and zero physical neighbours, then

$$
 2n_2+n_1=12,\qquad n_2+n_1+n_0=7.
$$

Hence $n_1+2n_0=2$. The three possibilities, with their physical labels as in the JSON file, are:

| Support name | Exterior arrangement |
|---|---|
| `same_private` | Five common neighbours; two private neighbours at one hub. |
| `split_private` | Five common neighbours; one private neighbour at each hub. |
| `isolate` | Six common neighbours; one isolated exterior good. |

No graph realization converse is needed.

### 2.2 Every actual personal book is generated

At a fixed row, replacing a hub by the dearer hub preserves every paid-spoke inequality. Thus if $ab$ is paid, the two personal spoke-neighbour sets are nested. The primary enumerator chooses the more expensive hub in either orientation and, independently for each exterior good, chooses one of three statuses: cold at both hubs, paid only at the higher hub, or paid at both. It discards edges outside the fixed aggregate graph.

If $ab$ is cold, the personal graph has no triangle, because every aggregate triangle uses $ab$. Two disjoint paid pairs in an additive row would give a paid triangle: take the most expensive of their four endpoints and replace either endpoint of the opposite paid pair by it. Thus the row's paid pairs are pairwise intersecting. A triangle-free pairwise-intersecting family is a star. Its centre is either a hub, with any permitted nonempty subset of its spokes, or an exterior good, with at most its two hub spokes. All these books are generated. Empty books are discarded because both active rows are genuinely active.

The enumerator takes every pair of generated books whose union is the entire thirteen-edge graph. It then quotients only by interchange of the two active row names and actual automorphisms of the physical support. The hubs are precisely the two vertices of degree greater than two, so no automorphism confuses a hub with an exterior good. In `same_private` the unequal hub degrees prohibit a hub swap. In the other two shapes a hub swap is permitted, with the corresponding exterior-neighbour types swapped. Within a fixed neighbour type, exterior permutations are unrestricted. Sorting the ordered pair of row-colour signatures in each such type is therefore an exact orbit representation.

The independent enumerator scans all $2^{13}-1$ nonempty edge submasks and rejects induced $P_4,C_4,2K_2$. Each such pattern is impossible in a single additive threshold row: a partition of its four labels into two paid pairs and another partition into two cold pairs would give contradictory comparisons with $2f_i$, although the total value is the same. It independently enumerates covering pairs of the surviving masks. The two personal-book sets and the complete two-author orbit catalogues agree exactly. A further automorphism check on the residual representatives confirms that no two named residual records are the same physical author orbit.

This comparison is an exhaustive finite check of necessary personal books. It does not assert that every two-row book combination admits all the additional price/source conditions of a bad profile.

### 2.3 Hand exclusions used before source dispatch

The catalogue applies precisely the following independently proved hand exits or necessary source conditions from [Sections 1–9 of the proof](PROOF.md):

- The reciprocal retained-bank condition: a real opposite-row paid pair must leave the nominated row's graph empty or a single star with at most four edges.
- The full-author exit.
- The exit when an active row has personal ordinary degree at least seven. This is a **personal**, not aggregate, degree condition.
- The exit when one active row pays at least four spokes at each hub.
- The exit when both active rows have at least four distinct exterior mates and one row's lesser hub has exactly three paid mates.

The catalogue does not identify a source common to both nominated orientations. It merely requires that a true source exist separately for each.

| Physical support | All two-author orbits | After the initial hand exits | After the three-mate exit; dispatch input |
|---|---:|---:|---:|
| `same_private` | 653 | 64 | 18 |
| `split_private` | 157 | 22 | 10 |
| `isolate` | 314 | 31 | 13 |
| **Total** | **1124** | **117** | **41** |

The signed dispatch processes **all 41** records. The additional conservative source summaries inside the support-census JSON do not silently remove any record from its input.

## 3. Sound finite value comparisons

For any packet Q, let `paid(i,Q)` mean that Q contains an actual pair in $E_i$. This is sufficient for $v_i(Q)\ge f_i$; for a two-good Q it is exactly funding. Let `independent_A(Q)` mean that no pair in Q belongs to $E_A$.

The procedure `ge(i,X,Y)` is a **sufficient** test for $v_i(X)\ge v_i(Y)$, not a complete price comparison. A negative result is never interpreted as the reverse strict inequality. Its rules are as follows.

### Cancellation and degree comparison

Cancel the same physical goods from X and Y. Additivity preserves the comparison. The empty target is affordable by nonnegativity. A smaller left cardinality is simply rejected conservatively by the implementation.

If a good g has larger degree than a good t in the row's actual paid-pair graph, then $v_i(g)>v_i(t)$. Indeed, $v_i(g)\le v_i(t)$ would imply that every third good paired successfully with g is also paired successfully with t. Their possible mutual edge contributes equally to their degrees, giving $\deg_i(g)\le\deg_i(t)$. This proves the contrapositive.

Accordingly, an injection from the target goods into distinct left goods, with each left degree strictly larger than its paired target degree, proves the comparison. Extra left goods have nonnegative values. The first implementation enumerates injections. The second sorts degrees and tests whether the largest $|Y|$ left degrees strictly dominate the sorted target degrees; this is exactly the same scalar matching condition.

### Paid-pair comparisons

A packet containing a paid pair buys an ordinary singleton from its favourite floor, and also buys a personally cold pair. These justify the next two rules.

Finally, suppose a three-good X is a paid pair plus g, and Y is a pair containing a good t with $\deg_i(g)>\deg_i(t)$. The good g buys t; the paid pair buys the other ordinary singleton of Y. Thus X buys Y. This proves the final rule. These statements remain true when some compared prices tie; a degree inequality is used only when it is strict.

No rule uses a hidden lower-marker interval, an assumed self-funding of the padded room, or a numerical sampling assumption.

## 4. A terminal with two new actual banks

The operator `two_reserves(T)` is used when T is an actual funded inactive tripod and its three heads are A-cold. It looks for an A-paid pair e and a B-paid pair f, physically disjoint from one another and from T, such that f buys every B-paid T-head by `ge`. A B-cold T-head is automatically paid from f's funding floor.

If it succeeds, use the physical partial allocation

$$
 A:e,\quad B:f,\quad K:T,\quad D:\{h\}.
$$

Every receipt funds. A buys T-heads because they are A-cold; B buys them by the test. D is pairless and buys all such pair-heads from h. Every head of e or f is an ordinary singleton, affordable at every funded row. The head of bare h is empty. These check every literal deletion and prove four-funded EFX.

The same operator can later be applied to an actual funded veto tripod X of the inactive continuer, provided X is A-independent. No assertion that an arbitrary proposed tripod funds an inactive row is made: the funding comes from the actual source or actual veto in the branch where the operator is invoked.

## 5. A complete three-tripod allocation

The operator `complete(T,basis)` has this exact premise: T is the genuine funded inactive tripod with A-cold heads, and the actual packet called `basis` funds B and buys every T-head at B. In applications the basis is B's original funded room, or B's genuine strict append-veto packet, whose strict improvement preserves its T-head budget.

The operator partitions $I\setminus T$ into triples X,Y and checks:

1. X contains an A-paid pair, hence funds A.
2. `ge(B,Y,basis)` holds, hence Y funds B and preserves B's T-head budget.
3. Every A-paid pair-head of Y is bought by X using `ge`.
4. Every B-paid pair-head of X is bought by Y using `ge`.

Give

$$
 A:X,\quad B:Y,\quad K:T,\quad D:\{h\}.
$$

The personally cold X/Y heads are paid from the respective funding floors. A pays T's A-cold heads; B pays T's heads through its basis. Both inactive rows pay every ordinary pair-head from their funded receipts. Thus all three ordinary tripods and the bare favourite are mutually literal-EFX, and they allocate all ten goods.

Notice that B's old tripod, when it is the basis, need not contain a B-paid pair. Its funding is part of the actual source premise, not inferred from the `paid` predicate.

## 6. Exhaustive width-three dispatch

Here $S,V,T$ are disjoint triples partitioning I. Each is A-independent. Appending the actual spare to A creates precisely the pair-heads of S. K and D are pairless and funded, so they afford all of them. If this is not complete EFX, B strictly vetoes some actual pair $e\subset S$. Then

$$
 v_B(e)>v_B(V)\ge f_B,
$$

so e pays T's old heads at B. If an A-paid pair q avoided $e\cup T$, the map $A:q,B:e,K:T,D:h$ would be four-funded EFX: A pays T's heads from its marker, B from its gain, D from the original allocation, and all newly introduced heads are singletons.

Consequently the real e has A-independent complement $I\setminus(e\cup T)$. It also meets every A-paid triangle: T contains at most one vertex of such a triangle, so an A triangle avoiding e would leave an A-paid edge outside $e\cup T$.

The code enumerates every B-paid pair e inside S satisfying these necessary conditions. If there are none, the chart cannot be actual. Otherwise it may discard the chart if `complete(T,V)` succeeds, or if `complete(T,e)` succeeds for **every** enumerated candidate e. The real veto is among those candidates, so at least its correct terminal is covered. No independently convenient candidate is substituted for the actual veto.

## 7. Exhaustive ordered width-four dispatch

Here S is an A-independent four-set, V is B's actual funded pair, and T is an A-independent funded inactive tripod. They partition I. The first attempted terminal is `complete(T,V)`.

### 7.1 Every possible genuine B-veto

Let $X=S\setminus\{g\}$ be a true B-veto of the append. Then X funds B and strictly improves over V, so it buys all T-heads at B. There are three sound ways to close this branch.

**A paid pair outside $X\cup T$.** If q is such a pair, give $A:q,B:X,K:T,D:h$. A buys T-heads because its original deficient room paid them; B buys them by its gain; D retains its old comparison. X's pair-heads are A-cold because $X\subset S$, and the inactive rows are pairless. All pair-bank heads are singletons. This is four-funded literal EFX.

**A complete three-tripod recut.** Apply `complete(T,X)`, with the actual veto X as B's basis. Section 5 checks every head.

**Ordinal replacement of the omitted good.** Suppose some $t\in X$ satisfies $v_B(g)>v_B(t)$, established by its strictly larger B-degree. Put

$$
 Y=(X\setminus\{t\})\cup\{g\}=S\setminus\{t\}.
$$

Then $v_B(Y)>v_B(X)>v_B(V)$. If an A-paid pair q lies in $V\cup\{t\}$, use

$$
 A:q,\quad B:Y,\quad K:T,\quad D:\{h\}.
$$

The rooms are physically disjoint. A funds, B strictly improves over its old funded V, and K,D keep their funded receipts. A buys T-heads from its marker and the original deficient bound; B buys them from its improvement; D already bought them. Every head of Y is A-cold because $Y\subset S$, and the inactive rows buy every pair. The pair q exposes only singleton heads. This is therefore a four-funded literal EFX partial. **The proof only needs A-independence of S; S need not be exterior.**

The B-veto part of the code retains a chart whenever there is at least one triple head X not disposed of by these tests. This is conservative: no retained X is asserted to be an actual veto.

### 7.2 Why the remaining veto must be at K

Suppose all genuine B-veto alternatives have been excluded. The old B receipt then buys every literal triple head of S. This conclusion is used only at this stage, after the B branches close.

D cannot fund any $X\subset S$ of size three. Otherwise give $A:h,B:V,K:T,D:X$. A's h buys the A-cold heads of T and X; B pays T's old heads and buys X even whole from the no-B-veto cap; K and D are pairless and funded; the bank V has singleton heads. This would be four-funded EFX. In particular D cannot veto the append. If appending does not complete, K must strictly veto some actual triple $X\subset S$, which therefore funds K.

### 7.3 Every possible genuine K-veto

The funded K-tripod X has A-cold heads. `two_reserves(X)` gives the terminal from Section 4 if it succeeds.

Alternatively suppose an A-paid pair q lies outside $V\cup X$. Use $A:q,B:V,K:X,D:h$. A buys X-heads from their A-coldness. B buys them from the already established no-B-veto cap. D is pairless; all other nonempty heads are singleton goods. Every recipient funds, giving four-funded EFX.

Thus a chart can remain only if some B alternative survives, **or**, after those have all closed, some K alternative survives these two tests. This is exactly the code's disjunction. It does not assume the no-B-veto cap while retaining a real B-veto possibility.

## 8. The actual core-bank exclusion

If the true old B bank is $V=ab$, its seven-good complement F is globally pair-cold. The dispatch checks whether, for every $x\in F$, A pays some pair inside $ab\cup\{x\}$. This is precisely the flexible-bank condition of the count-free [pair-cold-complement theorem](FLEXIBLE-BANK.md).

The source has A's old trio U, K's funded trio T, one free exterior good, B's genuinely funded bank, A's genuine eligible maximum, and the fixed-U secondary chosen at the outset. Every hypothesis of that theorem is therefore matched at the same actual prices. It gives complete EFX or four-funded stock and excludes this chart. No extra active row, cofunding of $ab$, or padded-room funding assumption is inserted; cofunding is only one sufficient way for the checked flexible condition to hold.

The source selection may change the physical bank. This causes no gap: enumeration is applied to the selected source, and covers whichever bank it actually has.

## 9. Why source enumeration loses no actual source

For each fixed pair of actual books, the implementation enumerates every three- or four-set S and every disjoint triple T, and takes $V=I\setminus(S\cup T)$. It keeps the necessary A-independence of S,T and, for tripod V, V. For pair V it requires actual B funding and the proved triangle-hitting condition. These loops contain the genuine selected source supplied by the inlet.

Every subsequent rejected chart is rejected by one of the explicit complete or four-funded allocations above, or by the source-independent flexible-bank theorem with its actual source hypotheses. Width-three veto alternatives are checked existentially with exhaustive physical pair lists. Width-four alternatives are checked in the sound order just proved. The code need not decide whether a surviving chart can be realized by prices; the proof requires only that the true chart cannot be discarded without a legitimate exit.

The dispatch is then run twice, once with A nominated and once with B nominated. If either orientation has no surviving source, the support is impossible at a genuine bad profile. If both have survivors, they need not be the same source, and no compatibility between their continuing inactive owners is presumed.

## 10. Exact remaining scope and local replay

The dispatch retains five records, all on the isolated physical support. Each height pair below counts **spokes only**, and both active rows in these records also pay $ab$.

| Record | Sorted spoke-height signature | Source counts (A, B) | Input to the hand argument |
|---|---|---:|---|
| `isolate-004` | $(3,3)$, $(3,3)$ | 36, 36 | The actual source/price comparisons in this signed record. |
| `isolate-010` | $(5,1)$, $(5,1)$ | 6, 6 | The actual source/price comparisons in this signed record. |
| `isolate-011` | $(5,2)$, $(5,1)$ | 6, 3 | The actual source/price comparisons in this signed record. |
| `isolate-012` | $(5,2)$, $(5,2)$ | 3, 3 | This first physical signed orbit, not all books with these heights. |
| `isolate-013` | $(5,2)$, $(5,2)$ | 3, 3 | The second, distinct physical signed orbit with these heights. |

The two height pairs form a sorted signature, not a labelling of the two rows. In `isolate-011`, for example, the actual rows have spoke heights (5,1) for A and (2,5) for B at the ordered hubs. The oriented counts are six and three respectively.

These are **105 oriented physical source charts** in total. The JSON [dispatch_residuals.json](residual-census/dispatch_residuals.json) records every remaining physical source chart in both nominated orientations. Use its explicit edge lists to identify the two $(5,2)/(5,2)$ orbits; the height signature alone is not a complete identifier. The finite reduction does **not** close these five records or the full worksheet.

The exact local replay commands, from the worksheet directory, are:

```sh
python3 -I -S -B residual-census/residual_census.py --verify
python3 -I -S -B residual-census/signed_dispatch.py --verify
```

The first command rebuilds the support input using independent personal-book enumerators and pair enumerators, verifies the saved catalogue, checks the residual quotient against explicit automorphisms, and compares its conservative source chart lists with an independent three-colouring implementation. The second compares the **entire** surviving chart sets of the set/permutation dispatch and the integer-mask/sorted-degree dispatch, in both orientations for every input record, and compares the resulting full ledger with the saved JSON. It also checks the archived upstream file's Git blob and byte hash and the recognized support-catalogue hash. Exact output hashes are printed and recorded in the machine-readable files; they identify the replayed bytes without relying on a mutable branch name.

The archived upstream is [upstream_finite_dispatch.py](residual-census/upstream_finite_dispatch.py), Git blob `2d31ac7ee1a1182804ddf724d47a10145e9e8c66`. Its source operators are reused count-freely. The present adaptation adds the proved no-quartet source restriction, the actual flexible-core-bank exclusion, and the ordinal B-veto head replacement. No no-individual-$K_4$ input or generic intermediate-price guard is inherited from another count.

The finite calculation stops at those five records. [Sections 11–12](PROOF.md) exclude them at the same actual prices. A surviving combinatorial chart by itself is neither a valuation witness nor evidence of failure of EFX.
