# Replay data

The binary files here carry the original inputs to the case checkers. They are stored in numbered parts to make their transfer reliable. In a writable copy of the repository, run `python3 -IBS prepare-evidence.py` from the root. This checks every part and restores the original path and bytes of each input without overwriting a different file. It does not run a proof.

Use `python3 -IBS prepare-evidence.py --check-only` to verify the packed data without extracting it. Read the [paper](../paper/efx-four-ten.pdf) and the [case evidence index](../manuscript-drafts/reader-case-register/READER-ENTRANCES.md) directly on GitHub.
