"""Regenerate Pro087's necessary support census and exact physical residual.

Run with Python's standard library only: python3 -IB replay.py
Add --independent to repeat the separately implemented census/source audits.
All large intermediates are regenerated in an automatically removed local
temporary directory. No repository connection, solver, Lean or CI is used.
"""
import gzip
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import argparse

HERE=Path(__file__).resolve().parent
SCRIPTS=['catalogue.py','source_screen.py','source_placements.py',
         'escrow_screen.py','spare_screen.py','reciprocity_screen.py','compact_data.py']
expected=json.loads((HERE/'SUMMARY.json').read_text())
parser=argparse.ArgumentParser(description=__doc__)
parser.add_argument('--independent',action='store_true')
args=parser.parse_args()
independent=args.independent
with tempfile.TemporaryDirectory(prefix='pro087-replay-',dir=HERE) as name:
    work=Path(name)
    for script in SCRIPTS:
        shutil.copyfile(HERE/script,work/script)
    stages=[('catalogue.py','--out','catalogue.json'),
            ('source_screen.py','catalogue.json'),('source_placements.py',),
            ('escrow_screen.py',),('spare_screen.py',),
            ('reciprocity_screen.py',),('compact_data.py',)]
    for args in stages:
        result=subprocess.run([sys.executable,'-I','-B',*args],cwd=work,
                              text=True,stdout=subprocess.PIPE,stderr=subprocess.PIPE)
        if result.returncode:
            sys.stdout.write(result.stdout)
            sys.stderr.write(result.stderr)
            raise SystemExit(result.returncode)
        print('checked',args[0],flush=True)
    actual=json.loads((work/'SUMMARY.json').read_text())
    assert actual==expected,(actual,expected)
    for directory in (HERE,work):
        cb=(directory/'support-catalogue.json').read_bytes()
        rb=gzip.decompress((directory/'remaining-sources.json.gz').read_bytes())
        assert hashlib.sha256(cb).hexdigest()==expected['support_catalogue_sha256']
        assert hashlib.sha256(rb).hexdigest()==expected['remaining_sources_uncompressed_sha256']
    if independent:
        checks=[('mixed_census_audit.py','catalogue.json'),
                ('mixed_source_audit.py','catalogue.json','mixed-source-audit.json'),
                ('enhanced_source_audit.py','.')]
        for check in checks:
            shutil.copyfile(HERE/'independent'/check[0],work/check[0])
            result=subprocess.run([sys.executable,'-I','-B',*check],cwd=work,
                                  text=True,stdout=subprocess.PIPE,stderr=subprocess.PIPE)
            if result.returncode:
                sys.stdout.write(result.stdout)
                sys.stderr.write(result.stderr)
                raise SystemExit(result.returncode)
            print('independently checked',check[0],flush=True)
        report=json.loads((work/'enhanced-source-audit.json').read_text())
        assert report==json.loads((HERE/'independent'/'enhanced-source-audit.json').read_text())
print('PASS supports 3119 -> 649 -> 523 -> 517 -> 513; actual-source-spare candidates 39431')
