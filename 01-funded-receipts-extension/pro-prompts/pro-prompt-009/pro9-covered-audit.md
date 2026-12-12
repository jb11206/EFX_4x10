# Worksheet 9 — covered-graph audit and proved reductions

This argument provides the two graph reductions, the two-active counterexample to an over-strong graph inference, and the scope of the all-core calculation. For the complete two-active argument see [the separate proof](TWO-ACTIVE-PROOF.md).

## 1. Model and the precise conditional inputs

There are four labelled agents and ten physical goods. Write the goods as
`I ∪ {h}`, where `|I|=9`. Prices are nonnegative and additive. In every
row `i`, `f_i=v_i(h)>v_i(g)` for every ordinary good `g∈I`. A pair
`{u,v}⊂I` is paid in row `i` when `v_i(u)+v_i(v)>f_i`. In the generic
source there are no relevant equalities. The union of paid physical pairs
is `E`, and `E_i` is the real row-specific paid book.

“Literal EFX” means that every observer `i` can afford every actual rival
bundle after deletion of every individual good belonging to that bundle.
A “four-funded partial” is a physical partial allocation, with disjoint
bundles, that is literal EFX and gives each row at least its own `f_i`.

The following elementary prohibition is used below:

**No rainbow matching.** If the genuine bad input has no four-funded
partial, there cannot be three disjoint ordinary pairs paid by three
different rows. Indeed, give those physical pairs to those rows and bare
`h` to the fourth. Every nonempty rival deletion head is one ordinary
atom, and is therefore cheaper than each observer's favourite floor.
Every assigned row is funded. This is the forbidden four-funded partial.

The two graph reductions below assume, separately:

1. `|E|=18` and a physical three-vertex cover `V={a,b,c}`.
2. Each real row's paid graph has no `K4`.
3. Each real row pays at most ten physical pairs.
4. No rainbow matching as just proved.

The first reduction additionally assumes the true two most expensive
ordinary labels of every active row lie in `V`. The second assumes there
is an actual mixed native pair `{a,x}`, with `x∈I\V`.

These are actual-price statements. No freely chosen edge colouring, changed
marker, common synthetic valuation, or simultaneous choice of appointed
partial witnesses is used.

### Native cover observation

In any active row its two most expensive ordinary goods form a paid pair.
Those two labels meet every paid pair in that row. If a paid pair `uv`
avoided both native labels `s,t`, replacing either or both of `u,v` by
the more expensive native labels shows that all six pairs on
`{s,t,u,v}` are paid in that same row, contrary to the no-`K4` input.

In particular, under the all-core input a row has spoke books at at most
two of `a,b,c`. Within a row the leaf books at two centres are nested:
if `v_i(a)>v_i(b)`, every paid `b+leaf` is also a paid `a+leaf`.

## 2. A proved all-core colour reduction, valid even with two active rows

**Lemma 1 (actual all-core dichotomy).** Under the inputs above and the
all-core native condition, the actual prices admit one of the following
descriptions, after common physical relabelling.

**Two rich rows.** There are different actual rows `A,B`, with native
pairs `ab,bc` respectively. Every present `a`-spoke is paid at `A`,
every present `c`-spoke is paid at `B`, and every `b`-spoke is paid
only at `A` or `B`. Either no other row pays any spoke (the ordinary
case), or, after reversing `A,a` with `B,c`, `A` has just one
`b`-mate `x`, the only physical spoke other rows may co-pay is
`a+x`, and that spoke is also paid by `A`. Several sparse rows may
co-pay that same physical spoke. The `c`-spokes remain exclusive to
`B`. The only possible missing core pair is `ac`.

**One saturated row.** A real row `A` exclusively pays two entire
present spoke banks, at centres `a,b`, of respective sizes `(6,3)`
or `(5,4)`. Its exact ten paid pairs are these nine spokes and native
`ab`. All three missing union keys are spokes in those two banks.
All three core pairs are present globally, and the remaining centre
`c` has all six spokes, each paid outside `A`.

**Proof.**
There are 21 possible edges meeting `V`: three core pairs and eighteen
spokes. Exactly three are missing, so each union spoke degree is at least
three, and the sum of the three degrees is at least fifteen.

