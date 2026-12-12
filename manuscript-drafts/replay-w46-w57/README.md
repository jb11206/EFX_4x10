# Worksheets 46 and 57: original-price hand cases with a triangle

The package includes one six-edge shape and three seven-edge shapes, with their original-price arguments and the three smaller-agent lemmas they use. A separate physical graph check independently reconstructs the exact shape reduction; the hand arguments require the shared original one-free inlet.

```sh
printf '%s  w46-w57-reader.tar.xz\n' e1f69430b1ca7ed9767dc1d26ddee33b76e6dba4db1795bd52c2868b40f070eb | sha256sum -c
tar -xJf w46-w57-reader.tar.xz
python3 -ISB mathematics/graph_check.py
```

Start with the archive's `mathematics/README.md`. The finite geometry check is optional for reading the hand arguments and does not establish their numerical hypotheses.
