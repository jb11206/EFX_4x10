"""Check all the selected W36 source and reading files, without executing their contents."""
import hashlib,json,os,stat,sys
from pathlib import Path,PurePosixPath
def ok(c,s):
 if not c:raise ValueError(s)
def load(p,h):
 ok(p.is_file() and not p.is_symlink() and p.stat().st_nlink==1,'missing regular manifest');b=p.read_bytes();ok(hashlib.sha256(b).hexdigest()==h,'wrong manifest edition');return json.loads(b)
def check(root):
 m=load(root/'FINAL-206.json','e51e55310bb28a428107abcd3d7cb26a1044747ec447eaa4f3f0907e6275890c');t=m['overlay']|m['external_required'];r=load(root/'READING-INPUTS.json','3c8a1d5c4f12c1cb668e28724d33fb55dcd949854d0e69c39439a41cdc45fb67');ok(len(m['overlay'])==143 and len(m['external_required'])==63 and len(t)==206 and len(r)==4,'wrong route count')
 entries={'native/'+k:q for k,q in t.items()}|r
 for prefix in ('native','reading'):
  p=root/prefix;ok(p.is_dir()and not p.is_symlink(),'missing ordinary '+prefix+' root')
  names={k for k in entries if k.startswith(prefix+'/')};dirs={str(d)for k in names for d in PurePosixPath(k).parents};seen=set()
  for b,ds,fs in os.walk(p,followlinks=False):
   for n in ds:
    z=Path(b)/n;ok(z.relative_to(root).as_posix()in dirs and not z.is_symlink(),'undeclared or linked folder')
   for n in fs:
    z=Path(b)/n;k=z.relative_to(root).as_posix();ok(k in names and k not in seen,'foreign member '+k);seen.add(k);q=entries[k];s=z.lstat()
    ok(stat.S_ISREG(s.st_mode)and s.st_nlink==1 and not s.st_mode&0o7111 and s.st_size==q['size']and q['mode']=='100644','wrong ordinary-file storage '+k)
    sh=hashlib.sha256();g=hashlib.sha1(b'blob %d\0'%s.st_size);sz=0
    with z.open('rb')as f:
     while v:=f.read(262144):sh.update(v);g.update(v);sz+=len(v)
    ok(sz==q['size']and sh.hexdigest()==q['sha256']and g.hexdigest()==q['git'],'wrong body '+k)
  ok(seen==names,'missing '+prefix+' input')
 print(json.dumps(dict(native_manifest='e51e55310bb28a428107abcd3d7cb26a1044747ec447eaa4f3f0907e6275890c',native_files=len(t),native_bytes=sum(x['size']for x in t.values()),reading_files=len(r),reading_bytes=sum(x['size']for x in r.values()),proof_run=False),sort_keys=True))
if __name__=='__main__':
 try:
  ok(len(sys.argv)in(1,2),'usage: verify-delivery.py [DELIVERY_ROOT]');check(Path(sys.argv[1])if len(sys.argv)==2 else Path(__file__).resolve().parent)
 except (OSError,ValueError,TypeError,KeyError)as ex:sys.exit('REFUSED: '+str(ex))
