"""Verify, or also restore, an exact pre-release W65 snapshot. No mathematical replay is run implicitly."""
from pathlib import Path,PurePosixPath
from contextlib import ExitStack
import argparse,base64,hashlib,json,os,re,stat,tempfile
ROOT=Path(__file__).resolve().parent
BASE_HASH='b96a26f6259cb1d84ba8d28d0c13e2387d237b893b8c652463d8841e89ed1b97'
HEX=re.compile(r'[0-9a-f]{64}\Z');GIT=re.compile(r'[0-9a-f]{40}\Z')
def require(x,why):
 if not x:raise ValueError(why)
def sha(b):return hashlib.sha256(b).hexdigest()
def regular(p,cap):
 require(not p.is_symlink(),'symlink refused: '+str(p))
 with p.open('rb')as f:
  v=os.fstat(f.fileno());require(stat.S_ISREG(v.st_mode) and v.st_size<=cap,'oversize or special file: '+str(p))
  b=f.read(cap+1);require(len(b)==v.st_size,'file changed while reading: '+str(p));return b
def pathkey(k):
 require(type(k)is str and k and not any(t in k for t in ('\\','\0')),'bad path')
 p=PurePosixPath(k);require(not p.is_absolute()and p.as_posix()==k and all(x not in ('','.','..')for x in k.split('/')),'unsafe relative path '+k);return k
def hkey(s):require(type(s)is str and HEX.fullmatch(s),'invalid SHA-256');return s
def exact_int(n,limit):require(type(n)is int and 0<=n<=limit,'invalid size');return n
def safe_copy_names(keys):
 ks=set(keys)
 for k in ks:require(not any(p.as_posix()in ks for p in PurePosixPath(k).parents),'file/directory conflict: '+k)
def base():
 b=regular(ROOT/'BASE.json',2**20);require(sha(b)==BASE_HASH,'incorrect base manifest')
 m=json.loads(b);rows=m['files'];pieces=m['parts']
 require(m['format']=='W65 exact reader transport v1' and m['source_files']==len(rows)==103 and m['decoded_bytes']==88842795 and len(pieces)==243 and m['max_part_bytes']==480000,'incorrect snapshot identity')
 seen=set();used=set()
 for r in rows:
  k=pathkey(r['path']);require(k not in seen and r['mode'] in (420,493),'duplicate or invalid member '+k);seen.add(k);hkey(r['sha256']);exact_int(r['bytes'],m['decoded_bytes'])
  require(sum(exact_int(pieces[hkey(w)][0],m['max_part_bytes'])for w in r['parts'])==r['bytes'],'wrong file length '+k);used.update(r['parts'])
 safe_copy_names(seen);require(used==set(pieces)and sum(r['bytes']for r in rows)==m['decoded_bytes'],'unbound part or total')
 return m
def overlay(q,digest,by):
 if q is None:require(digest is None,'an overlay directory is required');return None
 require(digest is not None,'an explicitly reviewed --overlay-sha256 is required');hkey(digest)
 require(q.is_dir()and not q.is_symlink(),'invalid overlay directory')
 b=regular(q/'OVERLAY.json',2**20);require(sha(b)==digest,'incorrect overlay manifest');o=json.loads(b)
 require(o['format']=='W65 verified overlay v1'and o['base_sha256']==BASE_HASH and isinstance(o['files'],list)and 0<len(o['files'])<=128,'wrong overlay base or format')
 require((q/'data').is_dir()and not(q/'data').is_symlink(),'bad overlay data directory')
 seen=set();total=0
 for z in o['files']:
  k=pathkey(z['path']);require(k not in seen and (k.startswith(('g4/','w107-fallback/'))or k in ('PROOF.md','README.md','replay.py','SHA256.json','negative-controls.py')),'out-of-scope overlay path '+k);seen.add(k)
  require(z['previous_sha256']==(by[k]['sha256']if k in by else None),'old member mismatch: '+k);hkey(z['sha256']);require(z['mode']in(420,493),'invalid permissions');total+=exact_int(z['bytes'],32*2**20)
 require(total<=32*2**20,'overlay exceeds the 32 MiB bound');safe_copy_names(set(by)|seen);return o
