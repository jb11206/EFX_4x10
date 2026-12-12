# Worksheet 4 — activity and actual distinct sponsors

The two conclusions below assume the stated Worksheet 3 inlet.

## 1. Fixed mathematical inlet

Let the four agent labels be fixed. Let `I` be the nine physical ordinary
goods, with `h` a tenth distinct physical good. Work at one selected marked
profile throughout: agent `i` values `h` at `f_i > 0`, and every ordinary
singleton satisfies `0 <= v_i(x) < f_i`. Values are additive and
nonnegative. All equations below concern these same values and markers.

For a physical bundle `A`, write `v_i(A)` for its additive value and
`H_i(A) = max({0} union {v_i(A\{x}) : x in A})`. Thus bounding `H_i(A)`
bounds every literal deletion, including the deletion of a good of value
zero. A partial map is literal EFX when every agent's actual own receipt
dominates every other room's `H_i`. A funded room at row `i` has actual
value at least `f_i`.

Assume the standing obstruction: no complete literal EFX map exists and
no literal EFX partial with all four rows funded exists. The latter is an
explicit part of the inlet; no completion theorem is invoked below.

For each nominated agent `W`, the Worksheet 3 source supplies distinct other
agents `J,K,B` and pairwise disjoint physical ordinary rooms `U,P,T`, with
exactly one spare ordinary good `z`, such that

* `I = U disjoint_union P disjoint_union T disjoint_union {z}`;
* the actual partial map is `(W:U, J:P, K:T, B:{h})` and is literal EFX;
* `eta = v_W(U)`, with every ordinary singleton below `eta < f_W`;
* `v_J(P) >= f_J` and `v_K(T) >= f_K`;
* every eligible literal EFX comparison partial, with `W` receiving an
  ordinary room, another row holding `h` bare, and the two remaining
  rows genuinely funded, has `W` utility at most `eta`. This upper bound
  has **no restriction on the number of free goods**. If eligibility is
  defined with `W` deficient, a nondeficient comparison instead directly
  violates the assumed absence of four funded partials, giving the same
  usable bound.

The source for one nominee need not agree with the source for another
nominee. Only prices, markers, and physical labels are shared. Positive
subset-generic ordinary data in the checked source theorems is used to
obtain this inlet, not in the elementary arguments below.

Define `E_i = {{x,y} subset I : x != y, v_i(x)+v_i(y) >= f_i}` and
`E = union_i E_i`. Row `i` is active if `E_i` is nonempty. A key is one
physical two-element set, not an ordered edge or a label carrying an
invented payer.

## 2. Activity: at least two actual rows

### Lemma 2.1: outside activity at every nominated source

For every nominee `W`, some row different from `W` is active.

**Proof.** Suppose all three outside rows are inactive. Their funded
ordinary rooms `P,T` cannot have size zero or one because every ordinary
atom is below its row's marker; they cannot have size two because their
owners are inactive. Hence `|P|,|T| >= 3`. Since `v_W(U)` strictly exceeds
every ordinary atom, `|U| >= 2`; put `S=U union {z}`, so `|S| >= 3`.
The disjoint partition of nine goods now gives

`9 = |S| + |P| + |T| >= 3+3+3`.

Consequently all three widths are exactly three. Append `z` to `W`.
The resulting map is complete. The utility of `W` increases or stays
constant; all old rivals of `W` are unchanged. All other agents' own
receipts and all rooms except `W`'s are unchanged. Thus any literal EFX
failure must be an outside observer `i != W` and a good `g in S` with

`v_i(S\{g}) > b_i`,

where `b_J=v_J(P)`, `b_K=v_K(T)`, and `b_B=f_B` are the *actual* old
receipts. Each `b_i >= f_i`. Since `|S\{g}|=2`, this is a real funded
ordinary pair at row `i`, contrary to its inactivity. In the absence of
such a veto the complete map is literal EFX, also contrary to badness.
This proves the lemma. ∎

### Proposition 2.2: exact activity split

There are two distinct active agent labels; hence the active count is
exactly two or at least three (indeed three or four).

