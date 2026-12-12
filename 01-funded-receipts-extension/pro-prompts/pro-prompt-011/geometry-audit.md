# Worksheet 11 — geometry inlet audit and a new two-active equality exclusion

> The component below is used at the exact input in [the twenty-edge proof](PROOF.md).

**Status:** checked handwritten proof of the exactly-two-active, exactly-twenty-edge subcase, conditional on the actual individual ten-edge cap and the no-individual-K4 theorem. These two inputs must be attached at the same marker by the main proof. No Lean was written or run. The proof below supplies the missing activity bridge for this subcase; it does not assume the historically claimed universal three-active theorem.

## 1. Activity hypothesis

The proper-four-core proof assumes at least three actual pair-active rows. In particular, the presence of a sparse real payer is not a consequence of two rich rows or of the bare physical graph.

Sections 2–8 close the two-active case directly at exactly twenty paid edges.

The no-K4 theorem has a different provenance. The pinned [original no-K4 theorem](../../../manuscript-drafts/replay-original-no-k4-hand/README.md) and [its case licences](../../../manuscript-drafts/replay-shared-no-k4/RECEIPT.md) are explicitly independent of three-active and of cap ten. They require actual attained, appropriately selected one-free sources at the unchanged prices. The source clauses are hand plus exact, not a consequence of their mere replay. Their remote-clique case is now a separate hand argument, avoiding the earlier apparent activity circularity. The present proof consumes the resulting no-K4 statement, not any shifted-price substitute.

## 2. Exact theorem proved here

There are four labelled agents and ten distinct goods, comprising a common strict favourite `h` and nine ordinary goods `I`. Values are finite, positive and additive; all comparisons below use the same actual marker `f_i = v_i(h)`. A physical ordinary pair is paid in row `i` when its value is at least `f_i`.

Assume:

1. There is no complete literal EFX allocation and no literal EFX partial allocation funding all four rows at their actual `f_i`.
2. Every row pays at most ten ordinary pairs and no row pays all six pairs on any physical four-set.
3. Exactly two rows, named `A,B`, pay any ordinary pair, and their union has exactly twenty distinct physical edges.
4. For each of `A,B` there is an actual designated-deficit one-free EFX source: the designated row receives an ordinary packet worth less than its own marker and strictly more than every own ordinary singleton; exactly one ordinary good is free; `h` is bare at another row; and the other two ordinary recipients and the bare holder are funded at their own markers. The source may be chosen independently for each nominee; no identification of its inactive continuing owner across the two sources is imposed.

**Theorem.** These assumptions are inconsistent.

The upper-Gamma price condition, lower-Eta price-gap condition, secondary Pareto maximality, and any assumption that the padded designated room funds its owner are **not used** in this subcase proof. Only the actual one-free sources in item 4 are needed. The sources' packets need not be the same across nominees.

## 3. Preliminary facts and safe recuts

Let `E_A,E_B` be the two pair books. Because each has size at most ten and their union has size twenty,

`|E_A| = |E_B| = 10` and `E_A ∩ E_B = ∅`.                         (1)

All other rows' pair books are empty. In particular, for any ordinary good `x`, the neighbour sets of `x` in the two books are disjoint and their degrees sum to at most eight.

Fix an `A` source. Write `D` for A's packet, `z` for its actual free good and `S = D ∪ {z}` for its physical pool. The three ordinary components are `S` and the two continuing ordinary packets, and they partition `I`. The pool has at least three goods; each continuing packet has at least two. A continuing packet of either pair-inactive row has at least three, since an ordinary singleton or pair does not fund that row.

**Pool fact.** `S` contains no A-paid pair. Otherwise give such a pair to A and retain the three other old receipts. A's new receipt funds and strictly improves its old deficient receipt, so pays all retained heads. Every new foreign head is a singleton, paid from every other owner's already funded receipt. This is a four-funded EFX partial, prohibited by item 1.

