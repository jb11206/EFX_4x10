"""Reassemble and verify the saved Pro079 final proof capsule using stdlib."""

import hashlib
import json
from pathlib import Path
import tempfile


ROOT = Path(__file__).resolve().parent


def sha256(path):
    digest = hashlib.sha256()
    with path.open('rb') as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b''):
            digest.update(block)
    return digest.hexdigest()


def main():
    manifest = json.loads((ROOT / 'FINAL-ARCHIVE-PARTS.json').read_text())
    name = manifest['archive_filename']
    assert Path(name).name == name
    target = ROOT / name
    if target.exists():
        assert target.stat().st_size == manifest['archive_bytes']
        assert sha256(target) == manifest['archive_sha256']
        print('Existing archive verified: ' + name)
        return
    temporary = None
    try:
        with tempfile.NamedTemporaryFile(dir=ROOT, prefix='pro079-archive-', delete=False) as out:
            temporary = Path(out.name)
            for record in manifest['parts']:
                assert Path(record['filename']).name == record['filename']
                part = ROOT / record['filename']
                data = part.read_bytes()
                assert len(data) == record['bytes'], record['filename']
                assert hashlib.sha256(data).hexdigest() == record['sha256'], record['filename']
                blob = hashlib.sha1(b'blob ' + str(len(data)).encode() + b'\0' + data).hexdigest()
                assert blob == record['git_blob_sha1'], record['filename']
                out.write(data)
        assert temporary.stat().st_size == manifest['archive_bytes']
        assert sha256(temporary) == manifest['archive_sha256']
        assert not target.exists(), 'Target appeared during assembly; inspect it first.'
        temporary.rename(target)
        temporary = None
        print('Archive assembled and verified: ' + name)
        print(manifest['archive_sha256'])
    finally:
        if temporary is not None:
            temporary.unlink(missing_ok=True)


if __name__ == '__main__':
    main()
