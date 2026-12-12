# Worksheet 9 — audit of the unanchored mixed exact-18 branches

The following source identities and checks refer to the earlier edition. For the local files see [the eighteen-edge reader](../../../manuscript-drafts/replay-w9-complete/README.md). This is the unanchored part of the proof under the six hypotheses below.

## 1. Historical source identities

| Object | Git blob SHA | SHA-256 when an archive |
|---|---|---|
| `funded-pair-18-mixed-missing-x/README.md` | `de251e85be22625399b195c2b70a737668ced8c0` | — |
| `funded-pair-18-mixed-missing-x/exact-old-x-room.md` | `702691d27cd34908cd14fd6197f6e005b0aacda7` | — |
| `funded-pair-18-mixed-missing-x/mixed18-missing-x-hand.tgz` | `555dc39ae1b6f06b0134ffe5a5261ca60dd66920` | `c75e8c56c9596ad8eaaa7651417456bcbf00c5637d2e872297838c8b0486d99f` |
| `funded-pair-union-cap-17/README.md` | `ede69ffc2d3b7a8925026e6a6cf98dd527514e93` | — |
| `funded-pair-union-cap-17/mixed18-both-present.tgz` | `ac8fe0559249abeea2397a19fa97a86f75cee079` | `99e6582acac23aa17d7187643b71a20a049bc627061bfcc2a47c09b6756f8dd7` |

The earlier run checked all fourteen missing-x hand digests and all forty-eight both-present package digests as well as the six numerical charts. Section 6 below includes the required exact-room addendum.

## 2. Exact conditional theorem being audited

Let the nine ordinary physical goods be partitioned into a cover `{a,b,c}` and six exterior goods `E`. Let `h` be the strict common favourite at the actual positive subset-generic prices, and let `f_i=v_i(h)`. A pair is funded if its actual recipient values it at least `f_i`; ordinary subset genericity makes every such ordinary funding strict.

Assume the following at these **same actual prices**:

1. There is no complete literal EFX allocation and no literal EFX partial in which all four rows are funded.
2. Every nominated row `i` has its attained eligible maximum `eta_i`, with `max_g v_i(g)<eta_i<f_i`, realised by a one-free partial. The row holding `h` is bare; the other two ordinary continuing rooms truly fund. Every actual partial EFX allocation with the other three rows funded has receipt at `i` at most `eta_i`.
3. No individual row funds all six pairs of a physical four-set; each individual row funds at most ten ordinary pairs.
4. The robust two-pair theorem is available at actual prices, with its stated sponsorship and atomic comparison hypotheses, or its four-funded intermediate stock implication under item 1.
5. The union of actual funded pairs has eighteen physical edges, admits the three-good cover `{a,b,c}`, and some actual row `R0` has true top-two ordinary pair `{a,x}`, where `x` is exterior.
6. In the actual-colour reduction, `B` is the dominant payer of the `b/c` tails to `E\{x}`. Every present `b+x` or `c+x` has no payer outside `B` (the unanchored condition).

**Conditional conclusion:** no such input exists. The appointed-source, original no-clique, individual cap and robust-stock premises are addressed in [the main argument](PROOF.md).

## 3. Two elementary facts used repeatedly

### 3.1 Three funded ordinary rooms give an actual four-funded partial

Suppose three disjoint ordinary rooms are internally literal EFX and truly fund their three distinct recipients. Put `h` bare at the fourth row. If the bare holder rejects a literal head, give it a highest-valued literal head among all three ordinary rooms and give bare `h` to the displaced owner. The incoming owner funds because it rejected a head at its marker. It buys the kept rooms' heads by its choice. Each kept owner already bought the selected head even whole as a head of the former room, and so buys every deletion from the smaller incoming room. At least one ordinary physical good is discarded. Repeat if the new bare holder rejects a head. The number of assigned ordinary goods strictly decreases, so this terminates in a four-funded EFX partial.

The procedure changes physical ownership, never prices. It permits a fourth-row veto initially; a three-room stock is not being mistaken for an already checked four-room map.

### 3.2 The nominated pool has no own funded pair

