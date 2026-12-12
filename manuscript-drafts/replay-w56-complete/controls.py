"""Negative controls on actual physical G05 chart 5, signed price vector and the W56 graph partition."""
from pathlib import Path
import argparse,hashlib,json,os,sys,tarfile,tempfile,subprocess
if not __debug__:raise RuntimeError('assertions required')
a=argparse.ArgumentParser();a.add_argument('g05',type=Path);q=a.parse_args();p=q.g05.resolve()
assert hashlib.sha256(p.read_bytes()).hexdigest()=='53497c587dd8217228fe9689a299dc0c58b63be1b08ff268a0da5e64723f2daf'
D=Path(__file__).resolve().parent
with tempfile.TemporaryDirectory()as temp:
 t=Path(temp)
 with tarfile.open(p) as arc:arc.extractall(t,filter='data')
 sub=next(t.rglob('seven_actual.py')).parent
 call="""from pathlib import Path
import sys
p=Path(sys.argv[1]);sys.path.insert(0,str(p));from seven_actual import CARDS,board
from kernel import read,validate,rup
d=p/'tapes';w=read(d/'5.exact-words.json');j=read(d/'5.bills.json');kind=sys.argv[2]
if kind=='physical':
 r=w[0][1];assert r[1] and r[2] and not r[1]&r[2];r[2]|=r[1]&-r[1]
elif kind=='price':j['bills'][0][1][0]+=1
else:assert kind=='clean'
F,L=validate(board(5,w),j['extra'],j['bills']);print(len(w),len(j['bills']),rup(L,(d/'5.lrat').read_text(),len(F)))"""
 for kind in ['clean','physical','price']:
  c=subprocess.run([sys.executable,'-I','-S','-B','-c',call,str(sub),kind],cwd=sub,capture_output=True)
  if kind=='clean':assert c.returncode==0,c.stderr
  else:assert c.returncode and b'AssertionError' in c.stderr,(kind,c.stderr[-480:])
  print(kind,'original G05 chart test passed',flush=True)
 s=(D/'dispatch/census.js').read_text()
 for src,bad,needle in [('matching:"03 15 26",coldCrosses:["05/13"','matching:"03 15 26",coldCrosses:["01/13"','a purported cold pair is present'),('const COVERED=["06 16 26 36 45 46 56"','const COVERED=["01 02 03 04 05 12 16"','')]:
  assert s.count(src)==1;m=t/'census-mutated.js';m.write_text(s.replace(src,bad));c=subprocess.run(['node',str(m)],cwd=t,capture_output=True,text=True)
  assert c.returncode and 'Error:' in c.stderr and needle in c.stderr,c.stderr[-500:];print('Rejected original W56 '+('false cold crossed pair' if needle else 'duplicate graph in signed catalogue'),flush=True)
