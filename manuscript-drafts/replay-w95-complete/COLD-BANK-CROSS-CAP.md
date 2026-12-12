# Worksheet 95 — at most five cross edges in the cold-bank source

**Status: proved original-source graph reduction.** In the remaining
cold-bank width-(3,2,3) source of a triangle-paying nominee, the actual
physical paid union has at most five edges avoiding the actual bank
partner p. Consequently its degree at p is at least seven. This hand
argument uses a separately appointed source for the other active row;
it never identifies the two sources' inactive owners or receipts.

## 1. Exact inlet and the other active row's maximum good

Use the source and all proved conclusions of
`WIDTH-323-COLD-BANK.md`:

`D:R, A:P={p,b}, C:Q, B:h; spare z`,

where `|R|=|Q|=3`, exactly D,A pay ordinary pairs, D pays a triangle,
and the full physical union has exactly twelve edges and minimum
cover three. The actual bank is paid at A and satisfies `D(P)<=eta`.
Deleting p leaves b,z isolated and leaves two edge-disjoint bipartite
threshold stars on the actual three-sets R,Q. The bank atom b is
isolated at D and has sole neighbour p at A.

At A, p is strictly dearer than **every other ordinary good except
possibly b**. Indeed,
for any x different from p,b, the actual pair p+b is paid and b+x
is cold, so

`A(p)+A(b)>=f_A>A(x)+A(b)`.

Let k be the number of paid union edges avoiding p and d the union
degree of p. Then `k+d=12`. Each actual off-p star has at most three
edges, so `k<=6`. Also `d<=8` gives `k>=4`, so A has at least one
off-p paid edge, say s+t. Since p is dearer than t, p+s is paid.
The pair b+s is cold; therefore `A(p)>A(b)` as well. Thus p really
is A's strictly dearest ordinary good. We now exclude `k=6`.

## 2. Equality forces one precise physical support form

Suppose `k=6`. Each active star has exactly three edges. Their centres
cannot lie on opposite sides, since the physical edge between the
centres would then belong to both full stars. They cannot have the
same centre, for then all three edges would be shared. Thus their
centres are different goods on the same side.

Call the D-centre x, the A-centre y, and the common opposite side
L, a physical triple. Write w for the third good on the centres'
side. The six off-p edges are precisely

`{x,l} paid at D, and {y,l} paid at A, for every l in L`.

Each is paid at only the displayed row. Every other edge avoiding
p is cold at both active rows. The inactive rows pay no pairs.

Because p is A-dearer than y and every l in L, A pays p+y and
all three p-to-L pairs. It also pays its actual bank p+b. These
are five distinct p-spokes. Every D triangle must use p, since its
off-p graph is a star; therefore a D triangle on p,x,l forces the
additional paid spoke p+x. This sixth spoke is different from the
five just listed.

Now `d=12-k=6`, so these are **all** p-spokes. In particular w and
the true original spare z are globally isolated. The complete physical
union is the six off-p star edges and the six spokes

`p-x, p-y, p-L, p-b`.

All D edges meet p or x; D pays every x-to-L edge and p+x. At A,
the required edges are p-y, p-L, p-b and y-L; the already present
union spoke p-x could additionally be paid at A. Its authorship
is not determined by the union count. At D, b is isolated, x has
degree at least four, and
the spokes p-y and p-L may be present or absent as allowed by the
actual prices. The argument does not assign invented signs to those
optional D spokes.

## 3. Appoint a separate genuine source for A

The physical row A now pays each triangle p,y,l, with l in L.
Choose its own actual attained source, with the same licensed finite
secondary choice before width dispatch. Denote its actual inactive
continuer by K and its actual bare inactive holder by J. These names
are local to this second source and need not equal C,B above.

The already proved whole width-(2,2,4) exit leaves widths `(3,2,3)`
and `(2,3,3)`. The actual D-paid banks used below meet every A-paid
triangle, with the following precise source-case licences.

In width `(3,2,3)`, both the padded deficient room S_A and the actual
continuing triple T are A-independent. They partition the complement
of the old actual D-pair. A triangle cannot lie in the union of two
independent sets, so every A-triangle meets that actual old pair.

In width `(2,3,3)`, the padded deficient room S_A, the old D-triple V,
and the continuing triple T are all A-independent. Let e be the actual
strong D-pair veto inside S_A, and let t be the third S_A-good. An
A-triangle avoiding e would have one vertex in each of `{t}`, V and T.
In particular it would contain a paid pair `{t,v}`, with v in V.
The physical partial `A:{t,v},D:e,K:T,J:h` then four-funds: A's paid
pair improves the old deficit and retains every old T-head comparison;
D:e exceeds its actual old funded V and retains every old T-head
comparison too. All other new heads are ordinary singletons or the
empty head of h, and the inactive rows fund and buy pair-heads. The
packets are disjoint because `{t,v}` avoids both e and the retained T.
This contradiction proves that every A-triangle meets the actual e.

