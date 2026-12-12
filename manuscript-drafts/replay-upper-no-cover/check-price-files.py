"""Verify the ten price-input sets and the seven companion hand archives.

Run with python3 -ISB check-price-files.py. No mathematical replay is performed.
"""
from collections import Counter
from hashlib import sha256
from pathlib import Path
import json
import re
import tarfile

ROOT = Path(__file__).resolve().parent
PINS = '61bc46f40707b842bcf4f0d33e4717a94aa02007018ff7d8d153cad41915eac4'


def require(ok, item):
    if not ok:
        raise SystemExit("Input mismatch: " + str(item))


def under(root, rel):
    require(rel and not rel.startswith("/") and
            all(x not in ("", ".", "..") for x in rel.split("/")), rel)
    p = root / rel
    require(p.is_file() and p.resolve(strict=True) == p, rel)
    return p


def digest(p):
    return sha256(p.read_bytes()).hexdigest()


def check(root=ROOT):
    manifest = under(root, "price-files.json")
    require(digest(manifest) == PINS, "price-files.json")
    log = json.loads(manifest.read_bytes())
    dirs = log["price_inputs"]
    prices = root / "prices"
    require(prices.resolve() == prices and
            {p.name for p in prices.iterdir()} == set(dirs), "price directories")
    actual = Counter()
    file_count = 0
    for stem, (number, seal, count, charts) in dirs.items():
        folder = prices / stem
        s = under(folder, "SHA256SUMS")
        require(digest(s) == seal, s)
        rows = s.read_text(encoding="utf-8").splitlines()
        expected = {"SHA256SUMS"}
        for row in rows:
            match = re.fullmatch(r"([0-9a-f]{64})  (?:\./)?([-.0-9A-Za-z_]+)", row)
            require(match, row)
            wanted, label = match.groups()
            require(label not in expected, label)
            expected.add(label)
            p = under(folder, label)
            require(digest(p) == wanted, p)
        require(len(rows) == count and
                expected == {p.name for p in folder.iterdir()}, folder)
        require(len(json.loads((folder / "menu.json").read_bytes())) == charts, stem)
        if "proofs.json" in expected:
            require(len(json.loads((folder / "proofs.json").read_bytes())) == charts, stem)
        else:
            require({f for f in expected if f.startswith("proof")} ==
                    {f"proof{j}.json" for j in range(1, charts + 1)}, stem)
        file_count += count
        actual[number] += charts
    require(file_count == 622 and dict(actual) ==
            {14:5198, 15:415, 16:105, 17:19, 18:3}, "price coverage")
    for n, h in log["constructors"].items():
        require(digest(under(root, n)) == h, n)
    require(len(log["constructors"]) == 18, "constructor coverage")
    chapters = {}
    for n, h in log["hand_archives"].items():
        path = under(root.parent, n)
        require(digest(path) == h, n)
        with tarfile.open(path, "r:xz") as book:
            for entry in book:
                if entry.isdir():
                    continue
                name = entry.name.removeprefix("./")
                require(entry.isfile() and name not in chapters and
                        not name.startswith("/") and
                        all(x not in ("", ".", "..") for x in name.split("/")), name)
                chapters[name] = sha256(book.extractfile(entry).read()).hexdigest()
    for name, h in log["source_chapters"].items():
        require(chapters.get(name) == h, name)
    for name, h in log["other_inputs"].items():
        require(digest(under(root.parent, name)) == h, name)
    return "Intact: 10 price directories (5,740 chart inputs), 18 constructor bindings, 7 hand archives. No mathematical replay."


if __name__ == "__main__":
    print(check())
