"""Compare the fresh 503-record residual with the exact input used by the next filter."""

import base64
import gzip
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent / "workings" / "finite-source-screen"
NAME = "source_check_survivors.json"
EXPECTED = "32a7abdf684f98ffc09407036a8970da51d5eadce339f5fde5ab3d9202f39d88"


def require(ok, reason):
    if not ok:
        raise SystemExit("FAIL: " + reason)


def object_from_pairs(pairs):
    obj = dict(pairs)
    require(len(obj) == len(pairs), "duplicate JSON key")
    return obj


def main():
    fresh = ROOT / NAME
    packed = ROOT / (NAME + ".gz.b64")
    recorded = ROOT / "generated-sha256.json"
    for item in (fresh, packed, recorded):
        require(item.is_file() and not item.is_symlink(), "missing or non-regular input: " + item.name)
    digests = json.loads(recorded.read_bytes(), object_pairs_hook=object_from_pairs)
    require(digests[NAME] == EXPECTED, "unexpected recorded digest")
    raw = fresh.read_bytes()
    require(hashlib.sha256(raw).hexdigest() == EXPECTED, "regenerated residual changed")
    encoded = b"".join(packed.read_bytes().split())
    compact = gzip.decompress(base64.b64decode(encoded, validate=True))
    rows = json.loads(compact, object_pairs_hook=object_from_pairs)
    require(isinstance(rows, list) and len(rows) == 503, "wrong number of packaged records")
    # The producer uses json.dump(..., indent=2), without a trailing newline.
    # Compare every field and its order, including both oriented source lists.
    require(json.dumps(rows, indent=2, allow_nan=False).encode() == raw,
            "packaged records differ from the regenerated residual")
    print("PASS: the 503 packaged records match the regenerated residual.")


if __name__ == "__main__":
    main()
