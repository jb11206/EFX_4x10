# Worksheet 73: five reader programmes and their original inputs

This is source identification, not a runnable worksheet bundle. Four programme texts listed in the [source manifest](SOURCE-ABI.json) are byte-for-byte the selected sources for the type-5/mask-128 join, the distinct type-5 and type-6 joins, and the ten-type final check. The fifth is the actual outer driver with only six directory names replaced by explicit family slots. No programme is executed here.

From this folder, with the [recorded evidence folder](../w73-recorded-price-reuse/README.md) as a sibling:

    python3 -IBS inspect.py inspect ../w73-recorded-price-reuse

The command checks the programme texts, three original registers, 29 physical role files, the four mask-131 commitments, the two distinct original mask-128 supplier receipts and the separate type-10 selector. Its [input specification](SOURCE-ABI.json) distinguishes a signed price result from a physical table, source address, or selector.

If the separately authenticated index of the proposed 1,758-file bank is available:

    python3 -IBS inspect.py bind-index ../w73-recorded-price-reuse /absolute/path/to/ORIGINAL-FILES.json

This additionally resolves six unique source-family roots using their actual file identities and checks that the literal outer driver is recovered byte for byte. The recovered text stays in memory. The old 94-part bank has a different index. Neither an old index, a claimed result nor a table with the same number of rows is a substitute.

**Still needed to run:** the complete authenticated bank, its recipient-side restore and launcher, a writable fresh working copy, the separately installed type-10 selector, and the original Python/C++17 runtime. The proposed 96-part transport is not included. Binding an index does not authenticate the actual 1,758 member bodies, perform a price calculation, or approve a worksheet or release. The earlier mask-128 join with two recorded suppliers is a separate, narrower result.