**Proof.** Nominate any row and obtain an active row `a` by Lemma 2.1.
Now nominate that actual row `a` and apply the lemma again, obtaining
an active row `b != a`. The physical paid pairs witnessed at these rows
may be identical; nothing requires otherwise. The two sources can be
chosen independently, since both use the one fixed marked profile. ∎

This proof does not assume positive key count or any graph geometry.
In particular, no `a=0` or `a=1` cell remains in the central obstruction.

## 3. An elementary common-payer reduction

Call a *distinct-sponsor disjoint matching* two disjoint physical pairs
`A,B subset I` and distinct actual rows `i,j` with
`v_i(A) >= f_i`, `v_j(B) >= f_j`.

Assume some two keys `P_0,Q_0 in E` are disjoint, but there is no
distinct-sponsor disjoint matching anywhere in the paid graph. Thus for
every two disjoint keys, every payer of one must equal every payer of
the other.

### Lemma 3.1: one actual row pays every key

There is an actual row `W` such that `E=E_W`. Moreover, every key paid
by an outside row `i != W` meets every global paid key.

**Proof.** Choose payers for the disjoint keys `P_0,Q_0`. They must be
the same row `W`. Let `R` be any key and choose an actual payer `i`.
If `R` is disjoint from `P_0` or from `Q_0`, the no-matching assumption
forces `i=W`, so `W` pays `R`.

Otherwise `R` meets both disjoint two-element sets; it consists of one
good from each. Let `C=(P_0 union Q_0)\R`, the complementary physical
cross-pair. It is disjoint from `R`, and additivity gives

`v_W(R)+v_W(C)=v_W(P_0)+v_W(Q_0) >= 2 f_W`.

If `W` pays `C`, no-matching applied to `C,R` forces `i=W`. If `W`
does not pay `C`, its value is strictly less than `f_W`, and the last
identity gives `v_W(R)>f_W` directly. Thus `W` pays every global key.
Conversely a key paid by `W` belongs to `E`, so `E=E_W`.

If an outside row `i != W` pays `R` and some global key `Q` were
disjoint from `R`, then `i` paying `R` and `W` paying `Q` would be the
forbidden distinct-sponsor matching. ∎

### Lemma 3.2: the real appointed source yields a fixed bank

For the real attained source of nominee `W`, after naming the actual
two-good keeper `J` and the actual three-good keeper `K`, there is a
fixed ordinary pair `P` with all of the following properties:

* `W` and `J` both genuinely fund `P`;
* `L=I\P` consists of seven goods, and every physical pair in `L` is
  strictly below every row's own marker;
* the actual one-free source is `(W:U,J:P,K:T,B:{h})`, spare `z`,
  where `U,T` are disjoint trios and `L=U disjoint_union T
  disjoint_union {z}`;
* its literal EFX guards, `eta=v_W(U)<f_W`, and the full eligible upper
  bound of Section 1 still hold.

**Proof.** Use the attained source of `W` and put `S=U union {z}`.
There cannot be a `W`-paid pair `R subset S`: assign `W:R` and leave
the two ordinary keepers and bare `h` owner unchanged. This is a
physical partial map. `W`'s new utility is at least `f_W>eta`, so it
covers all its old rival heads; the other agents cover the new pair's
singleton heads from their actual funded receipts. The map is literal
EFX with four funded rows, forbidden. As `W` pays every global key,
**every** physical pair in `S` is strictly below **every** marker.

We have `|S|>=3` and each continuing funded room has at least two
ordinary goods; therefore `|S|<=5`. If `|S|=3`, appending `z` to `W`
completes: all new heads are globally cold pairs in `S`, paid by each
outside observer's actual receipt. If `|S|=5`, both continuing rooms
are physical paid pairs at different actual rows and are disjoint,
contrary to no-matching. Hence `|S|=4` and the keeper widths are two
and three. Call their actual owners `J,K`, their rooms `P,T`, and
retain `W` and the same bare owner `B`.

`J` really pays `P`, and `W` pays it by Lemma 3.1. The same lemma says
that `P`, being outside-paid, meets every global key. A pair contained
in `L=I\P` therefore cannot be paid by any row. Finally `|U|=3` and
`|T|=3`, so the full claimed physical decomposition follows. No source
was replaced, no prices changed, and no secondary maximum was assumed.
∎