**Wide-room fact.** A continuing ordinary packet with at least three goods contains no A-paid pair. If it did, deleting any third physical good would expose that paid pair to deficient A, contradicting the source's literal EFX. A continuing exact pair also cannot be A-paid: its owner must be B, and the books are disjoint by (1). Thus **all three ordinary components are independent sets in A's paid graph**, including any exact continuing pair. The same statements hold with A and B reversed.

We repeatedly use the following explicit safe recut. Retain the actual funded inactive continuing packet `T` and the actual bare `h`. Replace the A and B packets by disjoint ordinary paid pairs `P_A,P_B` avoiding `T`. If the new B pair is at least B's old receipt, then every literal EFX inequality holds: A now exceeds its old deficient receipt and hence pays every old `T` head; B weakly improves and pays every old `T` head; both new pairs expose only ordinary singleton heads; and the unchanged inactive rows fund and pay those singleton heads. This is a forbidden four-funded partial. This explanation is also valid if a retained packet has four goods: its actual triple heads are paid from the retained old guards, not merely from the marker.

## 4. Exactly ten edges in a no-K4 additive row

Let `a,b` be the actual two dearest ordinary goods in one active row, with `a` the dearer. The pair `ab` is paid because the row is active. Every paid pair meets `{a,b}`: a paid pair disjoint from the two dearest goods would, by monotone replacement, make all six pairs on those four goods paid, contrary to no-K4.

Let `K` be the ordinary labels other than `a,b` paid with `a`, and `L` the ones paid with `b`. Additivity and `v(a) >= v(b)` imply `L ⊆ K`. All paid edges are exactly `ab`, the `a` spokes to `K`, and the `b` spokes to `L`. Writing `k = |K|`, `l = |L|`, ten edges give `1+k+l=10`, where `0 <= l <= k <= 7`. Consequently the only possibilities are

| Type | `(k,l)` | Degrees of the two native goods | Other degrees |
|---|---|---|---|
| U | `(7,2)` | `(8,3)` | two degree-2 leaves, five degree-1 leaves |
| V | `(6,3)` | `(7,4)` | three degree-2 leaves, three degree-1 leaves, one isolate |
| W | `(5,4)` | `(6,5)` | four degree-2 leaves, one degree-1 leaf, two isolates |

The two native goods are uniquely identifiable by their degrees in each of these types. The top-only leaves and isolates are physical goods, not synthetic price marks.

**Type U is impossible.** Its degree-eight apex belongs to no independent set of size at least two. Every source component has at least two goods and is independent by Section 3, so its designated source cannot exist.

**If A has type V, B has type W.** Name A's degree-seven top good `a` and its unique isolated good `t`. The apex `a` cannot belong to an independent source component of width three or more, so must be in the exact outside paid pair `{a,t}`. Its owner is B. Since A pays every pair incident with `a` except `at`, the degree of `a` in B's book is exactly one. In each remaining type its sole neighbour is B's actual top good, so B's top is `t`. If B were type V, its own degree-seven top would have to belong to an exact outside A-paid pair in B's source. But `t` is A-isolated, impossible. Type U is already excluded. Hence B is type W, and `a` is its unique degree-one/top-only leaf.

**The V/W combination is impossible.** In A's source retain the inactive ordinary continuer and bare `h`; the old B bank is `{a,t}`. The pool `S` has at least three goods and avoids `a,t`. B has only two isolated goods, so there is some `x in S` that is not B-isolated. It is either B's second native or one of B's four common leaves. Each such label costs strictly more than B's top-only leaf `a`: for common leaves compare their paid pairs with B's second native to its unpaid pair with `a`; for the second native use its rank. Thus B strictly improves by replacing its bank with `{t,x}`. Choose any distinct `y in S - {x}`. A pays `ay`, since its only nonmate of `a` was `t`. The safe recut gives A:`{a,y}`, B:`{t,x}`, and retains the inactive packet and `h`. It is four-funded EFX. This rules out type V altogether, by symmetry.

Therefore **both active books have type W**.

## 5. Complete source geometry for a type-W row

For A, use the physical notation

- native top and second: `a,b`;
- common leaves: a four-set `L`;
- unique top-only leaf: `c`;
- isolated goods: `d,e`.

