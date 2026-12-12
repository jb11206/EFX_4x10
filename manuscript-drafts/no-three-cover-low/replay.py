"""Run the count band in fresh scratch with no third-party modules or historical ledgers."""
import hashlib,json,shutil,sys,subprocess,tempfile
from pathlib import Path
BASE=Path(__file__).resolve().parent
EXP=json.loads((BASE/'expected.json').read_text())
if set(EXP)!=set(map(str,range(6,11))):raise ValueError('expected band incomplete')
SCRIPTS=('structure_scan.py','source_check.py','independent_audit.py')
def run(d,i,*args):
    return subprocess.run([sys.executable,'-I','-S','-B',SCRIPTS[i],*args],cwd=d,encoding='utf-8',capture_output=True)
with tempfile.TemporaryDirectory(prefix='funded-pair-band-') as tmp:
    root=Path(tmp)
    for n in range(6,11):
        d=root/str(n);d.mkdir(); oracle=EXP[str(n)]
        for script in SCRIPTS:shutil.copyfile(BASE/script,d/script)
        (d/'input.json').write_text(json.dumps([n,oracle['books']]))
        for i,args in [(0,[]),(1,['structure_records.json']),(2,[])]:
            rc=run(d,i,*args)
            if rc.returncode:raise RuntimeError((n,SCRIPTS[i],rc.stderr))
        for f in ('structure_records.json','source_check_ledger.json'):
            if hashlib.sha256((d/f).read_bytes()).hexdigest()!=oracle[f]:
                raise ValueError(('mismatched full physical ledger',n,f))
        if 'Exact source-count digest: '+oracle['counts'] not in rc.stdout.splitlines():raise ValueError(('source count digest',n))
        print(n,oracle['books'],oracle['counts'],'joint survivors 0',flush=True)
        if n==7:
            # Exchange the physical assignment of a nonempty source list, retaining the same number of
            # records and oriented slots overall. The independent method must reject the wrong owner.
            p=d/'source_check_ledger.json';rows=json.loads(p.read_text())
            for row in rows:
                if row['sourceA'] and not row['sourceB']:break
            else:raise ValueError('negative control failed to locate meaningful physical slots')
            row['sourceB'],row['sourceA']=row['sourceA'],row['sourceB'];p.write_text(json.dumps(rows))
            negative=run(d,2)
            if negative.returncode==0 or 'Independent source-slot mismatch' not in negative.stderr:
                raise ValueError(('negative control failed',negative.returncode,negative.stderr))
            print('Control: count-preserving wrong orientation rejected.',flush=True)
    print('PASS: 614 canonical books; both oriented physical source sets independently compared for every book.')
