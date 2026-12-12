# Worksheet 61: eight paid pairs, triangle-free and nonstar

In an empty directory, combine the numbered parts in order, check the SHA-256, extract them, and run the reader:

    cat /path/to/this-module/source-*.xzpart > eight.tar.xz
    sha256sum eight.tar.xz
    tar xJf eight.tar.xz
    python3 -ISB mathematics/eight-pair-two-cover/replay.py --jobs 2

The archive SHA-256 is d86ccbf3109e40361c904fc2119c3dd027f02b012cb9b3cbb3243e296e369aac. The original checkers use Python 3, sh and standard GNU/Linux command-line utilities; a C++17 compiler should be available as c++. They need no network, external Python modules, solver, historical working directory or compiled proof cache.

Start with mathematics/eight-pair-two-cover/theorem.md. The two-hub reduction gives twelve distinct original physical cases, ten independent-hub and two additional adjacent-hub cases. The same seven-one graph has two different cover descriptions and is counted once. Geometry is not a price proof: the original-price hand gates, the K₂,₄ crossed-book census, and all native proof generators and exact certificate checks are included.

For transparent bounded replay, replace --jobs 2 by --list and run each printed label with --only LABEL. A whole check needs every one of the 64 labels: the physical graph census, the crossed support census, fourteen direct original-price replay commands, seven wave support checks and forty-one disjoint native wave price commands. The seven waves are not seven generic certificates applied by count. To inspect the exact native source layout, pass --extract-module MODULE EMPTY-DIR. For a wave the module name is the part before the equals sign in a label. Each negative control (--negative adjacent-role, --negative wrong-graph and --negative missing-chart) must fail; the last removes a terminal physical price-proof clause and recomputes its checksum before invoking the native kernel.

This is a computer-assisted mathematical leaf at the standing selected marked-source inlet. It is not a Lean run, a proof of the two-active branch, or a claim about all eight-pair profiles.
