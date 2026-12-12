# Shared authority: original-price no-K4 numerical replay

**Result:** Passed twice from fresh, bounded extractions on 10 December 2026, once with the archive's own command and once with the independent standalone entry point. The two replay logs and the 325-entry manifest logs agree byte for byte. The command uses Python 3.12 standard library only, no solver or Lean, and no working repository, network, proof cache or prebuilt proof object. A one-byte mutation of the archive was rejected before extraction.

The frozen input is `original-k4-105-exact.tar.xz` (1,904,024 bytes, SHA-256 `3c1f3c29497150c2e746fd6ece7e2039be51440fef36cd8eb9ef3f892bed3fc2`). Its Git blob is `fd362e25136b7b2dfd05c4a7e852ea62a20ad485`, with canonical relative path `06-four-agents-ten-goods/frontier-package/original-no-k4/original-k4-105-exact.tar.xz`. In a release the same bytes are supplied once as a local evidence bundle item, not fetched from a private checkout.

```sh
python3 -I -S -B replay.py original-k4-105-exact.tar.xz new-check-output
```

| Portfolio | Charts | Exact integer cancellations | Positive-hint RUP steps |
|---|---:|---:|---:|
| Repeated | 10 | 22,992 | 34,703 |
| Single | 5 | 9,962 | 15,413 |
| Common | 15 | 18,488 | 27,129 |
| Distinct, union five | 75 | 2,932 | 6,595 |
| **Total** | **105** | **54,374** | **83,840** |

The entry point checks the frozen archive extent, forbids unsafe/nonregular members, verifies every manifested byte, then regenerates the inequality/physical-word inputs and runs the exact checkers. It verifies group and chart IDs and totals, not just the archive hash or the output exit status. Output `summary.json` SHA-256 is `354082a712bfd30916188e17173135028d90becc2f19e4bfc299abbe38313b87`. The replay log SHA-256 is `e81c32afa0ed60413ebf0c487900b2752b360a486b2c0bca6099f49a5c44e973`.

## Mathematical interface and use sites

- The [original theorem and case licences](../../frontier-package/original-no-k4/README.md) require the stated positive additive original-price setting and the actual attained one-free source. The written case dispatch, the remote two-clique union-at-least-six argument, and the actual-price marked-source hypotheses remain obligations in the companion manuscript; this replay does not prove them. In particular it does not adopt the older stronger assumption of a third pair-capable row, or replace the genuine prices with a shifted market.
- [W54](../../01-funded-receipts-extension/pro-prompts/pro-prompt-054/FINAL-WRITTEN-PROOF.md) uses the original no-paid-K₄ exclusion to rule out height seven. This does not replay its five heights or advance its Lean tally.
- [W115](../../01-funded-receipts-extension/pro-prompts/pro-prompt-115/PROOF.md) uses it at the genuine bad profile produced by its written marker transfer, before the separate cap-ten and 14–18 dispatch authorities. This is not a whole-W115 replay. Its proof and receipt are explicit about which assumptions supply each arithmetic inlet.
- The referenced original no-K₄ README has identical Git blob `100977b6a2674f40a173e0f9b26545f56d8e1d80` at both W54's and W115's pinned citations. The same 105-chart input should be bundled once with the explicit use sites, not counted twice as independent evidence.
