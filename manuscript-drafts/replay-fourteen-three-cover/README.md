# W114 · fourteen funded ordinary pairs, higher activity, triangle and minimum cover three

This bundle contains the whole original W114 conditional proof, exact price data, and the [restore and replay command](#replay). The mathematical inputs are W2/W3 at the actual selected marker, the original no-individual-K₄ theorem, and the original individual cap-ten theorem including its η bound. Do not count this as a full fourteen-edge or unrestricted EFX proof.

## Replay

    python3 -I -B -S check.py

Python 3 and a C++17 compiler named `c++` are required. No network, external archive, solver, Lean or Actions is used. To keep a copy for reading:

    python3 -I -B -S check.py --restore-only --directory NEW-DIRECTORY

Then read `NEW-DIRECTORY/README.md` and `shared/SOURCE-INTERFACE.md`. The importer verifies the whole XZ archive before unpacking; only ordinary files and directories are accepted, with expansion totals checked. The reconstructed proof includes the sealed native binary price fragments wherever the original p=3 verifier reads them, so no private Git storage, cached checker or generated solver output is substituted. The full archive has SHA-256 `a1b68d599478593141c81a8e9727c7f3116ce62146418d71f8e2748a34dba5c9`. Inside it the original source and every price/physical acceptance step have their own documented test and separate exact-input hashes.
