# Worksheet 4 — geometric exclusions

This note proves the common-source geometric exclusions needed for Worksheet 4.

## Exact hypotheses

Let `A` be the set of four actual labelled agents, `I` the set of nine distinct ordinary physical goods, and `h` a tenth good outside `I`. All valuations are finite, nonnegative and additive. At the **one actual marked market under consideration**, write

\[
 f_i=v_i(\{h\}),\qquad v_i(\{x\})<f_i\quad(i\in A,\ x\in I).
\]

In fact the arguments below only need the weak singleton inequalities, but the standing strict-favourite inlet supplies them. The symbols `f_i` must be the actual favourite budgets on this same market, not lower auxiliary prices.

For each actual row `i`, let

\[
 E_i=\{\{x,y\}\subseteq I:x\ne y,\ v_i(x)+v_i(y)\ge f_i\},
 \quad E=\bigcup_{i\in A}E_i.
\]

The union is a set of physical unordered pairs, so the paid graph `G=(I,E)` is simple. Assume there is **no partial literal EFX allocation funding all four agents at their actual respective favourite budgets**. A partial allocation may leave goods unallocated; its four allocated bundles must be physically disjoint. Literal EFX requires every deletion of a physical good from a target bundle.

No appointed one-free witness, source maximality, subset genericity, positive ordinary prices, original padded funding, or minimum number of active agents is needed for the geometric result once these hypotheses hold. In particular the same proof applies when exactly two rows are active and when at least three rows are active.

## 1. A triangle-free paid graph prevents one row paying two disjoint pairs

Suppose one actual row `i` pays the physically disjoint pairs `{a,b}` and `{c,d}`. Choose an endpoint of maximum `i`-value among the four; after exchanging the pair names and their endpoint names, call it `a`. Because `{c,d}` is paid and `v_i(a)` is at least both `v_i(c)` and `v_i(d)`,

\[
 v_i(a)+v_i(c)\ge v_i(d)+v_i(c)\ge f_i,
 \qquad
 v_i(a)+v_i(d)\ge v_i(c)+v_i(d)\ge f_i.
\]

Thus the three distinct physical edges `{a,c}`, `{a,d}`, `{c,d}` lie in `E_i`, and hence in `E`. They form a triangle. Consequently, if `G` is triangle-free, no row pays two physically disjoint paid edges. This argument uses addition and the unchanged row threshold; it does not move any price or choose a new marker.

## 2. A three-edge matching would give a forbidden true four-funded partial

Suppose `G` is triangle-free and contains three mutually disjoint edges `P_1,P_2,P_3`. Choose an actual payer `i_j` with `P_j in E_{i_j}` for each `j`. The preceding lemma implies `i_1,i_2,i_3` are pairwise distinct, regardless of which available payers were chosen. Let `k` be the fourth agent. Give `P_j` to `i_j`, and give `{h}` to `k`; leave the other three ordinary goods unallocated.

This is a physical partial allocation: the three pairs are disjoint, and `h` belongs to none of them. Every agent's own receipt is at least its own favourite budget: this is the actual payment inequality for the three pair recipients, and equality for the recipient of `{h}`.

For completeness, fix any observer `i` and any target agent `t`.

* If `t` holds `{h}`, deletion of its only actual good leaves the empty set, whose value is zero and is at most the observer's funded own receipt.
* If `t` holds one of the actual pairs `{x,y}`, deletion of `x` leaves `{y}` and deletion of `y` leaves `{x}`. Each remaining singleton has observer value at most `f_i`, while the observer's own bundle has value at least `f_i`.

These are all actual goods in all allocated target bundles, so all literal EFX heads hold. In particular no deletion of a zero-value physical good is omitted. We have produced a true four-funded literal EFX partial at the same prices, contradicting the hypothesis.

Therefore a triangle-free paid graph at the standing obstruction has matching number at most two.

## 3. Elementary fourteen-edge bound

**Lemma.** A simple triangle-free graph on nine vertices with matching number at most two has at most fourteen edges.

**Proof.** Let `M` be a maximum matching, and put `r=|M|`. Then `r` is 0, 1 or 2. The vertices left unmatched by `M` form an independent set: an edge between two of them could be added to the matching.

