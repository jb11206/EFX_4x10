#!/usr/bin/env python3
"""Offline, fresh-output W36 conditional reader from the complete distributed input."""
from pathlib import Path
import sys,tarfile,hashlib,subprocess,json,concurrent.futures,io,os
def check(x,s):
 if not x:raise ValueError(s)
src=Path(__file__).resolve().parent;root=src.parents[1]
check(len(sys.argv) in (2,3) and sys.flags.optimize==0 and sys.version_info>=(3,12),'usage: python3 -IBS replay-w36.py NEW_WORK_DIRECTORY [JOBS]')
out=Path(sys.argv[1]).resolve();jobs=int(sys.argv[2]) if len(sys.argv)==3 else 2
check(not out.exists() and not out.is_relative_to(root) and 1<=jobs<=4,'job limit 1..4; fresh work directory outside checkout');out.mkdir()
stage=out/'stage';stage.mkdir();res=out/'results';res.mkdir();logs=out/'logs';logs.mkdir()
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def git(p):
 b=p.read_bytes();return hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
def run(n,script,*args):
 with (logs/(n+'.log')).open('wb') as f:
  p=subprocess.run([sys.executable,'-IBS',str(script),*map(str,args)],cwd=out,env={'PATH':os.defpath,'LC_ALL':'C','HOME':'/nonexistent'},stdout=f,stderr=subprocess.STDOUT)
 check(p.returncode==0,'failed '+n+'; see '+str(logs/(n+'.log')))
for t in json.loads((src/'required-existing.json').read_bytes()):check((root/t['path']).is_file() and git(root/t['path'])==t['sha'],'missing or changed original '+t['path'])
def unpack(name,b,h):
 check(hashlib.sha256(b).hexdigest()==h,'incorrect released package '+name);d=stage/name;d.mkdir()
 with tarfile.open(fileobj=io.BytesIO(b),mode='r:xz') as t:
  ms=t.getmembers();check(all((m.isfile() or m.isdir()) and not Path(m.name).is_absolute() and '..' not in Path(m.name).parts for m in ms),'unsafe release member');t.extractall(d,filter='data')
 return d
late=root/'manuscript-drafts/replay-w36-late-66';j=unpack('joined',b''.join((late/('w36-late66.part%02d'%i)).read_bytes() for i in range(14)),'e336b47849c720779ea7ed33f4f30942bffab5a5ccf5fbaf564da228dbf236bb')
e=unpack('exchange',(src/'w36-exchange-closure.tar.xz').read_bytes(),'b11ebaa257d0942675e829f41b35f5ec7692675f587d6f1d38545fa65d891674')
t=unpack('two',(src/'w36-two-active-29.tar.xz').read_bytes(),'341880c1ea6ed09d098d96b6937dbdf084244560d359f320980a92c384b5ac3e')
geom=stage/'geometry';run('restore-geometry',root/'manuscript-drafts/replay-w36-geometry/restore-private-geometry.py',geom)
def historical():
 run('historical-and-66',j/'replay-w36-joined.py',root,res/'joined');run('exchange',e/'replay-w36-exchange-closure.py',root,res/'joined',res/'exchange');run('double',src/'double/replay-w36-double.py',res/'exchange',res/'double')
with concurrent.futures.ThreadPoolExecutor(max_workers=min(jobs,3)) as pool:
 future=[pool.submit(run,'geometry',geom/'replay-w36-geometry.py',root,res/'geometry',jobs),pool.submit(historical),pool.submit(run,'two',t/'replay-w36-two-active.py',root,res/'two')]
 for q in future:q.result()
run('whole-W36',geom/'join-w36.py',root,res/'exchange',res/'double',res/'two',res/'geometry',res/'W36')
receipt=res/'W36/summary.json';h=sha(receipt);check(h=='27e23bd5e86ab45fe77e8ba42f8cf64709ea315c64b48271c0d215fd927c0399','different final W36 receipt')
print(receipt.read_text().rstrip());print('W36 conditional receipt SHA256',h)
