# Worksheet 54: exact checks for fifteen original height-five cases

Run `python3 -ISB restore.py W54-F-outlets-15.tar.xz`, unpack in an empty directory, then run `python3 -ISB replay.py > fresh-results.txt` from the extracted archive root. Only after a successful exit, run `python3 -ISB export-originals.py <path-to-fresh-results.txt>` from this directory to obtain the original support tuples.

The offline reader reconstructs and independently checks the signed price proofs and each physical original case, not just old receipts. It uses bundled regular files only. The separate `--controls` invocation is for diagnostic refusals, not part of the positive transcript.
