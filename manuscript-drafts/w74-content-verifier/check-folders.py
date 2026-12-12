"""Verify complete Worksheet 74 folder contents, independently of their repository or location.
Source bytes only: this does not verify publication, a Git commit, evidence claims or prices.
"""
import argparse,hashlib,json,os,re,stat,sys
from pathlib import Path

# nfiles, ndirs (including root), raw file bytes, largest file, Git tree SHA-1,
# relative checksum-list length, SHA-256 of that list. Both complete roles are required.
ROLES={
 'native':(1633,326,407868959,89070624,'9ddab8e59c1b757e3b3b6a843cce7797bcee1b34',
           160653,'eaa9a88ca8da7106fc6cceb27765b03613c014427f4ec987d95489aff58dd8e1'),
 'recorded':(8,2,615448,603214,'c976309b34ee3b7483fa9e442e5d24359ae22cb4',
             724,'3f57206a16c44092132e5ab6a66a220cc7bb127c9c3a74270c12fb0db6c21a8a')}
class Refusal(ValueError):pass
def ck(ok,msg):
 if not ok:raise Refusal(msg)
def obj(t,b):
 return hashlib.sha1(t+b' '+str(len(b)).encode()+b'\0'+b).hexdigest()
def marker(s):
 return s.st_dev,s.st_ino,s.st_mode,s.st_nlink,s.st_size,s.st_mtime_ns,s.st_ctime_ns
def path(s):
 p=Path(s);ck(p.is_absolute()and p.resolve(strict=True)==p and p.is_dir(),'need canonical absolute directory')
 return p
def walk_root(p,limits):
 nf,nd,nb,maxbytes,root,linelen,hashpin=limits
 ds,n,size=0,0,0; rows={}; seen=set()
 flags=os.O_RDONLY|os.O_NOFOLLOW; dflags=flags|os.O_DIRECTORY
 def walk(fd,pre):
  nonlocal ds,n,size
  before=marker(os.fstat(fd));ds+=1;ck(ds<=nd,'too many directories');entries=[]
  with os.scandir(fd) as names:
   for ent in names:
    name=ent.name;ck(re.fullmatch(r'[A-Za-z0-9_][A-Za-z0-9_.-]{0,254}',name) and not name.endswith('.'),'unexpected component')
    rel=pre+name;ck(len(rel)<=1024 and rel.count('/')<64 and rel.lower() not in seen,'ambiguous path');seen.add(rel.lower())
    st=os.stat(name,dir_fd=fd,follow_symlinks=False)
    if stat.S_ISDIR(st.st_mode):
     child=os.open(name,dflags,dir_fd=fd)
     try:
      ck(marker(st)==marker(os.fstat(child)),'directory changed');ident=walk(child,rel+'/')
     finally:os.close(child)
     mode=b'40000';sortname=name.encode()+b'/'
    else:
     ck(stat.S_ISREG(st.st_mode)and st.st_nlink==1 and not(st.st_mode&0o7111),'non-ordinary file, link or executable')
     n+=1;size+=st.st_size;ck(n<=nf and st.st_size<=maxbytes and size<=nb,'file count or byte bound exceeded')
     git=hashlib.sha1(b'blob '+str(st.st_size).encode()+b'\0');dig=hashlib.sha256();got=0
     # O_NONBLOCK prevents a raced FIFO open from hanging before type recheck.
     with os.fdopen(os.open(name,flags|os.O_NONBLOCK,dir_fd=fd),'rb') as f:
      ck(marker(st)==marker(os.fstat(f.fileno())),'file changed')
      for b in iter(lambda:f.read(131072),b''):
       got+=len(b);ck(got<=st.st_size,'file grew');git.update(b);dig.update(b)
      ck(got==st.st_size and marker(st)==marker(os.fstat(f.fileno())),'file changed during read')
     ident=git.hexdigest();rows[rel]=dig.hexdigest();mode=b'100644';sortname=name.encode()
    entries.append((sortname,mode+b' '+name.encode()+b'\0'+bytes.fromhex(ident)))
  ck(entries and before==marker(os.fstat(fd)),'empty or changing directory')
  return obj(b'tree',b''.join(body for _,body in sorted(entries)))
 s=p.lstat();fd=os.open(p,dflags)
 try:
  ck(marker(s)==marker(os.fstat(fd)),'root changed');oid=walk(fd,'');ck(marker(s)==marker(p.lstat()),'root replaced')
 finally:os.close(fd)
 listing=b''.join((rows[k]+' *'+k+'\n').encode('ascii') for k in sorted(rows))
 observed=(n,ds,size,oid,len(listing),hashlib.sha256(listing).hexdigest())
 ck(observed==(nf,nd,nb,root,linelen,hashpin),'incomplete or changed folder contents')
 return {'files':n,'directories_including_root':ds,'bytes':size,'tree':oid,'relative_listing_sha256':observed[-1]}
def audit(a,b,expected):
 ck(os.name=='posix'and all(hasattr(os,k)for k in ('O_NOFOLLOW','O_DIRECTORY','O_NONBLOCK')),
   'requires POSIX no-follow directory descriptors')
 a=path(a);b=path(b);ck(a!=b and not(a in b.parents or b in a.parents) and not os.path.samefile(a,b),'two distinct nonnested folders required')
 r={name:walk_root(p,expected[name])for name,p in [('native',a),('recorded',b)]}
 return {'status':'complete_contents_match','roles':r,'commit_or_placement_verified':False,'proofs_executed':0,'recorded_evidence_interpreted':False,'publication_authorised':False}
def main():
 ck(__debug__ and sys.flags.isolated and sys.dont_write_bytecode and sys.flags.no_site,'use unoptimised python3 -IBS')
 ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('native_directory');ap.add_argument('recorded_directory');a=ap.parse_args()
 print(json.dumps(audit(a.native_directory,a.recorded_directory,ROLES),sort_keys=True))
if __name__=='__main__':
 try:main()
 except (OSError,ValueError,NotImplementedError,RecursionError)as ex:
  print('REFUSED:',ex,file=sys.stderr);sys.exit(3)
