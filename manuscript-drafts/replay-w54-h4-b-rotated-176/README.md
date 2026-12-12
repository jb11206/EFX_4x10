# Original signed prices on 176 height-four books

On an empty working directory, concatenate the numbered pieces, check SHA-256 and run the reader:

    cat /path/to/this-module/source-*.xzpart > originals.tar.xz
    sha256sum originals.tar.xz
    tar xJf originals.tar.xz
    python3 -ISB mathematics/seven-pair-signed-height-four/replay.py

Archive SHA-256: e7a52ad52d56a99cb69568de17be521b914201528b000b62dcbf0678e3e6ae14. Only Python 3 with its standard library is needed. See mathematics/seven-pair-signed-height-four/scope.md for hypotheses, and the hand notes for the original mathematical argument. Run --list and --only LABEL to reproduce each bounded unit in a clean workspace.

The 86 individually selectable native admissions regenerate each original physical and signed-price proof, rebuilding 113 historical split price inputs. Only the 176 distinct original keys listed here are credited. The controls --negative wrong-original and --negative missing-stock must both fail. The missing-stock control changes one actual signed physical-source chart before rerunning the original price arithmetic.

No network, solver, research repository, compiled caches or Lean are used. This is not a claim about all of height four or the complete worksheet.