Thus A pays precisely `ab`, all five `a` spokes to `L ∪ {c}`, and all four `b` spokes to `L`. Its two native goods are not adjacent to the same inactive labels: the nonneighbours of `a` are exactly `d,e`, and the nonneighbours of `b` are exactly `c,d,e`.

There must be an exact continuing pair in A's source. Otherwise all three independent ordinary components have size three. The component containing `a` must then be `{a,d,e}`. But `b` in another triple would need two as-yet-unused nonneighbours and only `c` remains, impossible. An exact continuing pair is necessarily at B; the other continuer is an inactive row and has at least three goods. There cannot be two exact continuing pairs, because only B can own one. The other two components, namely pool and inactive room, have widths three and four in some order.

If the exact B bank contains `a`, it is either `ad` or `ae`. After deleting this pair, `b` has precisely its two remaining nonneighbours available, so its component must be the triple consisting of `b,c` and the unused isolate. The other component is `L`.

If the exact B bank does not contain `a`, the component with `a` is exactly `{a,d,e}`; this uses both isolates and forces `b` into the exact bank with its only remaining nonneighbour `c`. Thus the complete alternatives are:

| Exact B bank | Other triple | Other quartet |
|---|---|---|
| `ad` | `{b,c,e}` | `L` |
| `ae` | `{b,c,d}` | `L` |
| `bc` | `{a,d,e}` | `L` |

In every row of the table, the triple and quartet can independently be pool or inactive continuer, subject to their actual source roles. No identity of this inactive continuer is assumed at B's separately selected source.

One immediate consequence is that the actual two native goods of either active row cannot **both** be isolated in the other row: every possible outside exact bank in this table contains one of those natives, and would then be unpaid outside.

## 6. Top-plus-isolate banks are impossible

Suppose the actual bank in A's source is `{a,d}`; the case `{a,e}` is the same. A pays six of the eight pairs incident with `a`, so B's degree at `a` is at most two. It is positive because B pays `ad`.

If that degree were two, `a` would be a common leaf of B, whose two neighbours are exactly B's actual natives. Disjointness of the books restricts those neighbours to A's isolates `{d,e}`. Both B natives would then be isolated in A, impossible by the final consequence of Section 5 applied to B's own source.

Thus `a` has B-degree one, B's actual top is `d`, and `a` is B's unique top-only leaf. A's pool `S` has at least three goods and avoids `a,d`. Because B has only two isolates, some `x in S` is not B-isolated. It is B's second native or a common leaf, and hence B prices `x` strictly above `a`. There is a label `y in S - {x,e}` since `|S| >= 3`; A pays `ay` because the only nonmates of `a` are `d,e`. Recut to A:`{a,y}` and B:`{d,x}`, retaining the actual inactive funded packet and bare `h`. The B bank strictly improves; A funds. Section 3 checks every head and gives the forbidden four-funded partial.

Therefore, **in every source of either active row, the actual outside bank is its second-native-plus-top-only pair**. For A this is exactly `bc`.

## 7. Canonical form forced by the two actual sources

Continue the notation of Section 5. B pays the actual bank `bc`. Since A's degree at `b` is five, B's degree there is positive and at most three. The only such degrees in a type-W book are one and two.

**Case 1: b has B-degree two.** It is a B-common leaf, so both B natives are among A's three nonmates of `b`, namely `{c,d,e}`. Let B's top, second and top-only goods be `p,q,w`. By Section 6 B's own actual source uses an A-paid exact bank `{q,w}`. The second native `q` therefore is not A-isolated, so `q=c`. The top is one of `d,e`; call it `t` and call the other A-isolate `e` again. Because `c` has exactly one A-neighbour, namely `a`, A's payment of `{c,w}` forces `w=a`.

We have consequently obtained the physical form

`A: top a, second b, top-only c, common L, isolates t,e;`

`B: top t, second c, top-only a; b is a B-common leaf.`       (2)

No claim is needed about which other three labels are B-common. Both native pairs `ab` and `tc` are real paid pairs at their true owners. In particular neither A nor B pays any pair entirely in `L`: A's cover is `ab`, B's cover is `tc`, and `L` avoids both covers. The two inactive rows pay no pair at all. Therefore **every pair inside L is globally unpaid**.