These are licences for the actual old bank or actual strict source
veto respectively, not conditions imposed on arbitrary paid pairs.

In the displayed support, a D-paid pair without p is x+l for some
l in L. Such a pair misses the A triangle p,y,l' whenever l' is
one of the two other members of L. Hence every actual bank contains
p. Its possible D-paid partners are x, y or a member of L. The
partners y and L give a pair also paid at A. The only possible
bank not cofunded by the newly designated A is therefore p+x,
and even it is cofunded if A pays that existing union spoke.

If A pays p+x, every possible actual bank is cofunded. A width-(3,2,3)
source then exits by the whole cofunded theorem. A width-(2,3,3)
source is impossible as well: its actual D-veto bank lies in its
A-independent padded deficient room and so cannot be cofunded at A.
Thus this case has already exited.

For the remaining argument assume that p+x is A-cold. Only now do
we conclude that x is isolated in A's book and that p+x is the sole
possible actual bank not cofunded by A.

## 4. The second source cannot have width (3,2,3)

If its old D-pair is cofunded at A, apply the proved whole cofunded
width-(3,2,3) exit. Otherwise the preceding section forces the old
pair to be p+x.

The newly designated row A pays a triangle, so the intermediate-bank
theorem also excludes an old-bank price strictly between its actual
maximum and its marker. The remaining bank lies in the cold-bank
inlet. That inlet requires one actual bank endpoint to be isolated
at the nominee A and to have degree exactly one at its old owner D.
The only candidate is x: p has nonzero A degree. But D pays p+x
and all three x-to-L pairs, so x has D degree at least four. This
is a contradiction.

This application uses A's own maximum and A's own selected source.
It does not compare the two nominees' maxima or transport a spare
rank from the original D source.

## 5. The second source cannot have width (2,3,3)

Write its actual partition as

`A:R_A, D:V, K:T, J:h; spare z_A`,

and put `S_A=R_A+z_A`. All three slots `S_A,T,V` have size three.
The usual append argument supplies a real D-paid strong pair
`e subset S_A`, exceeding D's actual old funded V and buying all
old T-heads. It is an actual bank of the preceding section.
The padded set S_A is A-independent, so e cannot be cofunded at A.
Consequently `e={p,x}`.

The only A-independent triple containing p,x is

`S_A={p,x,t}`, with `t in {z,w}`.

Let t' be the other globally isolated good. The remaining six goods
are y, the three members of L, b and t', partitioned into the actual
continuing triple T and the actual D-funded triple V. All pairs of
T are globally cold: they are A-cold by the old source, and D has
no edges outside p,x.

If y is outside T and `T!=L`, choose `l in L\T`. The partial word

`A:{p,y}, D:{x,l}, K:T, J:h`

is four-funded literal EFX. Both active pairs are paid and buy every
T pair-head because those heads are globally cold. Their own heads
are ordinary singletons. Both inactive rows fund and buy all ordinary
pair-heads; the bare marker has its empty deletion.

If y belongs to T, A-independence forbids every member of L from T.
Thus `T={y,b,t'}`. Choose two distinct `l_1,l_2 in L` and instead
use

`A:{p,l_1}, D:{x,l_2}, K:T, J:h`.

The same literal head check gives four funding. Therefore the only
remaining possibility is `T=L`, and then `V={y,b,t'}` genuinely
funds D at this second actual source.

In that last case consider the **complete** word

`A:{p,b,t}, D:{x,y,t'}, K:L, J:h`.

The new A-trio contains its actual paid pair p+b. The new D-trio
also funds: every x+l is D-paid while b+l is D-cold, so `D(x)>D(b)`;
replacing b by x strictly improves D's actual funded V=y+b+t'.
The actual K:L and J:h retain their funding.

Every foreign head of the new active trios is bought. At A, the
D-heads x+y, x+t' and y+t' are cold: x is isolated at A, and t'
is globally isolated. At D, the A-heads p+b, p+t and b+t are cold:
b is D-isolated and t is globally isolated. Both active rows buy
the old L-heads because L is globally pairquiet. Both inactive
funded rows buy all pair-heads. The bare marker's only head is empty.
The word has three disjoint ordinary trios and the bare favourite,
so it assigns all ten original goods and is complete literal EFX.

Every possible second-source width has exited. Therefore k=6 is
impossible. We have proved `k<=5` and hence `deg_union(p)>=7`. ∎

## 6. Scope

This is an analytical consequence of the exact count twelve, the
already proved original cold-bank inlet, and the existence of the
separately nominated original source for A. It uses no numerical
support catalogue, no source coincidence, no replacement prices,
and no individual cap-ten import. It does use the previous whole
width-(2,2,4), whole cofunded width-(3,2,3), and intermediate-bank
width-(3,2,3) exits. The original no-individual-K4 dependency enters
through the cold-bank inlet used for each nominee.

The cases with four or five off-p edges are not closed by this note.
