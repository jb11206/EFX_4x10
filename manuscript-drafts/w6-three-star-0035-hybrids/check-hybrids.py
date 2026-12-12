"""Isolated, one-at-a-time native checking of W6 three-star 0035 hybrid cards."""
import argparse, ctypes, errno, fcntl, gzip, hashlib, json, os, resource, signal, subprocess, sys, tempfile, time
from contextlib import ExitStack
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROLES = '1407986daad39f8278cba5db48c99c01aa016054e9bab32813795d0383231466'
SCOPE = 'W6/three-funded-pair-star/0035/genuine-hybrid'

def require(ok, msg):
    if not ok: raise ValueError(msg)

def sha(b): return hashlib.sha256(b).hexdigest()
def serial(o): return (json.dumps(o, sort_keys=True, separators=(',', ':'))+'\n').encode()

def read(root, nm, pin=None):
    p=root/nm
    require(not p.is_symlink() and p.is_file() and root.resolve() in p.resolve().parents, 'missing or external file: '+nm)
    b=p.read_bytes()
    if pin is not None: require(sha(b)==pin,'wrong original bytes: '+nm)
    return b

def expected(c):
    return (f"original Pro6 star 0035 hybrid card {c['card']}: {c['selected']} physical clauses, {c['integer_bills']} exact integer bills, {c['positive_rup']} positive RUP; contradiction\n").encode()

def validate(c, rc, out, err):
    require(type(rc) is int and rc==0 and err==b'', 'unsuccessful native return')
    require(out==expected(c) and sha(out)==c['prior_full_stdout_sha256'], 'wrong original card or native result')

def bind(failed):
    roles=json.loads(read(HERE,'ROLES.json',ROLES))
    require(not failed.is_symlink() and failed.is_dir(), 'expected failed-cut reader folder')
    for n,p in roles['companion_required'].items(): read(failed,n,p)
    r=json.loads(read(failed,'result/FAILED-CUT.json'))
    require(r['scope']=='W6 / three-edge star / 0035 / failed-cut card 0' and r['hybrid_cards_checked']==0 and r['whole_worksheet'] is False and r['outcome']=='contradiction' and r['final_empty_clause_id']==17748,'failed-cut hand/price connector')
    read(HERE,'hand/HYBRID-JOIN.md',roles['join_reading_text_sha256'])
    for n,row in roles['helper_hand'].items(): read(HERE,n,row['sha256'])
    source=HERE/'source'
    require(not source.is_symlink() and {x.name for x in source.iterdir()}==set(roles['shared_sources'])|{c['file'] for c in roles['cards']},'incorrect numerical file roster')
    for n,p in roles['shared_sources'].items(): read(source,n,p)
    require([c['card'] for c in roles['cards']]==list(range(10)),'missing or duplicated card')
    for c in roles['cards']:
        b=read(source,c['file'],c['certificate_sha256'])
        require(len(b)==c['certificate_bytes'],'compressed length')
        j=json.loads(gzip.decompress(b))
        require([len(j[k]) for k in ('atoms','selected','bills','rup')]==[c[k] for k in ('atoms','selected','integer_bills','positive_rup')] and j['rup'][-1][:2]==[c['terminal_empty_id'],[]] and sha(expected(c))==c['prior_full_stdout_sha256'],'archived card role')
    return roles

INNER="""import importlib.util,json,gzip,sys,resource,os
from pathlib import Path
def req(b):
 if not b:raise SystemExit('Incorrect original physical/proof role')
req(__debug__ and sys.flags.isolated and sys.flags.no_site and sys.flags.dont_write_bytecode and resource.getrlimit(resource.RLIMIT_AS)==(134217728,134217728) and len(os.sched_getaffinity(0))==1 and os.nice(0)==19)
c=json.loads(sys.argv[1]); k=c['card']; p=Path('/proof'); s=importlib.util.spec_from_file_location('original',p/'star-hybrid-replay.py'); m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
req(m.M=='PVKCY' and m.CNS[k]==c['candidate_physical'] and list(m.geo.chart(k))==c['chart'] and json.loads(json.dumps(m.geo.geo(k)))==c['trios_pads_and_omitted'])
with gzip.open(p/c['file'],'rt',encoding='utf8') as f:j=json.load(f)
cls,ct,ledger=m.test(k,j)
req(ct==len(ledger)==c['candidate_physical'] and cls[c['terminal_empty_id']]==[] and len(cls)==c['selected']+c['integer_bills']+c['positive_rup'])
"""
def netdeny():
    lib=ctypes.CDLL('libseccomp.so.2',use_errno=True)
    lib.seccomp_init.argtypes=[ctypes.c_uint32];lib.seccomp_init.restype=ctypes.c_void_p
    lib.seccomp_syscall_resolve_name.argtypes=[ctypes.c_char_p]
    lib.seccomp_rule_add.argtypes=[ctypes.c_void_p,ctypes.c_uint32,ctypes.c_int,ctypes.c_uint]
    lib.seccomp_export_bpf.argtypes=[ctypes.c_void_p,ctypes.c_int];lib.seccomp_release.argtypes=[ctypes.c_void_p]
    ctx=lib.seccomp_init(0x7fff0000);require(ctx,'seccomp initialisation')
    for n in 'socket socketpair connect sendto sendmsg sendmmsg bind listen accept accept4 socketcall io_uring_setup'.split():
        nr=lib.seccomp_syscall_resolve_name(n.encode())
        require(nr<0 or lib.seccomp_rule_add(ctx,0x50000|errno.EPERM,nr,0)==0,'seccomp rule')
    fd=os.memfd_create('network-denials')
    require(lib.seccomp_export_bpf(ctx,fd)==0,'seccomp BPF')
    lib.seccomp_release(ctx);os.lseek(fd,0,0);return fd

