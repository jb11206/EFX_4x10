# Worksheet 54: reading the evidence

Start with the [segmented proof record](../replay-w54-complete/README.md#segmented-proof-record).
The 44 component readers supply 46 projections. The union covers 65,384 distinct
original-price cases. A case can occur in more than one projection; simply adding
their lengths would overcount.

The [component index](../replay-w54-complete/component-index.json) specifies the
reader inputs, commands and output selectors. The [historical record](../replay-w54-complete/component-proof-record.json)
documents the earlier calculations. It does not assert a new numerical run on
this edition. The [file check](../w54-file-identity-check/README.md) verifies the
supplied sources only. To run the numerical checks, follow the [whole-worksheet
instructions](../replay-w54-complete/README.md).

## How to examine individual cases

- [One height-five case](../replay-w54-h5-pilot/README.md) illustrates the difference between a support, a labelled configuration and a signed certificate.
- [44 height-five cases](../replay-w54-h5-d0817-44/README.md) have a separate [historical comparison](../w54-d0817-source-admission/README.md).
- [505 height-four cases](../w54-guarded-reuse/README.md) and [420 height-five cases](../w54-rotated-h5-reuse/README.md) illustrate how the earlier results were compared with the supplied sources.

These examples are not additional cases. Their support counts must not be added
to the whole-worksheet total.
