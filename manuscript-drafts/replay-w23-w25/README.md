# Worksheets 23–25: two active rows and an unbalanced double-star

One shared argument covers the complete original W23–W25 family. Its three distinct inlets are the large-centre row alone funding the central pair (W23), both rows funding it (W24), or the small-centre row alone funding it (W25). These are not all five-pair worksheets. The argument uses the original W2 and W3 source theorems at a fixed physical marker and unchanged prices.

Read the [case-to-record index](../w23-w25-source-records/README.md). The shared inputs are the [Worksheet 3 source proof](../replay-w3-complete/W3.tar.xz) (`PROOF.md`, “An attained maximum and the last spare good”) and the [Worksheet 2 funding result](../replay-w2-neutral-reading/W2-NEUTRAL-READING.tar.xz) (opening of `ROUTER.md`). The latter gives existence of a complete allocation, not preservation of the original receipts.

## Checking the evidence

From this directory, with Python 3.12, GNU tar, xz and sha256sum available, use a new subdirectory so that extraction cannot replace this page.

```sh
set -eu
mkdir checked-w23-w25
cat evidence.tar.xz.part00 evidence.tar.xz.part01 evidence.tar.xz.part02 > checked-w23-w25/evidence.tar.xz
cd checked-w23-w25
printf '%s\n' '914359b85885b0cb65af4b0bf194a53f586647ca2cb6c49c537e2cbc0c84111f  evidence.tar.xz' | sha256sum -c -
tar -xJf evidence.tar.xz
sha256sum -c SHA256SUMS
python3 -I -B -S check-family.py
```

The extracted `README.md` introduces `hand/COMMON.md` and `hand/W23.md` through `hand/W25.md`. The archive uses neutral ownership and time fields. All 68 files in the nested evidence archive, including its 63 compressed data files and four checking scripts, are unchanged. In the outer checker only the digest of the repacked evidence archive changes. The instructions above reproduce the checks; rebuilding the reading edition is not itself an arithmetic check or a Lean verification.
