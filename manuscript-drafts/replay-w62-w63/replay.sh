#!/bin/sh
set -eu
D=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
A="$D/analytical-receipts-2026-12-06"
O=$1
mkdir "$O"
O=$(CDPATH= cd -- "$O" && pwd)
py() { python3 -ISB "$@"; }
pack() {
 source=$1; hash=$2; base=$(basename "$source")
 if test -f "$source"; then cp "$source" "$O/$base"; else cat "$source".part-* > "$O/$base"; fi
 printf '%s  %s\n' "$hash" "$O/$base"|sha256sum -c -
 # Only relative regular files/directories. The proof's staged overlays may replace earlier files.
 py -c 'import pathlib,sys,tarfile; a=tarfile.open(sys.argv[1],"r:gz"); assert all(not pathlib.PurePosixPath(m.name).is_absolute() and ".." not in pathlib.PurePosixPath(m.name).parts and (m.isdir() or m.isfile()) for m in a.getmembers())' "$O/$base"
 tar --no-same-owner -xzf "$O/$base"
}
cd "$O"
pack "$D/scoped-replays-2026-12-06-1540/PRO63-BOTH-REPEATING-11-HINGES.tgz" 221b55210a36a148fa0d9f49abf60ffdbfbdeb7d8c03c469e561118baf64662b
pack "$D/scoped-replays-2026-12-06-1550/PRO63-BOTH-REPEATING-PAIRED-67.tgz" 25b16d9726089b3ed229f336f80149674440ff17a4e901fe57ed472f7f0fe82a
pack "$D/scoped-replays-2026-12-06-1600/PRO63-BOTH-REPEATING-86-SUPPLEMENT.tgz" 00dd1d73f4e39bb240d1a151666b325e064e0ce6a50868af7ee0fcfd88db2c03
pack "$A/pro63-original/PRO63-BOTH-REPEATING-98-SUPPLEMENT.tgz" ee758bb022097c66695d5e3aa16c70aabebd82f2f1088c3365ff3153f66ea979
pack "$A/pro63-original/PRO63-98-REGEN-SOURCE-ADDENDUM.tgz" fabacd21513816f4940fcbaa95a46354471fb8b0a1d5ffffe399affe8449e36b
pack "$A/pro63-original/PRO63-WHOLE-ORIGINAL-ENDPOINT.tgz" 85290e2a10a304f5dce4122a019bd31915a57c39dd4b1955aa152d6775060388
for x in repeating-original/hinge-census.py repeating-original/pure-ledger.py repeating-original/direct-verify.py repeating-original/paired-hinge.py repeating-original/paired-cover.py repeating-original/price-arcs.py repeating-original/paired-verify.py repeating-original/narrow-inlet.py repeating-original/narrow-pack.py repeating-original/signed-narrow-verify.py repeating-original/seventeen/reduce.py repeating-original/seventeen/choose.py repeating-original/seventeen/packs.py repeating-original/seventeen/verify.py repeating-original/seventeen/last5.py repeating-original/last-five/pack.py repeating-original/last-five/verify.py; do echo "RUN $x"; py "$x"; done
pack "$A/pro62-whole-original/PRO62-REAL-TRIANGLE-OPPONENT.tgz" bdfe9a6917787b491b64aa1eedbea91edcc614e03a35c9169ed8bf035baec430
pack "$A/pro62-sharp-star-stage/sharp-star-stage.tgz" 5b2c4133531f9eb2fe334e282490d5cbb4c4aef0f31c8dca59d231b2479f99da
pack "$A/pro62-mixed-original-endpoint/mixed-star-endpoint.tgz" c1e2e225867fa85f836cad57d151406ab6117ba286ea8c66a9e28e685dcf0934
pack "$A/pro62-whole-original/PRO62-WHOLE-ORIGINAL-ENDPOINT.tgz" b35d3ff6e147eecf37449a06eeec2b7b25a2e6de67d38cd02dbab8c3a93684a6
sh cover-two-resume/replay-pro62-whole.sh
py raw-support/oldbooks.py --out regenerated.json
cmp regenerated.json raw-support/eight-raw.json
pack "$A/pro63-original/PRO62-63-TWO-NONREPEATING-ORIGINAL.tgz" c5bb258a13fb3375255b9a74e5dff538272e6c7d9def8c924cf6dabfa146d0ef
pack "$A/pro62-whole-original/PRO62-63-ALL-SOLE-OPPOSITE.tgz" bcdff81df00970c884d76874f4c8f25d3c0ffd68485a9561900307fcf1b80f3a
pack "$A/pro62-whole-original/PRO62-63-MIXED-SOURCE-AUDIT.tgz" 78f8ed787a4e1f6b49f5762fa1103cde9c5b20c7a4382b469267ee17fd73b918
pack "$A/pro62-whole-original/PRO62-FULL-AUTHOR-ORIGINAL.tgz" 4ff563d718c462ffface3faa7616f77911e37540a0322d593393e6dff0d09e32
pack "$A/pro62-whole-original/PRO62-NEAR-SEVEN-ORIGINAL.tgz" 4e680ca141e63373894183a945960de697220fc54d69289b3e978b305ce432eb
pack "$D/scoped-replays-2026-12-06-1540/PRO63-ALL-MIXED-ORIGINAL.tgz" d9185e5638cdc35f5bd12a6b668838201c0308de7292ae6c8f55a9413f773acb
for x in pro62-hinge/verify.py raw-support/verify-sole-marked.py mixed-source-audit/mixed-any.py mixed-source-audit/nine-cells.py mixed-source-audit/nine-hinge.py mixed-hinge-prices/verify-nine.py pro62-full-sparse/endpoint_replay.py pro62-full-sparse/endpoint_sparse.py pro62-full-sparse/endpoint_final.py pro62-near-seven-f2/verify_full.py cover-two-resume/triangle-inlet.py cover-two-resume/triangle-pack.py cover-two-resume/verify-triangle.py; do echo "RUN $x"; py "$x"; done
echo "PASS full W62/W63 original signed-book proofs."
