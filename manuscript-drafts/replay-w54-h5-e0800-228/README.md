# Original height-five prices and physical exteriors on 228 books

On an empty working directory, concatenate the numbered pieces, check SHA-256 and run the reader:

    cat /path/to/this-module/source-*.xzpart > originals.tar.xz
    sha256sum originals.tar.xz
    tar xJf originals.tar.xz
    python3 -ISB mathematics/seven-pair-price-exteriors/replay.py

Archive SHA-256: d0f5052a6b271d72babc8f9c456afdabef1e8f772e919b020017050cf0fed38a. Only Python 3 with its standard library is needed. See mathematics/seven-pair-price-exteriors/scope.md for hypotheses, and the hand notes for the original mathematical argument. Run --list and --only LABEL to reproduce each bounded unit in a clean workspace.

The 87 independently bound historic price and exterior admissions cover exactly the enumerated 228 distinct original keys, conditional on the funded-receipt worksheet assumptions. Each whole original proof reproduces before matching its historical output bytes. Nominees are kept distinct, including the genuine two-source relative-placement proof. A deletion that leaves the empty bundle has value zero and is paid by nonnegativity; every remaining physical deletion is checked at the original observer prices. Run --negative wrong-original and --negative missing-price-chart; both must fail. No claim for other height-five books is made here.

No network, solver, research repository, compiled caches or Lean are used. This is not a claim about all of the height or the complete worksheet.
