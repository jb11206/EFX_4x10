# Original worksheets 14 and 16: overlapping five-spoke stars

Two actual rows fund pairs at one selected marker. The shared two-source argument differs from the disjoint stars. W14 requires personal book sizes (3,3). W16 separately proves (4,2), (4,3) and (4,4). A payer funding all five is outside this package. A common pairless keeper is excluded by a hand price argument. Distinct keepers go to the exact checks.

Copy the seven parts to a fresh directory and run:

```sh
cat evidence.tar.xz.part0[0-6] > evidence.tar.xz
printf '%s\n' 'c671ea4593b5fe93b729f2b1e8e16faa3eae62870ebf26fed31c47b7f31ec500  evidence.tar.xz' | sha256sum -c -
tar -xJf evidence.tar.xz
python3 -I -B -S check.py
```

See the extracted README for the hand source proofs and exact checker. No network, solver or Lean is needed.
