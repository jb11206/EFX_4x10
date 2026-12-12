# Worksheet 95 — saved source frontier and exact tier status

> Intermediate result. Statements about open cases refer to this step only. See the [assembled proof](PROOF.md) and [final audit](FINAL-AUDIT.md).

**Status: the 230-record necessary support reduction is proved and
independently reproduced. The later 141-record source refinement is a
saved diagnostic, pending an independent implementation audit. Neither
number is a count of feasible prices or a whole-leaf closure.**

The newer hand proofs materially strengthen each actual source. This
file distinguishes those proved physical facts from the exact program
that currently attempts to use them. The 230-record theorem remains
available even if any later diagnostic filter needs repair.

## 1. Audited baseline and cofunded continuation

Read `FINITE-SOURCE-SCREEN.md` for the complete baseline source licence.
It uses the verified original no-individual-K4 dependency, the actual
count twelve, exact minimum physical cover three, and source lemmas
whose hypotheses do not import a different worksheet's edge count.
The individual cap ten is not an input.

| Stage | Necessary supports | Verification status |
|---|---:|---|
| All signed threshold-book orbits at the original graph inlet | 4,563 | Independent creation-sequence and clique/prefix constructions agree |
| Inherited physical source terminals and whole width-(2,2,4) exit | 503 | Both oriented source lists agree independently for every one of the 4,563 records |
| Whole cofunded width-(3,2,3) exit | 230 | Hand proof audited; separate physical-set and integer-mask filters agree on every retained source list |

The 230-record theorem removes only a source whose **actual old pair**
at the other active row is also paid in the designated book. It does
not replace an arbitrary paid pair by that actual bank. Its saved exact
output is `workings/finite-source-screen/after-cofunded-survivors.json.gz.b64`.
There are 1,166 width-(2,3,3) and 1,852 noncofunded width-(3,2,3)
source slots at the A nominee, and respectively 193 and 841 at the B
nominee. All 230 graph records happen to have at most ten edges in
each personal book; that is an output, not a cap-ten assumption.

Each of these 230 signed records has a triangle in **both** personal
books. This is a finite property of the saved residual, not an assumption
that both original active rows must always pay triangles. It licenses
using triangle-nominee hand reductions at either orientation within
this residual, once the additional computation is checked.

## 2. New actual-source restrictions supplied by audited hand proofs

Choose the actual source before width dispatch: first maximize the
sum of the two inactive utilities, then maximize the other active
utility, with the physical attained designated packet fixed. The choice
is finite and peer Pareto maximal. It is made separately for each
nominee; the two sources need not have the same continuing inactive
owner, spare, rooms, or veto head.

### Width (3,2,3)

The intermediate-bank theorem excludes `eta<D(P)<f_D` at a triangle
nominee; the whole cofunded theorem already excludes `D(P)>=f_D`.
Consequently the remaining actual old active pair satisfies `D(P)<=eta`.
Use the precise cold-bank source

`D:R, A:P={p,b}, C:Q, B:h; spare z`, with `S=R+z`.

`WIDTH-323-COLD-BANK.md` supplies the following source restrictions:

* Both `S` and `Q` are globally pairquiet.
* The old bank `P` buys every actual triple-head of `S` at `A`.
  The bare inactive row funds no such head. Hence the append obstruction
  is an actual strict veto `T subset S` at the continuing inactive row
  `C`; an active-veto alternative is no longer needed.
* The actual cheap bank endpoint `b` is isolated at `D` and has
  precisely one neighbour at `A`, its actual partner `p`.
* The actual spare `z` has no global neighbour other than possibly `p`.
* Every common paid edge of the two active books contains `p`, by
  the actual quartet argument independently recorded in
  `COLD-BANK-SHARED-CROSS.md`.

The diagnostic tests **existence** of suitable physical bank and spare
choices; it does not demand that all abstract representatives satisfy
the real source ranks. It also retains every candidate strict inactive
triple veto that escapes the inherited two-paid-pair terminals. The
actual veto is among those candidates.

### Width (2,3,3)

Write the actual source slot `[S,Q,P]`, where `S=R+z` has size three.
The new source choice and mixed-veto lemma supply

`D(z)<=min_R D`, `A(z)<=min_P A`,