If `r=0`, there are no edges.

If `r=1`, let its edge be `{a,b}`. The other seven vertices are independent. No such vertex can be adjacent to both `a` and `b`, because that would make a triangle with the matched edge. Hence there are at most seven edges between the matched and unmatched vertices, and only the matched edge within the matched vertices. Thus there are at most eight edges.

If `r=2`, let the matched edges be `{a,b}` and `{c,d}`, and let `U` be the five unmatched vertices. The set `U` is independent. A vertex `u in U` has at most one neighbour in `{a,b}` and at most one neighbour in `{c,d}`, again by triangle-freeness. It therefore has at most two neighbours among the matched endpoints. Summing over the five vertices of `U` gives at most ten crossing edges.

There are at most four edges among the four matched endpoints. To see this directly, if some vertex of the induced graph on those endpoints has degree three, its three neighbours must be pairwise nonadjacent, leaving exactly three edges; otherwise every induced degree is at most two, and the sum of the four degrees is at most eight, giving at most four edges. Thus the total edge count is at most `10+4=14`.

This proves the lemma. ∎

Combining Sections 1–3 gives:

> **Actual-source triangle-free exclusion.** Under the exact hypotheses above, if the actual paid graph is triangle-free, then `|E| <= 14`. Consequently the triangle-free cells at counts fifteen and sixteen are empty for every activity class, including both exactly two and at least three actual pair-active rows.

This deduction does not assume a two-good cover and does not use any finite graph-shape table or enumeration. It also proves emptiness for any higher count without undertaking the separate upper-boundary tasks.

## 4. Other geometrically empty cells

These facts use only that there are nine physical ordinary vertices and the graph is simple.

1. **Star bound.** If every edge contains one fixed physical vertex `c`, each edge has a distinct second endpoint in `I\{c}`. There are only eight such endpoints, so `|E|<=8`. Hence all star cells with count greater than eight are empty.
2. **Two-good cover bound.** If a vertex cover has size at most two, enlarge it if necessary to two distinct vertices `a,b`. Every edge is either `{a,b}`, one of the seven pairs from `a` to `I\{a,b}`, or one of the seven pairs from `b` to `I\{a,b}`. These fifteen pairs are distinct and exhaust the possibilities. Thus `|E|<=15`; in particular the two-cover cells at count sixteen are empty.
3. **Triangle cover lower bound.** A physical triangle on distinct vertices `x,y,z` has no cover of size zero or one. A lone triangle vertex misses the edge between the other two; a lone vertex outside the triangle misses all three. Hence any graph containing a triangle has minimum physical cover at least two.

At the fixed source, these observations license the triangle-bearing split by exact minimum cover `2`, `3`, or `>=4`, with the `2` cell omitted at count sixteen. The activity split is a separate source theorem, but this geometry is valid on either side of it without alteration.

## 5. Scope of the edge bound

The actual-price row replacement and three-matching obstruction above include the literal EFX check. Section 3 gives a direct edge bound: a bipartiteness argument and König's theorem for classifying two-cover shapes are not needed here.


The real marked entrance preserves ordinary funding signs at one selected marker; the funded-partial completion theorem is distinct from the unrestricted result. Our contradiction uses the standing absence of a true four-funded partial directly, so it does not re-prove or expand the scope of that completion theorem.

**Failed approaches:** none was needed to prove this sub-obligation. The earlier route through a graph classification was examined and replaced by a shorter direct argument; this is a methodological simplification, not a counterexample to that route.

**Integration:** the [complete Worksheet 4 theorem](../SOLUTION.md) combines this proof with [activity and actual sponsors](ACTIVITY_AND_SPONSORS.md) and [deterministic source dispatch](DISPATCH.md). No geometric gap remains in the fifteen/sixteen triangle-free omissions.

## 6. Independent five-edge three-cover proof

The same hypotheses also imply that at exactly five actual paid edges there is a physical vertex cover of size at most three. This verifies the shared five-edge geometric inlet by a hand proof, without relying on the finite support census.

### 6.1 A five-edge graph without a three-cover has a three-edge matching

