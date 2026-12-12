#!/usr/bin/env python3
"""Serial, isolated offline worksheet-74 verifier. A previous handoff, output tree or receipt is never an input."""
from pathlib import Path,PurePosixPath
import argparse,ctypes,errno,fcntl,hashlib,json,os,re,resource,runpy,shutil,socket,stat,subprocess,sys,tarfile,tempfile
def need(x,m):
 if not x:raise ValueError(m)
def E(x):return (json.dumps(x,sort_keys=True,separators=(',',':'),allow_nan=False)+'\n').encode()
H=lambda b:hashlib.sha256(b).hexdigest()
def read(p):
 need(stat.S_ISREG(p.lstat().st_mode),'not an ordinary file '+p.name)
 with os.fdopen(os.open(p,os.O_RDONLY|os.O_NOFOLLOW),'rb')as f:return f.read()
def digest(p):
 with os.fdopen(os.open(p,os.O_RDONLY|os.O_NOFOLLOW),'rb')as f:return hashlib.file_digest(f,'sha256').hexdigest()
def obj(p):
 def uk(kv):
  d=dict(kv);need(len(kv)==len(d),'duplicate key');return d
 return json.loads(read(p),object_pairs_hook=uk)
INDEX='ea9656fedf41f7b6dfe8bf2bf781fef861eca36cbf8f42e3d1dca13a0a9dd9a1'
COLLECTOR='04f02dc81ba3281812e53d772f1f8e9fae1ea533b2cb980435fbe13f77f96135'
PHYS='2de235563c91e38d3811f6b31d5dac97282bc47fb3536180c4ec6e31cc4c7042'
def mem():
    readings=[int(next(x.split()[1]for x in Path('/proc/meminfo').read_text().splitlines()if x.startswith('MemAvailable:')))//1024]
    # Cap host-reported availability by every visible cgroup-v2 headroom. In a namespace with hidden limits the operator can only tighten this value.
    cg=Path('/sys/fs/cgroup'); entries=Path('/proc/self/cgroup').read_text().splitlines()
    if (cg/'cgroup.controllers').is_file():
        rel=next((v.split(':',2)[2]for v in entries if v.startswith('0::')), '/')
        here=cg/rel.lstrip('/');need(here.is_relative_to(cg)and '..'not in here.parts,'unusable cgroup path');candidates={cg,here,*[d for d in here.parents if d.is_relative_to(cg)]}
        for d in candidates:
            limit=d/'memory.max';current=d/'memory.current'
            if limit.is_file():
                lim=limit.read_text().strip()
                if lim!='max':
                    need(current.is_file(),'visible memory limit has no measurement')
                    readings.append(max(0,(int(lim)-int(current.read_text()))//(1024**2)))
    return min(readings)
def seccomp():
    sc=ctypes.CDLL('libseccomp.so.2')
    sc.seccomp_init.argtypes=[ctypes.c_uint32];sc.seccomp_init.restype=ctypes.c_void_p
    sc.seccomp_syscall_resolve_name.argtypes=[ctypes.c_char_p]
    sc.seccomp_rule_add.argtypes=[ctypes.c_void_p,ctypes.c_uint32,ctypes.c_int,ctypes.c_uint]
    sc.seccomp_export_bpf.argtypes=[ctypes.c_void_p,ctypes.c_int];sc.seccomp_release.argtypes=[ctypes.c_void_p]
    ctx=sc.seccomp_init(0x7fff0000);need(bool(ctx),'seccomp unavailable')
    for s in ('socket','socketpair','connect','sendto','sendmsg','sendmmsg','bind','listen','accept','accept4','socketcall','io_uring_setup'):
        nr=sc.seccomp_syscall_resolve_name(s.encode())
        if nr>=0:need(sc.seccomp_rule_add(ctx,0x50000|errno.EPERM,nr,0)==0,'seccomp rule '+s)
    fd=os.memfd_create('w74-no-network');need(sc.seccomp_export_bpf(ctx,fd)==0,'seccomp export');os.lseek(fd,0,0);sc.seccomp_release(ctx);return fd
COUNTS={'G92':1279,'G137':244,'G145':788,'M3':305}
SCOPE={'G92':'4e4390b99637fc8330f41d87964a747d2d9eb2bf256396c37dc2e53e5721a4b2','G137':'28e405da8bb656ab987b52b753e6c1cc6717801336c38efa79ea33f9ec6572fd','G145':'b5f651f4fdff56b79a8f610709a7b786e10f0b3475012afa53d97999b3cf00be','M3':'bca2c9de4a7ea0efe636b5d7aa0e0beec1fb5b57012225bf88bdf4bac28ed59c'}
ORD=('physical','G0','G137','G92','G145','M3')
def plain(p):
 st=p.lstat();need(stat.S_ISREG(st.st_mode)and st.st_nlink==1 and not st.st_mode&0o7111,'needs independently materialised ordinary non-executable file: '+p.name)
def inspect(k,mp,collector):
 plain(mp);plain(collector);need(digest(mp)==INDEX and digest(collector)==COLLECTOR,'unexpected authority or collector')
 d=obj(mp);need(d['format']=='w74-neutral-complete-materials-v1'and set(d['complete_price_components'])==set(COUNTS) and len(d['complete_price_components'])==4 and d['pending_components']==[],'unfinished edition: refusing to schedule')
 files=d['files'];found={};dirs=set()
 for n in files:
  q=PurePosixPath(n);need(not q.is_absolute()and '..'not in q.parts and str(q)==n,'malformed key');dirs.update(str(x) for x in q.parents)
 for p in k.rglob('*'):
  n=str(p.relative_to(k));st=p.lstat()
  if stat.S_ISDIR(st.st_mode):need(n in dirs,'unexpected directory');continue
  plain(p);found[n]=[st.st_size,digest(p)]
 need(E(found)==E(files),'changed input, unknown file or missing component');return d
def result(p,x):
 b=E(x)
 with tempfile.NamedTemporaryFile(dir=p.parent,delete=False)as f:f.write(b);f.flush();os.fsync(f.fileno());n=f.name
 try:os.link(n,p)
 finally:os.unlink(n)
def g92_expand(k,where=None):
 arc=k/'graph92.tar.xz';al=k/'graph92-allowlist.json';plain(arc);plain(al)
 need(digest(arc)=='58c14f27bb82c25feae0e7472e082989e64188187785d4fd273543bba07a0e87'and digest(al)=='380ed6a0486f028685f9c6c0348e1490b2ed7acfb2332769e4f79a7c9dc1aaca','wrong 92 archive/manifest')
 m=obj(al);m['ALLOWLIST.json']=[al.stat().st_size,digest(al)];seen=set();total=0
 if where is not None:where.mkdir()
 with tarfile.open(arc,'r|xz')as t:
  for s in t:
   n=s.name;q=PurePosixPath(n);need(not q.is_absolute()and str(q)==n and '..'not in q.parts and n in m and n not in seen and s.isreg()and s.size==m[n][0]and not s.pax_headers,'unsafe or unknown 92 archive member');seen.add(n);f=t.extractfile(s);x=hashlib.sha256();count=0;tgt=None
   if where is not None:
    p=where/q;p.parent.mkdir(exist_ok=True,parents=True);tgt=p.open('xb')
   try:
    for b in iter(lambda:f.read(65536),b''):
     x.update(b);count+=len(b)
     if tgt:tgt.write(b)
   finally:
    if tgt:tgt.close()
   need([count,x.hexdigest()]==m[n],'92 decompressed file mismatch');total+=count
 need(len(seen)==6440 and seen==set(m)and total==257861604,'unsealed 92 chart set')
 return {'files':len(seen),'bytes':total,'sha256':digest(arc)}
def run(py,*argv,log,negative=None):
 if negative is not None:
  err=log.with_suffix('.stderr')
  with log.open('xb')as out_f,err.open('xb')as err_f:
   p=subprocess.run([sys.executable,'-IBS',str(py),*map(str,argv)],stdin=subprocess.DEVNULL,stdout=out_f,stderr=err_f,env={'HOME':'/nonexistent','LC_ALL':'C','PATH':'/usr/bin:/bin'})
  lines=read(err).splitlines()
  need(p.returncode==1 and lines[:1]==[b'Traceback (most recent call last):'] and lines[-1:]==[('ValueError: '+negative).encode()],'not an intended physical-role refusal')
  return {'exit_code':p.returncode,'expected_ValueError':negative,'stdout_sha256':digest(log),'stderr_sha256':digest(err)}
 with log.open('xb')as f:
  p=subprocess.run([sys.executable,'-IBS',str(py),*map(str,argv)],stdin=subprocess.DEVNULL,stdout=f,stderr=subprocess.STDOUT,env={'HOME':'/nonexistent','LC_ALL':'C','PATH':'/usr/bin:/bin'})
 need(p.returncode==0,'native stage failed; see '+log.name)
def inside(mode,stage):
 k=Path('/kit');o=Path('/out');entry=Path('/entry.py');cl=Path('/collect.py')
 need(Path(__file__)==entry and Path.cwd()==k and o.is_dir() and not list(o.iterdir())and os.statvfs(k).f_flag&os.ST_RDONLY and not any(os.path.lexists(s)for s in ('/workspace','/home','/root','/proc','/sys','/unused')),'isolation/fresh-output condition missing')
 for fam in (socket.AF_UNIX,socket.AF_INET,socket.AF_INET6):
  try:s=socket.socket(fam,socket.SOCK_STREAM)
  except OSError as e:need(e.errno==errno.EPERM,'wrong socket policy')
  else:s.close();raise ValueError('network available')
 inspect(k,Path('/SOURCES.json'),cl);r={'stage':stage,'mode':mode,'new_prices':0}
 if mode=='inspect':
  need(stage=='inspect','unexpected mode');r['G92_materials_streamed']=g92_expand(k)
 elif mode=='bind':
  if stage=='G0':
   run(k/'graph0/check-hand.py','bind',o/'hand.json',log=o/'hand.log');run(k/'first-clique/check-clique.py','bind',o/'first-clique-bind.json',log=o/'first-clique.log')
  elif stage=='G92':
   run(k/'dispatch/bind-g92-stream.py',k/'graph92.tar.xz',log=o/'native.log');need(digest(o/'native.log')=='c778e08eed72a52e49fa7222d6887293432c80c4a1992fa70d7e6254272d28d0','streamed bind lacks genuine typed 1,279-row source coverage');r['g92_bind_report_sha256']=digest(o/'native.log')
  elif stage=='G145':run(k/'graph145/check-g145.py','bind',o/'data',log=o/'native.log')
  elif stage=='G137':run(k/'g137/check-g137.py','bind',o/'data',log=o/'native.log')
  elif stage=='M3':run(k/'m3/check-m3.py','bind',log=o/'native.log')
  else:raise ValueError(stage)
 elif mode=='full':
  if stage=='physical':run(k/'dispatch/physical.py',o/'graph-partition.json',log=o/'physical.log')
  elif stage=='G0':run(k/'graph0/check-hand.py','physical',o/'graph0.json',log=o/'native.log')
  elif stage=='G137':
   t=k/'g137/general-k4';go={'swap-role':'physical scope mismatch: common','reuse-common':'remote terminal is not a disjoint funded physical stock'}
   checked={}
   for mut,why in go.items():checked[mut]=run(t/'check_admission.py',t/'original-k4-105-exact.tar.xz','--mutation',mut,log=o/(mut+'.log'),negative=why)
   result(o/'role-controls.json',checked);run(k/'g137/check-g137.py','full',o/'data',log=o/'native.log')
  elif stage=='G92':run(Path('/g92/check-g92.py'),'full',o/'data',log=o/'native.log')
  elif stage=='G145':run(k/'graph145/check-g145.py','full',o/'data',log=o/'native.log')
  elif stage=='M3':run(k/'m3/check-m3.py','prices',o/'data',log=o/'native.log')
  else:raise ValueError(stage)
  z=runpy.run_path(str(cl))['collect'](k,stage,o,Path('/g92')if stage=='G92'else None);r.update(evidence=z,new_prices=z.get('raw_count',0))
  if stage=='physical':need(z['phys_sha256']==PHYS,'incorrect independently rebuilt physical split')
 else:raise ValueError(mode)
 result(o/'STAGE.json',r)
def launch(src,k,mp,cl,new,mode,stage,expanded=None):
 bw=shutil.which('bwrap');need(bw and Path('/usr/bin/python3').is_file(),'Bubblewrap/system Python unavailable');fd=seccomp()
 a=[bw,'--die-with-parent','--new-session','--clearenv','--setenv','HOME','/nonexistent','--setenv','PATH','/usr/bin:/bin','--setenv','LC_ALL','C','--ro-bind','/usr','/usr','--ro-bind','/etc/alternatives','/etc/alternatives','--symlink','usr/bin','/bin','--symlink','usr/lib','/lib','--ro-bind','/usr/lib64','/usr/lib64','--symlink','usr/lib64','/lib64','--dev','/dev','--tmpfs','/tmp','--ro-bind',str(k),'/kit','--ro-bind',str(src),'/entry.py','--ro-bind',str(mp),'/SOURCES.json','--ro-bind',str(cl),'/collect.py','--bind',str(new),'/out','--chdir','/kit']
 if expanded is not None:a+=['--ro-bind',str(expanded),'/g92']
 try:subprocess.run(a+['--seccomp',str(fd),'--','/usr/bin/python3','-IBS','/entry.py','--inside',mode,stage],stdin=subprocess.DEVNULL,check=True,pass_fds=(fd,),env={'PATH':'/usr/bin:/bin','LC_ALL':'C'})
 finally:os.close(fd)
def main():
 need(__debug__ and sys.flags.isolated and sys.flags.no_site and sys.dont_write_bytecode,'invoke Python in non-optimised -IBS mode')
 if len(sys.argv)==4 and sys.argv[1]=='--inside':inside(sys.argv[2],sys.argv[3]);return
 ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('mode',choices=('inspect','bind','full'));ap.add_argument('absolute_new_out',type=Path);ap.add_argument('--reserve-ram-mib',type=int,default=0);ap.add_argument('--reserve-disk-mib',type=int,default=0);a=ap.parse_args()
 src=Path(__file__).resolve();k=src.parent/'modules';mp=src.parent/'SOURCES.json';cl=src.parent/'collect.py';out=a.absolute_new_out
 need(sys.platform.startswith('linux')and os.uname().machine=='x86_64'and min(a.reserve_ram_mib,a.reserve_disk_mib)>=0,'unsupported isolation or reserve')
 need(out.is_absolute()and out.resolve()==out and out.parent.is_dir()and not out.exists()and not out.is_symlink()and not out.is_relative_to(src.parent)and not src.parent.is_relative_to(out),'new output disjoint from input required')
 root=src.parent;need(all(p.resolve()==p for p in (root,k,cl,mp))and root.is_dir()and set(p.name for p in root.iterdir())=={'SOURCES.json','README.md','collect.py','check-w74.py','modules'},'unexpected release-root entry')
 plain(src);plain(root/'README.md');d=inspect(k,mp,cl);need(digest(root/'README.md')==d['readme_sha256'],'unrecognised instructions');parent=os.open(out.parent,os.O_RDONLY|os.O_DIRECTORY);fcntl.flock(parent,fcntl.LOCK_EX|fcntl.LOCK_NB)
 def capacity():
  ram=mem();disk=shutil.disk_usage(out.parent).free//(1024**2);need(ram>=a.reserve_ram_mib+{'inspect':220,'bind':580,'full':4608}[a.mode] and disk>=a.reserve_disk_mib+{'inspect':16,'bind':16,'full':512}[a.mode],'insufficient measured capacity for chosen stage')
  if a.mode=='full':
   for cap in resource.getrlimit(resource.RLIMIT_AS):need(cap==resource.RLIM_INFINITY or cap>=2800*(1024**2),'existing address space limit is below full admission')
 capacity();out.mkdir(mode=0o700)
 stages=ORD if a.mode=='full'else ('G0','G137','G92','G145','M3')if a.mode=='bind'else('inspect',);proofs={}
 for one in stages:
  capacity();part=out/one;part.mkdir();exp=None
  if one=='M3'and a.mode=='full':
   v=proofs['G137']['evidence'];need(v.get('general_no_k4_105')=='354082a712bfd30916188e17173135028d90becc2f19e4bfc299abbe38313b87'and v.get('isolated_eta_five')=='74f590a73b4b2c3f244e29858d35fc532cbf1087ac54dbbea6dfa4c5de43ad97' and v['role_refusals'],'missing previous evidence from this supervisor invocation')
  if one=='G92'and a.mode=='full':exp=out/'temporary-g92-inputs';g92_expand(k,exp)
  launch(src,k,mp,cl,part,a.mode,one,exp)
  y=obj(part/'STAGE.json');need(y['stage']==one and y['mode']==a.mode and y['new_prices']==(COUNTS.get(one,0)if a.mode=='full'else 0),'missing stage readback');proofs[one]=y
  if one=='G92'and exp is not None:
   if a.mode=='full':
    z=y['evidence'];need(z['source_sha256']==SCOPE['G92']and digest(part/'data/primary.json')==z['actual_input_licence']and digest(part/'data/independent.json')==z['independent_physical_admission']and digest(part/'data/source-roster.json')==SCOPE['G92']and len(list((part/'data').glob('*.json')))>=14,'refuse cleanup: all fresh native/physical outputs not retained')
   need(digest(k/'graph92.tar.xz')=='58c14f27bb82c25feae0e7472e082989e64188187785d4fd273543bba07a0e87','restore source lost');shutil.rmtree(exp) # only this invocation's new, fully reconstructible source expansion
 r={'worksheet':74,'mode':a.mode,'input_manifest_sha256':INDEX,'all_2616_repriced_and_compared':False,'new_price_originals':{},'new_price_original_count':0,'conditional_worksheet':True,'global_EFX_proved_by_this_command':False}
 if a.mode=='full':
  got={n:proofs[n]['evidence']['source_sha256']for n in COUNTS};counts={n:proofs[n]['new_prices']for n in COUNTS};need(E(got)==E(SCOPE)and E(counts)==E(COUNTS)and sum(counts.values())==2616 and len(proofs)==6,'incomplete fresh W74 mathematics')
  sig={'worksheet':74,'format':'neutral-w74-mathematical-rosters-v1','source_counts':counts,'source_roster_sha256':got,'same_price_general_and_scoped_clique_gates_distinct':True,'original_physical_split_sha256':proofs['physical']['evidence']['phys_sha256'],'G0_hand_material_sha256':proofs['G0']['evidence']['hand_manifest_sha256']};math=H(E(sig));need(math==d['precommitted_neutral_summary_sha256'],'wrong mathematical summary');result(out/'MATHEMATICAL-SUMMARY.json',sig);r.update(all_2616_repriced_and_compared=True,new_price_originals=counts,new_price_original_count=2616,new_neutral_mathematical_summary_sha256=math)
 inspect(k,mp,cl);r['fresh_stage_reports']={s:digest(out/s/'STAGE.json')for s in stages};result(out/'RESULT.json',r);print(out/'RESULT.json')
if __name__=='__main__':main()
