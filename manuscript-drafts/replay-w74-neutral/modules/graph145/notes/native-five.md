# Pro074: flexible native labels inside a five-set

## Theorem at the unchanged original prices

Let `I` be the nine actual ordinary goods, `h` the actual strict common
favourite, and `f_i=v_i(h)` the original four floors.  Let `K` be any five
physical ordinary goods, put `L=I\K`, and choose a nonempty `S⊆K`.  No
isolation or graph-count assumption is needed.

For each actual row `i`, let `b_i` be its true greatest singleton **within S**.
Suppose the four physical goods `K\{b_i}` can be divided into two pairs with
two distinct actual sponsors different from `i`.  Both pairs genuinely fund
their own sponsors at the original floors.  The choice of pairs and sponsors
may depend on `i`, and every actual cosponsor is retained.

Then either there is a true four-funded literal EFX partial allocation, or
every physical set in

`F_S = { W⊆S∪L : |W∩S|≤1 }`

is strictly below **every** actual floor.  If, moreover, the actual greatest
singleton of `K` at at least one row lies in `S`, there is a complete literal
EFX allocation or the same four-funded exit.

The theorem includes the previous native-five-set theorem when `S=K`.  When
`S` is a singleton it gives the robust-four-set cold complement and its
native-label exit.  Intermediate sets permit different rows to use different
actual best labels of `S`, without requiring those labels to be their best
labels of all of `K`.

## 1. All literal heads in the family are cold

Suppose some `W∈F_S` funds some actual row.  Among **all** such physical sets
and actual issuers choose one of minimum cardinality, with issuer `i`.
If `W` contains an `S` label `s`, replace that one physical label by `b_i`;
otherwise keep `W` unchanged.  Call the resulting physical set `W'`.

The new set is in `F_S`, has the same cardinality, and weakly improves its
actual issuer.  It therefore still funds `i`.  Every actual one-good deletion
of `W'` belongs to `F_S` and has smaller cardinality.  By the **global** minimum
choice, each such head is strictly below the floor at every actual row.  This
argument applies to the actual new heads after replacement, not just to the
old heads of `W`.

The actual reserve pairs on `K\{b_i}` avoid `W'`: its only possible `K` label
is `b_i`, and its other labels belong to the disjoint four-set `L`.  Assign
`W'` to `i`, the two reserve pairs to their two distinct actual sponsors, and
bare `h` to the remaining actual row.  These four recipients are different.
All three ordinary recipients genuinely fund, and the fourth funds by
owning `h`.  Every head of `W'` is globally below the original floors; every
head of a reserve pair is one ordinary singleton, below every observer's
favourite; and the head of bare `h` is empty.  Thus every literal EFX
comparison holds.  This is a true four-funded partial, contradiction.

Consequently, in the absence of that exit, every member of `F_S`, including
each whole five-set `{s}∪L` with `s∈S`, is below every actual floor.

## 2. A native label in S completes the physical inventory

Suppose row `i` has its true greatest label of `K` in `S`.  This label is
necessarily `b_i`, its greatest label of `S`.  Assign

- `{b_i}∪L` to `i`;
- the two actual reserve pairs partitioning `K\{b_i}` to their two distinct
  surviving sponsors;
- bare `h` to the remaining actual row.

These are exactly all ten physical goods, each assigned once.  At row `i`,
the own five-set buys every `K` singleton by the true greatest-label choice,
and buys every `L` singleton by containment and positivity.  It therefore
buys every head of the pair rooms and the empty head of `h`.  Each other row
owns at least its original floor and buys the **whole** five-set from Section
1, hence every literal head of that five-set.  The remaining heads are
ordinary atoms or empty.  The allocation is complete literal EFX.

No maximum cash, source appointment, normalization, or payer exclusivity is
assumed in either section.

## 3. Sound admission from an actual signed pair book

Let `deg_i(x)` be the degree of the physical good `x` in the **full** actual
row's paid-pair graph on all nine ordinary goods.  If `v_i(x)>v_i(y)`, every
paid pair `yz` with `z≠x,y` implies that `xz` is paid; the possible pair `xy`
contributes equally to both degrees.  Hence `deg_i(x)≥deg_i(y)`.

For any nonempty physical set `T`, its actual greatest singleton is therefore
among

`Top_i(T) = { x∈T : deg_i(x)=max_{y∈T}deg_i(y) }`.

The following finite admission is sufficient for the theorem:

1. For every actual row `i` and every `b∈Top_i(S)`, the four physical goods
   `K\{b}` have a two-pair reserve at distinct actual sponsors outside `i`.
2. At some actual row `j`, `Top_j(K)⊆S`.

Condition 1 includes the actual greatest `S` label at each row.  Condition 2
puts that row's actual greatest `K` label in `S`.  All the theorem's premises
are consequently proved, with no numerical rank guessed.  Equal row books
still denote different actual recipients throughout the reserve test.

For the compact graph145 this can be tested for each of the 31 nonempty
subsets of its physical five-core.  Such a test is a sufficient analytical
exit, not a purported complete characterization of which original price
profiles are possible.  Numerical counts and their replay are kept separate
from this theorem.

