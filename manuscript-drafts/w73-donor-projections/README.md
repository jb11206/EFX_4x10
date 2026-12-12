# Worksheet 73: compare four earlier proof records without private locations

These four [comparison records](records/whole.json) retain the scientific statements made by the original documents: original payer and graph types, physical layouts and deletion claims, counts and qualified source IDs, price evidence hashes, the two complementary mask-128 suppliers, and the links from 29 masks to their graph types and from ten types to the earlier W73 result. The old recorded verdict is quoted as an original field. It is **not** a fresh verdict of this checker or evidence that a new program ran.

The four originals are [type 5](records/type-5.json), [type 6](records/type-6.json), [type 5 / mask 128](records/mask-128.json), and [the original conditional worksheet join](records/whole.json), each represented in a new envelope. The deterministic [transformation](transform.py) is defined only for the four fixed original SHA-256 values. It removes 102 private custody fields from 41 references, replacing them with typed mathematical destinations: a graph type, a particular payer mask, or the earlier or complementary price supplier. Every other original field and nested value is unchanged, including the original evidence hashes and whole flags. A neutral document deliberately has different bytes from its original.

Use the [conditional proof-route folder](../w73-conditional-proof-route/README.md) as ROUTE and the [recorded evidence folder](../w73-recorded-price-reuse/README.md) as SHELF. From here:

    python3 -IBS compare-donors.py records "$ROUTE" "$SHELF"

This reads only the four pinned neutral projections and the selected comparison evidence. It checks the full graph-to-mask and mask-to-supplier relationships. Its output reports **zero original documents read**, because their old custody fields were not supplied. The shared scientific digest is `860a797f51affad60c775a0d3ddcbefa10d7e76d98e0bb4c173775b7c7a21541`. Neither the historical success field, that digest by itself, nor a restore marker can establish a fresh price result.

An auditor who independently holds the four authentic original documents may also run:

    python3 -IBS compare-donors.py compare-originals "$ROUTE" "$SHELF" "$OLD_T5" "$OLD_T6" "$OLD_128" "$OLD_WHOLE"

This second mode requires each entire original to have the fixed raw SHA-256 and to transform byte-for-byte into its neutral projection. It was tested against all four originals. Neutral copies cannot stand in for originals. Neither mode authenticates an archival chain of custody, a time of execution, a fresh numerical result or the unrestricted theorem. No native code or price checker is invoked.
