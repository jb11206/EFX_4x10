"""Offline W73 launch contract. 'plan' is read-only. 'start' requires the recipient's separately provisioned, timed, quota-bounded single-job Linux sandbox."""
import errno,hashlib,json,os,resource,runpy,socket,stat,subprocess,sys
from pathlib import Path as P
D=P(__file__).resolve().parent;RX='4a8d07c2820a0fa883026718352845feb0d7d27d66cf027456b7d0eeaa62fa5b'
def need(v,msg):
 if not v:raise ValueError(msg)
def h(b):return hashlib.sha256(b).hexdigest()
need(not (D/'recipient.py').is_symlink() and h((D/'recipient.py').read_bytes())==RX,'wrong recipient checker')
r=runpy.run_path(str(D/'recipient.py'),run_name='w73_source_admission');co=r['co'];J=r['J'];read=r['rd'];M=1<<20
CMD=['/usr/bin/python3','-IBS','/work/sources/run-native.py','/work/results','1'];END='0cd3261b4a8645a271b4dd94e3bc998fe06f4b95c4049f79be1ad15d1aad0125'
def plan():
 return {'mode':'plan-only','native_executed':False,'requires_new_ordinary_sources':1761,'source_transport_sha256':r['wire']['transport_sha256'],'required_native_argv':CMD,'projected_final_bytes_sha256_not_a_receipt':END,'whole_worksheet_result':None}
def pre(work):
 need(work.is_absolute() and work.resolve()==work and not work.is_symlink()and work.is_dir()and {p.name for p in work.iterdir()}=={'sources','READY.json'},'fresh restored tree with only sources and successful readback marker required')
 ready=J(read(work/'READY.json',3000));mode=ready.get('operation');need(mode in ('restore94','restore96')and co(ready)==co({**r['receipt'](),'restored_to_disk':True,'actual_ordinary_source_readback_count':1761,'operation':mode}),'stale, wrong or source-only receipt')
 rows=r['verify_restored'](work/'sources');d=next(n[:-len('/final-128.py')] for n,row in rows.items()if n.endswith('/final-128.py')and row[2]=='ecaff2834875cb704fb81385b42325d61d970991d09576b377c135d233173ec0')
 # Seal input hashes before launching: do not let subsequent native writes re-define the comparison.
 src=work/'sources';regs={};intypes=J(read(src/'verification-final/authorities.json',2000,'ba9fbaab12abdfde21661b0e225cb1347546b017ac056973512653e165c517b8'))
 for t,file,pin in ((5,'T5-TWENTY-IMMUTABLE-AUTHORITIES.json','0e46b1fe6c8c67f653842057acdb5e3c85f2cd0fe7dc2bb62a1192b3d6156976'),(6,'T6-NINE-IMMUTABLE-AUTHORITIES.json','fed460839591a09b0d94514577a2bb0b29ead6d627bb5607ccdcb66170e29202')):
  for x in J(read(src/d/file,3000,pin)):regs[t,x['mask']]=x['sha256']
 need(len(regs)==29 and len(intypes)==10,'wrong source roles');return regs,intypes
