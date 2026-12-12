# Pro074: elementary exhaustion of the matching-two physical graphs

## Statement

Let E be a simple graph on the nine **actual ordinary goods**. Suppose E
has exactly nine edges, contains a triangle, has matching number two, and
has minimum vertex-cover size three. Then E has one of the following four
physical shapes, up to a permutation of all nine real labels:

| Shape | Nonisolated graph | Actual isolated goods |
|---|---|---:|
| graph0 | a triangle and a six-edge star whose centre meets one triangle vertex | 0 |
| graph92 | a triangle and a six-edge star whose centre meets two triangle vertices | 1 |
| graph137 | a triangle and a six-edge star whose centre meets all three triangle vertices | 2 |
| graph145 | K5 with one edge deleted | 4 |

In each of the first three descriptions the star centre is outside the
displayed triangle; the remaining star edges go to distinct private leaves.
Thus those shapes have respectively five, four, and three private leaves.
The table classifies physical edge sets only. It asserts no price witness,
sole author, shared source, or restriction on actual cosponsors.

## 1. Fix the given actual triangle

Fix a triangle T on three actual goods. Let J be the other six ordinary
goods and let H be the graph induced by E on J. H cannot have two disjoint
edges: they and any edge of T would be a three-edge matching in E.

A graph in which every two edges intersect is empty, a single edge, a star,
or a triangle. For completeness, if it has two different edges xy and xz,
every edge avoiding x must be yz. If yz occurs, a further edge xw with a
new label w is disjoint from yz, and any edge avoiding x besides yz fails
to meet xy or xz. The graph is therefore that triangle. If yz does not
occur, every edge meets x and the graph is a star.

We now exhaust all possibilities for the actual graph H. No isolated good
is removed from the nine-good ground set.

## 2. H cannot be a triangle

Suppose H is a triangle on three of J. Any edge tz from T to J, whether z
is on that outside triangle or is one of its isolated goods, is disjoint
from an edge of the outside triangle avoiding z and from the edge joining
the two other T vertices. Those three edges form a matching of size three.
Thus there are no edges between T and J. E then consists of just the two
triangles and has six edges, contrary to its exact nine-edge count.

## 3. H is a star with at least two edges

Let d be its centre, and let k be its number of private leaves. Any edge
tz with t in T and z in J other than d can be combined with a star edge
whose leaf is different from z and the opposite side of T. This again
gives a three-edge matching. Therefore all edges from T to J meet d.

Write t for the number of neighbours of d in T. Every edge of E is now
either one of the three triangle sides or one of the k+t edges incident
to d. Exact nine gives k+t=6. There are only five available private labels
besides d in J, and at most three triangle neighbours, so

    (t,k) is (1,5), (2,4), or (3,3).

These are exactly graph0, graph92, and graph137. The unused labels in J
are, respectively, zero, one, or two actual isolated ordinary goods.

## 4. H is a single edge

Let its endpoints be d and e. An edge from T to any of the other four
labels of J, together with de and the opposite side of T, would be a
three-edge matching. Hence every edge of E lies on the five labels
T union {d,e}. A simple graph on five vertices has ten possible edges;
exactly nine are present here. The graph is K5 with one edge deleted,
and the other four actual goods are isolated. This is graph145.

## 5. H is empty

For each vertex a of T, let N_a be its set of neighbours in J. Every N_a
is nonempty. If one were empty, the other two vertices of T would meet
all triangle edges and all edges to J, giving a two-good cover of E.

The three sets N_a cannot have distinct representatives: three such
representatives would give three disjoint T-to-J edges. For three nonempty
sets, failure of distinct representatives has exactly two possible forms:
their total union has size at most two, or some pair has union of size one.
A direct proof of this small set statement is given below.

If the total union has size at most two, all edges lie on at most five
actual vertices. Exact nine forces five vertices and all but one of the
ten possible edges, giving graph145 with its four real isolates.

Otherwise two vertices b,c of T have the same sole outside neighbour d.
Let a be the third triangle vertex. The triangle contributes three edges,
and bd,cd contribute two more. The exact nine-edge count forces a to have
exactly four distinct outside neighbours.

If a is adjacent to d, the four goods a,b,c,d induce K4. The other three
outside neighbours are private leaves of a, and the two unused labels are
isolated. This is graph137.

If a is not adjacent to d, the four goods a,b,c,d induce the diamond with
missing edge ad. The four outside neighbours of a are private leaves,
and the unused ninth label is isolated. Equivalently, {b,c,d} is the
triangle and a is a six-edge star centre adjacent to b,c and its four
private leaves. This is graph92.

### The three-set statement, without an external matching theorem

Suppose three nonempty sets A,B,C have total union of size at least three,
and every two of them have union of size at least two. Choose distinct
x in A and y in B, which is possible by the latter condition. If C has a
label outside {x,y}, the three representatives have been found.

Otherwise C is a nonempty subset of {x,y}. If it contains both, a third
label z in the total union belongs to A or B. Assign z to that set, its
original x or y to C, and the other original representative to the other
set. These three choices are distinct.

If C={x}, then either A has a label z outside {x,y}, immediately giving
representatives z,y,x, or every third label is in B. In the latter case
A must contain y, since A union C has at least two labels. Representatives
y,z,x work. The case C={y} is symmetric. Thus distinct representatives
always exist under the stated two lower bounds, proving the contrapositive
used above.

## 6. Exhaustion and scope

Sections 2--5 exhaust every possible outside graph H, so the four physical
shapes in the table exhaust the original matching-two branch. This proof
uses only the given physical triangle, nine real ordinary goods, exact nine
physical edges, matching number two, and the absence of a two-good cover.
It uses no graph catalogue, signed-book enumeration, valuation normalization,
Tutte--Berge theorem, or contraction of an isolated good.

In the original Pro074 argument every physical permutation is accompanied
by the same permutation of all forty original price entries and all actual
packets. Each physical edge retains its full actual sponsor set. The four
whole-shape price theorems therefore apply precisely after this exhaustive
hand split; no additional author or source condition is created here.
