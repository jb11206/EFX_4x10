# Worksheet 95 — complete exit for the mixed maximum-veto co-funded branch

**Status: complete hand closure of this appointed source branch.**
Choose the continuing inactive row's **most valuable actual head**
when dispatching its append veto. If that chosen head is mixed and
the corresponding new bank E is cofunded, the original Worksheet 95
source exits. The construction below closes both physical residuals
left in [MIXED-COFUNDED-QUIET.md](MIXED-COFUNDED-QUIET.md).

This head choice changes neither the original source allocation nor
any valuation or marker. A different branch, in which the maximum
head is the whole old active trio, remains assigned to its own
`H=P_old` proof. No source owner is identified across nominations.

## 1. Choosing the actual C-veto without an extra hypothesis

Start with the licensed selected width-(2,3,3) source in
[WIDTH-233-MIXED-CONTINUATION.md](WIDTH-233-MIXED-CONTINUATION.md).
Appending the real spare z to A's old triple P_old cannot complete.
The saved width proof says that the remaining obstruction is a
strict veto by the **actual continuing inactive row C** of a
three-good literal head of the actual four-set P_old+z.

Among those four physical heads, choose one of maximum C-value.
It is still a strict veto from C's actual Q budget. This is simply
a choice of witness to an already existing strict veto, with no
new source, inequality assumption, or changed marker.

If the chosen head is mixed, write

`P_old={p}+M`, `H=M+z`,

where M is a physical pair. Maximality among the four heads implies

`C(p)<=C(z)`.                                              (1.1)

Indeed deleting p gives at least the C-value obtained by deleting
z from the same four-set. Under the assumed cofunding of the actual
new bank, the original strong A-pair has form e={r,z}, the original
deficient room is R={r,u}, and the new bank is E={r,p}.

If A strictly vetoes some old-bank spare pair z+q from A(P_old),
[MIXED-COFUNDED-CONTINUATION.md](MIXED-COFUNDED-CONTINUATION.md)
already gives a physical two-cover, contrary to the worksheet's exact
minimum cover three. Thus assume the remaining old-bank pair guard

`A(z+q)<=A(P_old)` for every q in Q.

All deductions of MIXED-COFUNDED-QUIET then apply to these same
actual goods. In particular its Sections 2–7 supply:

* `C(u)<C(z)<=C(q)` for every q in Q, and `C(H)>C(Q)>=f_C`;
* `D(r)>=D(p)>D(u)>=D(z)`, with `eta=D(r+u)<f_D`;
* every pair in H+u or Q+u is globally cold, and every triple
  inside either four-set has D-value at most eta;
* all p-Q pairs and p+u are globally cold;
* an actual A-veto `X=z+N`, where N is a pair in Q, with
  `A(X)>A(P_old)>=f_A`; write `y=Q-N`;
* an actual m in M for which `D(y+m)>D(E)`;
* `A(z)>A(y)`, and `C(M+y)>=C(H)`.

The last strict D-veto is the necessary residual from the explicit
four-funded trial `D:E,A:X,C:M+y,B:h`; it is not an assumed price
pattern. If any earlier trial already exits, the present branch is
finished without reaching the construction below.

## 2. A funded pair and an actual complementary quartet

Set

`F={r,y}`, `W={p,u} union N`, `U'=M+y`.

The physical sets F,W,H partition all nine ordinary goods. Every
pair inside W is globally cold: p-Q and p+u were excluded in the
quiet proof, u-Q and internal Q pairs are cold in Q+u, and the two
inactive rows pay no pairs by definition.

The pair F funds D. For every m' in M, cold p+m' and paid r+p give
`D(m')<D(r)`. Thus the actual residual `D(y+m)>D(r+p)` implies

`D(y)>D(p)>D(u)`, and `D(r+y)>D(r+p)>=f_D`.                (2.1)

The quartet W funds A, with a strict improvement over its original
budget:

`A(W)=A(p)+A(u)+A(N)>A(P_old)+A(p)-A(z)+A(u)>A(P_old)`,

because the old spare rank gives `A(p)>=A(z)` and ordinary prices
are positive. Hence A:W buys the singleton heads of F and all
cold pair heads of H.

