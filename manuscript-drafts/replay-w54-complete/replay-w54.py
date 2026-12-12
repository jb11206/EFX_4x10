"""Replay every independent component and join exact labelled originals. Requires only this distribution and the Python standard library. Previously saved result ledgers cannot supply a positive."""
from pathlib import Path
from collections import defaultdict
import stat,argparse,hashlib,json,os,runpy,subprocess,sys,tempfile,tarfile
if not __debug__ or sys.version_info<(3,12):raise SystemExit('Python 3.12+ without -O is required')
D=Path(__file__).resolve().parent
H=lambda b:hashlib.sha256(b).hexdigest()
def K(z):return (json.dumps(z,sort_keys=True,separators=(',',':'))+'\n').encode()
def J(f):return json.loads(f.read_bytes())
def safe(n):
 assert isinstance(n,str) and n and n!='.' and '\x00' not in n and '\\' not in n;p=Path(n);assert str(p)==n and not p.is_absolute()and all(i not in ('..','.') for i in p.parts);return p
def path(root,n):p=root/safe(n);assert p.resolve()==p and p.is_relative_to(root);return p
def git_id(t,b):return hashlib.sha1(t+b' '+str(len(b)).encode()+b'\0'+b).digest()
def tree_id(d):
 assert d.is_dir()and not d.is_symlink();items=[]
 for p in d.iterdir():
  name=p.name;assert name not in ('.','..','.git')and not p.is_symlink()and '/'not in name
  b=os.fsencode(name);mode=p.stat().st_mode
  if stat.S_ISDIR(mode):key=b+b'/';z=tree_id(p);m=b'40000'
  else:assert stat.S_ISREG(mode);key=b;z=git_id(b'blob',p.read_bytes());m=b'100755'if mode&0o111 else b'100644'
  items.append((key,m+b' '+b+b'\0'+z))
 return git_id(b'tree',b''.join(raw for key,raw in sorted(items)))
def books(j,sel):
 for k in sel.get('path',[]):j=j[k]
 if 'match'in sel:
  a=sel['match'];j,=[r for r in j if r[a['field']]==a['value']];j=j[a['return']]
 if 'index'in sel:j=[q[sel['index']]for q in j]
 assert type(j)==list;seen=set()
 for row in j:
  assert type(row)==list and len(row)==4 and all(type(m)is int and 0<=m<128 for m in row)and row==sorted(row)
  b=tuple(row);assert b not in seen;seen.add(b)
 return seen
