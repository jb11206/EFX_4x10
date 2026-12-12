"""Full local join. Python 3 and a C++17 compiler on PATH; never run Python -O."""
from pathlib import Path
import sys,subprocess,json,hashlib
p=Path(__file__).resolve().parent
def need(c,msg):
 if not c:raise ValueError(msg)
def readback(label,d,cmd,receipt):
 out=subprocess.check_output([sys.executable,'-I','-S','-B',*cmd],cwd=p/d)
 need(out==(p/d/receipt).read_bytes(),label+' receipt mismatch')
 print(label,'PASS',flush=True)
if __name__=='__main__':
 need(sys.flags.optimize==0,'assertions must be enabled')
 for f,h in json.loads((p/'SHA256.json').read_bytes()).items():
  need(hashlib.sha256((p/f).read_bytes()).hexdigest()==h,'wrong reader input: '+f)
 readback('Cold: no-cross hand + exact A/D + pure append','a-113/cold',['check.py'],'COLD.json')
 readback('Hot original 2/2/4','b-113',['final/check.py'],'final/COLD.json')
 readback('Hot original 2/3/3','c-113',['q/replay.py','q/first/manifest.json','q/last/manifest.json'],'COLD.json')
 readback('Hot original 3/2/3','e-113',['replay.py'],'COLD.json')
 readback('Hot original 4/2/2','f-113',['check.py'],'COLD.json')
 readback('Physical hot join: 51 before offer splitting','c-113/hot-join',['check.py'],'RESULT.json')
 subprocess.run([sys.executable,'-I','-B','-S',str(p/'check-sample.py')],check=True)
 print('W113 local reader PASS, conditional on W2/W3 and the original same-marker individual cap-ten lemma; one worksheet.')
