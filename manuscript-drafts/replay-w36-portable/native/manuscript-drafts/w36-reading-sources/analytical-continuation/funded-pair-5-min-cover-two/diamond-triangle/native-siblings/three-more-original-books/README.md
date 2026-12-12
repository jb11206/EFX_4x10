# Three independently checked original-price diamond books

The prior audited matched ledger had 757 conservative supports plus 398 separate. These three disjoint canonical original-price books were independently replayed against their actual same-price sources and predecessor identities:

| Canonical book | Real role safeguards | Exact chart receipts |
|---|---|---:|
| (11,15,15,21) | Actual J11/I23/K21/S23; both genuine HIGH divider masks; LOW unique 21 on each of the three positions; K-a/d/b separate. | 27 charts, 1,205 words, 41,785 cancellations, 57,634 RUP |
| (15,15,15,29) | Actual J27/I23/K23/S23; every outside role really has mask 23; J bd is paid, never presumed cold. | 6 charts, 27 words, 832 cancellations, 1,024 RUP |
| (11,15,15,29) | Actual J27/I23/K21/S23; unique 21 fixed; genuine J c+U versus a recut supplies the b-native keeper cap without the old bd-cold sign. | 27 charts, 398 words, 12,487 cancellations, 17,516 RUP |

The [checked set difference](audited-ledger-754.json) removes exactly these three and no other earlier role. **754** conservative, **732** conditional older-name, **398** separate one-indispensable. The matched ledger does not establish the separate no-distinct-bank diamond entrance. Hand plus independently exact replay, no whole-five or Lean claim.

```sh
sha256sum -c SHA256SUMS
cat three-original-diamond-books.tar.xz.part-* > proof.tar.xz
printf '%s  %s\n' f30c45da884f63ef126a04eb48a20854a510c2dd293e1ad23db0e9906e868a77 proof.tar.xz | sha256sum -c -
tar xJf proof.tar.xz && cd export
sha256sum -c SHA256SUMS
for a in *.tar.xz; do tar xJf "$a"; done
for d in */; do (cd "$d"; env -i PATH=/usr/bin:/bin python3 -B -I -S check_join.py); done
```

No GitHub Actions.