First some actual row-centre book has at least three leaves. Suppose all
books had size at most two. There are at most eight positive row-centre
incidences. Sort the union degrees increasingly. A degree three or four
needs at least two books; a degree five or six needs at least three.
The only possible sorted degree triples with sum at least fifteen and
at most eight required books are `(3,6,6)`, `(4,5,6)` and `(4,6,6)`.
Consequently the smallest centre has exactly two books, at distinct rows
`J,K`, and each other centre has exactly three books. At the full
degree-six centre all three books are disjoint two-sets.

Choose a middle-centre book at a row `R` outside `{J,K}`. For the test
using the smallest-centre book at `J`, choose a full-centre book at a
row outside `{J,R}`; this is possible because there are three full-centre
rows. Make the analogous test for `K`. Each test has three different
owners and centres. It has at most one singleton book. Thus Hall's
condition for distinct leaves can fail only if the union of all three
books has size at most two. If the middle book has size two and both
tests fail, both smallest-centre books are contained in that two-set,
contrary to smallest union degree at least three. If the middle book is
a singleton, the smallest union degree is four; its two books are
disjoint two-sets, so they cannot both contain that singleton, again
ruling out two failed tests. A successful test gives a forbidden rainbow.
This contradiction proves the asserted book of size at least three.

Choose such a row `A` and call its rich centre `a`. Since its native
cover has size two, some other centre `c` has no spoke at `A`; call the
remaining centre `b`. There is a row `B` with at least two actual
`c`-mates. If the union degree at `c` is at least four, three rows
outside `A` cannot cover it with singleton books. If its degree is
three and all outside books are singletons, the three `c`-mates have
three distinct actual payers. All three union holes are then at `c`,
so `a,b` have full stars. Any outside-`A` payment of `b+s` forms
a rainbow with a different actual `c`-payer whose mate differs from
`s`, and an `A:a`-mate differing from both. Therefore all six
`b`-spokes are `A`-exclusive. Applying the same argument with that
full `b` bank rules out all outside-`A` payments at `a`. Row `A`
would pay twelve spokes and native `ab`, exceeding ten. This proves
the existence of the required `B`.

No row outside `A,B` can pay `b+s`: remove `s` from the `A:a`
book and the `B:c` book and choose different remaining mates. There
are at least two and at least one choices, respectively. Together with
`b+s` these give a rainbow.

If both `A,B` pay a `b`-spoke, their native pairs are `ab,bc`.
One of their `b`-books has at least two mates. Suppose first that
`B`'s does. An outside `c+s` forms a rainbow with the rich `A:a`
book and the `B:b` book, so all `c`-spokes are exclusive to `B`;
in particular `B` has at least three `c`-mates. If `A` also has
at least two `b`-mates, the symmetric rainbow excludes every sparse
`a`-spoke. Otherwise `A`'s sole `b`-mate is some `x`; a sparse
`a+s` with `s≠x` forms a rainbow using `A:b+x` and a suitable
`B:c`-mate. Only `a+x` can be co-paid. Nesting and the rich
`A:a` book imply `v_A(a)>v_A(b)`, so `A` itself pays `a+x`.
If instead `B`'s `b`-book is singleton, the same argument first
limits sparse `c`-spokes to that one mate, proves all are also paid
by `B`, and then excludes every sparse `a`-spoke. Reversing the
orientation gives the description above. Native `ab,bc` are present,
so only `ac` may be a core hole.

If only `A` pays `b`-spokes, it has at least three such mates.
Together with the `B:c` book this rules out every outside-`A,B`
`a`-spoke. If `B` also pays an `a`-spoke, rename old `a` as
the shared centre and old `b` as the first outer centre; both rows
then share a real centre, reducing to the previous paragraph. If
`B` pays no `a`-spoke, both `a,b` banks are `A`-exclusive.
The case in which only `B` pays the shared bank is symmetric.
A row exclusively owning two banks pays at least nine spokes plus
its native pair, because only three global holes are available. Its
ten-pair cap therefore forces exactly nine spokes and no further key.
All three holes are in those banks, all core pairs are present, and
the third bank is full. Both bank sizes lie between three and six
and sum to nine, so they are `(6,3)` or `(5,4)`. ∎

This lemma is independent of any assumption of at least three active
rows. That assumption is needed in some **exits** of the published
all-core proof, not in the colour dichotomy itself.

## 3. A proved mixed-native reduction and exact unanchored partition

