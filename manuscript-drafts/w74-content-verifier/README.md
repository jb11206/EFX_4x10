# Worksheet 74: check the two folders

This tool checks the bytes of the **complete native source folder** and the **complete recorded-evidence folder**. Use it only for an edition that includes both folders unchanged. Their outer names and locations do not matter; their contents, internal names and ordinary file modes do.

From the directory containing the checker, run:

```sh
python3 -IBS check-folders.py /absolute/native-folder /absolute/recorded-evidence-folder
```

Use an unoptimised Python 3.9+ on a POSIX system that supports no-follow directory descriptors. Give the two folders in that order, as distinct canonical absolute paths outside one another. Use a stable, read-only copy with ordinary single-linked, non-executable files. No Git, network, external manifest or proof software is needed. If the release supplies an independently authenticated checksum for the checker, verify it before use. This version's SHA-256 is `a1ead9fde563804f05e06aec44b54852a6b9ceafb648bdaf6d9f3e381bfded70`.

| Folder | Files | File bytes | Expected content tree |
|---|---:|---:|---|
| Native source | 1,633 | 407,868,959 | `9ddab8e59c1b757e3b3b6a843cce7797bcee1b34` |
| Recorded evidence | 8 | 615,448 | `c976309b34ee3b7483fa9e442e5d24359ae22cb4` |

Accept only exit zero and a JSON result with `status: complete_contents_match` and both roles. The checker reconstructs each content tree from the files and independently hashes a list of their relative names and SHA-256 digests. Missing, changed or extra contents are a refusal. Do not skip a role or substitute the test report.

Success establishes the contents of those **1,641 files**. It does not establish which repository or commit supplied them, approve a release, interpret the recorded evidence or rerun any mathematics. The success report includes role labels and content fingerprints, not repository or filesystem paths; failure diagnostics from the operating system may mention the caller's own path.

[TEST-GRADE.json](TEST-GRADE.json) describes the synthetic relocation and refusal tests. It is not an input to the checker or evidence of a run on a published edition.
