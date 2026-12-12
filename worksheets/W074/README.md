# Worksheet 74: evidence and checks

Start with the [recorded mathematical evidence](../../manuscript-drafts/w74-mathematical-evidence/README.md), the same page the manuscripts cite. Of the 2,616 selected price cases, 2,311 matching-two cases were checked on the selected sources. For the other 305, earlier exact matching-three checks apply by case-by-case comparison. This was not one fresh run of all 2,616.

First restore the [replay data](../../evidence-data/README.md) in a writable copy. From this directory, run `python3 -IBS ../../prepare-evidence.py`.

To check the files, open a POSIX shell in the directory containing this guide. Use unoptimised Python 3.9 or later and a stable checkout with ordinary, single-linked files.

```sh
set -eu
D=$(CDPATH= cd -P ../../manuscript-drafts && pwd -P)
python3 -IBS "$D/w74-content-verifier/check-folders.py" "$D/replay-w74-neutral" "$D/w74-mathematical-evidence"
python3 -IBS "$D/w74-mathematical-evidence/inspect.py"
```

The [folder verifier](../../manuscript-drafts/w74-content-verifier/README.md) checks the files in the native and recorded-evidence folders. Look for exit zero and `complete_contents_match`. The second command inspects the saved results. Neither runs a price proof. For the separate fresh-run procedure and its Linux requirements, see the [native reader](../../manuscript-drafts/replay-w74-neutral/README.md).