def limits():
    resource.setrlimit(resource.RLIMIT_AS,(128<<20,128<<20))
    resource.setrlimit(resource.RLIMIT_CPU,(20,22))
    resource.setrlimit(resource.RLIMIT_CORE,(0,0));resource.setrlimit(resource.RLIMIT_FSIZE,(64<<10,64<<10))

def store(d,n,b):
    with (d/n).open('xb') as f: f.write(b)

def token(c):
    return {'scope':SCOPE,'card':c['card'],'chart':c['chart'],'trios_pads_and_omitted':c['trios_pads_and_omitted'],'selected':c['selected'],'integer_bills':c['integer_bills'],'positive_rup':c['positive_rup'],'generated_physical_clauses':c['candidate_physical'],'final_empty_id':c['terminal_empty_id'],'certificate_sha256':c['certificate_sha256'],'tested_native_stdout_sha256':c['prior_full_stdout_sha256'],'native_exit':0,'roles_sha256':ROLES,'checker_sha256':sha(Path(__file__).read_bytes()),'whole_0035':False,'whole_W6':False}

def card(roles,k,d,locks):
    require(d.name==f'card-{k}' and not d.exists() and not d.is_symlink(),'expected new card-N output')
    require(not d.resolve().is_relative_to(HERE) and not HERE.is_relative_to(d.resolve()),'output must be separate from reader')
    require(resource.getrlimit(resource.RLIMIT_AS)==(128<<20,128<<20) and os.nice(0)==19 and len(os.sched_getaffinity(0))==1,'start with address, nice and affinity limits')
    c=roles['cards'][k]; source=HERE/'source'
    with ExitStack() as stk:
        require(len(locks)==2 and len({p.resolve() for p in locks})==2 and sum(p.is_dir() for p in locks)==1 and sum(p.is_file() for p in locks)==1,'one distinct existing file lock and directory lock required')
        for path in sorted(locks,key=lambda p:str(p.resolve())):
            require(not path.is_symlink(),'symlink lock not permitted')
            fd=os.open(path,os.O_RDONLY|os.O_NOFOLLOW|(os.O_DIRECTORY if path.is_dir() else 0))
            stk.callback(os.close,fd);fcntl.flock(fd,fcntl.LOCK_EX|fcntl.LOCK_NB)
        free=int(next(l.split()[1] for l in Path('/proc/meminfo').read_text().splitlines() if l.startswith('MemAvailable:')))
        fs=os.statvfs(d.parent)
        require(free>=4800*1024 and fs.f_bavail*fs.f_frsize>=600*(1<<20),'insufficient current RAM or durable space')
        d.mkdir(exist_ok=False)
        # Never expose the reference record, previous results, other certificates or the reader checkout.
        with tempfile.TemporaryDirectory(dir=d.resolve(),prefix='.inputs-') as td:
            for n,p in {**roles['shared_sources'],c['file']:c['certificate_sha256']}.items():
                target=Path(td)/n;target.write_bytes(read(source,n,p));target.chmod(0o444)
            fd=netdeny()
            cmd=['/usr/bin/bwrap','--die-with-parent','--new-session','--clearenv','--setenv','LC_ALL','C','--setenv','HOME','/absent','--ro-bind','/usr','/usr','--symlink','usr/bin','/bin','--symlink','usr/lib','/lib','--symlink','usr/lib64','/lib64','--ro-bind',td,'/proof','--dir','/tmp','--remount-ro','/','--chdir','/proof','--seccomp',str(fd),'--','/usr/bin/python3','-IBS','-c',INNER,json.dumps(c)]
            try: child=subprocess.Popen(cmd,env={},stdin=subprocess.DEVNULL,stdout=subprocess.PIPE,stderr=subprocess.PIPE,preexec_fn=limits,pass_fds=(fd,),start_new_session=True)
            finally: os.close(fd)
            timedout=False
            try:o,e=child.communicate(timeout=24)
            except subprocess.TimeoutExpired:
                timedout=True
                try:os.killpg(child.pid,signal.SIGKILL)
                except ProcessLookupError:pass
                o,e=child.communicate(timeout=2)
            store(d,'native.stdout',o);store(d,'native.stderr',e);store(d,'native.exit',f'{child.returncode}\n'.encode())
            require(not timedout,'native time limit');validate(c,child.returncode,o,e)
            store(d,'accepted.json',serial(token(c)))
            return token(c)

