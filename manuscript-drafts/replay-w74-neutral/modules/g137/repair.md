# Original-price ordinary stocks and protected source improvements

This lemma licenses finite exclusion atlases. It does **not** call an internally
EFX three-owner stock a four-row EFX allocation. Its conclusion is obtained by
a finite repair on the same physical goods and the same original prices.

## Fixed original data

There are four actual recipients, nine ordinary physical goods `I`, and their
common strict favourite `h`. All original prices are positive. Write
`f_i=v_i(h)`. No value is rescaled or moved between recipients.

An **ordinary stock** is three pairwise disjoint nonempty subsets of `I`, at
three distinct actual recipients; ordinary goods may remain unassigned. It is
internally literal EFX when each of these three recipients buys **every actual
one-good deletion** of each of the other two assigned ordinary packets. The
self comparisons follow from positive prices. The fourth actual recipient is
called the bare recipient after it receives `{h}`.

## 1. Funded stock repair

Suppose all three ordinary stock recipients really fund their own packets:
`v_i(X_i)>=f_i`. Give `{h}` to the fourth recipient `d`. If its every comparison
against every actual ordinary deletion head holds, this is a four-funded,
four-row literal EFX partial allocation.

Otherwise, among **all** heads `X_j\{g}` of the three ordinary packets, choose
a head `H=X_j\{g}` of maximum value at the actual bare recipient `d`. The failure
of a bare comparison implies `v_d(H)>f_d`. Replace the two rooms by

- `d:H`, using the actual physical subset of `X_j`;
- `j:{h}`;

and release the single actual good `g`. The other two ordinary packets and
recipients remain exactly as before.

Every retained ordinary recipient `i` bought the whole `H` before the switch,
because `H` was a literal deletion of `X_j`. It therefore buys every literal
head of the smaller new packet `H`, by positivity. Its comparisons to the
other retained packet remain true. The incoming ordinary recipient `d` buys
every head of every retained ordinary packet because `H` was chosen to
maximize its value over the complete old head list. The self comparisons are
again positive-price tautologies. All three ordinary recipients therefore
remain internally literal EFX. Their own original funding remains true, and
`d` strictly funds its new room. The actual new bare recipient is `j`.

Exactly one assigned ordinary physical good was released. Consequently the
number of assigned ordinary goods strictly decreases at every such step. The
procedure terminates, and it can terminate only when the current bare
recipient buys all actual ordinary heads. At that point all four actual
recipients fund and all literal EFX inequalities hold. This contradicts the
original bad inlet.

Thus an internally literal EFX stock of three actually funded ordinary
recipients is impossible under that inlet, even when its prospective bare
recipient initially rejects some heads.

## 2. Protected nominee repair

Fix a genuine original source for nominee `A`, with original maximum eligible
cash `eta_A`, and let `R` be its actual source packet. In particular
`eta_A=v_A(R)<f_A`. Suppose an internally literal EFX ordinary stock includes
`A`, whose packet `Y_A` has `v_A(Y_A)>eta_A`, and the other two ordinary
recipients actually fund their own rooms. Give `h` to the remaining actual
recipient and apply the same maximum-head repair.

While `A` is not displaced, its physical packet is unchanged, so its original
cash stays strictly above `eta_A`. Every other ordinary recipient continues
to fund, since an incoming former bare recipient gets a head of value strictly
above its own `f_i`. If the repair terminates without displacing `A`, the result
is a genuinely eligible original partial allocation: all three other actual
recipients fund, `h` is absent from `A`, and the whole allocation is literal
EFX. Its actual cash at `A` is still strictly greater than `eta_A`, contrary to
the genuine eligible maximum.

If `A` is ever displaced, it receives the actual singleton `h`; the three
ordinary recipients at that moment all fund. Section 1 then terminates in a
four-funded literal EFX partial allocation, again contrary to the inlet.

Therefore this protected internally EFX stock is also impossible. The proof
uses the original eligible maximum; it does not enlarge or redefine the
eligible family. No padding packet or free pool is claimed to fund anyone.

## 3. Exact atlas interface

An `ordinary_stock` record consists of four ordinary masks, exactly three
nonempty, pairwise disjoint, with no `h` bit. Its excluded condition is the
conjunction of all internal literal EFX comparisons and all three actual
funding inequalities.

