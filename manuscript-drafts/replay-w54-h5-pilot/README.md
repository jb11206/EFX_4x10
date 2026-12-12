# One height-five case in Worksheet 54

At the original prices for the four-row support `(42, 46, 106, 121)`, keep row **3** as the nominee. The [record at that fixed source](fixed-source.json) lists 177 physically labelled source configurations: 122 have an old-budget exit, 36 have a shortest exit, 12 give a complete marker word, and seven go to signed charts. Five distinct source proof bodies supply the seven charts. Two charts need a relabelled body checked at the destination prices, so the seven destination hashes are distinct. They account for 1,737 signed deletion comparisons; a further 360 marker deletion comparisons bring the total to **2,097**.

The [admission record](admission.json) binds this same support and nominee to that result. The 177 configurations belong to **one** of the 22,360 original height-five supports. They do not count as 177 original supports, and the seven charts are not seven graph cases. The [whole-worksheet evidence](../replay-w54-complete/README.md#segmented-proof-record) has a different scope.

## Checking this case

The [supplement](../replay-w54-historical-e-supports/README.md) contains the single-case selector and the two records above. Its price inputs come from the [height-five source component](../replay-w54-h5-e1100-46/README.md). The selector below checks this case only: it does not run the other 46-original component as a separate worksheet, or the height-four price branches. The earlier numerical result is identified above; repackaging those sources is not a new numerical run.

From this directory on Linux, using Python 3, GNU tar and sha256sum:

```sh
set -eu
work=$(mktemp -d)
cat ../replay-w54-historical-e-supports/source-000.xzpart > "$work/supplement.tar.xz"
cat ../replay-w54-h5-e1100-46/source-00[0-8].xzpart > "$work/height-five.tar.xz"
(cd "$work" && printf '%s  %s\n' \
  a5bafa0b03498cbd3ac79d8e997a7a2c1b2450ef1797f9f5ac3045db77d5ae94 supplement.tar.xz \
  af96c5f07fa6c2c5a1536b00b9779214e66d31ad4e9099e46900d86c66044b3b height-five.tar.xz | sha256sum -c -)
tar -xJf "$work/supplement.tar.xz" -C "$work"
python3 -IBS "$work/mathematics/seven-pair-historical-bindings/replay.py" \
  --only pilot --height-five "$work/height-five.tar.xz" --output "$work/result.json"
```

A successful single-case run returns `{"4":[],"5":[[42,46,106,121]]}` in the output file. The earlier five-part pilot archive is neither needed nor selected here.