**Lemma 2 (actual mixed colour and hole reduction).** Assume the same
inputs but an actual mixed native `ax` at row `W_0`. Let
`L=I\{a,b,c,x}`, so `|L|=5`. Then a single actual row `B≠W_0`
exclusively pays every present `b/c`-to-`L` spoke, and its actual
native is `bc`. Let `k` be the number of missing `b/c`-to-`L`
spokes, `u` the number of missing `a`-to-`L` spokes, `v` the
number missing among `bx,cx`, and `d` the number missing among
`ab,ac`. Then

```
k + u + v + d = 3,      1 ≤ k ≤ 3.
```

If no present `bx,cx` has a payer outside `B` (the unanchored case),
then `u=d=0`, `k+v=3`, and `B`'s ten keys are exactly its tail
spokes, `bc`, and all present `x`-spokes. The unanchored possibilities
are exactly `(k,v)=(1,2),(2,1),(3,0)`.

If a present `qx`, `q∈{b,c}`, has actual payer `R≠B`, every
present `a`-to-`L` spoke is exclusive to `R`, and every outside-`B`
payer of any `x`-spoke is `R`. In that row,

```
v_R(a)>v_R(b), v_R(c), v_R(x),
v_R(x)>v_R(t) for all t∈L.
```

Thus `R` pays `ax` and at least one `a`-core pair, and `d≤1`.
For the anchored `k=3` case all other holes are absent and nesting
leaves exactly tail-size patterns `(2,5)` or `(3,4)`, up to switching
`b,c`.

**Proof.**
Each tail bank has at least two present spokes and their total size is
at least seven, since there are only three union holes. The native
cover observation excludes all tail payments at `W_0`. Any two
disjoint tail edges must have the same unique real payer: two
different actual payers, together with `W_0:ax`, would be a rainbow.
Every tail edge has a disjoint opposite-bank edge because the latter
bank has at least two mates.

The graph whose vertices are tail edges and whose adjacency means
physical disjointness is connected. To see this, one of the two banks
has at least four mates. Any two edges of the opposite bank have a
common disjoint edge in that larger bank. Each edge of the larger
bank has a disjoint edge of the other bank. Consequently all tail
edges have the same unique payer `B`. A two-label cover of `B`'s
tail must contain the centre of the bank with at least four mates,
and then must contain the other centre, whose bank has at least two
mates. Hence `B`'s actual native is `bc`, which is itself paid.

The tail and `bc` consume `(10−k)+1=11−k` keys at `B`, so
`k≥1` and it has room for at most `k−1` other keys. Since `ax,bc`
are present, the three missing keys are precisely the four listed
categories, proving the hole equation.

In the unanchored case `B` pays all `2−v` present `x`-spokes.
Thus `2−v≤k−1`, or `k+v≥3`. The hole equation forces
`k+v=3,u=d=0`; the count at `B` is then exactly ten.

For the anchored case, fix the actual outside payer `R` of `q+x`.
A different payer `S` of `a+t` is not `B` by the native-cover
observation. Use `R:q+x`, `S:a+t`, and a `B`-spoke at the other
tail centre with mate different from `t`. These are a rainbow.
Hence every present `a+t` is exclusive to `R`. There are at
least three such spokes. The same test, using one of these
`R:a+t` spokes and an opposite-centre `B` spoke with a different
mate, forces every other outside-`B` `x`-spoke payer to equal
`R`.

At `R`, any paid `a+t` compared with the unpaid `b+t,c+t`
gives `a>b,c`. The paid `q+x` compared with every unpaid
`q+t` gives `x>t` for all `t∈L`. A paid `a+t` compared
with the globally unpaid exterior pair `x+t` gives `a>x`.
Replacing endpoints in the paid `q+x` now proves that `ax`
and `a+q` are paid. Finally `k=3` forces `u=v=d=0`.
The two true tail books of the one row `B` are nested and have
total size seven; their sizes are therefore `2,5` or `3,4`.
∎

This reduction treats every actual payer multiplicity and does not
require three active rows. Its proof does not reuse a count-19
source or independently select several appointed witnesses.

## 4. A graph-realizable two-active all-core example

This is **not** a bad-profile counterexample. Its purpose is only to
show why `q=18`, the no-`K4` row gate, the row cap ten, a
three-cover, and the all-core native condition do not by themselves
imply at least three active rows.

