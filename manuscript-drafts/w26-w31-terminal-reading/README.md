# Five-spoke stars: which proof to open

[Worksheets 26–31 in the scope register](../replay-w129-scope-register/fixed-original-scopes.json) all link to [one five-spoke reader](../replay-w26-w31/mathematics/five-spoke-star/README.md). They do not all use the same terminal proof. At the original strict generic common-favourite prices, there must be exactly five funded ordinary physical pairs through one centre and at least three active rows. Take the designated maximum-height row **at its own attained one-free source**. Read across by its personal number of paid spokes and by what the two actual ordinary continuers own:

| Paid spokes at the designated row | One continuer owns a funded pair | Both continuers own funded trios |
|---|---|---|
| 2 | W26: `w26/PROOF.md` | W27: `w27/PROOF.md` |
| 3 | W28: the three chapters in `w28-k01`, `w28-k2` and `w28-k3` | W29: `w29/PROOF.md` |
| 4 | W30: `w30-hand/PRO30-ORIGINAL-SOURCE-MAP.md` | W31: `w31/PRO31-SOURCE-JOIN.md` |

These paths are **inside** the eight-piece source archive. From the repository root the following uses the [included launcher](../replay-w26-w31/replay-w26-31.py) to check all eight piece hashes and the combined hash, then extract the proof pages into a **new** directory. With `--extract` it does not run any proof.

```sh
python3 -IBS manuscript-drafts/replay-w26-w31/replay-w26-31.py --extract five-spoke-pages
```

**W30: follow the included k=2 proof, not an old archive name.** The paired source map first treats the direct/cofunded and hot-spare exits. For the remaining cold spare, count the designated row’s paid mates in its own old room. For one or three, follow the respective hand chapter. For two, open `w30-k2/PRO30-ORIGINAL-K2-PROOF.md`. The historical separate tarball named in the map is not included or needed to open this chapter. The actual checker is `w30-k2/replay_pro30_k2.py`: its opening description says “Pro28”, but its code imports the **Pro30** source, selects chart 03 by default and reads the three `w30-k2/checked/cone-03.*` inputs. This is the k=2 branch only, not all of W30.

**W31: the count is not the proof.** Here the two continuers own trios; the relevant count is the number of the designated row’s paid mates in the *captor’s* trio. The source join directs k=3 (either spare) to `w31/pinned-geometry/ORIGINAL-K3-AUDIT.md`, and k=1 or 2 with q free to `w31/pinned-geometry/ORIGINAL-Q-FREE-ISOLATE-REFUND.md`. With u free, read the separate `w31/PRO31-U-FREE-K1-COMPLETE.md` and `w31/PRO31-U-FREE-K2-COMPLETE.md` for the respective cases. Those chapters and the source entrance are included; the historical `pinned-geometry/PINS.tsv` mentioned in the join is not. The optional count of 229 + 307 marked roles reconciles an index; it does not establish either u-free implication.

This guide identifies the conditional sources. It neither checks prices nor replaces the one-free entrance, the four-funded completion theorem or the passage to weak valuations.
