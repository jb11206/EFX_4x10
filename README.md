# Complete EFX allocations for four agents and ten goods

J. Bratby

Every instance with four labelled agents, ten distinct goods and non-negative additive valuations admits a complete EFX allocation. The envy test uses every actual one-good deletion, including deletion of a good worth zero to the observer.

| What you want to do | Start here |
|:---|:---|
| Read the paper | [Manuscript (PDF)](paper/efx-four-ten.pdf) |
| Follow the proof | [Proof assembly](manuscript-drafts/W129-PROOF-ASSEMBLY.md) and [reading order](manuscript-drafts/PROOF-READING-ORDER.md) |
| Inspect the individual cases | [Case register](manuscript-drafts/reader-case-register/CASE-REGISTER.md) and [proof and evidence index](manuscript-drafts/reader-case-register/READER-ENTRANCES.md) |
| Check the supporting data and certificates | [Verification instructions](manuscript-drafts/REVIEW-EVIDENCE.md) and [replay data](evidence-data/README.md) |

The paper, written proofs and case index can be read on GitHub. To check the binary evidence, run `python3 -IBS prepare-evidence.py` from the root of a writable copy. This verifies the numbered parts and restores their original files without changing the existing proof files.

Some archived source notes use paths from earlier working trees. For the current links, use the case register and proof and evidence index above.

This is a computer-assisted proof. The repository distinguishes hand arguments, exact certificate checks and file verification; it does not claim an end-to-end Lean build.
