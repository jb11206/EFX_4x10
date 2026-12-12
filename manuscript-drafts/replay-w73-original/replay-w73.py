"""Portable W73 reader. No downloads, cached receipts, symbolic links, optimised Python or prepopulated destination."""
import sys,hashlib,subprocess,base64,shutil,tarfile,os,json
from pathlib import Path,PurePosixPath
def ck(c,s):
 if not c:raise ValueError(s)
def H(b):return hashlib.sha256(b).hexdigest()
def git(b):return hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
def safe(s):
 p=PurePosixPath(s);ck(not p.is_absolute() and '..' not in p.parts and all(not x.startswith('-')for x in p.parts),s);return p
P=Path(__file__).resolve().parent
ck(len(sys.argv)in(2,3)and not sys.flags.optimize,'usage: python3 -IBS replay-w73.py NEW_OUTPUT [JOBS]')
N=Path(sys.argv[1]).resolve();J=int(sys.argv[2])if len(sys.argv)==3 else 3
ck(not N.exists()and not N.is_relative_to(P)and 1<=J<=8,'supply a new destination outside the reader directory and 1..8 jobs')
N.mkdir();S=N/'sources';S.mkdir();arc=N/'bank.tar.gz'
b=(P/'BANK.json').read_bytes();ck(H(b)=='f359c7a03c0bc84c6b8825d732a063aa3af91510a970b1737e1eaff3e14cf013','bank manifest');m=json.loads(b)
parts=m['parts'];ck(len(parts)==94 and [v['path']for v in parts]==[f'w73-native-{n:03d}.b64'for n in range(94)],'bank roster')
with arc.open('xb')as f:
 for x in parts:
  b=(P/'parts'/x['path']).read_bytes();ck(len(b)==x['bytes']and H(b)==x['sha256']and git(b)==x['git_blob'],x['path']);f.write(base64.b64decode(b.rstrip(b'\n'),validate=True))
ck(arc.stat().st_size==m['archive_bytes']and H(arc.read_bytes())==m['archive_sha256']=='38c260cb2c0fa5432ff50324331c19d74a321322f79c8a0af60bd6d7238f9b3c','bank bytes')
with tarfile.open(arc,'r:gz')as t:
 seen=set();total=0;files=set()
 for e in t.getmembers():
  n=safe(e.name);ck(n not in seen and(e.isdir() or e.isfile()),'unsafe archive member: '+str(n));seen.add(n);total+=e.size
  if e.isfile():files.add(str(n))
 ck(total<=80*1024*1024,'bank expansion');t.extractall(S,filter='data')
b=(S/'ORIGINAL-FILES.json').read_bytes();ck(H(b)==m['original_materials_sha256']=='e3868a436d80af00e37c22a37d8da12d29109019803b32baa873d25fc46430ec','original file ledger')
rows=json.loads(b);ck(len(rows)==1758 and files=={u[0]for u in rows}|{'ORIGINAL-FILES.json'},'original file roster');md=[]
for n,o,d in rows:
 v=(S/safe(n)).read_bytes();ck(H(v)==d,n)
 if o!=git(v):
  ck(n.endswith('.md'),n+' changed from original');md.append(n)
ck(len(md)==5,'redacted manuscript links only')
v=(P/'T10-source-selector.json').read_bytes();ck(H(v)=='72d71a4cdaf95956cf6501407a0ae936dc49cd58f52b7377e4179e839f7dc6e1'and git(v)=='5e1cbfb2960263b43384faa16ba07768ae2dda62','original T10 selector');(S/'continuation-2026-12-09-a-original/authority.json').write_bytes(v)
b=(P/'run-native.py').read_bytes();ck(H(b)=='bb5d9e93f2665c5295affe51d4cee147ec608df2e04813bdfda732e5b08b6e5c','driver');(S/'run-native.py').write_bytes(b)
subprocess.run([sys.executable,'-IBS',str(S/'run-native.py'),str(N/'results'),str(J)],check=True)
h=H((N/'results/W73-summary.json').read_bytes());ck(h=='28b5632f75c116795646d41fd0eb38941cbfef927cbef2924027a93a46d6623f','whole W73');print(h,flush=True)
