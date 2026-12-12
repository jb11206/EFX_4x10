# Worksheet 5: reverse append eliminates every actual failed cut

This is a hand proof for the complete failed-cut alternative
of `PRO05-PRIVATE-ADJACENT-TWO-NOMINATION-DISPATCH.md`.
It works for **one** actual nomination, with no second
price or role comparison. Thus it subsumes the narrower
two-cut/distinct-author elimination without using it.

The original only paid pairs are P=px at A and Q=py at B,
and C,D fund none. The genuine A-nominated old partial is
```
A:X (three)   B:Q (two)   C:T (three)   D:h
real spare s,   S=X+s.
```
All prices are the original prices. The exact designation has
(A(X)>A(p)). Moreover s is an actual A-cheapest atom of
the physical S: any higher-valued replacement trio of S
would improve the real A receipt, still paying all its old
rival heads, and all its new pairheads omit p and are cold at
the three funded peers. This is the old maximum argument,
not a new marked profile.

C has the original genuine veto head (W=S-g) with
(C(W)>C(T)\ge f_C). The cut used in the dispatch is:
```
one transfer: W | T+g;
two transfers: W+t | T+g−t, after moving the actual least t
              from the quartet T+g when it rejected W.
```
These are disjoint cuts of the real seven ordinary goods
outside Q. Assume that **all actual chooser tests fail**.
At A the two whole cut receipts are both strictly below
A(p), because A's native p is dearer than outsider y.
At B and D both cut receipts are below their respective
larger singleton price of p and y. No other comparison
on who would choose a room is used.

## Every actual tripod in the seven-good pool is cold at B,D

Fix (i=B) or D. If a physical tripod `a+b+c` in the
pool funded i, some two of its actual atoms, say a,b,
would lie in one cut room. The other atom c is neither
p nor y. At B only py is a paid pair, and D is pairless,
so both pairs p+c,y+c cost strictly below (f_i).
Subtract c from the hypothesised tripod receipt:
```
i(a+b+c) ≥ f_i > i(p+c), i(y+c)
⇒ i(a+b) > max(i(p), i(y)).
```
Its containing physical room is at least this expensive,
contrary to that row's actual failed chooser test on
both whole rooms. Thus all these tripods are cold at B,D.

## A pays the original T plus the true spare

With one transfer, (A(g)\ge A(s)), because s is
A-cheapest in S. Therefore
(A(T+s)\le A(T+g)<A(p)<A(X)).

With two transfers, W+t contains W. The real g cannot
be s, because then W=X, contradicting failed chooser
at A. Thus g was allocated in the old X and
```
A(W+t)=A(X)−A(g)+A(s)+A(t) < A(p) < A(X).
```
Hence (A(s)+A(t)<A(g)), and now
```
A(T+s)=A(T+g−t)−A(g)+A(s)+A(t)
      < A(T+g−t) < A(p) < A(X).
```
This uses the real free s and the real transferred t;
neither is identified with a synthetic reserve.

## Complete board

Use the genuine original-price reverse append
```
A:X    B:Q    C:T+s    D:h.
```
The four actual rooms are disjoint and complete.
A pays all new C-heads even from the C-room whole
bound and keeps its other old literal comparisons.
B from its true Q and D from bare h both buy every
C-head by the tripod lemma; A's heads are ordinary
pairs outside Q and are cold at both those rows.
D also buys the singleton heads of B's Q from its
real common favourite. C really funds from T and
pays all ordinary pair and singleton rival heads.
No funding of the old deficient receipt X is
needed. This is complete literal EFX, contradiction.

The result eliminates **every** failed cut constructed
by the two-nomination dispatch, with either leaf
placement, either transfer count and either actual
pairless author. No Lean or solver is used.
