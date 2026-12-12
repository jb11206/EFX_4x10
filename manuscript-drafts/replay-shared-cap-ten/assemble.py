"""Reassemble the exact original cap-ten archive from ordered binary chunks."""
import hashlib
import sys
from pathlib import Path

SOURCE = Path(__file__).resolve().parent / "parts"
EXPECTED_GIT = "1471330af413f1fd5f777e435c0f3a2969b688ad"
EXPECTED_SHA256 = "046736e7ff63c36765ebcdba3ca36e07e7d79f3ed8442ef84ee1aa2cecd5e79b"
CHUNKS = ["e4a124bc474c241e2013f60f82446ed3e283062c","2ba635e91dae13809fa4d9c4684ea20aa5d11607","0a178f904b5687f086e2a610c358b656d301b82a","b7177a0e97e888b5edf2410d3af8a87083d751a8","fd52841ee0fce4a0237835ee5a12f5f8c4a311c6","0b153a1d0f3ef6364c32d87972114f6eb8c4b057","657dd49c31427b38658545f6fffaac6de707b4e9","4641ca0cf903d47785f17fcaa48ccdf0a61d0305"]
def require(ok, why):
    if not ok:
        raise ValueError(why)
def git_blob(data):
    return hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()
def main():
    require(len(sys.argv) == 2, "usage: assemble.py NEW_ARCHIVE")
    target = Path(sys.argv[1])
    names = [f"individual-cap-ten-replay.tgz.part-{i:02d}" for i in range(len(CHUNKS))]
    require({p.name for p in SOURCE.iterdir()} == set(names), "part roster mismatch")
    parts = [(SOURCE / name).read_bytes() for name in names]
    require([git_blob(p) for p in parts] == CHUNKS, "chunk identity mismatch")
    data = b"".join(parts)
    require(len(data) == 3596956 and git_blob(data) == EXPECTED_GIT and
            hashlib.sha256(data).hexdigest() == EXPECTED_SHA256, "wrong assembled archive")
    with target.open("xb") as f:
        f.write(data)
    print("PASS: exact cap-ten archive reconstructed")
if __name__ == "__main__":
    main()
