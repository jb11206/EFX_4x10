# Pro074 graph0: complementary triangle natives without a shared spoke

**Subfamily proof, subsequently used in `WHOLE-SIX-STAR-PROOF.md`.** The final boundary below states only what this theorem alone leaves; the later whole-graph proof closes that remainder.

## Theorem

At the unchanged original prices let the physical funded-pair union be

\[
E=\{ab,ac,bc,ad\}\cup\{d\ell:\ell\in L\},\qquad |L|=5.
\]

Suppose there are exactly two actual triangle authors (X,Y) and exactly two actual private-spoke authors (U,V). The two groups are disjoint by the elementary equal-sum rule; thus these are the four different actual rows. Put (K=\{a,b,c\}). Assume that true greatest ordinary atoms (t_X,t_Y\in K) can be selected so that

\[
K\setminus\{t_X\}\in E_Y,
\qquad
K\setminus\{t_Y\}\in E_X.                                \tag{1}
\]

Then complete literal EFX or an all-four-funded literal EFX partial exists at these same prices. No cofunding of a private spoke is required. All bridge authors and every literal deletion are retained.

The assumptions on true greatest atoms can be admitted conservatively from signed books by the TopCandidates filter proved in `COMPLEMENTARY-NATIVES-TRIANGLE-BANK.md`. This is a sufficient admission, never an assumption on books where the filter fails.

## Shared-spoke case

If (U,V) fund any common private pair (Q=d\ell), use the general complementary-native triangle-bank theorem in `COMPLEMENTARY-NATIVES-TRIANGLE-BANK.md`, with (T=K). The physical triangle union is funded by (X,Y), and (1) is precisely the two actual-native gate. This case is therefore already closed.

## Disjoint private books

It remains to consider disjoint nonempty mate sets

\[
L_U=\{\ell\in L:d\ell\in E_U\},\qquad
L_V=\{\ell\in L:d\ell\in E_V\},
\qquad L_U\sqcup L_V=L.                                  \tag{2}
\]

The bridge (ad) need not be exclusive or cold. It is not used in the argument below.

Define the finite downward-closed physical family

\[
\mathcal F=\{W\subseteq K\cup L:
              |W\cap K|\le1,\ |W\cap L|\le4\}.           \tag{3}
\]

Suppose some member is funded at an actual row. Choose a funded member (W) of minimum cardinality over the whole family and all four rows. Every smaller member of (mathcal F) is then cold at every actual marker. Keep its actual issuer.

**Triangle issuer (i\in\{X,Y\}).** If (W) contains a triangle label, replace that label by the chosen actual greatest ordinary atom (t_i); otherwise leave (W) unchanged. Call the result (W'). Its funding is retained, it remains in (mathcal F), and its cardinality is unchanged. The other triangle row funds (K\setminus\{t_i\}) by (1). At least one private atom (ell\in L\setminus W') remains, because (W') contains at most four private atoms. Its actual private-spoke payer, one of (U,V), funds (d\ell). Give these three disjoint packets to their three different actual payers and bare (h) to the fourth row.

**Private issuer, say (U).** If some (ell\in L_V\setminus W) exists, retain (W), give (d\ell) to (V), and give a triangle side avoiding (W)'s possible triangle label to one of its actual (X/Y) payers. Every physical side has such a payer by the triangle union. Give bare (h) to the fourth row.

Otherwise (L_V\subseteq W). This set is nonempty. Choose (q\in L_V\subseteq W). Since (W) contains at most four private atoms, choose (ell\in L\setminus W). By (2), (ell\in L_U). At the actual issuer (U), (d\ell) is funded while (dq) is cold, so

\[
v_U(\ell)>v_U(q).
\]

Replace the actual label (q) in (W) by the actual outside label (ell), obtaining (W'). The packet strictly improves (U), remains in (mathcal F), and has the same cardinality. Give (dq) to its actual payer (V), a physical triangle side avoiding (W')'s possible triangle label to one of its actual (X/Y) payers, and bare (h) to the fourth row. All three ordinary packets are disjoint. The case with issuer (V) is the same argument with the two actual private rows interchanged.

In each construction, every literal deletion from the tested or replaced packet belongs to (mathcal F) and has smaller cardinality. Thus every such head is globally cold by the original minimum-cardinality choice. The two pair heads are ordinary singletons. All four owners fund and all literal comparisons hold. This is an all-four-funded EFX partial.

Consequently, under the bad-profile inlet, every packet in (mathcal F) is globally cold.

Now choose any actual private pair (d\ell), and let (U) denote one of its genuine private payers; let (V) be the other private row. Allocate all ten goods by

\[
X:\{t_X\}\cup(L\setminus\{\ell\}),\qquad
Y:K\setminus\{t_X\},\qquad
U:d\ell,\qquad V:h.                                      \tag{4}
\]

The five-label receipt of (X) contains its true greatest ordinary atom, so it buys all rival singleton heads. The other three rows genuinely fund and buy even that whole five-label packet, since it is in (mathcal F). They therefore buy each of its five literal deletion heads. All their other rival heads are ordinary singletons or empty. Hence (4) is complete literal EFX.

## Consequences and exact remaining boundary

This theorem closes the 2+2 author regime whenever the two triangle books have complementary true greatest ordinary atoms in the sense of (1). In particular:

* an exclusive two-edge star and its complementary single side satisfy (1), including warm bridge payments;
* two different two-edge triangle stars whose union is the physical triangle satisfy (1);
* two full triangle books satisfy (1).

The assertion for a two-edge star follows from paid-edge/cold-edge subtraction: its centre dominates the other two triangle atoms, every private atom, and (d), so is its true greatest ordinary atom. For a sole internal triangle side, at least one endpoint dominates (d), both endpoints dominate every private atom, and the cold other triangle sides make the greatest triangle atom an endpoint of that paid side. The complementary star pays the side opposite either endpoint. These are actual-price statements, not imposed rankings.

Thus any graph0 2+2 bad profile surviving this theorem must have a full triangle row and a failure of its complementary-side condition against the other triangle row's book. Cases in which the full row has a suitable greatest atom still close by the theorem. No whole closure of this final common-native regime is asserted here.
