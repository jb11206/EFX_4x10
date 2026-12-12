"""Gate-free eleven-edge extension of the adjacent source checker (one extra row layer)."""
from pathlib import Path
import hashlib,shutil,tempfile,subprocess,sys,json
H=Path(__file__).resolve().parent
L=H.parent/'no-three-cover-low'
EXPECTED=json.loads((H/'expected.json').read_text())
def edit(s,a,b):
    if s.count(a)!=1:raise ValueError(('unknown generator',a))
    return s.replace(a,b)
with tempfile.TemporaryDirectory(prefix='two-active-eleven-') as t:
    d=Path(t)
    names=('structure_scan.py','source_check.py','independent_audit.py')
    for name in names:
        s=(L/name).read_text()
        if hashlib.sha256(s.encode()).hexdigest()!=EXPECTED[name]:raise ValueError('unrecognised low-band source')
        if name==names[0]:
            s=edit(s,'if len(es) <= 10:','if len(es) <= 11:')
            s=edit(s,'if len(core) + sum(ds) > 10:', 'if len(core) + sum(ds) > 11:')
        if name==names[2]:
            s=edit(s,'if k * (k-1) // 2 + sum(tails) > 10:','if k * (k-1) // 2 + sum(tails) > 11:')
            s=edit(s,'assert len(result) == 39','assert len(result) == 48')
        (d/name).write_text(s)
    (d/'input.json').write_text('[11,1714]')
    for name,args in zip(names,[[],['structure_records.json'],[]]):
        r=subprocess.run([sys.executable,'-I','-S','-B',name,*args],cwd=d,check=True,capture_output=True,text=True)
    for f in ('structure_records.json','source_check_ledger.json'):
        if hashlib.sha256((d/f).read_bytes()).hexdigest()!=EXPECTED[f]:raise ValueError(f)
    if 'Exact source-count digest: '+EXPECTED['source_counts'] not in r.stdout.splitlines():raise ValueError('physical-source digest')
    print(r.stdout.strip().split('PASS:')[-1]);print('PASS: 1,714 unrestricted eleven-edge books; both original slots audited.')
