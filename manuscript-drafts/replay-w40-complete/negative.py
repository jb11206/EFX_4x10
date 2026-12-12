"""Real G50 sole-edge chart 1: one physical overlap, one false integer cancellation."""
from pathlib import Path
import sys,subprocess,os
if not __debug__:raise RuntimeError('assertions required')
root=Path(sys.argv[1]).resolve()
d=root/'G50-solepair'
run=r"""from pathlib import Path
import sys
d=Path(sys.argv[1]);sys.path.insert(0,str(d))
from boards import board
from kernel import validate,read,rup
w=read(d/'1.exact-words.json');j=read(d/'1.bills.json');kind=sys.argv[2]
if kind=='physical':
 m=w[0][1];assert m[1] and m[2] and not m[1]&m[2];m[1]|=m[2]&-m[2]
elif kind=='price':j['bills'][0][1][0]+=1
else:assert kind=='clean'
F,C=validate(board(1,w),j['extra'],j['bills']);print(rup(C,(d/'1.lrat').read_text(),len(F)))
"""
for n in ('clean','physical','price'):
 r=subprocess.run([sys.executable,'-I','-B','-S','-c',run,str(d),n],cwd=d,capture_output=True)
 if n=='clean':assert r.returncode==0,r.stderr
 else:assert r.returncode and b'AssertionError' in r.stderr and (b'boards.py' if n=='physical' else b'kernel.py') in r.stderr,(n,r.stderr[-700:])
 print(n,('passed'if n=='clean' else 'wrong genuine G50 data rejected'))
