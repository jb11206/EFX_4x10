# Worksheet 36: source and reading files

From this folder run:

```sh
python3 -IBS verify-delivery.py
```

The [native manifest](FINAL-206.json) has SHA-256 `e51e55310bb28a428107abcd3d7cb26a1044747ec447eaa4f3f0907e6275890c`. All 143 formerly enclosed and 63 formerly external inputs are ordinary files under `native/`. The [separate reading manifest](READING-INPUTS.json) names four actual files under `reading/`. No repository, network connection, historical carrier, omitted companion or previously saved mathematical result is needed for this verification.

The [partition](native/01-funded-receipts-extension/pro-prompts/PARTITION.md) and [W36 proof](native/01-funded-receipts-extension/pro-prompts/pro-prompt-036/PROOF.md) cite the supplied [W2 source](reading/w2/W2-NEUTRAL-READING.tar.xz); its entrance is `ROUTER.md`. The rank-freeze passages cite the [weak two-row source](reading/w36-rank-freeze-sources/TwoRowCompletion.lean), [capped-eight theorem](reading/w36-rank-freeze-sources/capped-eight.md) and [funded-eight theorem](reading/w36-rank-freeze-sources/funded-eight.md). The copy inside the three-history reader includes its own exact copies of those three sources. Viewing typed source is not a formal verification run.

The [native entry](native/manuscript-drafts/replay-w36-complete/README.md) describes a separate, more demanding calculation. Its serial command, from this folder, is `python3 -IBS native/manuscript-drafts/replay-w36-complete/replay-w36.py /absolute/new-output 1`; use a new output path outside the delivery with an existing writable parent. It was not run in preparing this edition. W36 depends on its stated mathematical inlets; this source delivery is not the complete 4×10 theorem, a claim that every historical link is a current reading route, or approval for publication.

The W2 companion in this edition has revised reading notes. Its eight numerical tapes and their mathematical checkers are unchanged. The earlier W2 acceptance applies to the previously identified archive; it is not a new execution of this edition. The W36 source verifier checks delivery bytes, not either theorem.
