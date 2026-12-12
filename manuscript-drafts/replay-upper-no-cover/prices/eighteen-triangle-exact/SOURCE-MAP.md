# Assertion-by-assertion licence for the exact triangle replay

This map concerns the **actual last-gap prices in the reduced
triangle chart**, not arbitrary relowered inputs. The proof tape
uses forty original price coordinates `(row, physical label)`,
in row order A,W,C,D and label order a,b,x,y,z,l0,l1,l2,l3,h.
An atom value is not a supplied numerical valuation; every bill
is verified symbolically as an integer cancellation.

## Hand-to-certificate dependency chain

1. [Canonical exact-eighteen no-three-cover structure](../../PRICES.md):
   starting with no physical 3-vertex cover, derive actual
   reciprocal rich rows, or its triangle architecture. In the
   triangle, the reciprocal representatives are actually mixed,
   with one strong and one weak label per row and common third
   triangle mate z. Sparsely sponsorable keys are exactly
   bounded by a+x, a+z, b+y, b+z, ab.
2. [Triangle sparse-side and robust exits](../../PRICES.md):
   exclude other sparse menus. The only residual has C paying
   alternative a+z and strong cross ab, D paying opposite true
   native b+y, and no sparse a+x. Both sparse alternatives
   cannot coexist. Sparse rows cannot sponsor both native sides
   here. Thus C's exact book is {a+z,ab}; D's exact book is
   {b+y} with optional ab; neither optional marker was fixed.
3. [Last physical pair books and two real deficits](../../PRICES.md):
   derive the rest of the signs and quantitative assumptions
   below and reduce to A actually deficient, C actually at
   a+z, D actually bare h, W in one of two real rooms.
4. The W:xy+anonymous room is hand-impossible: its pool is
   b plus anonymous leaves. A's actual deficit sees the a-head
   deleting z from C:a+z. The pool is worth at most A(x+L)
   by A(x)>=A(b), and this is strictly smaller than A(a).
5. The terminal W:b+M room (nonempty anonymous M of size
   at most three) enters `check.py`. The actual free label
   is anonymous: removing x or y from A's pool would leave
   its old receipt worth at most A(x+L)<A(a), contrary to
   that same a-head guard. A single common physical leaf
   relabelling sends M to the first k positions and the
   actual free label to the next position. There is no
   imposed price equality or rank order among those leaves.

## Positive variables and pair signs in check.py

- The true positive subset-generic common-favourite chart gives
  0 < v_i(g) < v_i(h) for each ordinary atom. The actual
  ordinary W receipt is strictly funded: subset-generic prices
  distinguish that physical subset from the singleton h.
  A's actual receipt is strictly deficient by its entrance.
- `paid[0]` all eight a-spokes and x+b,x+z:
  the earlier reciprocal geometry gives actual A x+z and the
  sparse C a+z reserve rules out A:xy by literal rainbow.
  If A:x+b were cold, x+z versus x+b and x+y would give
  z>b,y at A; split a+z by giving z to A and a to C, freeze
  W:b+y, and apply the robust two-pair theorem. C's a covers
  b,y via C:a+z paid versus C:b+z,y+z unpaid. Thus in the
  remaining chart A:x+b is paid, so A:ab is paid by replacing
  x with top a. W cannot pay a+y (see next bullet), so the
  globally present a+y must be at A. This is all ten A keys;
  imposing any other paid A-pair would violate cap ten.
- `paid[1]` seven non-a b-spokes and x+y,y+z, optional ab:
  the global physical x+y belongs to W, not A or sparse.
  Replace y by W's higher b to get actual b+x; the native
  b+y, the five exterior b-spokes, that b+x, x+y and y+z
  give nine physical keys. W:a+y would imply W:ab and
  eleven total, so it is cold. All other cold keys follow
  from the actual top-two cover and the physical missing
  leaf spokes. The allowed W:ab sign remains unspecified.
- `paid[2]`, `paid[3]`: exact sparse menus in step 2 above.
  The optional D:ab sign remains unspecified.

## Actual marked atom orders and all single-tag bounds

