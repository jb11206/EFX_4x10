"""Offline source transport only. Never imports workbook code or invokes a subprocess."""
import argparse,base64,gzip,hashlib,io,json,os,resource,runpy,stat,sys,tarfile,zlib
from pathlib import Path as P
D=P(__file__).resolve().parent
def need(x,s):
 if not x:raise ValueError(s)
def H(b):return hashlib.sha256(b).hexdigest()
def G(b):return hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
def rd(p,n,h=None):
 need(p.is_absolute() and p.resolve()==p,'symlink or noncanonical input')
 with os.fdopen(os.open(p,os.O_RDONLY|os.O_NOFOLLOW|os.O_NONBLOCK),'rb')as f:
  st=os.fstat(f.fileno());need(stat.S_ISREG(st.st_mode) and 0<st.st_size<=n,'nonregular or oversized input');b=f.read(n+1);need(len(b)==st.st_size and (h is None or H(b)==h),'incorrect input bytes')
 return b
def load():
 p=D/'wire.py';rd(p,5300,'52593b962f9d926b3ba274d73218c9448eb7bd71bf73b9603ef1f24f5785845c');return runpy.run_path(str(p),run_name='w73_wire_utility')
W=load();J=W['readjson'];co=W['co'];wire=J(rd(D/'WIRE.json',19000,'90ff01b062ccbaf404894f99c6611036396c2172cb2c29a4054aaa5a2784cf22'))['wire']
spec=J(rd(D/'REBIND.json',9000,'46919283820397f3c0530c2c88a901c53e868f5593ad70697f26379f5f7f2b9c'))
SEL='72d71a4cdaf95956cf6501407a0ae936dc49cd58f52b7377e4179e839f7dc6e1'
DRV='7d18194aa48758c09f939be5b52c4df7203ae0826c19a3f60a0e4e6fbd2ba2dc'
def external(programs,shelf,idx):
 abi=J(rd(programs/'SOURCE-ABI.json',9000,'41491b258bd4951f5322e955d04041c7a094f83cb13a5f78c75bcaaaa8390139'));need(H(idx)==wire['source_ledger_sha256'],'wrong 1,758-row source index')
 template=rd(programs/'programs/run-native.py.in',11000,abi['programs']['run-native']['sha256_in_folder']);rows=J(idx);roots={}
 for tag,q in abi['six_family_anchors'].items():
  suf='/'+q['member'];r=[n[:-len(suf)]for n,g,h in rows if n.endswith(suf) and '/'not in n[:-len(suf)]and (g,h)==(q['git_blob'],q['sha256'])]
  need(len(r)==1,'wrong family anchor');roots[tag]=r[0];token=('@'+tag+'@').encode();need(template.count(token)==1,'wrong template token');template=template.replace(token,r[0].encode())
 need(len(set(roots.values()))==6 and (len(template),H(template),G(template))==(10661,DRV,'e3299c50dde23e9a4efedf1d534b8db8115bdc00'),'incorrect driver identity')
 sel=rd(shelf/'support/t10-selector.json',32,SEL);need(co(J(sel))==co({'representative':1,'height':8})and G(sel)=='5e1cbfb2960263b43384faa16ba07768ae2dda62','wrong T10 selector')
 return {'run-native.py':template,roots['A']+'/authority.json':sel}
def authenticated_part(i,row,b,old=False):
 name=('w73-native-' if old else 'part-')+f'{i:03}.b64'
 need(row['path']==name and len(b)==row['bytes'] and H(b)==row['sha256']and G(b)==row['git_blob'] and b[-1:]==b'\n','wrong encoded part or sequence')
 raw=base64.b64decode(b[:-1],validate=True);need(base64.b64encode(raw)+b'\n'==b,'noncanonical part bytes');return raw
def dirparts(folder,rows,old=False):
 need(folder.is_dir()and folder.resolve()==folder and {p.name for p in folder.iterdir()}=={r['path']for r in rows},'extra or missing input part, or linked part directory')
 for i,row in enumerate(rows):
  yield authenticated_part(i,row,rd(folder/row['path'],520001),old)