An `ordinary_improvement` record uses the same physical gate and includes
nominee row `0`. Its excluded condition is all internal literal EFX comparisons,
`v_0(Y_0)>v_0(R)`, and actual funding of the other two nonempty rooms. No guard
made by the absent ordinary recipient is inserted or assumed; Section 2
repairs precisely those missing comparisons.

When the nominee is present, the protected condition is the stronger valid
exclusion: since the original source has `eta_A<f_A`, a fully funded nominee
also satisfies `v_A(Y_A)>eta_A`. A source atlas should therefore record a found
funded stock containing `A` as an `ordinary_improvement`. Stocks omitting `A`
retain their `ordinary_stock` type.

A previous four-row, `h`-bare funded or improved map can be converted by
removing the singleton `h` from its bare owner. This preserves three disjoint
ordinary packets and the required internal guards. Its ordinary repair
condition is weaker than its old four-row condition, so excluding the ordinary
condition strengthens the contradiction without introducing any new price
assumption.

The discovery program `ordinary_exit_atlas.py` checks physical disjointness,
owner count, every literal internal head, and the original cash/floors using
exact rational prices before retaining a candidate. Its floating arithmetic
is only a search filter. Independently reconstructed symbolic atlas clauses
and integer proof certificates remain necessary before an atlas is credited
as a universal proof.

## 4. A justified secondary maximum and its protected repair

This section introduces a new **proved selection**, not a condition inferred
from the word “appointed”. Fix nominee `A` and any genuine eligible maximum
source. Choose one of its two ordinary funded peers, called `B`. Genericity at
the fixed selected marker implies `v_B(X_B)>f_B`.

The family of all eligible allocations with own cash exactly `eta_A` at `A`
is finite and nonempty. Within it maximize the own cash of this same actual
recipient `B`; call the attained value `beta_B`. It satisfies
`beta_B>=v_B(X_B)>f_B`. Every eligible allocation has `h` assigned bare to a row
different from `A` (the original attained-source argument, Pro003 Section 6).
Consequently a board attaining `beta_B` cannot put `h` at `B`: the bare receipt
would have value exactly `f_B`. Thus `B` is an actual ordinary continuer on every
board attaining this secondary maximum.

Now maximize the remaining own utilities lexicographically in that finite
fibre. The resulting allocation is Pareto terminal among all EFX partial
allocations. Indeed, a Pareto improvement preserves the other three rows'
funding; giving `h` to or funding `A` would make all four funded. Thus the
improvement remains eligible, designated maximality keeps `A` at `eta_A`, and
secondary maximality keeps `B` at `beta_B`. A strict increase at either of the
two remaining rows then contradicts the last lexicographic choices. The
original terminal-source/no-two-free theorem therefore applies to this
selected board, giving exactly one ordinary free good. This is the same
original-price source gate described in Pro003 Section 6, lines279–281; it
requires terminality and the strict native bound, not a particular numerical
sum-maximizing tie breaker.

Consider three disjoint internally literal EFX ordinary rooms including this
same `A` and `B`. Suppose their actual prices satisfy

- `v_A(Y_A)>=eta_A`;
- `v_B(Y_B)>beta_B`;
- the third ordinary owner really funds its room;
- every literal head of `Y_B` has value at most `f_i` at **each** actual row `i`.

Run the maximum-head bare repair. The ordinary room of `B` cannot be displaced:
a rejecting bare holder selects a head strictly above its own floor, while
every head of the unchanged `B` room is at most that floor. Until `A` is
possibly displaced, both `A` and `B` keep their physical rooms. The third
ordinary owner continues to fund. If `A` is displaced, it receives `h` and all
four recipients are funded; Section 1 completes the contradiction. Otherwise
the finite repair terminates in an eligible allocation keeping both rooms.
Its nominated cash is at least `eta_A`; if strictly larger, it violates the
first maximum, and if equal, the cash at `B` violates `beta_B`. Both outcomes
contradict the original maxima.

For a two-good room at `B`, its heads are ordinary singletons, so the last
bullet follows automatically from the common strict-favourite premise. For a
wider room the atlas includes every actual head/floor comparison explicitly.