This is a statement about **every** simple graph with five edges, without any triangle assumption. Suppose that no matching has size three. Choose a maximum matching `M`; its endpoints cover all edges, since an edge with both endpoints unmatched could be added to `M`. If `|M|<=1`, those endpoints already give a cover of size at most two.

It remains that `|M|=2`. Let `C` be its four endpoints. If some `C\{x}` covers every edge, it is a three-cover. Otherwise, for every `x in C`, an edge is missed by `C\{x}`. Since `C` itself covers all edges, such a missed edge must join `x` to a vertex outside `C`. The four vertices `x` give four distinct crossing edges. Together with the two edges of `M`, which lie wholly inside `C`, these would give at least six distinct edges, contrary to the count five.

Thus a graph with five edges and no cover of size at most three must have a three-edge matching.

If the five-edge paid graph is triangle-free, that matching has three distinct actual payers by Section 1, and the physical allocation in Section 2 contradicts the absence of four-funded literal EFX stock. Therefore the triangle-free five-edge paid graph has a three-cover.

### 6.2 The triangle-bearing case without a three-cover is exactly a triangle plus two disjoint isolated edges

Fix a triangle `T` in a five-edge graph, and write `e_1,e_2` for the two remaining edges. Suppose there is no three-cover. If `e_1` meets `T`, select two vertices covering `T`, including a vertex of `e_1` in `T`, and select one endpoint of `e_2`. These at most three vertices cover every edge. Thus neither `e_1` nor `e_2` can meet `T`.

If the two extra edges share a vertex `u`, then two vertices of `T` together with `u` again cover all edges. Therefore `e_1,e_2` are disjoint, and the edge-bearing components are exactly `K_3`, `K_2`, and `K_2`. There are no other edges because the total count is five.

No one actual row can pay edges in two different edge-bearing components. Indeed, if it paid `{a,b}` and `{c,d}` in different components, both cross-pairs `{a,c}` and `{b,d}` would be globally cold, hence strictly below this row's marker. Addition would then give simultaneously

\[
 v_i(a)+v_i(b)+v_i(c)+v_i(d)\ge 2f_i
 \quad\hbox{and}\quad
 v_i(a)+v_i(c)+v_i(b)+v_i(d)<2f_i,
\]

a contradiction. Here strict coldness follows from the definition of the paid set; no genericity assumption is needed.

Choose one actual paid edge from each of the three components. They are physically disjoint, and their actual payers are pairwise distinct by the preceding argument. The same three-pair-plus-bare-`h` allocation checked in Section 2 gives true four-funded literal EFX stock, a contradiction. This proves the triangle-bearing five-edge graph also has a three-cover.

Combining the two cases proves the exact five-edge three-cover theorem for every activity class at the unchanged actual marker. The triangle-free case uses the short general graph lemma above.

## 7. Geometric omissions in the partition

The explicit geometric omissions at counts six through sixteen in the [scope register](../case-scopes.json) are exactly:

| Omitted possibility | Complete justification in this note |
|---|---|
| A star at count greater than eight | Section 4.1 |
| A triangle-bearing graph with minimum cover zero or one | Section 4.3 |
| A triangle-free graph at count fifteen or sixteen, in either activity class | Sections 1–3 |
| A graph with a two-good cover at count sixteen | Section 4.2 |

The finer count-seven and count-sixteen branches are named predicates followed by their printed complements. They do not require additional geometric emptiness theorems: the proof must preserve the same fixed source and apply the stated ordered predicates. At count five, Worksheet 36 explicitly takes the complement of the named graph/author/source leaves, so unnamed physical shapes cannot be discarded as empty. Section 6 additionally proves the existing shared three-cover inlet at count five, for all activity classes.

The graph has at most `C(9,2)=36` physical edges. The integer count regions `0–4`, `5–16`, and `17–36` therefore cover all counts. The endpoints outside `5–16` are assigned boundary obligations, not geometrically omitted cells, and are outside the scope of this note.

The printed assertion about only two continuing widths in the **relevant marked-star input** requires its own source and payer-height argument. It is not a consequence of graph geometry alone, and this note does not assume it. See [the deterministic source argument](DISPATCH.md).