Let the nominated row hold `P` at its attained deficit `eta`, with free good `g`. If `{u,v}⊆P∪{g}` funded that row, replace `P` by that pair and leave its other three funded peers fixed. The nominated row strictly improves from below its favourite and preserves its outgoing old guards. The newly exposed heads are singleton atoms, which all funded peers buy because `h` is their favourite. This would be a four-funded EFX partial. Thus every own pair in the actual pool is unpaid. This is an actual-maximality/no-four-funded consequence, not a global head-budget premise.

## 4. Actual unanchored colour and degree reduction

There are twenty-one possible edges meeting the cover `{a,b,c}`: three internal cover edges and eighteen exterior spokes. Exactly three are missing.

The ten `b/c`-to-`E\{x}` spokes include at least seven edges, with at least two at each centre. Two disjoint such edges exist. If their actual sponsors differed, those two pairs and `R0:a+x` would be three disjoint funded exact pairs at distinct recipients, contradicting Section 3.1. Thus choose a common sponsor `B` of two disjoint edges `uv` and `wz`, with `u` the `B`-dearest of the four atoms. Then `B` also pays `uw` and `uz`, by comparison with its paid `wz`.

A further tail edge sponsored by a row different from `B` must meet all four edges `uv,uw,uz,wz`; otherwise it and a disjoint `B` edge coexist with `R0:ax`. The only two-element transversals of those four edges are `uw` and `uz`, which already pay `B`. Hence `B` pays every tail edge. Its true top-two pair covers its whole funded graph: if a funded pair avoided its top two, monotonicity would give a funded four-clique. Since one centre has at least four leaves and the other at least two, that two-cover must be exactly `{b,c}`. Thus `B` has true native `bc` and pays it.

Every tail edge is in fact `B`-exclusive: any second sponsor has an opposite-centre disjoint `B` tail, giving the same forbidden stock with `R0:ax`. By unanchoredness every present x-spoke also pays exclusively `B`.

Write `k` for holes among the ten non-x tails and `v` for holes among the two x-spokes. `B` pays at least `(10-k)+(2-v)+1=13-k-v` pairs. The row cap ten forces `k+v≥3`. There are only three holes total, so equality holds, all holes are tails, and all a-spokes and cover edges are present. `B` has exactly nine exterior tails plus `bc`, exhausting its cap, and cannot pay an a-edge. Its two additive tail menus are nested. On six exteriors, their only degree pairs summing to nine are `(5,4)` and `(6,3)`, naming the higher centre `c`.

This reduction counts actual physical edges and actual sponsors. It does not assume that a graph-isomorphic support has a real price witness.

## 5. The B-deficit and robust exclusivity bridge inside the packages

`mixed-eighteen-unanchored-reduction.md` uses the actual designated maximum at `B` to force another actual sponsor of `bc`. Under the contrary assumption, exact continuing pairs must involve `a`; the two true centres cannot share a pool or wide continuing room because their paid `bc` would be exposed to the deficient observer. The high-centre room is forced to be exact `c+a`.

For degree `(5,4)`, the other marked compartment is `b` plus its two misses, and the third compartment is the four common true mates. For `(6,3)`, it is `b` plus two or all three lower misses, and the remaining compartment is pure. The manuscript checks both choices of which compartment is the pool. A cheap append completes; an actual paid minimum veto is reassigned to its real claimant, using a released centre with a real unused true mate to refund `B`. All newly exposed heads are physical atoms or globally unpaid pure pairs. The `(6,3)` subcases requiring `x` to be released into `R0` are explicitly handled in that source.

An outside `bc` sponsor cannot be `R0`: true top-two `x` at `R0` makes a paid `bc` imply a paid `c+x`, contrary to tail exclusivity. If another row `D` paid `ax`, then `D` would have `a_D>b_D,c_D` because it pays `a+x` but neither `b+x` nor `c+x`. Split `ax` into `D:a` and `R0:x`; each atom buys both `b,c` in its recipient. Row `B` sponsors `bc` and its true atoms dominate both `a,x`. Both pairs have at least two real sponsors, and their sponsor union has at least three rows because `B` cannot sponsor `ax`. These are precisely the robust two-pair inlet hypotheses. Thus `ax` is exclusive to `R0`.