A canonical source inventory may interchange the two ordinary continuing
owners only if it records where the distinguished secondary maximizer goes.
The implementation uses the same canonical board and two possibilities,
`ordinary_lex1` and `ordinary_lex2`. A source orbit not already excluded without
secondary maximality requires a checked proof for **both** possible peer
labels before it is removed from the universal source inventory.

### 4.1 Only the two other rows need the secondary packet caps

The head cap in Section4 can be weakened: it suffices to check each literal
head of `Y_B` at each actual row **outside `{A,B}`**. Before `A` is displaced,
the current bare holder is one of precisely those two rows, because `A` and
`B` still hold their ordinary packets. Its capped tastes cannot choose a
rejecting head from `B`, so `B` stays protected inductively. If `A` is displaced,
all four already fund and the funded repair closes; preserving `B` thereafter
is unnecessary. Therefore no cap at `B` itself is needed. A cap at `A` is
unnecessary as well (and, with the frozen actual `A:R` search subfamily,
internal EFX already gives every `B`-head value at `A` at most `eta_A<f_A`).

The first, stronger-cap atlases use record names `ordinary_lex1` and
`ordinary_lex2`. The weakened-cap versions are explicitly distinguished as
`ordinary_lex_outer1` and `ordinary_lex_outer2`. Both are valid exclusions;
the independent physical-clause auditor reconstructs the different observer
lists literally, so an old atlas is not silently reinterpreted.

## 5. Two elementary consequences of choosing a terminal source

Even without a distinguished secondary peer, the original finite η fibre
admits a Pareto-terminal maximizer: maximize the sum of own utilities there,
as in Pro003 Section6. Any EFX Pareto improvement remains eligible at η or
creates a forbidden four-funded allocation; hence the selected sum cannot
increase. The original no-two-free source theorem then gives a one-free board.
This is a justified choice of a witness on the original prices, not an extra
condition on every initially appointed witness.

First, if any ordinary source room at its actual owner `i` is the exact pair
`{u,v}`, both its atoms are strictly more valuable to `i` than the actual spare
`g`. If, for instance, `v_i(g)>v_i(u)`, replace `u` by `g` in that room, releasing
`u`. The owner strictly improves. Every foreign head of the new pair is an
ordinary singleton, which every funded observer buys and the nominee buys
from its strict native η bound. All unchanged-room guards persist. This is
an actual EFX Pareto improvement, impossible. Equality is excluded by original
subset genericity.

Second, the directed graph of strict preferences for other **whole source
rooms** is acyclic. A directed cycle would rotate those same physical rooms
among its actual participants; each participant would strictly improve. Every
observer's own cash weakly increases and the multiset of rival room heads is
unchanged, so every literal EFX inequality remains true. Funding of the other
three rows persists; if the nominee receives `h` or funds, all four fund, and
otherwise one has an eligible Pareto improvement of the selected source.
Either outcome is forbidden. Because different actual source rooms are
different physical subsets, original genericity makes all these whole-room
comparisons unequal. For each directed cycle there is therefore at least one
strict reverse comparison. The four-row implementation enumerates all20
simple directed cycles (6 of length2, 8 of length3, 6 of length4).

The `terminal_source` option adds precisely these pair/spare rank inequalities
and cycle clauses. It is separate in the stored metadata and reconstructed by
the independent source-premise auditor. It does not alter any original price,
physical room, or literal source deletion. When lexicographic secondary
maxima are also used, their selected source is terminal by Section4, so the
same consequences apply to it.

### 5.1 The actual spare lies below every owner's own literal head

The pair-rank consequence extends to every ordinary source room `X_i`:
`v_i(g)<v_i(X_i\{x})` for every actual `x` in that room. Otherwise original
subset genericity gives the strict reverse inequality, and replacing the
whole room by the exact physical pair `{x,g}` strictly improves its actual
owner. Every foreign head of that new pair is an ordinary singleton, bought
from every other actual source receipt. The improved owner retains all its
old foreign guards. Releasing the old other room goods produces an EFX
Pareto improvement, which contradicts the selected terminal source. This
argument claims no funding for a pool or a padded room.

The implemented terminal-source gate uses this stronger literal-head version
for all three ordinary owners (eight own-head/spare inequalities), together
with the20 whole-room cycle clauses. On an exact pair it is exactly the two
atom/spare inequalities proved above. No terminal-source certificate was
produced under the earlier pair-only code; stored gate reconstruction uses
the literal-head version explicitly.