def ro(p):return bool(os.statvfs(p).f_flag&os.ST_RDONLY)
def guard(work):
 need(D==P('/reader')and work==P('/work')and os.getpid()==1 and os.getppid()==0,'requires dedicated PID namespace with this launcher as PID 1')
 roots={a.name for a in P('/').iterdir()};need(roots<={'reader','work','usr','bin','lib','lib64','etc','dev','tmp'}and {'reader','work','usr','dev','tmp'}<=roots,'unexpected host root mount')
 need(P('/etc').is_dir()and {p.name for p in P('/etc').iterdir()}<={'alternatives','ld.so.cache'}and ro('/etc')and ro('/')and ro('/reader')and ro('/usr')and not ro('/work')and not ro('/tmp'),'unexpected mounts or root exposure')
 need({p.name for p in P('/dev').iterdir()}=={'null'}and stat.S_ISCHR(P('/dev/null').stat().st_mode),'only real null device allowed')
 need(not any(P('/tmp').iterdir())and P('/tmp').stat().st_dev!=P('/work').stat().st_dev,'isolated initially empty bounded compiler temp volume required')
 for n in ('/work','/tmp'):
  f=os.statvfs(n);need(0<f.f_blocks*f.f_frsize<=16*1024*M,'separate bounded working volumes; no shared host partition')
 for k in (resource.RLIMIT_AS,resource.RLIMIT_CPU,resource.RLIMIT_FSIZE):
  soft,hard=resource.getrlimit(k);need(0<soft<=hard<resource.RLIM_INFINITY if resource.RLIM_INFINITY>0 else 0<soft<=hard,'missing externally enforced resource limit')
 need(resource.getrlimit(resource.RLIMIT_CORE)==(0,0)and os.getpriority(os.PRIO_PROCESS,0)==19 and len(os.sched_getaffinity(0))==1,'missing one-core/nice/core-file restrictions')
 for fam in (socket.AF_UNIX,socket.AF_INET,socket.AF_INET6,socket.AF_NETLINK,None):
  try:s=socket.socketpair()if fam is None else socket.socket(fam,socket.SOCK_DGRAM)
  except OSError as e:need(e.errno==errno.EPERM,'network-denial profile changed')
  else:raise ValueError('socket allowed')
 # Namespace supervisor must use close_fds, outer wall deadline + kill of namespace, kernel socket filter, exclusive volumes, and process cap. No inherited host file descriptor.
 lo,hi=resource.getrlimit(resource.RLIMIT_NOFILE);need(8<=lo<=hi<=4096,'bounded descriptor table required')
 for fd in range(3,hi):
  try:os.fstat(fd)
  except OSError as e:need(e.errno==errno.EBADF,'bad FD check')
  else:raise ValueError('unexpected inherited descriptor')
 for fd in (0,1,2):need(not stat.S_ISSOCK(os.fstat(fd).st_mode),'inherited socket')
 need(all(os.access('/usr/bin/'+n,os.X_OK)for n in ('python3','g++','sha256sum','sh')),'missing native compiler or tools')
def save(p,b):
 with p.open('xb')as f:f.write(b);f.flush();os.fsync(f.fileno())
def start():
 work=P('/work');guard(work);regs,types=pre(work)
 with (work/'driver.stdout').open('xb')as so,(work/'driver.stderr').open('xb')as se:
  z=subprocess.run(CMD,cwd=work,stdin=subprocess.DEVNULL,stdout=so,stderr=se,close_fds=True,env={'PATH':'/usr/bin:/bin','HOME':'/nonexistent','LC_ALL':'C'})
 save(work/'driver-exit.json',co({'returncode':z.returncode,'arithmetic_accepted_here':False}));need(z.returncode==0,'native failure; retain complete work directory')
 dest=work/'results';role=dest/'role-receipts';out=dest/'receipts'
 need({p.name for p in role.iterdir()}=={f'{t}-{m}.json' for t,m in regs}|{'131-lower.json','131-upper.json'},'missing or extra role data')
 for (t,m),pin in regs.items():read(role/f'{t}-{m}.json',1<<22,pin)
 need({p.name for p in out.iterdir()}=={f'T{i}.json'for i in range(1,11)}|{'baseline.json','authorities.json'},'wrong ten-type output directory')
 for row in types:read(out/f"T{row['type']}.json",1<<22,row['native_sha256'])
 q=J(read(dest/'W73-summary.json',1<<20,END));v=q['mathematical_result'];need(q['format']=='w73-native-result/v2'and v['worksheet']==73 and v['true_prices']is True and v['literal_physical_deletions']is True and v['whole_types']==10 and not v['uncovered_types'],'unexpected final mathematical fields')
 save(work/'NATIVE-VERIFIED.json',co({'format':'w73/serial-native-recheck/v1','scope':'W73 conditional selector only','returncode':0,'actual_final_sha256':END,'ten_native_types':10,'native_signed_nested_roles':29,'global_theorem':False}))
if __name__=='__main__':
 need(__debug__ and sys.flags.isolated and sys.flags.no_site and sys.dont_write_bytecode,'require -IBS')
 if sys.argv[1:]==['plan']:print(co(plan()).decode(),end='')
 elif sys.argv[1:]==['start']:start()
 else:raise SystemExit('plan | start (only inside an explicitly authorised offline container)')
