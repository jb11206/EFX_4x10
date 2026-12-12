"""Read the pinned W7-61 source. Only the explicit replay command runs any worksheet code."""
import sys
if not(__debug__ and sys.flags.isolated and sys.flags.no_site and sys.dont_write_bytecode and sys.version_info>=(3,12)):raise SystemExit('use unoptimised Python 3.12+ with -IBS')
from pathlib import Path
import hashlib,os,json,stat,subprocess,io,tarfile
R=Path(__file__).resolve().parent
PINS={'source.tar.xz':(1143976,'b33ffe24d6a4aad8486d211d7f62af08f907ef245931206de31955e5e6d7c42a'),'native.py':(None,'537a26af436ae6db3e5802cb5dc4884e2544c069943ae8fcfefe674d6c708d41'),'source-register.json':(26655,'962c9bf15187f58017d987f77b02ff5d57739be49abffd7f88e788916adae659')}
H=lambda b:hashlib.sha256(b).hexdigest()
def need(b,m):
 if not b:raise ValueError(m)
def file(p):
 st=p.lstat();need(stat.S_ISREG(st.st_mode)and st.st_nlink==1,'ordinary independent files required')
 with os.fdopen(os.open(p,os.O_RDONLY|os.O_NOFOLLOW),'rb')as f:
  fs=os.fstat(f.fileno());b=f.read();need((fs.st_dev,fs.st_ino,fs.st_size)==(st.st_dev,st.st_ino,len(b)),'unstable source')
 return b
def tar(b):
 out={}
 with tarfile.open(fileobj=io.BytesIO(b))as a:
  for t in a:
   n=t.name;p=Path(n);need(t.isreg()and not t.issparse() and not p.is_absolute() and str(p)==n and '..'not in p.parts and '\\'not in n and n not in out,'unregistered path')
   need(t.uid==t.gid==t.mtime==0 and not t.uname and not t.gname and t.mode==0o644 and not t.pax_headers,'unexpected headers');out[n]=a.extractfile(t).read()
 return out
def inspect():
 need(not any(k in os.environ for k in ('EFX_WORKSPACE','EFX_PRO07_3ACTIVE')),'caller-supplied resource override not accepted')
 data={}
 for n,(size,h) in PINS.items():
  data[n]=file(R/n);need(H(data[n])==h and (size is None or len(data[n])==size),'wrong source: '+n)
 m=json.loads(data['source-register.json']);bags={'outer':tar(data['source.tar.xz'])};bags.update({n:tar(bags['outer'][n+'.tgz']) for n in ('deps','first','tail')})
 need({k:{n:[len(v),H(v)] for n,v in bb.items()}for k,bb in bags.items()}==m['selected_regular_members'],'closed member map differs')
 return m
def main():
 need(sys.argv[1:]==['inspect'] or (len(sys.argv)==3 and sys.argv[1]=='replay'),'usage: inspect | replay ABSOLUTE_NEW_DIRECTORY')
 m=inspect()
 if sys.argv[1]=='inspect':
  print('Source inspection only: 61 original signed books (45 direct, 2 adaptive, 14 exceptional); selected price replay not run.');return
 p=Path(sys.argv[2]);need(p.is_absolute()and p==p.resolve()and p.parent.is_dir()and not p.is_relative_to(R)and not os.path.lexists(p),'new canonical output outside reader required')
 # Use a trusted offline machine/read-only kit. Do not let a caller choose the mathematical source directories.
 p.mkdir(mode=0o700)
 with (p/'stdout').open('xb')as o,(p/'stderr').open('xb')as e:
  c=subprocess.run([sys.executable,'-IBS',str(R/'native.py'),str(p/'native-work')],cwd=p,env={'LC_ALL':'C','PATH':os.defpath,'HOME':str(p)},stdin=subprocess.DEVNULL,stdout=o,stderr=e)
 (p/'native-exit').write_text(str(c.returncode)+'\n')
 need(c.returncode==0,'native process did not complete');v=file(p/'stdout')
 need(H(v)==m['prior_native_summary_sha256']and json.loads(v)==m['prior_native_summary'],'native result differs')
 with (p/'selected-result.json').open('xb')as f:f.write(v)
 print('Selected W7 four-star 61 component: fresh native replay accepted; not all of W7.')
if __name__=='__main__':
 try:main()
 except (OSError,ValueError,KeyError)as exc:print('REFUSED:',exc,file=sys.stderr);sys.exit(2)
