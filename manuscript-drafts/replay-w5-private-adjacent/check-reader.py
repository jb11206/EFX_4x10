"""Read-only source/role verification. Archived numerical programs are not imported."""
import hashlib,json,re,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parent
def check(ok,msg):
    if not ok:raise ValueError(msg)
def sha(data):return hashlib.sha256(data).hexdigest()
def load(rel):return json.loads((ROOT/rel).read_bytes())
def main():
    manifest=load('CONTENTS.json')
    for rel,h in manifest.items():
        p=ROOT/rel
        check(not p.is_symlink() and p.is_file() and sha(p.read_bytes())==h,'wrong source: '+rel)
    s=load('SOURCE-CUSTODY.json');r=load('results/FOUR-CONE-RECORD.json')
    check(s['original_transport_sha256']=='e6c10524aa1e1111c709d655385177b997a64b8430c30989f0161f85840ec893','carrier')
    wanted={'double-hybrid-geometries.py','double-hybrid-replay.py',*(f'double-hybrid-{k}-certificate.json.gz' for k in range(4))}
    check({p.name for p in (ROOT/'source').iterdir()}==wanted,'incorrect Python sources or price files')
    for item in s['source']:
        check(manifest[item['file']]==item['sha256'],'unbound mathematical material'); 
        if item['file'].startswith('source/'):check(item['sha256']==item['precursor_sha256'],'changed original price input')
    check(set(r['native_outputs'])==set('0123') and r['whole_W5'] is False and r['fresh_single_uninterrupted_all_four'] is False,'scope')
    expected=[];hashes=('ad010772f1f27becf32805bae2eaf20cba96769a3e19f13ac6d2b0977bf69564','6cff32d813b1adf34dcefd0d551d329deae34458b7560654777d4e331db6abf4','d6a5299c143e3b754fa3f5174a176bfa1e90bd8ab8236c574502a68fef39f409','69d607879c156a8db2b6423aa927a8c39254852c1eab1de6d532a71af2699229')
    for k,h in enumerate(hashes):
        o=r['native_outputs'][str(k)];b=(ROOT/o['output']).read_bytes();lines=b.splitlines(keepends=True)
        check(o['raw_output_sha256']==sha(b)==h and len(lines)==2 and b.startswith(f'original double hybrid {k}: '.encode()),'wrong native role')
        check(o['native_exit']==0 and not o['native_stderr_bytes'] and sha(lines[0])==o['unmodified_native_line_sha256'],'incorrect process facts')
        expected.append(lines[0])
    check(b''.join(expected)==(ROOT/'results/native-four-expected.stdout').read_bytes(),'wrong four-line comparison')
    for p in [ROOT/'README.md',*(ROOT/'hand').glob('*.md')]:
        body=p.read_text()
        for x in re.findall(r'\[[^\]\n]*\]\(([^)\s]+)\)',body):
            q=p.parent/x;check(':' not in x and not x.startswith('/') and q.is_file() and ROOT in q.resolve().parents,'missing or external link: '+x)
        for n in re.findall(r'`([A-Z][A-Z0-9_-]+\.md)`',body):
            check((p.parent/n).is_file(),'missing named hand source: '+n)
    print('Bound four earned isolated price results, six unmodified numerical inputs, hand dependencies and separate reverse append. No price proof was run.')
if __name__=='__main__':
    try:main()
    except (ValueError,OSError,KeyError) as e:sys.exit('REFUSED: '+str(e))