class Old:
 def __init__(s,it):s.i=iter(it);s.buf=bytearray();s.n=0;s.h=hashlib.sha256()
 def read(s,n):
  need(0<n<=131072,'unbounded archive read')
  while len(s.buf)<n:
   r=next(s.i,None)
   if r is None:break
   s.buf.extend(r);s.h.update(r);s.n+=len(r)
  v=bytes(s.buf[:n]);del s.buf[:n];return v
def fids(b):return [len(b),G(b),H(b)]
class Receiver:
 def __init__(s,dst=None):
  s.compressed=hashlib.sha256();s.n=s.i=0;s.z=zlib.decompressobj(31);s.tar=W['TarCheck']();s.fs=Sink(dst)if dst is not None else None
 def raw(s,b):
  s.compressed.update(b);s.n+=len(b);need(s.n<=wire['transport_bytes'],'oversized gzip')
  while b:
   v=s.z.decompress(b,49152);s.tar.write(v)
   if s.fs:s.fs.feed(v)
   need(not s.z.unused_data,'second or trailing gzip');b=s.z.unconsumed_tail
 def frame(s,b):
  need(s.i<len(wire['parts']),'too many encoded frames');raw=authenticated_part(s.i,wire['parts'][s.i],b);s.i+=1;s.raw(raw)
 def close(s):
  need(s.i==96 and s.z.eof and s.n==wire['transport_bytes']and s.compressed.hexdigest()==wire['transport_sha256'],'incomplete or wrong 96-part wire')
  actual=s.tar.finish();need(actual=={k:v for k,v in wire.items()if k not in ('parts','transport_bytes','transport_sha256')},'wrong decoded file set, modes, hashes or historical exceptions')
  if s.fs:s.fs.close(s.tar.rows)
class Frames:
 def __init__(s,recv):s.r=recv;s.buf=bytearray()
 def write(s,b):
  s.buf.extend(b)
  while len(s.buf)>=390000:
   v=bytes(s.buf[:390000]);del s.buf[:390000];s.r.frame(base64.b64encode(v)+b'\n')
  return len(b)
 def flush(s):pass
 def finish(s):
  if s.buf:s.r.frame(base64.b64encode(s.buf)+b'\n');s.buf.clear()
def make94(old,pg,sh,r):
 src=J(rd(old/'BANK.json',21000,spec['historical_map']));need(len(src['parts'])==94,'wrong old part roster')
 o=Old(dirparts(old/'parts',src['parts'],True));sink=Frames(r);rep={};used=set();seen=set();dirs=set()
 for n,before,after,which,addr in spec['replacements']:
  b=rd((pg if which=='programs'else sh)/addr,10000,after[2]);need(fids(b)==after,'wrong replacement');rep[n]=(before,after,b)
 def hd(n,l):
  m=tarfile.TarInfo(n);m.mode=0o644;m.uid=m.gid=m.mtime=0;m.size=l;m.uname=m.gname='';return m.tobuf(tarfile.USTAR_FORMAT,'ascii','strict')
 legacy=None
 with gzip.GzipFile(mode='wb',fileobj=sink,filename='',compresslevel=1,mtime=0)as out,tarfile.open(fileobj=o,mode='r|gz',bufsize=32768)as t:
  for m in t:
   n=m.name.removeprefix('./');need(m.name=='.'or m.name=='./'+n,'wrong source member spelling')
   if m.isdir():
    need(n not in dirs and (n=='.'or W['safe'](n))and m.size==0,'invalid old directory');dirs.add(n);t.members.clear();continue
   need(not m.pax_headers and m.isreg()and W['safe'](n)and n not in seen and 0<m.size<=12<<20,'invalid historical file')
   inc=t.extractfile(m);need(inc is not None,'missing historical body');seen.add(n);need(len(seen)<=1759,'old member count overflow')
   if n=='ORIGINAL-FILES.json':
    need(m.size<350000,'old index too large');b=inc.read(m.size+1);need(H(b)==spec['historical_source_index'],'old index pin');legacy=J(b)
    b=co([[x,*rep[x][1][1:]]if x in rep else [x,g,h]for x,g,h in legacy]);need(H(b)==wire['source_ledger_sha256'],'wrong changed index');sz=len(b);out.write(hd(n,sz));out.write(b)
   elif n in rep:
    before,after,b=rep[n];need(m.size==before[0] and fids(inc.read(m.size+1))==before,'stale original control');used.add(n);sz=len(b);out.write(hd(n,sz));out.write(b)
   else:
    sz=m.size;out.write(hd(n,sz));ct=0
    while b:=inc.read(49152):ct+=len(b);out.write(b)
    need(ct==sz,'truncated original')
   out.write(bytes((-sz)%512));t.members.clear()
  out.write(bytes(1024))
 while o.read(32768):pass
 need(used==set(rep)and legacy is not None and set(row[0]for row in legacy)|{'ORIGINAL-FILES.json'}==seen and o.n==36420824 and o.h.hexdigest()==src['archive_sha256']=='38c260cb2c0fa5432ff50324331c19d74a321322f79c8a0af60bd6d7238f9b3c','incomplete original input')
 sink.finish()
