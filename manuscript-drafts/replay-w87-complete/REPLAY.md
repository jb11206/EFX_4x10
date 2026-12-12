# Worksheet 87: complete local replay

From this worksheet directory run:

```sh
python3 -I -S -B REPLAY.py
```

Python's standard library suffices. The replay uses only the files saved
in this worksheet. It makes no network call and invokes no numerical
solver, Lean, or GitHub Actions. Its final line is:

```text
PASS FULL ORIGINAL PRO087:3119 -> 649 -> 523 -> 517 -> 513 -> 442 -> 153 -> 148 -> 115 -> 0
```

## The two complete proof packets

Use the [source index](continuation-2026-12-07/SOURCE-ARCHIVE-PARTS.json)
and [terminal index](continuation-2026-12-07/TERMINAL-ARCHIVE-PARTS.json).
The parent of the worksheet and its `exact/` directory must be writable:
the command creates temporary working directories in both.

| Packet | Parts | Assembled bytes | SHA-256 |
| --- | ---: | ---: | --- |
| `PRO087-CHECKED-SOURCE-REDUCTION.tgz` | 23 | 4,087,381 | `2d7115a40b120ada3e6327d06efa403c5ff6d1c9ed45270be5ee422b0b88d53c` |
| `PRO087-COMPLETE-TERMINALS.tgz` | 9 | 1,560,389 | `4d68d62f8a423614c3dc161fcb4144d283fb10100629c0e07bbe2a1a8d74c062` |

`SOURCE-ARCHIVE-PARTS.json` and `TERMINAL-ARCHIVE-PARTS.json` give every
binary part's ordered name, length, SHA-256 and Git blob SHA. `REPLAY.py`
checks every part, assembles each archive, checks the assembled hash, and
extracts it into a fresh temporary directory. It then verifies every
extracted file against the packet manifest. No unsupported source files
are needed from outside the worksheet.

The first packet is the independently checked original source reduction
from 513 to 115. Its internal status documents concern that intermediate
stage alone. The second packet is the full original-price terminal cover
of all 115 remaining books. The main proof composes these with the earlier
complete 3,119-book denominator in the `exact/` packet.

## What the default command checks

1. Reconstructs and independently checks the original catalogue and source
   stages through all 513 saved books with `exact/replay.py --independent`.
2. Compares every continued physical U/V/T/g source and its veto restrictions
   with the saved compact original roster, then regenerates the selected
   source list and checks exact byte agreement with the saved 442-book list.
3. Independently checks the complete v1, v2 and v3 source ledgers, producing
   the exact stages `442 -> 153 -> 148 -> 115`.
4. Compares **all 7,367** live original source alternatives at both independent
   nominations with the terminal packet's actual physical input.
5. Reconstructs every physical source-to-kernel-to-interval transport without
   importing the producer's scope-checking implementation. It keeps h fixed,
   transports actual active authors and actual shelf owners, and checks a
   complete genuine nomination for each whole book.
6. Replays all 54 pure and two typed exact proofs, reconstructing every
   actual literal deletion/funding/eligible-improvement inequality, every
   positive-integer cancellation, and every explicit RUP inference.

The final result has 115 covered books, split into 112 pure and three typed
books, and an empty remaining-book list. Counts of words and arithmetic
clauses are counted with their market labels.

The option `--skip-earlier-census` skips only regeneration of the already
checked original `exact/` catalogue and source stages. It still checks their
saved-roster bridge and all new reduction/coverage/terminal certificates.
The full default command was used in the historical check. The first archive
has since been repacked solely to remove an obsolete machine location; the
input manifest and outer digests above refer to the reader edition.

## Standalone terminal replay and inspection

After reassembling and extracting the terminal packet, its standalone
command is:

```sh
python3 -I -S -B continuation2/finite/EXACT-TERMINALS/replay.py
```

Each market contains its genuine signed/physical case and
`exact-certificate.json.xz`. The latter is compressed JSON readable with
Python's standard-library `lzma` module. It retains the full four-room
physical words, all comparison atoms, exact positive-integer arithmetic
witnesses, and the explicit Boolean proof. This data, not a discovery
solver's answer, is the finite analytical proof authority.

The [historical final cover receipt](final-cover-receipt.json) is a byte-for-byte
copy of `continuation2/book908/scope_audit/final-cover-receipt.json` from the
terminal archive. Its scope audit and both narrow proofs are in that archive.
