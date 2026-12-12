# Actual cap-ten numerical authorities: clean replay

Two frozen archives replay from a fresh, isolated directory. These checks supply finite numerical exclusions used by the actual cap-ten argument; they do not prove the marker-transfer or source-licensing lemmas, or give a whole worksheet or Lean result.

## Files and original identities

In a writable copy of this directory, join the eight numbered pieces under `parts/` with the [assembler](assemble.py). Use a fresh filename for the joined file and a new output directory. The hand argument and the licence for changing the marker are [separate](HAND-LICENCE.md).

| Authority | Local archive | Git blob of the original archive |
|---|---|---|
| Rooted cases 11–15 | `individual-cap-ten-replay.tgz` (3,596,956 bytes after assembly) | `1471330af413f1fd5f777e435c0f3a2969b688ad` |
| Shifted first-clique | [single-k4-five-exact.tar.xz](single-k4-five-exact.tar.xz) | `f4a72b20166a2c05fc968d089b2f44c62970b847` |

Run with Python 3.12 or later (standard library), Bash, GNU tar and sha256sum:

```sh
python3 -I -B -S assemble.py individual-cap-ten-replay.tgz
python3 -I -B -S replay.py individual-cap-ten-replay.tgz single-k4-five-exact.tar.xz new-output-dir
```

## Recorded results

The following results refer to the original checks. The source note has SHA-256 `62a567ef79a3481dc41b8d873c6f27bf413293955e76e32f81d8cae3a1152b76`. This edition changes the locations and assembly instructions, not the numerical evidence.

Two fresh runs, one directly and one with the standalone wrapper, produced byte-identical logs. The wrapper verifies both outer SHA-256 digests before writing output, checks outer and nested archive paths and members, and runs each frozen checker with assertions on. A one-byte corruption was rejected before any extraction or output creation. The full archive and replay hashes are in [summary.json](summary.json); [charts.tsv](charts.tsv) records every exact chart, including the explicitly discarded old split fragment.

- **Rooted:** 525 charts replayed, of which **521 necessary** (125,478 exact signed cancellations, 207,572 RUP steps). Four old `splitw2` charts from the combined twelve-pair qpool package, 14 cancellations and 277 RUP steps, replay only for historical integrity. The written root index instead licenses the seven `qpool` charts and the complete later tight split.
- **Shifted first-clique:** five genuine charts, 9,962 cancellations and 15,413 RUP steps. The frozen outer archive has no inner SHA-256 manifest. It contains 18 regular files, all protected by the outer digest. This authority is applied at the first shifted clique, not confused with the separate original-market no-clique result.
- **Scope:** compose these exact packages with the written root/sponsor licences, genuine attained one-free source, safe price change and original-market no-clique inputs stated in the cap-ten proof. Worksheet 115 uses the resulting cap-ten theorem at its actual newly marked market; a matching hash or replay is not an automatic licence at arbitrary prices.