## 4. Fixed-bank terminal, with all literal comparisons

We now prove that the inlet of Lemma 3.2 is impossible. The proof below
is a hand translation of the rank-free fixed-bank argument. It avoids
the broader historical flexible-bank premise and avoids assuming a
secondary continuing-receipt maximum.

Write the four original bills as

`b_W=eta`, `b_J=v_J(P)>=f_J`, `b_K=v_K(T)>=f_K`, `b_B=f_B`.

Two recurring observations account for all literal heads:

**Cold-head observation.** Every physical trio in `L` has every literal
head a physical pair in `L`, hence each such head costs at most `f_i`
at any observer `i`. Every head of the bank `P` is an ordinary
singleton, hence costs less than `f_i`. The bare `h` head is empty.
Nonnegative additivity bounds a room's own heads by its full value.

**Clash observation.** Two disjoint trios in `L` cannot be funded at
two distinct rows other than `W`. If `i,j != W`, `i != j` fund `A,B`,
give `W:P`, `i:A`, `j:B`, and the last row `{h}`. These are disjoint
physical rooms, all four really funded. By the cold-head observation,
every funded bill covers every literal head. This is a forbidden
four-funded EFX partial. In particular, the bank owner and bare owner
in this comparison need not be their old owners; all prices still
belong to their actual rows.

**Eligible comparison observation.** Suppose `A,R` are disjoint trios
in `L`, `K` funds `R`, and `H_W(R)<=eta`. Then `v_W(A)<=eta`.
Indeed, if `v_W(A)>eta`, use the physical map

`(W:A, J:P, K:R, B:{h})`.

At `W`, the heads of `P` are paid from the original source guard
`H_W(P)<=eta`, the heads of `R` by the displayed assumption, and the
bare `h` head is zero. At all other agents the actual own bills are
funded; the cold-head observation pays every rival trio, bank, or
bare head. Thus this map is literal EFX and contradicts the designated
upper bound (or no-four-funded if `W` now funds). Here the two trios
and bank use eight ordinary goods, so the comparison is one-free,
although its free good need not be the original `z`. The actual
eligible bound is available without any spare-count restriction;
no weaker bound tied to one immutable physical source is substituted.

### Step 4.1: `W` buys every trio obtained by deleting from `U+z`

For each `g in U union {z}`, take `A=(U union {z})\{g}` and `R=T` in
the eligible comparison observation. The rooms are disjoint trios;
`K` truly funds `T` and the old source has `H_W(T)<=eta`. Hence

`v_W((U union {z})\{g}) <= eta`.

For `g in U`, additivity gives `v_W(z)<=v_W(g)`. The case `g=z` is
the identity `v_W(U)=eta`.

### Step 4.2: all appending failures are actual outside invoices

Appending the one spare to either `W` or `K` yields a complete
physical allocation. The receiving agent's own utility weakly
increases and all its old rival heads remain the same. Every other
room and outside own receipt stays fixed. Thus if the completion is
not literal EFX, some *outside* observer strictly vetoes a literal
three-good head of the enlarged room from its *old actual bill*.

For append-to-`W`, the veto is at `i!=W` with
`v_i((U union {z})\{g}) > b_i >= f_i`.
For append-to-`K`, the veto is at `i!=K` with
`v_i((T union {z})\{y}) > b_i`; if `i!=W`, then `b_i>=f_i`.
Badness guarantees such a veto in either test.

### Step 4.3: `K` cannot fund `U`

Suppose `v_K(U)>=f_K`. In the append-to-`K` test, let `A` be its
vetoed trio and `i!=K` the vetoer. `A` is disjoint from `U`.
If `i!=W`, `A` at `i` and `U` at `K` form a clash. If `i=W`, then
`v_W(A)>eta`, while `H_W(U)<=v_W(U)=eta`; the eligible comparison
observation with `R=U` contradicts that strict improvement. Hence

`v_K(U)<f_K`.

### Step 4.4: `K` supplies a strict invoice on `U+z`