Order the ordinary labels as `(a,b,c,x,p,q,r,s,t)`. All favourite
quotes are one. Start with these base prices:

|row|a|b|c|x|p|q|r|s|t|
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
|A|.80|.60|.10|.48|.47|.46|.25|.24|.23|
|B|.10|.60|.80|.48|.47|.25|.46|.24|.23|
|C|.35|.35|.35|.35|.35|.35|.35|.35|.35|
|D|.35|.35|.35|.35|.35|.35|.35|.35|.35|

To make all ordinary subset values distinct within every row, add
`2^j/102400` to the ordinary good in position `j=0,…,8`, in
each row. This total perturbation is less than .005. All base
subset differences are integer multiples of .01; a nonzero base
difference therefore cannot be cancelled. If the base difference
is zero, the two distinct binary subset sums are unequal. This
proves positive subset-genericity, while preserving every pair
sign and every true active native below.

The exact books are

```
E_A = {ab} ∪ {aℓ : ℓ∈{x,p,q,r,s,t}} ∪ {bx,bp,bq},
E_B = {bc} ∪ {cℓ : ℓ∈{x,p,q,r,s,t}} ∪ {bx,bp,br},
E_C = E_D = ∅.
```

Each active row has ten pairs and is row-`K4`-free. Their overlap
is exactly `{bx,bp}`, so the physical union has
`10+10−2=18` keys. The cover `{a,b,c}` contains their actual
natives `ab,bc`. The three missing keys in the 21-edge join are
`ac,bs,bt`. Exactly two rows are active.

The example is explicitly compatible with an EFX exit: allocate
`A:{a,q}`, `B:{c,x}`, `C:{r,s,t}`, `D:{h}` and leave
`b,p` unassigned. All rows fund, every head of the pure leaf
triple is an unpaid exterior pair in every row, and all other
heads are atomic or empty. Thus the source's no-four-funded
hypothesis fails, as it should. This is only a refutation of a
**graph-only** shortcut to three activity.

## 5. Published all-core conditional exclusion: what is actually checked

The published all-core theorem assumes the following **additional**
conditions beyond Lemma 1:

- At least three actual active rows.
- A genuine positive generic common-favourite bad input, with no
  complete literal EFX and no all-four-funded partial at the same
  real prices.
- For each designated row used, an actual eligible one-free
  literal EFX partial with that row's receipt strictly between
  every ordinary atom and `f_i`, bare `h` at another row, two
  funded continuing ordinary rooms, and maximality of the
  designated receipt among the stated eligible original-price
  partials.
- The ordinary-stock lift for the certificate words that test
  only three mutually EFX funded ordinary owners: such a stock
  can be extended/trimmed to a four-funded partial in the actual
  `h` inventory.

The published join then excludes every all-core exact-18
three-cover input **in this conditional scope**. Its principal
case split is exhaustive after Lemma 1:

|Actual geometry|Published hand source within archive|
|---|---|
|Two rich, ordinary, some actual outer hole|`hand/eighteen-ordinary-outer-hole-join.md`|
|Two rich, exceptional, some actual outer hole|`hand/eighteen-exceptional-outer-hole-join.md`|
|Both actual outer banks full, `ac` present|`hand/a2-18-full-outer-two-rich-complete-index.md`|
|Both actual outer banks full, `ac` absent|`hand/a2-18-both-outer-full-sparse-ab-flat.md`|
|Saturated one-rich `6+3` or `5+4`|`hand/a2-exact18-all-core-joined-audit-20261204.md`, final section|

In the missing-`ac`, full-outer ordinary branch, the third active row
has no spoke and must really fund `ab` or `bc`. That is where
three activity supplies the sparse reserve. In saturated branches,
the same activity premise also supplies genuine sparse core sponsors
when needed. Lemma 1 does not supply either sponsor in a two-active
input.

The present audit independently checked the all-core colour
reduction above, every one of the eight numerical source maps,
the arithmetic/RUP checker mechanism, and a fresh complete replay.
It is a source-and-certificate audit, not a new independent
line-by-line proof of every hand recut in the 67-file package.

### 5.1 Exact identity and replay receipt

