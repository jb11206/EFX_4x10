# Worksheet 21: the final one-spare completion

In the unmatched diamond book `(1,31)`, some final arrangements have one pair, two trios and a singleton. The singleton contains the common weak favourite. **If the arrangement is already EFX and each owner can afford its own value of that favourite, give the unused good to the current singleton owner.** This completes the allocation without moving any other good.

### Why the append works

Let the ten goods be physically distinct, the four owners labelled, and each valuation additive and nonnegative. Write h for the same weak favourite at all four rows. Literal EFX means that for every observer i, every other owner's bundle Y, and *each physical good* a in Y, the observer values its own bundle at least as highly as Y without a. This includes deleting a good the observer values at zero.

Suppose the four original bundles are disjoint, with widths 2, 3, 3 and 1, the singleton being {h}. Nine goods are allocated; exactly one good g is unallocated. Each owner i's own bundle pays its own marker vᵢ(h), and all old EFX inequalities hold. For every rival of the singleton owner, deleting g from {h,g} leaves h; deleting h leaves g. Its own value is at least vᵢ(h), and vᵢ(h) ≥ vᵢ(g). Those are **both** new deletion comparisons, including at equality or zero. Comparisons with other rival bundles are unchanged. For the owner receiving g, nonnegativity weakly increases its own value against unchanged rival bundles. Thus the resulting complete labelled allocation is literal EFX. This step is the [singleton-append argument](singleton-append.txt).

### Which arrangements qualify in the unmatched book?

The [physical source](central-pair.txt) gives the key fact: W pays P = ab, and every paid edge meets P. Thus in the seven-good complement L every pair is affordable at the marker of *each* observer. Originally W has U, J has P, K has T and B has {h}; U and T are disjoint L trios and f is the remaining L good. Here J denotes the continuing row paying just the central pair, not W. J pays its marker from P; K pays its own marker from T. U is W's fixed physical room in the secondary comparison.

In a **clash**, two distinct non-W rows each fund their own disjoint L trio. Give them those trios, W its funded P, and the remaining row {h}. The bare row can now be someone other than B. In a **funded W improvement**, W takes its improved trio, K the disjoint funded trio, J keeps P and B keeps {h}. This second construction qualifies only if W's *new* trio actually pays v_W(h). In both constructions the trios expose only L pairs, the pair exposes singletons, and {h} exposes the empty set. Each owner pays every one of those heads from its own marker floor. This proves the required old literal EFX, rather than inferring it from bundle widths.

The [five-step source argument](flexible-bank.md) explains why the following branch premises hold. The table distinguishes the four direct clashes from the three conditionally funded W improvements. A veto always means that this observer strictly prefers the actual head to its own current receipt.

| Step | Actual comparison | Two disjoint funded trios in the resulting stock |
|---|---|---|
| 1. Append to W | J or B vetoes a head X of U+f from a funded receipt | The vetoer takes X; K keeps T. |
| 2. Test K funding U | K funds U; J or B vetoes a head X of T+f | K takes U; the vetoer takes X. |
| 2. Test K funding U | K funds U; W vetoes X | W takes X **if funded**; K takes U. |
| 3. Test W on T | W vetoes T; K prefers f+M to its funded T, with M a pair of U | W takes T **if funded**; K takes f+M. |
| 3. Test W on f+N | W vetoes f+N, with N a pair of T; z is the good of U outside M and W values z at least as highly as f | W takes z+N **if funded**; K takes f+M. |
| 4–5. Rank, then finish | J or B vetoes T | The vetoer takes T; K takes f+M. |
| 4–5. Rank, then finish | J or B vetoes f+N; y is the good of T outside N | The vetoer takes f+N; K takes y+M, worth at least K(f+M) > K(T) by step 4. |

A strict improvement for W that still falls below its marker belongs to the separate maximality argument, **not** to this append. In the more general flexible-bank formulation W may choose a funded pair in P plus the seventh L good x. If that pair uses x, the unused good g is the other P atom; g must be identified from the actual allocation. Here W can choose P itself.

### Scope and offline use

This is one conditional hand argument. It does not establish the upstream one-free source, its attainment or fixed-room secondary maximum. It does not decide every W21 branch, cover the eight matched books, or replace the general W2 completion theorem where the original stock may have two spares or a different shape.

With Python 3.9 or later and its standard library, run from this directory:

```sh
python3 -IBS review.py inspect
python3 -IBS review.py refusals
```

The first command checks the exact [source and branch map](sources.json). The second confirms that altered hypotheses, wrong owners and neighbouring cases are rejected. Neither command evaluates a valuation or substitutes a numerical result for the proof above.