In the append-to-`W` test let the vetoed trio be `A`. If its outside
vetoer were different from `K`, it and the old funded `K:T` would
form a clash, since `A subset U union {z}` is disjoint from `T`.
The vetoer is consequently `K`, and its invoice is the exact strict
inequality `v_K(A)>v_K(T)`, not merely `v_K(A)>=f_K`.

It cannot delete `z`, for then `A=U` would violate Step 4.3 and
`v_K(T)>=f_K`. Thus for some actual `g in U`, writing `M=U\{g}`,

`D_*={z} union M`, with `v_K(D_*)>v_K(T)>=f_K`.

Step 4.1 also gives `v_W(D_*)<=eta`, and therefore
`H_W(D_*)<=eta`.

### Step 4.5: `W` buys all four literal heads of `T+z` as wholes

For the head `T` (delete `z`), apply the eligible comparison
observation to `A=T`, `R=D_*`. They are disjoint, `K` funds `D_*`,
and `H_W(D_*)<=eta`; hence `v_W(T)<=eta`.

For a head `{z} union (T\{y})`, where `y in T`, instead compare
`A={g} union (T\{y})` against the same `R=D_*`. Physical disjointness
holds because `g` is the unique omitted good of `U` and `T` is
disjoint from `U+z`. It follows that `v_W(A)<=eta`. Since Step 4.1
gives `v_W(z)<=v_W(g)`,

`v_W({z} union (T\{y})) <= v_W({g} union (T\{y})) <= eta`.

This checks every physical deletion, including deletion of the spare
and any tied or zero-valued atom.

### Step 4.6: establish the needed `K` rank by a real source recut

Choose an actual good `m` of minimum `K` value among the four goods
`T union {z}`; set `D=(T union {z})\{m}`. This is a physical trio,
and

`v_K(D)=v_K(T)+v_K(z)-v_K(m) >= v_K(T)>=f_K`.

The map `(W:U,J:P,K:D,B:{h})` with spare `m` is a new literal EFX
one-free source at the **same** prices and same `W` receipt. Indeed,
Step 4.5 gives `v_W(D)<=eta`, so `W` pays all heads of `D`; its
bank guard is unchanged. The other rows cover every triple and bank
head by funding and the cold-head observation. In particular all
original source conditions, the same designated upper bound, and the
same fixed bank still apply. Moreover `v_K(m)<=v_K(y)` for all
`y in D`. This construction preserves the physical owner of `U`,
the physical owner of the continuing trio, and the bank `P`.

Steps 4.1–4.5 were proved for an arbitrary source with these explicit
properties, so they can now be applied to this new source. No
assumption about a separately chosen appointed source is being made.

### Step 4.7: the final clash

Apply Step 4.4 to the new source. For some `g in U`, putting
`M=U\{g}`, the physical trio `B_*={m} union M` satisfies

`v_K(B_*)>v_K(D)>=f_K`.

Append the spare `m` to `K:D`. A literal veto exists by Step 4.2.
Its observer is not `K`; it is not `W` by Step 4.5 applied to the
new source. Hence it is one of the two actual outside rows `J,B`.
Let that row be `i` and its vetoed funded trio be

`A=(D union {m})\{y}`, with `v_i(A)>b_i>=f_i`.

If `y=m`, then `A=D` is disjoint from `B_*`, so the two funded
trios at `i` and `K` clash. If `y in D`, put `C={y} union M`.
It is a trio disjoint from `A={m} union (D\{y})`, and by the
minimum choice of `m`,

`v_K(C) >= v_K(B_*) > v_K(D) >= f_K`.

The funded trios `A` at `i` and `C` at `K` again clash. All cases
are impossible. This completes the fixed-bank terminal. ∎

## 5. Actual-sponsor theorem and exact scope

### Proposition 5.1

At the standing marked obstruction, if any two globally paid physical
pairs are disjoint, there exist disjoint physical pairs `A,B` and
distinct actual payer rows `i,j` with `v_i(A)>=f_i` and
`v_j(B)>=f_j`.

**Proof.** If no such matching exists, Lemma 3.1 gives the actual
common payer, Lemma 3.2 gives its actual fixed-bank source, and Section
4 contradicts that source. ∎

