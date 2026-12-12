# Worksheets 43 and 53: two active rows and no three-cover

The branch proof uses a shared actual-source and bank lemma. The original-price reduction and hand cases are included. The finite geometry check establishes the stated shape classification and does not prove the source hypotheses.

From an empty directory, extract both `w43-w53-reader.tar.xz` and the checked [W46/W57 archive](../replay-w46-w57/README.md) into the same directory. The latter supplies the shared geometry module and smaller-agent arguments.

```sh
printf '%s  w43-w53-reader.tar.xz\n' aa1a0ff43092235a43e0b131d9f167e01a287889b454fbddfa5ded146d8b36bf | sha256sum -c
tar -xJf w43-w53-reader.tar.xz
python3 -SB mathematics/check_two.py
```

The Python command imports the supplied sibling geometry module; run it in the empty, extracted reader directory without a custom PYTHONPATH.

Read `mathematics/W043.md` and `mathematics/W053.md` for the arguments.
