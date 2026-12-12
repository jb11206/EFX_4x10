# Matching-three: earlier exact checks on the selected sources

All 305 matching-three cases were checked at their original prices. The selected edition keeps the same formula, proof, cut list and arithmetic certificate for every case. It removes documentary fields from the status files and renames three references to unchanged proof modules in the 135 cases that use an optional rule. The exact results therefore apply to the selected inputs. This is not a claim that the new reader executed those 305 checks.

The two grades are recorded separately in [the scope](scope.json). The [case register](recorded-equivalence.jsonl) gives the indexed physical licence, proof result and input fingerprints, together with the previous and selected fingerprints. Each register entry is explicitly labelled as a transported earlier result, not a new run. [The source comparison](source-semantics.json) identifies the status fields used by the checkers and the restricted formula language relevant to the comparison.

The 305 orbits account for 4,900 named physical sources, or 2,450 up to exchange of the two continuing rows. The 305 checks include 775,033 distinct-within-case arithmetic certificates and 304,164 literal-deletion guards. These are totals within matching-three, not additional cases. The argument also uses a general 105-case prerequisite and a separate five-case prerequisite at the appropriate sources. The remaining matching-two cases are not settled by this register.

Using an unoptimised Python 3.9 or later, run from this directory:

    python3 -IBS check-register.py inspect

This checks exact record identities, mathematical fingerprints, row totals and the distinction between earlier and newly executed checks. It does not rerun a price proof or establish an entire-worksheet result.
