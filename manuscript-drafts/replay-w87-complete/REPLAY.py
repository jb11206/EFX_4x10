"""Full standard-library replay of the original analytical Pro087 proof.

Run python3 -I -S -B REPLAY.py from any working directory.  All archive
parts are local. No network, external solver, Lean or Actions is invoked.
The saved original structural dependencies remain the cited written results.
"""
import argparse
import hashlib
import io
import json
from pathlib import Path,PurePosixPath
import subprocess
import sys
import tarfile
import tempfile

HERE=Path(__file__).resolve().parent
PACKETS=HERE/'continuation-2026-12-07'
def sha(b):return hashlib.sha256(b).hexdigest()

def unpack(index_name,manifest_name,destination):
    index=json.loads((PACKETS/index_name).read_text())
    parts=[]
    for item in index['parts']:
        data=(PACKETS/item['file']).read_bytes()
        assert len(data)==item['bytes']and sha(data)==item['sha256']
        parts.append(data)
    data=b''.join(parts)
    assert len(data)==index['archive_bytes']and sha(data)==index['archive_sha256']
    with tarfile.open(fileobj=io.BytesIO(data),mode='r:gz')as tf:
        for item in tf.getmembers():
            path=PurePosixPath(item.name)
            assert item.isfile()and not path.is_absolute()and '..'not in path.parts
            assert not item.name.endswith('.lean')
            target=destination/Path(*path.parts)
            target.parent.mkdir(parents=True,exist_ok=True)
            payload=tf.extractfile(item).read()
            if target.exists():assert target.read_bytes()==payload
            else:target.write_bytes(payload)
    manifest=json.loads((destination/manifest_name).read_text())
    for item in manifest['files']:
        payload=(destination/item['path']).read_bytes()
        assert len(payload)==item['bytes']and sha(payload)==item['sha256']
    print('PASS archive',index['archive'],index['archive_sha256'],flush=True)

def final_bridge(packet):
    stock=json.loads((packet/'continuation2/commonbank/cold_stock/v3/receipt/closure-survivors.json').read_text())
    terminal=json.loads((packet/'continuation2/finite/EXACT-TERMINALS/v3-source-roster.json').read_text())
    expected={b['catalogue_index']:b for b in stock}
    assert len(expected)==len(stock)==len(terminal)==115
    count=0
    for b in terminal:
        original=expected.pop(b['catalogue_index'])
        assert all(b[k]==original[k]for k in ('activeA','activeB'))
        for i,o in enumerate(b['orientations']):
            assert o['nominee']==('A','B')[i]
            records=[]
            for s in o['sources']:
                assert s['g']not in s['U']
                records.append((''.join(sorted(s['U']+s['g'])),s['T'],s['V'],s['g'],s['H'],
                                'B'if s['mode']=='J'else s['mode']))
            old=list(map(tuple,original['final_sources'][i]))
            assert len(records)==len(set(records))==len(old)
            assert set(records)==set(old)
            count+=len(records)
    assert not expected and count==7367
    print('PASS exact final source bridge:115 books,7367 physical alternatives',flush=True)

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--skip-earlier-census',action='store_true')
    args=ap.parse_args()
    with tempfile.TemporaryDirectory(prefix='pro087-full-replay-',dir=HERE.parent)as tmp:
        packet=Path(tmp)
        unpack('SOURCE-ARCHIVE-PARTS.json','SOURCE-REDUCTION-MANIFEST.json',packet)
        unpack('TERMINAL-ARCHIVE-PARTS.json','TERMINAL-MANIFEST.json',packet)
        def run(script,*arguments):
            path=script if isinstance(script,Path)else packet/script
            print('REPLAY',path.name,flush=True)
            subprocess.run([sys.executable,'-I','-S','-B',str(path),*map(str,arguments)],
                           cwd=packet,check=True)
        if not args.skip_earlier_census:
            run(HERE/'exact/replay.py','--independent')
        run('continuation2/source-package/verify_input_bridge.py',HERE/'exact',packet)
        selected=packet/'selected-replay.json'
        run('continuation2/finite/select_sources.py',
            packet/'graph_structure/reciprocity-source-placements.json',selected)
        assert selected.read_bytes()==(packet/'continuation2/finite/selected-source-roster.json').read_bytes()
        stock=packet/'continuation2/commonbank/cold_stock'
        audit='continuation2/book908/cold_stock_audit/'
        run(audit+'check_ledger.py',packet/'continuation2/finite/selected-source-roster.json',
            stock/'receipt/closure-ledger.jsonl.gz')
        run(audit+'check_v2.py',stock/'receipt/closure-survivors.json',stock/'v2/receipt/closure-ledger.jsonl.gz')
        run(audit+'check_v3.py',stock/'v2/receipt/closure-survivors.json',stock/'v3/receipt/closure-ledger.jsonl.gz')
        final_bridge(packet)
        # Fresh physical scope reconstruction, followed by all56 independent
        # literal-root, integer-cancellation and RUP certificate checks.
        run('continuation2/book908/scope_audit/check_scope.py')
        run('continuation2/book908/scope_audit/check_final_cover.py')
        report=json.loads((packet/'continuation2/book908/scope_audit/final-cover-receipt.json').read_text())
        assert report['complete_original_frontier_cover']and report['remaining_books']==[]
        assert report['source_books']==115 and report['pure_books']==112 and report['marked_books']==3
        print('PASS FULL ORIGINAL PRO087:3119 -> 649 -> 523 -> 517 -> 513 -> 442 -> 153 -> 148 -> 115 -> 0',flush=True)

if __name__=='__main__':main()