Original all-core source: exact18-all-core-standalone-20261204.tgz. The hash here and the computation below refer to the **original** edition, not a fresh run of the reading edition.
  Git blob `0d84d3427909e96209d22279efa0eb766cdaa63b`.
  Independently computed archive SHA-256:
  `47848ea467ba123b22bb16efb546dc398b54c2892abf303ac70c3691779fbde2`.

Command from the extracted root:

```sh
python3 -I -B -S replay.py
```

A writable scratch `TMPDIR` was supplied so each of the eight
component archives was unpacked independently, without overlapping
its files with any other component. The observed result was:

```
Manifest: 67 files validated
PASS: 8 archives, 41 charts, 599 words, 21230 integer cancellations, 27654 RUP steps.
```

|Component|Charts|Words|Integer cancellations|RUP|
|---|---:|---:|---:|---:|
|exceptional hot-cx, three c holes|12|67|1,813|2,497|
|full outer, both shared books full|2|111|4,942|7,445|
|full outer, co-spoke and sparse bc, B2|11|52|1,940|2,096|
|full outer, co-spoke and sparse bc, B3, A:T0 cold|2|20|549|630|
|full outer, co-spoke and sparse bc, B3, A:T0 paid|2|50|2,126|2,456|
|full outer, proper nonempty nested shared books|2|109|3,615|4,404|
|full outer, no sparse bc, B2|1|24|236|236|
|saturated 6+3, exact ab, width-five|9|166|6,009|7,890|

These are selected physical owner words, not enumerations of
valuation profiles or independently proved source premises.

### 5.2 Why the exact check is mathematically sound

For each chart, the checker reconstructs the source inequalities
from the physical labels, the actual signed pair books, literal old
EFX heads, and the declared case-specific comparisons. It separately
reconstructs each prospective allocation denial from disjoint owner
masks. Complete words cover all ten actual goods. Four-funded
partial words include all required funding comparisons. Every
literal deletion of every physical good in a rival room is tested.

A real valuation satisfying the source and lacking the relevant
EFX/funded exit would therefore satisfy every reconstructed base
clause.

A positive Boolean literal represents a homogeneous linear
inequality `F≥0`, and its negation represents `F<0`. Each
arithmetic bill is an explicitly checked nonnegative integer
linear combination of assumed signed inequalities, cancelling
every coefficient to zero, with at least one positive-weight
strict inequality. Such a conjunction would imply `0>0` and is
impossible. Its negation is a valid theory clause. Reverse unit
propagation checks each subsequent Boolean clause by propagating
the negation of that clause to contradiction from earlier
clauses. A final empty clause proves inconsistency.

Where the certificate instead checks a three-owner ordinary stock,
the ordinary-stock lift is an extra mathematical dependency;
one must not say that the omitted row accepts the displayed rooms
merely because its nominal mask is bare `h`.

### 5.3 Source-map audit: no hidden marker movement

All eight maps were read:

- `hand/eighteen-exceptional-c3-cx-exact/SOURCE-MAP.md`;
- `hand/a2-18-full-outer-both-shared-books-replay-source-map.md`;
- `hand/a2-18-full-outer-co-bc-B2-replay-source-map.md`;
- `hand/a2-18-full-outer-co-bc-B3-cold-T0-replay-source-map.md`;
- `hand/a2-18-full-outer-co-bc-B3-paid-T0-replay-source-map.md`;
- `hand/a2-18-full-outer-proper-nonempty-nested-replay-source-map.md`;
- `hand/a2-18-shared-three-B-two-broad-replay-source-map.md`;
- `hand/a2-18-saturated-one-rich-63-exact-ab-replay-source-map.md`.

They use the fixed original prices. Independent positive row
scaling to `f_i=1` preserves all funding, ranking, EFX and
maximality comparisons. There is no relowering of `h` inside
these charts. In particular these maps do not assert an
unproved interval with no ordinary subset price between a lower
`η_i` and the real upper marker, and do not assume a funded
padded `h`-room.

Additional ordering premises involving a free good are obtained
by an explicit original-price maximality argument: replace a
strictly cheaper atom of the designated old room by the free
good, retaining all other actual owners. The changed row's
value strictly increases, so its old outward head guards persist.
The maps/checking hand inlets justify all new incoming literal
heads either by atomic heads, globally cold pure pair/triple
heads, or a named actual funded observer's old receipt. Such a
replacement remains an eligible original one-free partial; if
it becomes funded it instead gives the already forbidden
four-funded exit. Therefore maximality forces the claimed
ordering. No numerical `η`-cash licence is used merely from
the name “η”.

