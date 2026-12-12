from pathlib import Path
import hashlib,json,re,subprocess,sys
P=Path(__file__).resolve().parent
def check(ok,msg):
    if not ok: raise ValueError(msg)
M=json.loads((P/'MANIFEST.json').read_text())
for f,h in M.items():
    check(hashlib.sha256((P/f).read_bytes()).hexdigest()==h,'wrong authority: '+f)
proofs={p.name for p in (P/'proof').glob('*.md')}
prov=json.loads((P/'SOURCE-PROVENANCE.json').read_text())
check(proofs==set(prov) and len(proofs)==24,'unexpected original portfolio')
check(all(re.fullmatch(r'[0-9a-f]{40}',x['original_blob']) for x in prov.values()),'historical source pointer')
for f in [P/'README.md',*(P/'proof').glob('*.md')]:
    for s in re.findall(r'\]\(([^ )]+)\)',f.read_text()):
        x=s.split('#')[0]
        if not x or x=='../../replay-w3-complete/README.md':continue
        check(not x.startswith('http') and (f.parent/x).is_file(),f'{f.name}: orphan link {x}')
for f in ('stock.py','sixcut.py'):
    subprocess.run([sys.executable,'-I','-B','-S',str(P/f)],cwd=P,check=True)
print('W109: 24 written authority objects; actual-spare bridge, original terminal dispatch and two supplemental checks. Conditional on W2/W3.')