This is the only robust-stock call in this unanchored reduction. For its capped three-agent and completion hypotheses see [the common inputs](../../../manuscript-drafts/replay-w9-complete/README.md) under “Common hypotheses and local references”.

## 6. Missing x-spoke: exhaustive hand join and required patch

If an x-spoke is missing in `(5,4)`, `x` is a lower-centre miss and at least four true lower mates are dearer at `B`. A pure packet of width at most four containing `x` leaves a dearer true replacement. At a non-B issuer, either an unused a-spoke has another actual payer or its issuer pays every such spoke; the latter makes each unused mate dearer than `x` there because `ax` is exclusive. These reserve/substitution moves exclude all outside paid pure trios, pure continuing rooms, and pure pools. The ledger then treats a-marked pools, the other marked ownerships, and all six possible `(pool,A,B-room)` widths. The final widths are closed in sequence:

- Pool width three: exact outside `J:a+r`, `B:q+w+t` with its two dearest available exterior mates, and `R0:p+x+z` give a strict actual deficit improvement.
- Exact B room: append the actual free exterior directly to that room. The local actual-maximality bound `eta_R0≥v_R0(E\{r})` pays even its whole at `R0` after replacing the core price by true-top `x`.
- Width `(4,2,3)`: the two actual append failures yield a marked B offer and a marked outside offer. Either disjoint funded stock immediately exits, or swap the actual free good into the B room and release its cheaper old mate. This strict physical B improvement makes the next R0 append affordable at B; any remaining sparse/bare minimum veto has the earlier hand exit.

The final argument is in the **last sections** of `mixed-eighteen-unanchored-five-four-missing-x-ledger.md`; its earlier chronological “not yet closed” paragraphs are superseded there, not omitted cases.

For `(6,3)`, the three true lower mates are `N`, with lower misses `x,s,t`. The sole pure-quartet reserve shortage is `Q={x}∪N`, paid at `B`, with both other misses cheaper at `B` than `x`, unique outside `bc` payer `C`, and both `a+s,a+t` exclusive to `C`. The safe branch gets the usual pure-five eta bound. The unsafe branch instead uses actual exact `C:a+p` and `B:q+n` for `n∈N` and obtains

`a_R0 > v_R0(x+s+t) + (the two largest R0-values among N)`.

It does **not** assert `eta≥v(E\{r})` for an unsafe reserve `r`. The pure-sector chapter supplies four explicit complete maps for the exceptional Q chart; the width-three and wide chapters use the appropriate safe or unsafe cash throughout. The marked ownership chapter and final two-append a-pool chapter close the remaining orientation.

### Necessary exact-B x-room patch

The old six-three marked ownership manuscript says: “If B owns the x-room W, it has width three.” This omits the possible exact high-centre room `q+x`; the extra argument recorded under `exact-old-x-room.md` is essential. It is set out here in this section; the identifier above is historical.

At this exact source, the other room is a wide `J` room and the a-pool has at least two real exterior mates. If bare `H` pays a pool a-pair, swapping that pair for `h` with `R0` exits. Otherwise those a-pairs pay only `J`. The true free good is an exterior `k`, not `a`: exact old pairs improve by including true-top `a`; for a pure old triple, the safe pure-five cash or the explicitly stated unsafe cash contradicts its true eta value.

Two independent same-price tests establish:

- `eta_R0≥v_R0(q+x)`, by testing exact rooms `R0:q+x`, `B:p+n`, `J:a+r`, `H:h`, with real distinct true mate `n` and pool mate `r`.
- `eta_R0≥v_R0(x+k)`, by testing `R0:x+k`, `B:bc`, `J:a+r`, `H:h`, with `r≠k`.

All test heads are singletons. A strict violation would be a genuine eligible improvement at `R0`. Since `x_R0≥q_R0`, eta also buys `q+k`. Appending `k` to `B:q+x` now exposes exactly `q+x,x+k,q+k`; these are paid at `R0` by the two tests and at `J,H` by their funded markers (B-exclusive/pure pair heads). B strictly improves, preserving even guards to a width-four kept J room. The map is complete literal EFX. After this exact case, the remaining B x-room has width three; width four would strand an unfunded exact tail at the other owner. This repairs the omitted width without changing prices or source identities.

