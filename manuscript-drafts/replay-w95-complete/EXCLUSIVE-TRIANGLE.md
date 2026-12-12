# Worksheet 95 — checked partial theorem: an exclusive physical triangle

> Intermediate result. Statements about open cases refer to this step only. See the [assembled proof](PROOF.md) and [final audit](FINAL-AUDIT.md).

**Status:** rigorous partial result, not whole-leaf closure. This strengthens
the count-free exclusive-triangle argument: the
per-outside-row intersecting-book hypothesis is unnecessary. It applies
to the specified case when one active row has a paid triangle whose three
vertices occur in no paid pair of the other active row.

## Source and terminology

There are four agents, nine ordinary physical goods `I`, and a distinct
common favourite good `h`. Values are nonnegative and additive. Put
`f_i=v_i(h)` and assume `v_i(x)<f_i` for every ordinary good `x` and
observer `i`. A pair `xy` is paid at `i` if `v_i(x)+v_i(y)>=f_i`.

Assume, for contradiction, that neither a complete literal EFX allocation
nor a literal EFX partial allocation funding all four agents exists.
For a nominated agent `W`, use its genuine one-free source

`W:R, J:P, K:Q, B:{h}; free good z`.

The rooms and the spare are disjoint and exhaust all ten goods; `P,Q`
are ordinary rooms funded at their own actual holders. The source is
literal EFX and `v_W(R)=eta_W<f_W`, with `eta_W` strictly larger than
every ordinary singleton at `W`. Write `S=R union {z}`. Thus
`S,P,Q` partition the nine ordinary goods and `|S|>=3`.

These are all the attained-source facts used in the proof. In particular,
the proof does not assume that `S` funds at `W`, does not change the
marker, and does not invoke a gap between `eta_W` and `f_W` containing no
ordinary subset values.

## Theorem

Suppose `W` pays all three pairs of a physical triangle
`H={a,b,c}`. Suppose that every pair funded by an agent other than `W`
is disjoint from `H`. Then the above bad-source hypotheses are
inconsistent.

For Worksheet 95, with active rows `W,X`, the second hypothesis is
equivalent to requiring every `X`-paid pair to avoid `H`, because the
two inactive rows pay no ordinary pair. The theorem permits arbitrary
additional paid pairs at `W`, and arbitrary additional pairs at `X`
on `I minus H`; the latter book need not be intersecting.

## Proof

### 1. The source has three ordinary trios

There is no `W`-paid pair inside `S`. If there were such a pair `d`,
replace `R` by `d` and retain `J:P, K:Q, B:{h}`. At `W` the new
utility is at least `f_W>eta_W`, so all previous outgoing literal EFX
comparisons to `P,Q,{h}` remain valid. The other three agents are
funded at their actual markers and can afford every new head of `d`,
because these are ordinary singletons. The unchanged comparisons were
already valid. This is a four-funded literal EFX partial, a
contradiction. In particular `S` contains at most one vertex of `H`.

Each of `P,Q` has at least two goods, since ordinary singletons are
below their holder's marker. If one of these rooms has at least three
goods and contains two vertices of `H`, deleting a third physical good
leaves a head containing a `W`-paid pair. Its value at `W` is at least
`f_W>eta_W`, contrary to the original literal EFX comparison from
`W:R`. Therefore any such room contains at most one vertex of `H`.
If one of these rooms has exactly two goods, it is a pair paid by its
actual holder, who is not `W`. By the theorem's authorship hypothesis,
it contains no vertex of `H`.

All three vertices of `H` belong to the partition `S,P,Q`. Each set
contains at most one, so each contains exactly one. In particular
neither keeper room has size two. As all three sets have size at least
three and their total size is nine, all are trios.

### 2. A true continuing keeper vetoes the appended trio