At C, both p and u are no dearer than **every** Q-good, by (1.1)
and the inherited inactive ranks. Consequently each actual
three-good head of W has C-value at most C(Q):

* N+p and N+u are bounded by Q by replacing its omitted y;
* p+u+n, for n in N, is bounded by Q by injecting the two cheaper
  atoms p,u into the two Q positions other than n.

Therefore C:H buys all W heads from its strict comparison
`C(H)>C(Q)`. It also buys F's singleton heads from funding.

## 3. D's only possible quartet-head failure has its own exit

The heads of W are N+u, N+p, and the two triples p+u+n, n in N.
D buys the first two from F:

`D(N+u)<=eta=D(r+u)<D(r+y)`

by the Q+u head bound and (2.1). Also `D(Q)<=eta` gives

`D(p+N)<=D(r)+D(p)+D(u)-D(y)<D(r)+D(y)`,

since `2D(y)>D(p)+D(u)` follows from `D(y)>D(p)>D(u)`.

Suppose one remaining actual head

`J={p,u,n}`, n in N,

strictly exceeds D(F). Then use the physical partial word

`D:J, A:e={r,z}, C:U'=M+y, B:{h}`.                        (3.1)

The rooms are disjoint; the other member of N is the sole ordinary
spare. All four receipts fund: D:J is above its funded F, A:e is
the actual original strong veto pair, C:U' is no worse than its
funded H, and B has h.

Every literal head is bought as follows. D buys the pair M because
`D(M+u)<=eta` implies `D(M)<=D(r)`, and buys every mixed U' head
y+m' because `D(m')<D(r)` and `D(J)>D(r+y)`. It buys A's singleton
heads from funding. A buys J's heads because they are pairs inside
the globally pairquiet W. It buys U' heads by replacing y with the
dearer z in the globally cold H pairs; the internal pair M is cold
too. C and B are inactive and funded, so they buy every new pair
head and every singleton head. The head of the bare h is empty.

Thus (3.1) is a literal four-funded partial, a forbidden exit. A
surviving source must therefore have D(F) buy **all four** actual
triple heads of W.

## 4. The complete recut and the bare-holder fallback

Now use

`D:F={r,y}, A:W={p,u} union N, C:H=M+z, B:{h}`.           (4.1)

The sizes are 2,4,3,1, and every original good is allocated exactly
once. D and A fund by Section 2; C and B fund from their actual
receipts. D buys W heads by Section 3 and H's cold pair heads from
funding. A buys F's singleton heads and H's cold pair heads from
its funded W. C buys every W head by Section 2 and F's singleton
heads from funding. B buys F's singleton heads and H's pair heads
by its marker and inactivity.

If B also buys every W head, (4.1) is complete literal EFX. If B
strictly vetoes an actual triple head J of W, use instead

`D:F, B:J, C:H, A:{h}`.                                  (4.2)

All four receipts fund. D buys J even whole from the proved
quartet-head bound, and buys H's pair heads from funding. The two
inactive funded rows B,C buy every pair head. The newly bare A
buys J's pair heads because W is globally pairquiet, buys H's
globally cold pair heads, and buys F's singleton heads because
every ordinary singleton is below its actual marker. All empty
heads are automatic. Word (4.2) is therefore a literal four-funded
partial.

Both outcomes contradict the standing inlet. This closes the quiet
mixed maximum-C-veto branch with cofunded E. Combined with the
strict-old-pair two-cover exclusion, the entire mixed maximum-veto
cofunded branch is closed. ∎

## 5. Scope and source-choice audit

The maximum-C-head choice is the only additional organization of
the earlier analysis; it is a choice among four actual strict-veto
witnesses at the same old source. If that maximum is P_old, dispatch
to the whole-old-trio branch. If it is mixed, (1.1) is justified and
the present proof applies whenever E is cofunded. Thus no original
price profile is excluded merely by the choice of head.

The proof uses the exact cover-three condition only through the
earlier strict-old-pair and A-paid-p-Q two-cover exclusions. It
does not use the twelve-edge equality, a no-K4 premise, a nearby
marker, solver infeasibility, or funding of a padded deficient
room. Every terminal word and every literal deletion is displayed
above. The branch with a cold new bank and any other original
source width still needs its own proof before worksheet 095 can
be declared complete.
