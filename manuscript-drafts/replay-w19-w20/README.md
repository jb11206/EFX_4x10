# Original worksheets 19–20: split-leaf triangle

The common scope is two active rows and the five-edge split-leaf triangle. W19 is the case where the larger personal book has size three. It needs the two true designated sources at one unchanged price profile. W20 has size four and closes using only one such source. These inlet scopes are disjoint.

From a fresh directory, with these parts copied in:

```sh
cat evidence.tar.xz.part0[0-8] > evidence.tar.xz
printf '%s\n' 'a067b1a00411bf04821407e416b42db0c642619875f35f6391cebb4f9127ad6e  evidence.tar.xz' | sha256sum -c -
tar -xJf evidence.tar.xz
python3 -I -B -S check.py
```

See the extracted README and original proof for the hand conditions and separate exact checks. No network, external solver or Lean is needed.
