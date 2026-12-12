# One five-edge tree, three distinct cases (review appendix)

**Claim.** At the selected bad profile, exactly two agents cannot fund pairs whose union is an adjacent double-star with three private leaves on one side and one on the other. The argument below separates what follows from the actual valuations from what the [W23–25 reader](replay-w23-w25/README.md) proves by certificate.

There are nine ordinary goods and the common strict favourite $h$. Put $b_i=v_i(h)$. An ordinary pair $uv$ is paid by $i$ when $v_i(uv)\ge b_i$; otherwise it is unpaid. All prices stay fixed. [W3](replay-w3-complete/README.md) supplies, for each nominated agent $P$, an actual one-free EFX partial. Its ordinary receipt $U$ attains the maximum $\eta_P$ among **all** eligible partials, exceeds every ordinary singleton in its row, and falls short of $b_P$; the other three owners are funded, one with bare $h$. A complete EFX allocation contradicts badness directly; a four-funded EFX partial is the separate [W2 exit](replay-w2-neutral-reading/README.md).

## Which agent pays which pair?

Call the large centre $8$, the small centre $7$, the three large-side leaves $4,5,6$ and the small-side leaf $3$. The other three goods are isolated. From the common proof’s opening labels $04,15,25,35,45$, adding three modulo nine gives respectively $37,48,58,68,78$. Fix $h$ and the owners; carry prices, rooms and both witnesses by this **one** permutation. This identifies graph coordinates, not independently numbered source records. For any $t\in\{4,5,6\}$ one row cannot pay both $8t$ and $73$. Their total would be at least $2b_i$, whereas the absent cross-pairs $83$ and $7t$ total strictly less than $2b_i$. The totals are identical by additivity. Since exactly two rows are active, one row $A$ alone pays all of $84,85,86$, and the other row $B$ alone pays $73$. Only the central edge $78$ remains:

| Case | Rows paying $78$ |
|---|---|
| W23 | $A$ only |
| W24 | $A$ and $B$ |
| W25 | $B$ only |

This argument allows equality in a funding test. At the selected positive subset-generic profile, a paid ordinary pair actually exceeds the distinct singleton $h$ in its payer’s row. It is only at this inlet that a strict price certificate may use that stronger fact. Nothing orders $7$ and $3$ in $B$’s row merely because it pays $73$.

## The two possible source widths

Nominate an active row $P$; let $J$ be the other active row. It cannot be $J$ that holds bare $h$. Otherwise both funded ordinary keepers are pairless and require at least three goods each. With spare $f$ and $|U|\ge2$, the nine ordinary goods force $S=U\cup\{f\}$ and the two keeper rooms all to have size three. Appending $f$ completes unless a rival strictly rejects a pair-head $F$ of $S$. Neither pairless keeper can reject one, so $v_J(F)>b_J$. Give $P$ bare $h$, $J$ that pair, and leave both keepers in place. The changed recipients improve and still pay the old keeper heads; the new rival heads are at most singletons. This is a forbidden four-funded EFX partial.

Thus the rooms are $P:U,J:V,K:T,D:\{h\}$, where $K,D$ are the two pairless rows and $V,T$ are funded in their **actual** owners’ rows. No pair in $S$ is paid by $P$: giving it to $P$ would fund everyone and expose only singleton heads. Each pair in $T$ lies in an old deletion head since $|T|\ge3$; hence it costs $P$ at most $\eta_P<b_P$. The widths $(|S|,|V|,|T|)$ sum to nine, with individual lower bounds $(3,2,3)$. The candidate $(3,2,4)$ is impossible: appending $f$ either completes or $J$ vetoes a paid pair in $S$ disjoint from its paid pair $V$, whereas all its paid pairs have a common endpoint. The possibilities left are $(3,3,3)$ and $(4,2,3)$.

At width three, append failure yields a strict $J$-veto on an actual pair $X=S\setminus\{e\}$. At width four, either $J$ vetoes an actual triple $X$, or $J$ affords **every** triple-head of $S$. In the latter case $D$ cannot fund any such triple $Y$: $P:h,J:V,K:T,D:Y$ would give four funded EFX rooms. At $P$ every pair in $Y$ lies in $S$ and is below $b_P$; at $J$ the cap on triples pays their heads. Old $T$ heads remain affordable and pairless funded rows buy all ordinary pairs. Hence the failing append has a strict $K$-veto $v_K(X)>v_K(T)$. Only this last alternative licences retaining $K$ on $X$ rather than $T$. The omitted good $e$ may equal the spare $f$.

## An original-price cancellation, and what it does not prove

For either width, $v_P(U)$ bounds every head of $S$: a dearer head could replace $U$. A width-three head is a pair; at width four it is a triple disjoint from $J$’s paid pair $V$, so its pair-heads are unpaid at $J$. Both pairless funded rows pay them too. With the old other rooms retained this would be an eligible improvement (or a four-funded exit). In the width-four $K$-veto alternative, $v_P(U)$ also bounds every triple $Z\subset T\cup\{e\}$. Otherwise give $P:Z,J:V,K:X,D:h$. The previous bound pays $X$’s pair-heads at $P$; $J$’s no-veto cap pays them at $J$. The pair-heads of $Z$ are disjoint from $V$, the rooms are disjoint, and $K$ strictly improves. This contradicts the same maximum.

For example, one W25 cell nominates $P=B$ and has $S=0123$, $T=457$, $V=68$, $f=0$, $e=3$, with a $K$-veto. Thus $U=123$ and the last bound with $Z=347$ gives $v_P(12)\ge v_P(47)$. Suppress the row subscript. The following sum is exactly zero by additivity:
$$
 (b_P-v(123))+v(4)+(v(37)-b_P)+(v(12)-v(47)).
$$
Yet the first term is positive by the actual nominee deficit, the second by positivity, the third by its paid pair and subset-genericity, and the last is nonnegative. This excludes that cell without solving for any prices. It does not exclude its neighbours.

The certificates handle the rest. An actual source either has an explicit exit in the source screen or enters a cell with its own physical spare, omitted good and veto type. A candidate partial must fund each owner at its own floor as well as satisfy every EFX test; a complete candidate need only satisfy EFX. To exclude a cell the checker must cover every strict failure of a proposed candidate or derive a contradiction from the actual price premises. An inconclusive comparison is not a sign in the opposite direction.

W25 ends with the $B$ nomination alone. In W23 and W24 the two nominations share prices and goods, not necessarily the same spare or keeper. Relabel both witnesses **together**, test whether their actual $K$ is the same, and credit only that row with its funded targets. All different-keeper cases exit before the last stage. For the 60 remaining cases, the candidate complete allocations assign bare $h$ and three disjoint ordinary triples. All actual rival deletions are tested. The final proofs require integer coefficient cancellations in the actual rows and checked Boolean inferences to contradiction. For sizes and the earlier numerical results, see the reader’s separate three-case table; this hand argument does not independently regenerate those results.

The [reader](replay-w23-w25/README.md) contains `hand/COMMON.md`, the three individual inlet proofs `hand/W23.md`, `hand/W24.md`, `hand/W25.md`, and the finite checks. Weak EFX and maximality comparisons remain weak in those checks; strict violations are not inferred from numerical tolerance. No original good, including one of zero value, may be erased. The terminal is invoked only at the positive selected profile. The [outer argument](W129-PROOF-ASSEMBLY.md) obtains the result at arbitrary nonnegative valuations by a recurring complete owner map; it does **not** assume a weak profile keeps this five-edge tree under perturbation.