The same hand package separately closes the `(5,4)` both-present case where `x` is the B-cheapest true lower mate. Its three other true lower mates play `N`; the two lower misses play `s,t`. This transfer is used only at that actual rank condition in the final exact emitter.

## 7. Both x-spokes present: correct original-price licences

The outside-bc support cases are exhaustive: both other rows sponsor `bc`, or exactly one does. In the unique-sponsor branch split further according as B has a paid pure trio. The three dedicated pure-compartment chapters treat these alternatives. They do not assume a global eta head budget. In particular the `E\{x}` tray exposes atomic `x` at an exact rival and correctly yields only

`v_R0(E\{x}) < max(v_R0(a),v_R0(x)) < eta_R0`.

This is sufficient where that tray is used. A stronger **a-only** inequality is proved for a genuinely different deck: if actual outside row `D` pays `a+r` with `r≠x`, use exact `B:bc`, `D:a+r`, `R0:E\{r}`, and bare `h`. The deck now physically contains `x`. The pure-compartment results buy all its literal quartet heads at the three funded observers; at `R0`, `x` already buys exposed atoms `r,b,c`. If the tray bought `a` too, the map would be complete. Hence

`v_R0(a) > v_R0(E\{r})`, and `eta_R0≥v_R0(E\{r})`.

This actual reserve supplies the marked-room guards in standalone `(3,3,3)` and `(3,2,4)` proofs and in the exact `(4,2,3)` inlet. No independently lowered favourite is substituted for the true marker. The old nominated maximum is invoked only for a real partial at fixed prices.

### Small written correction to an auxiliary two-bc statement

`mixed-eighteen-unanchored-both-present-two-bc.md` says `a_R0>v_R0(E\{n})` for “EVERY high-c true n”. Taken literally, its proof does not justify `n=x`: that tray lacks x while the exact B pair exposes x. The correct a-only auxiliary statement requires **`n≠x`**. The final `COVERAGE.md`, `exact/423-physical-inlets.md`, and `premises423.py` already use that corrected condition. The following argument repairs the broader pure-quartet consequence without using n=x.

Let `T` be any physical pure quartet. If `x∈T`, the two exterior goods omitted from T are both non-x; high c has at most one hole, so at least one omitted `n` is a true high mate. The valid n≠x bound gives `v(T)≤v(E\{n})<v(a)`. If `x∉T`, replace a member `z` of T by x to obtain `T'`. Choose z so that either z or the other omitted non-x exterior is high-true; this is always possible because high c has at most one hole. Then `T'` contains x and has an omitted true high non-x `n`. True-top x makes `v_R0(T)≤v_R0(T')<v_R0(a)`. Smaller pure sets extend to quartets by positivity. Likewise x-free marked heads are bounded by replacing their core by x and choosing a valid omitted high non-x mate. This supplies the actual consequence used later, while explicitly refusing the n=x inference.

### Remaining hand ownership and width joins

Once pure compartments are removed, each of the pool and two ordinary continuing rooms contains exactly one cover good. The marked join eliminates B bare, B owning the a-room, x in the opposite B room, and exact-B cases using actual max refunds. The exact x-room proof uses the two independent refunds described in Section 6.

The wide a-pool chapter performs two physical descents: exchange a free exterior into B when it improves B; exchange it into J when it improves J and releases a strictly B-cheaper free label. The finite set of physical goods makes each descent terminate. The remaining crossed map creates a **real new outside a-reserve**, `J:a+r`, which supplies the local whole cash needed for the final comparison. Thus it does not assume that another source selected independently has the same continuing owner.

The only remaining orientation is x in R0's b/c-marked pool, B on the opposite wide marked room, and J on the a-room. Physical counting gives exactly widths `(3,2,4)`, `(3,3,3)`, `(4,2,3)`. The first two have standalone hand proofs. Their true B comparison is forced by testing `R0:p+x+z`, `B:q+l1+l2`, `J:a+r`, `H:h`; if all heads were affordable, R0 would improve. The only possible B failure forces its paid exact `p+x` to dominate every needed opposite marked triple. The subsequent complete maps and minimum-offer cases explicitly check all literal heads. The last width has the six exact charts below.

