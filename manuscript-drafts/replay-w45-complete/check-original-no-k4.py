from pathlib import Path
import tempfile,sys,argparse,tarfile,json,hashlib,subprocess
if not __debug__:raise SystemExit('Do not disable assertions.')
D=Path(__file__).resolve().parent
a=argparse.ArgumentParser();a.add_argument('--companions',type=Path,default=D.parent,help='directory containing the two original no-K4 release modules');o=a.parse_args();root=o.companions
for obj in json.loads((D/'hand/NO-K4-OBJECTS.json').read_text())['files']:
 path=root/Path(obj['path']).relative_to('manuscript-drafts');b=path.read_bytes();assert len(b)==obj['size']and hashlib.sha256(b).hexdigest()==obj['sha256'] and hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==obj['git_blob']
archive=root/'replay-shared-no-k4/original-k4-105-exact.tar.xz'
with tempfile.TemporaryDirectory()as tmp:
 t=Path(tmp)
 with tarfile.open(root/'replay-original-no-k4-hand/original-clique-hand.tar.xz')as z:z.extractall(t,filter='data')
 hand=t/'mathematics/original-clique/check_admission.py'
 def cmd(path,args):
  return subprocess.run([sys.executable,'-I','-S','-B',str(path),*map(str,args)],capture_output=True,text=True)
 p=cmd(hand,[archive]);assert p.returncode==0,p.stderr;print(p.stdout.strip(),flush=True)
 for mut in ('swap-role','reuse-common'):
  p=cmd(hand,[archive,'--mutation',mut]);assert p.returncode and ('ValueError' in p.stderr or 'AssertionError' in p.stderr),(mut,p.stderr);print('Rejected changed original clique '+mut+'.')
 p=cmd(root/'replay-shared-no-k4/replay.py',[archive,t/'numeric']);assert not p.returncode,p.stderr;assert 'PASS: 105 exact charts, 54,374 integer cancellations, 83,840 RUP steps' in p.stdout;print(p.stdout.strip(),flush=True)
