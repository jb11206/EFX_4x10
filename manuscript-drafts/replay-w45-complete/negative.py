from pathlib import Path
import tempfile,subprocess,json,sys,shutil,os
def main(root):
 for kind in ('physical','price'):
  with tempfile.TemporaryDirectory()as tmp:
   d=Path(tmp);orig=next(root.rglob('replay_chart.py')).parent
   for p in orig.iterdir():
    if p.is_file() and (p.suffix=='.py' or p.name.startswith(('0.','1.'))):shutil.copyfile(p,d/p.name)
   k=0 if kind=='physical'else 1;fn=d/(str(k)+('.exact-words.json'if kind=='physical'else'.bills.json'));j=json.loads(fn.read_bytes())
   if kind=='physical':
    m=j[0][1];assert not (m[1]&m[2]);m[1]|=m[2]&-m[2]
   else:j['bills'][0][1][0]+=1
   fn.write_text(json.dumps(j));r=subprocess.run([sys.executable,'-B','replay_chart.py',str(k)],cwd=d,capture_output=True,env={'LC_ALL':'C','PATH':os.defpath})
   assert r.returncode and b'AssertionError' in r.stderr,(kind,r.stderr[-600:]);print('Rejected genuine G07 '+kind+' corruption.',flush=True)
if __name__=='__main__':main(Path(sys.argv[1]))