**Case 2: b has B-degree one.** It is B's unique top-only leaf and B's top is `c`. Let B's second native be `u`. Its own actual bank is `{u,b}`, paid by A. A's neighbours of `b` are `a` and `L`, while `u != a` because otherwise the paid B native `ca` would also be A-paid. Thus `u in L`. Also `a` is B-isolated: the A-paid pair `ac` is not B-paid and `c` is B's top, so a good not adjacent to `c` is adjacent to no B good. Swap the names of the two active rows. Their physical parameters then satisfy exactly (2), with B's `c,u,b` playing the first row's `a,b,c` and A's `a,b,c` playing the second row's `t,c,a`. Hence Case 1's canonical form is exhaustive up to interchanging the two actual rows.

This derivation uses the two sources only separately, to know which exact outside banks actually exist. It never identifies their inactive continuing owners, their free goods, or their utility-maximising packets.

## 8. The two terminal sources in canonical form

Use (2) and choose A's actual source. Its outside B bank is `bc`, and its other components are

`X = {a,t,e}` and the four-set `L`.

Let `C` denote the actual inactive ordinary continuer in this source and `D` its actual bare-holder. These are the two pair-inactive rows, in whatever order this source has chosen.

### 8.1 Pool X; funded inactive room L

Give the physical pairs `ab` to A and `tc` to B, keep the actual whole L at C and keep h at D. The pairs are disjoint and avoid L. A funds and improves its old deficient receipt. B's `tc` is its true top pair, so is strictly at least its old pair `bc` (indeed `t` is more valuable than `b`). The safe-recut proof of Section 3 pays every actual triple head of C's unchanged quartet. All new foreign heads are singletons. Thus this is a four-funded EFX partial, contradiction.

### 8.2 Pool L; funded inactive room X

First append the actual free good to A, so A receives all four goods of L; retain B:`bc`, C:`X`, D:`h`. A improves its own receipt and therefore keeps every old comparison. Every possible new violation is a real outside observer rejecting some literal triple head `F = L - {ell}` from A's enlarged room.

If no such violation occurs, the displayed map assigns all ten physical goods and is complete EFX, contradiction.

Otherwise take an actual rejecting observer. It is B, C or D, and its valuation of F is strictly greater than its old funded receipt. All pair heads of F are globally unpaid, by (2).

If the observer is B, give

`A: {b,ell}; B: F; C: X; D: {h}`.

A's new pair is paid because `ell in L`; A improves above its old deficient receipt and pays every old head of X. B strictly improves above its old bank `bc`, so also pays every old head of X. The new tripod F exposes only globally unpaid pair heads, affordable from each other owner's funded receipt. A's pair exposes only singleton heads, and bare h only an empty head. The physical packets are disjoint. This is four-funded literal EFX.

If the observer is C, give

`A: {a,b}; B: {t,c}; C: F; D: {h}`.

If the observer is D, give

`A: {a,b}; B: {t,c}; C: {h}; D: F`.

In either map the requesting inactive row funds because it strictly preferred F to an already funded old receipt. Both native pairs fund their actual owners, and the remaining row funds from h. All new foreign heads are either singletons, empty, or globally unpaid pairs inside F. Thus all literal head inequalities hold. Again this is a forbidden four-funded partial.

These alternatives exhaust the real append vetoes, including every physical deletion. No padded-funding claim about A's pool was used. Both terminal source shapes are impossible, completing the theorem in Section 2.

## 9. Limits of the argument

- **Discarded shortcut:** two disjoint ten-edge additive threshold books are not impossible as abstract price patterns. Their own genuine source restrictions are essential. The type-U examples disappear because their universal apex cannot occupy any genuine independent source component.
- **Discarded inlet:** citing a universal three-active theorem from an older union bound is not justified by the current frontier audit. The proof above replaces that input only for the exactly-twenty, exactly-two-active leaf.
Sections 4–8 give a symbolic exhaustion and explicit physical recuts; no numerical replay is needed for this bridge.
