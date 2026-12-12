from pathlib import Path
import tempfile,tarfile,subprocess,json,sys,shutil,os
# Argument: extracted original G06 root.
def main(root):
 for kind in ('physical','price'):
  with tempfile.TemporaryDirectory() as tmp:
   with tarfile.open(next(root.rglob('*height6.tgz'))) as t:t.extractall(tmp,filter='data')
   d=next(Path(tmp).rglob('height6-all-six'))
   fn=d/'tapes'/('0.exact-words.json'if kind=='physical'else'0.bills.json');v=json.loads(fn.read_bytes())
   if kind=='physical':
    w=v[0][1];assert w[1]&w[2]==0 and w[2];w[1]|=w[2]&-w[2]
   else:v['bills'][0][1][0]+=1
   fn.write_text(json.dumps(v));r=subprocess.run([sys.executable,'-B','replay.py'],cwd=d,capture_output=True,env={'PATH':os.defpath,'LC_ALL':'C','PYTHONDONTWRITEBYTECODE':'1'})
   if not (r.returncode and b'AssertionError' in r.stderr):raise ValueError((kind,r.returncode,r.stderr[-500:]))
   print('Rejected actual G06 '+kind+' corruption.',flush=True)
if __name__=='__main__':main(Path(sys.argv[1]))
