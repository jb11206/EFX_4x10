# Exact terminal replay for the no-three-cover triangle chart

Run `python3 check.py` in this directory. The checker uses only
Python's standard library, integer vectors, and literal physical
owner words. It does not import a solver. The expected lines are

```text
1 12 337 401
2 15 390 462
3 16 395 508
```

The columns are the actual anonymous leaf count in W's old room,
the number of tested complete/three-stock words, exact nonnegative
integer Farkas cancellations, and RUP derivation lines. There are
43, 1122, and 1371 in the last three columns respectively. This
is not ordinary Lean.

## Mathematical statement checked

Four actual rows A,W,C,D; ten physical goods a,b,x,y,z,
four anonymous labels l0,l1,l2,l3 and the common favourite h.
They have nonnegative additive valuations. The following actual
normalised inlets are assumed, rather than asserted for arbitrary
preferences: each ordinary atom is strictly positive and below
its own h; the designated actual deficit has a strict comparison
at A, and genuine funded old K at W. The pair row books are:

- A's exact paid physical book is all eight a-spokes plus x+b,x+z.
- W's book is precisely the seven non-a b-spokes, x+y,y+z, and
  optional a+b.
- C pays exactly a+z and a+b.
- D pays b+y, optionally a+b, and nothing else.

Paid means strictly above the actual own h; all unspecified signs
are weakly cold. At A the actual top ordinary atoms are a,x in
that order, at W they are b,y, and at C they are a,b.
C(b)>C(z). All three single-tag tails U_t={t,l0,l1,l2,l3},
for t=x,y,z, are cold in all rows. The scalar residual guards are
A(a)>A(U_x), W(b)>W(U_y), C(a)>C(U_z), D(b)>D(U_y).

Only the actual witness scope `W:K=b+M` is tested here, with
1<=|M|<=3 and M a subset of the four anonymous labels. The actual
old continuing C room is a+z and D holds bare h. U is the physical
complement of those rooms amongst ordinary labels. A's old
deficient receipt is U minus exactly one actual free label.
Every literal old head guard is required. A's old receipt pays
the physical a-head of C:a+z. If the free label were x or y,
its old receipt would be contained in one weak label plus the
anonymous leaves, and A(x)>=A(y) and A(a)>A(U_x) would make
that impossible. Thus the free label is anonymous. For each
k=1,2,3, relabel W's k anonymous leaves as the first k labels
and the actual free leaf as l[k]; no order of anonymous prices
at any row is imposed. These three labelled charts exhaust this
entrance up to a common physical rename.

The previous hand reduction also allowed W:xy+anonymous
subset. It does not enter the replay: then the pool is b plus
some anonymous leaves, and the old A receipt costs at most
A(b+L)<=A(x+L)<A(a), contrary to the actual literal head guard
against C:a+z.

The conclusion of the three-chart replay is that there is either
a complete literal EFX word or three mutually literal EFX funded
ordinary rooms at their actual owners. The latter is the genuine
ordinary three-stock input of the common-marker guard lift,
which yields a four-funded partial. Thus either outcome
contradicts the stated genuine bad-profile assumptions.

## What the checker validates

For each chart, it reconstructs the whole literal input as
integer forms on the 40 actual singleton-price coordinates.
The sign convention is: positive literal f means f>=0; negative
literal means f<0. For a physical tested word the blocking clause
lists every actual strict failed head or funding comparison.
For a full word all goods must be assigned disjointly and all
four rows are checked. For a three-stock word its three actual
ordinary rooms must be disjoint and truly funded, and their
literal mutual heads are checked; the missing row is not
silently required to afford these heads. Its h placeholder
merely identifies the omitted row for the physical index.

Each Farkas step consists of a list of asserted signs and
positive integer weights. The checker verifies a strict term
occurs and every coordinate of the signed weighted sum is
zero. Those simultaneous signs are impossible. The added
clause negates them. The complete Boolean derivation is then
checked by reverse unit propagation using explicitly listed
hints, reaching the empty clause. No floating-point comparison,
arithmetic oracle, or solver result is trusted.

The checked terminal has the original narrow triangle
mathematical entrance described in
[eighteen-triangle-last-book-reduction.md](../../PRICES.md).
It is only one component of the no-three-cover hand/certificate
join. It does not on its own assert a global cap of seventeen,
exhaust three-cover eighteen-key graphs, or prove unrestricted
four-agent ten-good EFX.