def verify_completion(coverage,domain):assert coverage==domain,('missing',len(domain-coverage),'unexpected',len(coverage-domain))
def main():
 a=argparse.ArgumentParser();a.add_argument('output',type=Path);a.add_argument('--only',action='append',default=[]);a.add_argument('--keep-work',action='store_true');a.add_argument('--check-inputs',action='store_true',help='Check all declared file trees only; produces no positive proof');args=a.parse_args();O=args.output.resolve();assert not O.exists()and not D.is_relative_to(O) and not O.is_relative_to(D)
 lock=J(path(D,'INPUT-SHA256.json'));assert set(p.name for p in D.iterdir())-{'components','INPUT-SHA256.json'}==set(lock)
 for n,h in lock.items():assert safe(n).name==n and H(path(D,n).read_bytes())==h
 cfg=J(D/'component-index.json');assert cfg['version']==1
 if (D/'components').exists():assert (D/'components').resolve()==D/'components' and all(p.name in cfg['mounts'] for p in (D/'components').iterdir())
 df=path(D,cfg['domain']['file']);assert H(df.read_bytes())==cfg['domain']['sha256'];z=runpy.run_path(str(df));domain=set.union(*z['R'].values(),*z['X'].values());assert len(domain)==65384 and H(K(sorted(domain)))=='f4376a61cc6c3b5cd45fb752bc2b22a845b33c8aa4004294cc247545a49a7db6'
 assert all(not O.is_relative_to((D.parent/safe(v['sibling'])).resolve()) for v in cfg['mounts'].values());O.mkdir(parents=True)
 assert H((D/'replay-w54.py').read_bytes())==cfg['checksums']['replay-w54.py']
 for n,h in cfg['checksums'].items():assert H(path(D,n).read_bytes())==h
 mounts={}
 def source(k):
  if k not in mounts:
   v=cfg['mounts'][k];n=v['sibling'];assert safe(k).name==k and safe(n).name==n and n.startswith('replay-w54-');choices=[D/'components'/k,D.parent/n];found=[p for p in choices if p.exists()]
   assert found,('missing component',k,'expected',n);assert all(p.resolve()==p and tree_id(p).hex()==v['tree']for p in found),('component changed or contains unlisted files',k);mounts[k]=found[0]
  return mounts[k]
 groups=cfg['components'];labs={g['id']for g in groups};assert len(labs)==len(groups)and set(args.only)<=labs;chosen=[g for g in groups if not args.only or g['id']in args.only];proven=defaultdict(set);(O/'positive').mkdir();(O/'logs').mkdir()
 if args.check_inputs:
  requested=sorted({k for g in chosen for k in g['sources']});[source(k) for k in requested];(O/'inventory.json').write_bytes(K({k:cfg['mounts'][k]['tree']for k in requested}));print(len(requested),'intact components; no native proof was run');return
 for g in chosen:
  label=g['id'];assert safe(label).name==label
  roots={k:source(k)for k in g['sources']};assert roots;root=next(iter(roots.values()));w=O/('work-'+label);w.mkdir();t=w/'extracted'
  tags={'$BUNDLE':root,'$EXTRACT':t,'$WORK':w,'$DISTRIBUTION':D,**{'$'+k:v for k,v in roots.items()}}
  def expand(v):
   tag,sep,rest=v.partition('/');assert tag in tags
   return str(path(tags[tag],rest)if sep else tags[tag])
  for i,cmd in enumerate(g['commands']):
   cwd=expand(cmd['cwd']);args0=[expand(v)if v.startswith('$')else v for v in cmd['args']];log=O/'logs'/(label+'-'+str(i)+'.log')
   with log.open('xb')as log_stream:
    if 'stdout' in cmd:
     assert cmd['stdout'].startswith('$WORK/');dest=Path(expand(cmd['stdout']))
     with dest.open('xb') as out:p=subprocess.run([sys.executable,'-ISB',*args0],cwd=cwd,stdout=out,stderr=log_stream)
    else:p=subprocess.run([sys.executable,'-ISB',*args0],cwd=cwd,stdout=log_stream,stderr=subprocess.STDOUT)
   if p.returncode:raise RuntimeError(f'{label}: original verifier failed ({p.returncode}); see {log.name}')
  sets=[]
  for s in g['fresh_outputs']:
   n=s['file'];assert n.startswith('$WORK/')or n.startswith('$EXTRACT/');f=Path(expand(n));ps=books(J(f),s['selector']);assert len(ps)==s['count']and H(K(sorted(ps)))==s['keys_sha256'] and ps<=domain;sets.append(ps)
  union=set.union(*sets)
  for b in union:proven[b].add(label)
  (O/'positive'/(label+'.json')).write_bytes(K(dict(originals=sorted(union),proof_projections=len(sets))));print(label,len(union),'originals;',len(proven),'in union',flush=True)
  if not args.keep_work:
   import shutil
   shutil.rmtree(w)
 if not args.only:verify_completion(set(proven),domain)
 ledger=[[list(b),sorted(ns)]for b,ns in sorted(proven.items())];(O/'verified-originals.json').write_bytes(K(ledger));j=dict(separately_verified_components=len(chosen),full_worksheet_original_prices=(set(proven)==domain),verified_originals=len(proven),by_height={str(h):sum(max(map(int.bit_count,b))==h for b in proven)for h in sorted(z['R']|z['X'])},whole_key_sha256=H(K(sorted(proven))),provenance_sha256=H(K(ledger)),end_to_end_lean=False);(O/'summary.json').write_bytes(K(j));print(json.dumps(j,sort_keys=True))
if __name__=='__main__':main()