- A's weak ordered pair a>=x>=other atoms is the actual
  reciprocal native; the strong a exceeds x from the full
  a-spokes versus absent x-spokes to anonymous leaves.
  Similarly W's actual native gives b>=y>=other atoms.
  The checker uses only their displayed weak orders.
- C(b)>C(z) is the residual after the robust split:
  if C(z)>=C(b), paid a+z versus cold a+y also gives
  C(z)>C(y); give z to C, a to its true rich partner A,
  and freeze W:b+y. Genuine sponsors A,C and W,D meet
  that theorem. Also C(a)>C(b) by the common-z comparison
  paid a+z versus unpaid b+z; C(b) dominates x,y and
  anonymous leaves by paid ab versus the corresponding
  cold a-spokes, and dominates z by the strict residual.
  Thus the weak C a>=b>=others used by the checker holds.
- U_x=x+L is cheap in **every** row. Otherwise select a
  globally inclusion-minimal paid physical subset of U_x.
  Its heads are all cold; after its actual sponsor is removed,
  the disjoint pairs a+z and b+y still have two distinct
  sponsors (A,C and W,D). Reserve them plus bare h for
  four funds. This is a true literal four-funded stock.
- U_y=y+L in **A** follows from U_x and A(y)<A(x).
  At actual W as issuer of a globally minimal paid subset,
  reserve C:ab,A:x+z. At actual sparse C or D as issuer,
  reserve A:a+x,W:b+z. All reserves and the target are
  physically disjoint with cheap actual heads. This proves
  U_y in all remaining rows. In choosing global minima A
  cannot issue U_y or one of its subsets.
- U_z=z+L in **A** follows from A(z)<=A(x); in **W** from
  W(z)<=W(y); in **D** from its same-b comparison paid b+y
  versus unpaid b+z; in **C** a globally minimal paid
  physical subset would combine with A:a+x,W:b+y and h.
- Strict marked scalar A(a)>A(U_x): on failure use the
  literal complete map A:U_x,C:a+z,D:b+y,W:h.
  A pays all rival atoms via the true top a; the three
  others pay the whole U_x by its universal cap.
- W(b)>W(U_y): otherwise W:U_y,C:a+z,A:b+x,D:h.
  W's dominating b is true top, and all pay U_y whole.
- C(a)>C(U_z): otherwise C:U_z,A:a+x,W:b+y,D:h.
  C's a is true top, and counterparts all pay U_z whole.
- D(b)>D(U_y): otherwise D:U_y,A:a+z,W:b+x,C:h.
  At D, b dominates a,x,z by the paid b+y versus
  unpayable a+y,x+y,z+y with common y. All pay U_y whole.
  Each contrary complete roster partitions all ten actual
  labels, uses the stated paid pairs, and has only atom
  deletions in those pair rooms.

## The actual witness, and why every word is an available exit

The original [one-free designated deficit](../../../replay-w3-complete/README.md)
is a literal EFX partial allocation at the genuine normalized
market, not a virtual receipt. For k=1,2,3 the checker rebuilds
K=b+first k anonymous labels, physical U=complement(K,a+z),
and the four actual old rooms (U minus actual free l[k], K,
a+z, bare h). It requires each deletion of a physical good
from each distinct rival actual room. It does not equate old
receipt with the enlarged pool.

Each `kind=0` blocker is the logical negation of an explicitly
listed complete physical EFX allocation. The checker requires
four disjoint rooms covering the full ten-label inventory
and tests all actual deletions at every rival row. Each
`kind=1` blocker negates three true funded pairwise EFX ordinary
rooms on the actual assigned inventory. The marker holder is
omitted from those comparisons; it is a missing row, not a
fabricated additional guard. The [true common-marker funded
gateway](../../../replay-w40-complete/hand/ORIGINAL-STOCK-GUARD.md)
licenses contradiction from such an ordinary three-stock via
the literal marker guard lift. The signs and quantitative
gates above are mathematical inputs to the tape; they are
not inferred merely because Z3 or CaDiCaL found a proof.
