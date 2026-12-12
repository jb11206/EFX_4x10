#!/bin/sh
set -eu
D=$(CDPATH= cd -- "$(dirname "$0")" && pwd)
(cd "$D/hand" && sha256sum -c SHA256SUMS)
(cd "$D" && sha256sum -c EVIDENCE.sha256)
mkdir "$1"
O=$(CDPATH= cd -- "$1" && pwd)
for a in "$D"/evidence/*.tgz; do
 name=$(basename "$a" .tgz)
 python3 -ISB -c 'import sys,tarfile,pathlib; a=tarfile.open(sys.argv[1]); p=sys.argv[2]; assert all((m.isfile() or m.isdir()) and m.name.split("/")[0]==p and ".." not in pathlib.PurePosixPath(m.name).parts for m in a.getmembers())' "$a" "$name"
 tar --no-same-owner -xzf "$a" -C "$O"
 (cd "$O/$name" && sh replay.sh >"$O/$name.log" 2>&1) || { tail -20 "$O/$name.log"; exit 1; }
 printf '%s\n' "PASS $name"
 tail -3 "$O/$name.log"
done
echo 'PASS exact price portfolios for eight original sectors; the remaining small-overlap sectors are hand-proved in hand/PRO126-COMPLETE-PROOF.md.'
