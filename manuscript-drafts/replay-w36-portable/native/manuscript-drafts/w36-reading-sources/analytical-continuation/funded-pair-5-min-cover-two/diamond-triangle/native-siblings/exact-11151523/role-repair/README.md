# Original-price unequal-support role repair

The actual orientation is J15/I23/K21/S23. Only I and S have the same support; the actual 21 row cannot be renamed into a 23 row. This supplement supplies the **four** genuine high 23-divider/21-chooser widths and the **two** genuine low 21-on-bare-h widths. The fixed K-non-a and old checked roles are carried through unchanged from the [first component](../README.md).

The six new original-price tapes replayed **303** literal words, **9,602** integer cancellations and **13,163** RUP additions; all **25** prior tapes also independently replayed in the combined scope. No shifted prices, padded guard or repeated credit. Only one original canonical book is excluded by both components together. The audited current conservative ledger after the next two independent books is 757 plus 398 separate, not a whole count-five closure.

```sh
sha256sum -c SHA256SUMS
cat no-bc-11151523-unequal-roles-repair-original-v2.tar.xz.part-* > repair.tar.xz
printf '%s  %s\n' 1b55849000589acaba15d9424594c745146c37a626e851def152270b5f2e0434 repair.tar.xz | sha256sum -c -
mkdir -p replay && tar xJf repair.tar.xz -C replay
# Replace OLD_COMPONENT with the absolute path to the extracted first component.
for d in replay/*/; do (cd "$d" && env -i PATH=/usr/bin:/bin python3 -B -I -S check_join.py OLD_COMPONENT); done
```

Without the optional first-component argument the checker verifies only the six new tapes. No GitHub Actions or Lean assertion.