def one_part(w,pieces):
 sz,gh=pieces[w];require(GIT.fullmatch(gh),'invalid transport Git hash')
 raw=regular(ROOT/'pieces'/(w+'.b64'),4*((sz+2)//3)+1);require(len(raw)==4*((sz+2)//3)+1 and raw[-1:]==b'\n','bad encoded size or framing')
 require(hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()==gh,'different transport Git blob')
 b=base64.b64decode(raw[:-1],validate=True);require(len(b)==sz and sha(b)==w,'incorrect decoded part');return b
def checkdir(q,m):
 require(q.is_dir()and not q.is_symlink(),'invalid restored directory');actual=set()
 for p in q.rglob('*'):
  require(not p.is_symlink()and(p.is_dir()or p.is_file()),'unexpected restored link or special file: '+str(p))
  if p.is_file():actual.add(p.relative_to(q).as_posix())
 require(actual==set(m),'restored file list mismatch')
 for k,r in m.items():
  p=q/k;require(sha(regular(p,r['bytes']))==r['sha256']and stat.S_IMODE(p.stat().st_mode)==r['mode'],'restored bytes or permissions differ: '+k)
def work(args):
 m=base();by={r['path']:r for r in m['files']};o=overlay(args.overlay,args.overlay_sha256,by);final=dict(by)
 require((ROOT/'pieces').is_dir()and not(ROOT/'pieces').is_symlink(),'bad pieces directory')
 with ExitStack()as stack:
  stage=None
  if args.directory:
   dest=args.directory.absolute();require(dest.parent.is_dir()and not dest.exists()and not dest.is_symlink(),'destination must be new');stage=Path(stack.enter_context(tempfile.TemporaryDirectory(prefix='.w65-verify-',dir=dest.parent)))/'reader';stage.mkdir()
  for k,r in by.items():
   hh=hashlib.sha256()
   with ExitStack()as fs:
    f=None
    if stage:
     name=stage/k;name.parent.mkdir(parents=True,exist_ok=True);f=fs.enter_context(name.open('xb'))
    for w in r['parts']:
     b=one_part(w,m['parts']);hh.update(b)
     if f:f.write(b)
   require(hh.hexdigest()==r['sha256'],'base member mismatch: '+k)
   if stage:name.chmod(r['mode'])
  if o:
   for z in o['files']:
    k=z['path'];b=regular(args.overlay/'data'/z['sha256'],z['bytes']);require(len(b)==z['bytes']and sha(b)==z['sha256'],'overlay bytes mismatch: '+k);final[k]=z
    if stage:
     name=stage/k;name.parent.mkdir(parents=True,exist_ok=True)
     with name.open('wb'if k in by else 'xb')as f:f.write(b)
     name.chmod(z['mode'])
  if args.verify_directory:checkdir(args.verify_directory,final)
  if stage:
   checkdir(stage,final);require(not dest.exists()and not dest.is_symlink(),'destination appeared during restoration');stage.rename(dest)
 print('Authenticated original W65 transport:',len(by),'base files,',m['decoded_bytes'],'bytes; optional overlay changes:',len(o['files'])if o else 0)
 print('Transport integrity only; W65 mathematical completion is not asserted.')
if __name__=='__main__':
 ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--directory',type=Path,help='restore only into a new directory');ap.add_argument('--verify-directory',type=Path,help='also compare an existing restored tree exactly');ap.add_argument('--overlay',type=Path,help='explicitly reviewed optional W107/G4 follow-up');ap.add_argument('--overlay-sha256',help='exact pinned hash of the separate OVERLAY.json');work(ap.parse_args())
