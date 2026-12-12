# Worksheet 54: check the complete reader inputs

Use Python 3.12 or later and the ordinary distribution containing the 45 selected folders under manuscript-drafts. The second argument must be a **new** output directory; its parent must already exist, outside the distribution.

    python3 -ISB verify.py /absolute/path/to/distribution /absolute/path/to/output/w54-input-check

The check verifies the lengths, SHA-256s and Git blob identities of all 562 selected files, the master and all 44 source trees. It then calls the unmodified master from its own directory, using its genuine relative sibling lookup and its input-only option. It requires all 44 sources to be reported intact; a numerical result is not accepted as an input-only result. To use the master gate alone from the selected master folder:

    python3 -ISB replay-w54.py /absolute/path/to/output/another-new-directory --check-inputs

The [input list](source-files.tsv) specifies the exact reader edition. Its
master tree is `96b51b48222bb70ee23edd08cda60b782fcb3e70`.
The [input-check summary](acceptance.json) identifies that edition and the
expected success message. The historical numerical results are recorded
[separately](../replay-w54-complete/README.md#segmented-proof-record).
An input check is not a fresh numerical run.