## 8. Exact (4,2,3) block: independently checked logic

Physical old source:

`R0:p+x+u; J:a+r; B:q+t+w; H:h; g free`.

The six modes are the two strict actual centre orders (`p` or `q` lower at B) times the three actual outside-bc sponsorship sets (`{J,H}`, `{J}`, `{H}`). They exhaust all possibilities because R0 cannot pay bc. Exactly seven of the ten non-x p/q spokes fund B: the two x-spokes plus bc and these seven exhaust the true cap ten. The Boolean cardinality clauses express this exactly: every four non-x spokes include a paid one and every eight include an unpaid one.

The source includes positive prices, common strict favourite, actual old literal EFX, native atom comparisons, actual sponsorship/absence signs, source eta, and only the locally licensed cash. In unique-outside modes the encoder emits no global outside pure-quartet premise. The necessary failures of both appends and the rank-conditioned physical B re-seatings are attached to their actual guards. In particular, if the B-cheapest member z of `{g,t,w}` were at least x, then all three members would be true lower mates above x; the lower bank would have exactly four true mates and x would be its cheapest, the precisely proved transfer case. Otherwise the rank guard uses z<x. This is an actual price implication, not sampled-rank evidence.

Every candidate word is checked directly from disjoint physical bit masks and is one of:

1. A complete allocation, denying at least one actual literal EFX inequality.
2. Three internally EFX funded ordinary rooms, denying an actual funding or internal EFX inequality. Section 3.1 licenses their exclusion.
3. A one-free literal EFX allocation, with H bare, B and J truly funded, and R0 strictly above its actual old eta, denying an actual head, funding, or strict-improvement condition. The eligible maximum licenses its exclusion.

The word list need not exhaust all possible allocations: it suffices that every listed word is a legitimate forbidden exit and that denying these exits contradicts the inlet. `Forms.denial` checks masks, disjointness, the correct complete/partial inventory, bare h and designated identities, then regenerates all literal deletions itself.

For soundness of the exact arithmetic, a positive Boolean variable means a forty-coordinate integer linear form is nonnegative, and a negative variable means it is strictly negative. Each added cancellation clause is the negation of a conjunction of such signed inequalities. The checker verifies positive integer weights, exact zero weighted sum in every coordinate, and at least one strict signed premise. The conjunction would therefore imply `0<0`, so its negation is valid over actual real valuations. There is no floating-point tolerance. The positive-hint RUP verifier then checks each Boolean proof addition by unit propagation from its negation, ultimately deriving the empty clause. Skipping deletion records only retains valid old clauses, which is sound. Assertions are enabled; the script rejects Python `-O`.

Successful fresh replay:

| Lower centre | Outside bc sponsors | Physical words | Integer cancellations | RUP additions |
|---|---|---:|---:|---:|
| p | J,H | 329 | 195 | 369 |
| p | J | 1,103 | 2,175 | 3,938 |
| p | H | 1,391 | 4,712 | 8,986 |
| q | J,H | 425 | 234 | 369 |
| q | J | 1,004 | 1,414 | 3,119 |
| q | H | 1,285 | 3,364 | 6,488 |
| Total | | **5,537** | **12,094** | **23,269** |

Local replay command from the both-present extraction:

```sh
sha256sum -c SHA256SUMS
python3 -BS exact/check423.py
```

Observed final output: `Six (4,2,3) local charts: integer, RUP totals (12094, 23269)`. Exit code was zero. This verifies the six **conditional original-price** charts. It is not evidence for any omitted upper-marker source premise.

## 9. Limits of the argument

The following shortcuts were deliberately rejected:

- Trusting the cap-17 README without inspecting its archives.
- Treating the old width-three B-x assertion as exhaustive; the exact q+x addendum is required.
- Inferring a-only cash from the E-minus-x tray; its rival exposes x, so only max(a,x) follows.
- Reading the auxiliary two-bc “EVERY n” sentence literally at n=x; the valid proof and final emitter require n≠x, with the repair in Section 7.
- Treating successful exact replay as proof that its source premises follow at the shared upper marker.