Examples where this matters:

- B2 mode 1 has a genuine old two-good B room; replacement heads
  are atomic, proving the free good is below each old B atom.
  The ensuing real `ac` payment follows by replacing that
  free atom in a truly paid `c`-spoke.
- B3 cold-`T0` has globally cheap pure triple heads; the actual
  free hole must be B-cheaper than every old physical leaf.
- B3 paid-`T0` with the free good in the true shared book forces
  the actual A comparison `A(T0)>A(old_A)`; otherwise the old
  cheap hole can be replaced while every pure triple head
  remains covered at the actual old observers.
- Saturated 6+3 exact-ab uses three separate modes. When the
  outside mate lies in `T`, all replacement heads miss `T`.
  When it does not and B's `T` is affordable from its actual
  old `c+t` room, those heads are still covered. In the
  remaining mode, the free good must lie in `T`, and only
  replacements within those three physical labels are used.

The B2 source maps explicitly distinguish the actual owner of an
old `ac` pair from the originally named sparse co-payer. They
rename the actual sparse owner when appropriate and retain
optional pair signs, using only the top comparisons licensed
for that actual row. Thus the maps do not identify independent
appointed continuing owners.

These observations check the chart **price licences**. The
external no-`K4`, cap-ten, activity and one-free-attainment
theorems still have to be applied at the shared genuine source;
a passing arithmetic tape does not prove them.

## 6. Anchored mixed-hand scope inspected

The following original-price documents were read:

|Path below `06-four-agents-ten-goods/analytical-continuation/`|Git blob|
|---|---|
|`funded-pair-18-mixed-three-core/README.md`|`43657aff235f4f5b8e2bbf466808323afeec182a`|
|`funded-pair-18-mixed-three-core/mixed-eighteen-three-core-reduction.md`|`944ce788f0d2a7061005f1cb7c0dc1c450c2ae1e`|
|`funded-pair-18-mixed-three-core/mixed-eighteen-anchored-three-four-tail.md`|`ee9ac097bd768bb80898675d25d2838535c3cb0a`|
|`funded-pair-18-mixed-three-core/mixed-eighteen-anchored-two-five-tail.md`|`e4338ffafc95cad1b925ffa58cff725b341441de`|
|`funded-pair-19-mixed-one-tail-hole.md`|`0628ea93150f4bf59efda140b9775403597a03c7`|
|`funded-pair-19-mixed-two-tail-holes.md`|`5a3f61eaadc337e6b883da5e105250d20077bea0`|

The hand join first uses an actual B-designated one-free source
to force a genuine outside payer of `bc`, or an immediate
literal EFX/four-funded exit. It then applies the separately
cited robust two-pair theorem to make the true `ax` native
exclusive to the real row `R`. With `B,C` as two actual
`bc` sponsors outside `R`, a paid pure exterior trio at an
outside row exits by assigning that trio to its true payer,
a disjoint supported `R:a+leaf` pair, `bc` to a remaining
actual sponsor, and bare `h`. Literal trio heads are pure
exterior pairs and hence cheap in every row.

The last R-source argument retains actual old room owners.
If a pure old room is reused, its heads at `R` are covered by
the true old deficient receipt; other observers' pure triple
heads are covered using the preceding pure-trio exclusion.
If a complete append is vetoed and a wide old room is retained,
the source calls for the **actual strict vetoer**, so that
row's increased receipt preserves its old guard. A globally
minimum funded offer alone is used only where all old rooms
are exact or where the argument explicitly verifies retained
wide heads. This distinction is essential.

The anchored `k≤2` notes handle the sole two-a-hole shortage
separately with a physical replacement. The anchored `k=3`
notes give separate `(3,4)` and `(2,5)` B-tail analyses.
Lemma 2 proves these are the complete anchored tail-size
possibilities. Their source assumptions are genuine fixed-price
B/R one-free witnesses, no-four-funded, and the robust
two-pair theorem; the `(2,5)` note explicitly does not assume a
separate lower-`η` head budget.

The reduction uses the hand arguments, not the optional 31/51 enumeration. For local copies of the five source arguments see [the anchored mixed case](anchored/README.md).