Give the free good `z` to `W`, so its new room is the physical trio
`S`, leaving the other rooms unchanged. This would be complete. The
only possible new failure of literal EFX is an outside observer's
comparison to a head of `S`: `W` has not lost value, and all other
old comparisons are unchanged. Since there is no complete literal
EFX allocation, some outside agent `D` and some pair `e` obtained by
deleting one actual good from `S` satisfy

`v_D(e) > v_D(old room of D) >= f_D`.

The bare holder `B` cannot be such an agent. If it were, use the
physical partial allocation

`W:{h}, B:e, J:P, K:Q`.

Both changed agents strictly improve their actual old utilities:
`f_W>eta_W` and `v_B(e)>f_B`. They therefore still afford every head
of the two unchanged rooms. All other new rival heads are singletons
of `e`, or the empty head of `{h}`, so every funded recipient can
afford them. All four agents are funded, a contradiction.

Consequently a true ordinary keeper is the vetoer. Relabel the two
actual continuing roles so that `D=J`; this means its actual old room
is `P`, the other unchanged keeper is `K:Q`, and

`e subset S`, `|e|=2`, and `v_J(e)>v_J(P)>=f_J`.

Since `J` is an agent other than `W`, its paid pair `e` is disjoint
from `H` by hypothesis. No newly selected source, changed prices, or
interchange of separately appointed owners is involved in this
relabelling.

### 3. The literal four-funded recut

Let `q` be the unique vertex of `H` in the actual unchanged room `Q`.
Put `d=H minus {q}`. The set `d` is a physical paid pair at `W`; it
is disjoint from `Q`. It is disjoint from `e`, because `e` avoids
`H`. The pair `e` is itself disjoint from `Q`, because it lies in
`S`. Use the partial allocation

`W:d, J:e, K:Q, B:{h}`.

All four receipts are genuinely funded: `d` is paid by `W`, `e`
strictly exceeds the genuine old funded receipt `P` at `J`, `Q`
remains with its actual funded holder `K`, and `B` keeps bare `h`.

Here is the complete literal-head verification.

* A head of either pair `d,e` is a single actual ordinary good. Every
  agent's own funded receipt is at least its marker, and its marker
  is greater than the value of this singleton.
* The only head of the singleton room `{h}` is the empty set.
* For a head `Q minus {t}`, `W`'s original source comparison gives
  `v_W(Q minus {t})<=eta_W<f_W<=v_W(d)`.
* For the same head, `J`'s original source comparison gives
  `v_J(Q minus {t})<=v_J(P)<v_J(e)`.
* At `B` the receipt `{h}` and the rival room `Q` are unchanged, so
  the original comparison remains valid.
* At `K`, self-comparison with `Q minus {t}` follows from
  nonnegativity.

This is a literal EFX partial allocation funding all four agents,
contradicting the bad-source hypothesis. The theorem follows.

## Where the older extra condition was used and how it is removed

The older argument bounded the vetoer's cost of the retained tripod's
heads by observing that a paid pair disjoint from its new pair would
violate an intersecting personal book. This bound is unnecessary:
the new pair is an actual *strict veto* of the appended trio, so its
value exceeds that keeper's actual old receipt. The original literal
EFX comparisons therefore give the stronger direct comparison in
step 3. This is the sole change in the mathematical argument.

## Remaining part of Worksheet 95

This theorem closes the subclass with an active paid triangle that
is vertex-disjoint from every paid edge of the other active row.
The exact twelve-edge, minimum-three-cover leaf is not exhausted:
both active books may touch every paid triangle at the other row,
and the aggregate triangle may be assembled across both rows while
neither individual book contains it. The latter possibility must
be examined using the threshold property (two triangle-free books
would both be stars and their union would have a two-cover, so in
the specified case at least one row does contain a paid triangle).

The precise residual is therefore: twelve physical paid pairs,
exactly two active rows, physical cover number three, with at least
one active paid triangle, and for every paid triangle of either
active row, the other active row funds some edge incident to that
triangle. No claim of whole-leaf closure is made.