`D(Q)<=eta=D(R)`, `A(Q)<A(P)`,

and the original bound `D(J)<=eta` for every triple `J subset P+z`.
The actual maximum A-pair `e subset S` satisfies `A(e)>A(P)`.
An actual strict inactive veto `H subset P+z` funds the same continuer
as `Q`; it is either `P` or mixed. The whole `H=P` branch is now
excluded for a triangle nominee by `WIDTH-233-CONTINUATION.md`.

For a mixed `H=P-p+z`, the true disjoint paid bank is

`E=e` if `z not in e`, and `E=e-z+p` otherwise.

It satisfies `A(E)>=A(e)>A(P)>=A(H)` and buys the actual old `Q`
heads. Thus a D-paid pair disjoint from either `E union H` or
`E union Q` would give a literal four-funded partial. A separate
retained-trio test can use any disjoint paid pairs only when it also
checks the other active payer's real head budget, either directly or
against the actual old basis `P`.

The diagnostic enumerates **every possible** physical spare `z`,
maximum-pair candidate `e`, and mixed veto `H`, and retains the slot
if some marking escapes all its sufficient tests. It uses only strict
personal-degree comparisons, actual paid/cold pair signs, cancellation
of common goods, and the original source inequalities above. Equal
degrees never stand for equal prices. A failed comparison means unknown.

## 3. Historical diagnostic and its limits

This section describes exploratory calculations, not a replay route.
Their scripts and logs are not included. The [final proof](PROOF.md)
uses the proved 230-record residual, not either diagnostic tier.

The first diagnostic recomputes the original source
screen on the 230 signed records, adds the cold-bank restrictions above,
and leaves width-(2,3,3) otherwise at the inherited coarse screen.
It presently outputs **217** joint support records. Their source-slot
counts are:

| Orientation | Width (2,3,3) | Cold-bank width (3,2,3) |
|---|---:|---:|
| A-designated | 1,088 | 718 |
| B-designated | 186 | 586 |

The second diagnostic then enumerates the real
width-(2,3,3) markings and applies the stated strict-rank and actual-bank
restrictions, including the proved `H=P` exit. Its `rank` mode outputs
**141** joint records:

| Orientation | Mixed width-(2,3,3) slots | Their surviving `(z,e,H,E)` markings | Cold-bank width-(3,2,3) slots |
|---|---:|---:|---:|
| A-designated | 24 | 96 | 678 |
| B-designated | 0 | 0 | 510 |

The optional `quartet` mode tries further sufficient exact-head exits
and gives the same support count. Counts alone cannot replace the
exact source lists and markings.

Of the 96 remaining mixed markings, 12 have the new bank `E` paid at
the designated row and 84 have it cold there. Every one of the 24 slots
has at least one cold-E marking. Thus removing paid-E markings alone
does not lower this diagnostic support count. The subsequently completed
Section 9 of `MIXED-COFUNDED-QUIET.md`, together with the strict-pair
two-cover argument, now excludes those 12 paid-E markings. The earlier
diagnostic retained them. The original support count of 141 would be
unchanged by deleting them.
The remaining markings still need their actual prices and every full
hand-source hypothesis, rather than only the displayed graph signs.

**The 217/141 numerical tiers have not been independently implemented.**
Their mathematical filter licences have been reviewed, but that is not
a second source-list implementation. Neither tier is promoted to the
proved 230-record theorem. In
particular, no claim of feasible prices, a counterexample, or whole-case
closure is inferred from a surviving diagram.

## 4. What an independent diagnostic check would require

For an independently checked finite reduction, first implement the
minimal `rank` tier separately, preferably with integer vertex masks,
and compare **both full oriented marked source lists**, not only the
number 141. Preserve the existential choices of the real spare and
real inactive veto. There is no need to use the optional quartet tier
unless it resolves an actual remaining difference or removes a source.

Alternatively, continue the hand proof at either actual source frontier:
the cold-bank width-(3,2,3) inlet, or the remaining quiet mixed
width-(2,3,3) regime with its actual new bank E cold at D. New complete
or four-funded recuts must carry
their real bank budgets and every literal deletion. The continuation
proofs, rather than a graph-support label alone, specify which physical
owner and head inequalities are available.