This is a count-free theorem. It assumes neither three active rows,
no `K_4`, a five-edge count, nor any altered prices. The existential
output pairs `A,B` need not be the initially supplied `P_0,Q_0`.
Claiming distinct sponsors for every fixed disjoint edge pair would
be a stronger statement and is not the theorem proved here.

For any nonstar graph of at least four keys, the requisite disjoint
keys exist: if two-element sets pairwise intersect, take `ab,ac`.
Either every edge contains `a` (a star), or an edge avoiding `a`
must be `bc`. An edge meeting all of `ab,ac,bc` is one of those
three, so there are at most three edges. Therefore a nonstar with
at least four keys has disjoint edges, and Proposition 5.1 applies.

## 6. Hypotheses used by each argument

The arguments and the assumptions they use are given in §§2–4.

1. [Activity at actual rows](#2-activity-at-least-two-actual-rows):
   `named_outside_active`, `outside_at_attained`, `two_actual_payers`,
   `activity_split`. The source-level theorem `named_outside_active`
   uses nine goods, nonnegativity, distinct favourite, marker validity,
   badness, and a real source. The endpoints additionally use positive
   subset-generic ordinary data to call the attained-source theorem.
   Section 2 above gives the written argument with all these roles
   explicit. The actual rows can pay the same edge.
2. [Common-payer reduction](#3-an-elementary-common-payer-reduction):
   `common_payer`, `outside_meets`, `named_bank`,
   `actual_flexible_bank`. Section 3 supplies the elementary proofs.
   The disjoint-key premise is essential; this argument is not valid
   on a pure star. Relabelling is a simultaneous permutation of the
   actual row names and their own prices/markers.
3. [Fixed-bank terminal](#4-fixed-bank-terminal-with-all-literal-comparisons):
   `paid_clash`, `cannot_improve`, `k_cold_u`, `k_invoice`,
   `w_other_heads`, `rank_spare`, `no_actual_flexible_bank`,
   `disjoint_actual_sponsors`. Section 4 is an explicit written
   proof of the same fixed-bank implication. The last endpoint's
   entire nongeometric hypothesis list is nine ordinary goods,
   nonnegativity, favourite outside the ordinary set, positivity,
   valid same marker, ordinary subset genericity, and genuine
   no-complete/no-four-funded badness. It has no activity-count
   hypothesis and no price-padding premise.
4. The fixed-bank argument permits comparison maps with arbitrary spare counts. The rank-spare construction in §4 supplies the required step without an additional choice.

### Source and price requirements, by use

| Requirement | Exact use |
|---|---|
| Nine physical ordinary goods | Activity widths; bank reduction widths; seven-good reserve |
| Markers dominate ordinary singletons | Funded ordinary rooms have width at least two; new pair heads are affordable |
| Nonnegative additive prices | Monotonicity when appending; a room covers its own heads; exchange identities |
| `eta` exceeds ordinary atoms | `|U|>=2`; no fabricated empty or singleton deficient source |
| No complete literal EFX | Every attempted append has a strict literal outside veto |
| No all-four-funded EFX partial | Paid pair inside the nominee pool is forbidden; the clash is forbidden |
| Actual eligible upper, any spare count | All comparison maps in the fixed-bank terminal |
| Actual `J:P`, `K:T`, `B:h` bills | Veto inequalities; in particular the key invoice is `v_K(new trio)>v_K(T)` |
| A real attained source for every nominee | Nominate the active row in the activity proof, and the derived common payer in the sponsor proof |
| One common marker throughout | Pair signs, global common payer, and all source allocations refer to the same profile |
| Positivity and genericity | Upstream attainment and normalisation only; not re-assumed to justify a new payer or physical owner |

## 7. Conclusion

At the stated Worksheet 3 inlet, the two disjoint
activity classes exhaust the actual rows, and every physically
nonintersecting paid support has the required genuine two-sponsor
entrance. These statements do not close any terminal leaf or the
unrestricted 4-by-10 problem.

This module is assembled with [geometry](GEOMETRY.md) and
[deterministic dispatch](DISPATCH.md) in the [complete Worksheet 4 theorem](../SOLUTION.md).
The common marker and the existential matching-output quantifier are
retained throughout.
