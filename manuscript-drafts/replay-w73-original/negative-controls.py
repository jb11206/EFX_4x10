"""Optional negative controls. Run after the positive replay; do not edit its original bank."""
from pathlib import Path
import sys,hashlib,json,gzip,runpy,copy
def check(b,s):
 if not b:raise ValueError(s)
if len(sys.argv)!=2 or sys.flags.optimize:raise SystemExit('usage: python3 -IBS negative-controls.py PREVIOUS_NEW_OUTPUT')
p=Path(sys.argv[1]).resolve()/'results/a2-exact9-62-allkey-23'
verify=runpy.run_path(str(p/'verify.py'))['verify']
with gzip.open(p/'chart2.json.gz')as f:obj=json.load(f)
def bad(name,part,change,expected):
 # Make each mutation in memory, after transport checks. Isolate the changed part.
 v=dict(obj);v[part]=copy.deepcopy(v[part]);change(v[part])
 try:verify(v,2)
 except (ValueError,AssertionError)as e:
  check(expected in str(e),name+': failed for a different reason: '+str(e));print(name+': rejected ('+expected+')');return
 raise RuntimeError('accepted '+name)
def offbyone(bills):bills[0][1][0]+=1
def remove_final(clauses):clauses[:]=[c for c in clauses if c]
bad('omit a reconstructed physical-source clause','B',lambda c:c.pop(),'base reconstruction mismatch')
bad('change one signed price multiplier','bill',offbyone,'nonzero cancellation')
bad('delete the empty RUP conclusion','RUP',remove_final,'no final empty clause')