class Sink:
 # Used only inside a new 0700 root under the recipient's own private directory.
 # Preliminary headers are independently checked by TarCheck before these bytes are passed here.
 def __init__(s,dst):s.root=dst;s.buf=bytearray();s.f=None;s.left=s.pad=s.zeros=0;s.names=set()
 def feed(s,b):
  s.buf.extend(b)
  while True:
   if s.left:
    if not s.buf:return
    n=min(len(s.buf),s.left);s.f.write(s.buf[:n]);del s.buf[:n];s.left-=n
    if s.left:return
    s.f.close();s.f=None
   if s.pad:
    if len(s.buf)<s.pad:return
    need(not any(s.buf[:s.pad]),'nonzero sink padding');del s.buf[:s.pad];s.pad=0
   if len(s.buf)<512:return
   h=bytes(s.buf[:512]);del s.buf[:512]
   if not any(h):s.zeros+=1;need(s.zeros<=2,'excess sink terminator');continue
   n=h[:100].split(b'\0')[0].decode('ascii');z=int(h[124:136].rstrip(b'\0 '),8)
   need(not s.zeros and W['safe'](n)and n not in s.names and h[156:157]==b'0'and 0<z<=12<<20,'unsafe sink path/type')
   s.names.add(n);p=s.root/n;p.parent.mkdir(parents=True,exist_ok=True);need(p.parent.resolve()==p.parent,'symlink parent');s.f=p.open('xb');s.left=z;s.pad=(-z)%512
 def close(s,rows):need(not s.buf and s.f is None and not s.left and not s.pad and s.zeros==2 and s.names==set(rows),'incomplete ordinary-file restore')
def walk(root):
 files={};dirs=set()
 for here,sub,leaves in os.walk(root,followlinks=False):
  for name in sub:
   p=P(here)/name;need(p.is_dir()and not p.is_symlink(),'unexpected linked directory');dirs.add(p.relative_to(root).as_posix())
  for name in leaves:
   p=P(here)/name;st=p.lstat();need(stat.S_ISREG(st.st_mode)and st.st_nlink==1 and 0<st.st_size<=12<<20 and st.st_mode&0o7111==0,'nonordinary restored node');h=hashlib.sha256();g=W['git'](st.st_size)
   with os.fdopen(os.open(p,os.O_RDONLY|os.O_NOFOLLOW),'rb')as f:
    while b:=f.read(49152):h.update(b);g.update(b)
   files[p.relative_to(root).as_posix()]=[st.st_size,g.hexdigest(),h.hexdigest()]
 need(dirs=={p.as_posix()for n in files for p in P(n).parents if p!=P('.')},'extra empty directories')
 return files
