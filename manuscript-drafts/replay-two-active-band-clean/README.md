# Clean reader archive: two active rows, counts 11–20

This is a canonical tar/xz repack of the same exact historical check. All 16 member payloads are byte-identical, and the original inner checker verifies the 15 input digests. The outer archive metadata and compression changed; no price data, scope or proof was changed. Fresh offline replay of this exact archive passed the original ten reported counts. This is not a second count of the same keys.

Copy the archive into an empty directory, then run:

```sh
printf '%s  two-active-band.tar.xz\n' bdc66852269b52b9d927d980bce0a70d59044d27245868871c530866236e611f | sha256sum -c
mkdir two-active-band
tar -xJf two-active-band.tar.xz -C two-active-band
(cd two-active-band && bash replay.sh)
```

The historical [scope and provenance](../TWO-ACTIVE-BAND-REPLAY.md) still identify the original archive. This reader repack does not alter its mathematical inlet.
