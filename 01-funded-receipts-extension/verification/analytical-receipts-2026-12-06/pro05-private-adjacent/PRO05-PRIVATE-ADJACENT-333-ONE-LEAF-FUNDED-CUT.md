# Worksheet 5: actual both-funded cut in the one-leaf centre-complement source

Use the original one-leaf protected (3/3/3) source
[
 W=p+x+z,\qquad F=y+U,\qquad J=V,\qquad |U|=2,\ |V|=3
]
of the [two-nomination dispatch](PRO05-PRIVATE-ADJACENT-TWO-NOMINATION-DISPATCH.md) (the only input needed here is the displayed one-leaf source).
Only px pays A and only py pays B; pairless C funds
the two actual banks F,J at original prices. The
badness assumptions exclude complete literal EFX
and true four-funded literal EFX partials. This
argument does not need the extra old bank-head
inequalities. All rooms and price comparisons are
physical and funding means weak comparison with h.

## A balanced identical-C cut of the seven other goods

Keep the physical paid pair (P=px) provisionally
outside the cut. In the actual pool (M=F\cup J+z)
of seven other goods choose a 3/4 cut maximising its
lesser C-value. There is a cut with both receipts
C-funded, namely F versus (J+z); thus both rooms
of the chosen cut fund C too. Denote the actual trio
by T and quartet by S.

The chosen cut is C-EFX whichever room C receives.
If a richer trio is envied after deletion, its head
is an ordinary pair below (f_C), but the other
room funds, so this is impossible. If the richer
quartet loses its C-cheapest atom g and still exceeds
the poorer trio, transfer g to the trio. Both new
room values strictly exceed the previously smaller
one, the widths remain 3/4, and both are still
C-funded. This contradicts the choice of cut.
All literal deletions are therefore paid at C.

## Actual head ceilings from the native-pair stocks

For either (j=B,D), every quartet head is cold
at j: if it funded j, retain (A:P,C:T), give the
true head to j, and the remaining row bare h.
Both trios omit p, so all their pairheads are
globally cold, and the other heads are empty or
singletons. This is a true four-funded partial.
The same reasoning is independent of which cut
room C later receives.

For A, an exact sufficient licence to buy the
quartet's heads from its real P is one of these:

1. The actual y lies in S. If an S-head omits y,
   give it to A, retain (B:py,C:T,D:h): if the
   head funded A this is a true stock. If it contains
   y, replace that y with native x, dearer at A.
   The new trio is disjoint from (B:py,C:T,D:h)
   and its pairheads are globally cold. It cannot
   fund either. Both arguments bound the original
   actual S-head below (f_A\le A(P)).
2. The actual y lies in T, and for each physical
   (q\in S), the actual replacement (T-y+q)
   still funds C. Compare (A:S-q,B:py,C:T-y+q,D:h):
   if A funds its displayed head, it is a true
   stock. Thus all original quartet heads are cold
   at A. In particular this licence holds if y
   is C-cheapest among the seven pool goods.

In the second licence it is enough to confirm the
test for each actual offending head; it is not legal
to declare the changed C room funded merely by
reassigning its owner or by changing the marker.
All pairheads of T are cold already, because T
omits p.

## Actual chooser and crossed-pair exits

Suppose A's quartet licence holds. If a chooser
(b\in\{B,D\}) can buy singleton heads p,x from
its preferred whole cut room, give b that room,
the other cut room to C, give the real P to A, and
give h bare to the other of B,D. At the chooser,
the preferred whole certainly buys all heads of
the other cut room. C's choices are both internally
C-EFX, funded, and so cover singleton heads at A;
A and the new bare row have the proved head
ceilings. This is complete. It suffices that the
chooser's greatest pool atom pays both p,x, or
that its whole pool value is at least twice the
greater of those singleton values.

If both B and D fail this chooser test but A can
buy p,x from its own preferred whole cut room,
give (B:px), give A its preferred cut room,
give the other to C, and D bare h. This is a
**crossed, deficient pair** at B, not a purported
new B payer. B's failure as chooser says that
both cut wholes cost strictly less than its p
singleton (native p is dearer than outsider x
at B). Thus B's actual (px) receipt covers both
whole cut rooms, let alone all their heads. A's
chooser receipt pays the actual singleton heads
p,x, C is unchanged, and D's quartet ceiling
above still applies. This completes and does not
need the sufficient A quartet licence.

Consequently, whenever the indicated A quartet
licence holds, either some genuine outsider among
A,B,D can buy the singleton heads p,x from one
of the two precise cut rooms and there is a
complete exit, or **all three** strictly fail
that actual chooser test. The latter forces
[
 i(M)<2\max\{i(p),i(x)\}\qquad(i=A,B,D)
]
but it does not yield a contradiction here.
When y is in T and some actual omitted quartet
atom does not buy its C replacement, the A-head
debt is also genuinely open. No entire one-leaf
terminal is claimed, and no Lean or solver is used.