def verify_restored(root):
 need(root.resolve()==root and root.is_dir(),'invalid restored source root');rows=walk(root);need(len(rows)==1761,'wrong source plus external file count')
 idx=rd(root/'ORIGINAL-FILES.json',350000,wire['source_ledger_sha256']);rr=J(idx);names={n for n,g,h in rr}|{'ORIGINAL-FILES.json'}
 picked=[[n,*rows[n]]for n in sorted(names)];need(H(co(picked))==wire['effective_roster_sha256'],'changed restored source roster')
 ext=set(rows)-names;need(len(ext)==2 and 'run-native.py'in ext and rows['run-native.py']==[10661,'e3299c50dde23e9a4efedf1d534b8db8115bdc00',DRV],'old or unbound driver')
 addr=next(iter(ext-{'run-native.py'}));need(W['safe'](addr)and addr.endswith('/authority.json')and rows[addr]==[32,'5e1cbfb2960263b43384faa16ba07768ae2dda62',SEL],'unbound T10')
 abi_root=[n.split('/')[0]for n in names if n.endswith('/t5-131/131-INPUTS.json')and rows[n][2]=='219bc836811c73558324b2de45994723e69c0c8db6590f162b72a6e073899977'];need(len(abi_root)==1 and addr==abi_root[0]+'/authority.json','T10 not installed at authentic A input')
 return rows
def receipt():
 return {'format':'w73-recipient/v1','original_source_files':1758,'decoded_members':1759,'frames':96,'transport_sha256':wire['transport_sha256'],'effective_source_roster_sha256':wire['effective_roster_sha256'],'separate_driver_sha256':DRV,'separate_selector_sha256':SEL,'native_executed':False,'worksheet_result':None}
def main(argv):
 need(__debug__ and sys.flags.isolated and sys.flags.no_site and sys.dont_write_bytecode,'require -IBS');W['limits']()
 ap=argparse.ArgumentParser();ap.add_argument('mode',choices=('check94','check96','restore94','restore96'));ap.add_argument('carrier',type=P);ap.add_argument('programs',type=P);ap.add_argument('shelf',type=P);ap.add_argument('new',type=P,nargs='?');a=ap.parse_args(argv)
 for q in (a.carrier,a.programs,a.shelf):need(q.is_absolute()and q.resolve()==q and q.is_dir(),'absolute unlinked input directory required')
 create=a.mode.startswith('restore');need(create==(a.new is not None),'only explicit restore takes a destination')
 def pass1(dst=None):
  r=Receiver(dst)
  if a.mode.endswith('94'):make94(a.carrier,a.programs,a.shelf,r)
  else:
   parts=a.carrier;need(parts.resolve()==parts and {p.name for p in parts.iterdir()}=={t['path']for t in wire['parts']},'extra or missing one of 96 parts')
   for t in wire['parts']:r.frame(rd(parts/t['path'],520001))
  r.close();files=external(a.programs,a.shelf,r.tar.ledger);need(set(files).isdisjoint(r.tar.rows),'external inputs collide');return files
 ex=pass1();out=receipt();out.update({'operation':a.mode,'restored_to_disk':False,'actual_ordinary_source_readback_count':0})
 if create:
  loc=a.new;need(loc.is_absolute()and loc.resolve()==loc and not os.path.lexists(loc)and loc.parent.is_dir()and loc.parent.stat().st_uid==os.getuid()and not loc.parent.stat().st_mode&0o022,'destination must be new in recipient-controlled parent')
  for q in (a.carrier,a.programs,a.shelf,D):need(not loc.is_relative_to(q)and not q.is_relative_to(loc),'input/output overlap')
  st=os.statvfs(loc.parent);need(st.f_bavail*st.f_frsize>=80<<20,'reserve 80 MiB for source restoration only');os.umask(0o077);loc.mkdir(mode=0o700);src=loc/'sources';src.mkdir(mode=0o700)
  ex2=pass1(src);need(ex2==ex,'inputs changed between passes')
  for n,b in ex.items():
   p=src/n;need(p.parent.resolve()==p.parent,'linked external input parent')
   with p.open('xb')as f:f.write(b)
  rows=verify_restored(src);out.update({'restored_to_disk':True,'actual_ordinary_source_readback_count':len(rows)})
  with (loc/'READY.json').open('xb')as f:f.write(co(out));f.flush();os.fsync(f.fileno())
 print(co(out).decode(),end='')
if __name__=='__main__':main(sys.argv[1:])