def join(roles,d):
    require(not d.is_symlink() and d.is_dir(),'ten complete card outputs required')
    require({p.name for p in d.iterdir()}=={f'card-{k}' for k in range(10)},'ten distinct result directories, no other entries')
    checked=[]
    for c in roles['cards']:
        dd=d/f"card-{c['card']}";require(not dd.is_symlink() and dd.is_dir(),'missing card')
        require({q.name for q in dd.iterdir()}=={'accepted.json','native.stdout','native.stderr','native.exit'},'incomplete or extra receipt')
        require(read(dd,'native.exit')==b'0\n','nonzero or absent native exit')
        raw=read(dd,'native.stdout');validate(c,0,raw,read(dd,'native.stderr'))
        require(read(dd,'accepted.json')==serial(token(c)),'saved card not bound to native role')
        checked.append({'card':c['card'],'raw_stdout_sha256':sha(raw)})
    return {'scope':SCOPE,'price_outcomes':checked,'failed_cut_price_and_written_connector_bound':True,'source_roles_and_historical_hands_authenticated_not_reproved':True,'separately_observed_native_prices':True,'single_whole_0035_run':False,'whole_W6':False}

def retain(r):
    # This is retained earlier arithmetic, not a substitute for running a changed input.
    z=json.loads(read(HERE,'evidence/RETAINED.json','48b4a3fbbda601e92ad14e4b90b0e673eb3ed55a86739690d53905b6182d2b59'))
    raw=read(HERE,'evidence/original-ten.stdout','d2bb85d71686b1d061460b181de1fe70f5926b262dae2b55407f7909f84a7bf5')
    require(z['source_role_record_sha256']==ROLES and z['retained_prices']==10 and z['native_inputs_unchanged']==12 and z['changed_native_inputs']==[] and z['one_prior_native_process_finished_all_ten'] and z['whole_worksheet'] is False,'historical source/return connection')
    require(z['required_earned_failed_cut_result_sha256']==r['companion_required']['result/FAILED-CUT.json'] and z['required_failed_cut_hand_sha256']==r['companion_required']['hand/ACTUAL-DISPATCH.md'],'historical failed-cut source/return connector')
    require(z['unchanged_numerical_inputs']=={**r['shared_sources'],**{c['file']:c['certificate_sha256'] for c in r['cards']}},'historical price dependencies differ')
    lines=raw.splitlines(keepends=True);require(len(lines)==len(z['rows'])==10,'historical card rows')
    for c,row,line in zip(r['cards'],z['rows'],lines):
        require(c['card']==row['card'] and c['overlap_type']==row['overlap_type'] and c['r']==row['shared_leaf'] and c['certificate_sha256']==row['certificate_sha256'] and sha(line)==row['raw_stdout_line_sha256']==c['prior_full_stdout_sha256'] and line==expected(c),'historical source/price row mismatch')
    return {'historically_successful_original_prices_retained':10,'changed_numerical_inputs':0,'separate_earned_failed_cut_bound':True,'new_prices_run':0,'whole_W6':False}

def main():
    require(__debug__ and sys.flags.isolated and sys.flags.dont_write_bytecode and sys.flags.no_site,'use python3 -IBS and no optimisation')
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--failed-cut',type=Path,required=True)
    sub=p.add_subparsers(dest='mode',required=True);sub.add_parser('bind');sub.add_parser('retain')
    x=sub.add_parser('card');x.add_argument('card',choices=range(10),type=int);x.add_argument('new_output',type=Path);x.add_argument('--lock',action='append',type=Path,required=True)
    x=sub.add_parser('join');x.add_argument('output_parent',type=Path)
    a=p.parse_args();r=bind(a.failed_cut)
    if a.mode=='bind': print('Two original checkers, ten separate original certificates and failed-cut source/outcome bound; no arithmetic ran.')
    elif a.mode=='retain': print(json.dumps(retain(r),sort_keys=True))
    elif a.mode=='card': print(json.dumps(card(r,a.card,a.new_output,a.lock),sort_keys=True))
    else: print(json.dumps(join(r,a.output_parent),sort_keys=True))
if __name__=='__main__':
    try:main()
    except (ValueError, OSError, KeyError,RuntimeError,subprocess.SubprocessError) as err:sys.exit('REFUSED: '+str(err))
