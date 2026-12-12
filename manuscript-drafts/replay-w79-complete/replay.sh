#!/bin/sh
set -eu
D=$(CDPATH= cd -- "$(dirname "$0")" && pwd)
mkdir "$1"
O=$(CDPATH= cd -- "$1" && pwd)
cd "$O"
cp "$D"/*.part-* "$D"/FINAL-ARCHIVE-PARTS.json "$D"/assemble_final_archive.py .
cat PRO79-SOURCE-CONTINUATION.tgz.part-* > PRO79-SOURCE-CONTINUATION.tgz
printf '%s  %s\n' 734507ea6949457e744eb4c9abd019f1f36f698a868944d8babef5d8a49fa8c2 PRO79-SOURCE-CONTINUATION.tgz | sha256sum -c -
tar --no-same-owner -xzf PRO79-SOURCE-CONTINUATION.tgz
(cd pro079-continuation && python3 -ISB replay.py --full)
cat PRO79-STOCK-COLD-TRANSFER.tgz.part-* > PRO79-STOCK-COLD-TRANSFER.tgz
printf '%s  %s\n' ea9b928db512eb060428c5d57573b8e5849d5588e8a81b0d2dbba8e589f08800 PRO79-STOCK-COLD-TRANSFER.tgz | sha256sum -c -
tar --no-same-owner -xzf PRO79-STOCK-COLD-TRANSFER.tgz
(cd pro079-stock-cold-transfer && python3 -ISB replay_transfer.py)
cmp pro079-continuation/replay-work/paired/survivors.json pro079-stock-cold-transfer/input/pro079-paired-249.json
printf '%s  %s\n' 884d11d40f0ab05d96100dc30133f6df1d1d08358dbf60c1dd00725cb4a04a69 pro079-stock-cold-transfer/full/survivors.json | sha256sum -c -
python3 -ISB assemble_final_archive.py
tar --no-same-owner -xJf PRO79-FINAL-ORIGINAL-LEAF.tar.xz
python3 -ISB pro079-final-original-leaf/replay_all.py --out pro079-final-original-leaf-replay
