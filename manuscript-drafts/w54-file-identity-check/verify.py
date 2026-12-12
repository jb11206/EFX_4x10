"""Verify the exact regular-file W54 distribution and run its genuine input-only entrypoint. No prices are run."""
from pathlib import Path
import argparse,collections,csv,errno,hashlib,json,os,socket,stat,subprocess,sys,time
D=Path(__file__).resolve().parent; master='replay-w54-complete'; H=lambda b:hashlib.sha256(b).hexdigest();K=lambda j:(json.dumps(j,sort_keys=True,separators=(',',':'))+'\n').encode()
def need(b,s):
 if not b:raise ValueError(s)
def main():
 a=argparse.ArgumentParser(description=__doc__);a.add_argument('distribution_root',type=Path);a.add_argument('new_output',type=Path);a.add_argument('--isolated',action='store_true',help='require the minimal isolated validation workspace and both socket denials');args=a.parse_args();w=args.distribution_root.absolute();O=args.new_output.absolute()
 need(w==w.resolve(strict=True)and O.parent==O.parent.resolve(strict=True)and not O.exists()and not O.is_relative_to(w)and not w.is_relative_to(O),'ordinary input and NEW external output required')
 if args.isolated:
  for f in (socket.AF_INET,socket.AF_UNIX):
   try:q=socket.socket(f,socket.SOCK_STREAM)
   except OSError as e:need(e.errno==errno.EPERM,'socket did not fail by mandatory policy')
   else:q.close();raise ValueError('socket available')
  need(not any(Path(p).exists()for p in ['/home','/root','/workspace','/.git','/tmp','/cache','/run/user','/var/tmp'])and set(os.listdir('/'))<=set(['usr','lib','lib64','data','check','output','guard','.oldroot','proc','dev']),'previous workspace or caches visible')
  need(not list(O.parent.iterdir()),'nonempty output area')
 pin=(D/'source-files.tsv').read_bytes();need(H(pin)=='c6c18910f3a4f0b565fbc9b6221f1b12aa2eeef44c1fe91fbf8386f83db0530c','incorrect source-file list');rows=list(csv.DictReader(pin.decode().splitlines(),delimiter='\t'));expect={r['path']:[r['git_blob'],int(r['bytes']),r['sha256']]for r in rows};need(len(rows)==len(expect)==562 and len({r[0]for r in expect.values()})==556,'incorrect input cardinality');ds=w/'manuscript-drafts';names={p.split('/')[1]for p in expect};need(len(names)==45 and master in names and all(Path(p).parent!=w and p.split('/')[0]=='manuscript-drafts' and '..'not in Path(p).parts for p in expect),'incorrect source paths');files={}
 for n in sorted(names):
  p=ds/n;need(p.is_dir()and p.resolve()==p,'missing or symlinked sibling '+n)
  for f in p.rglob('*'):
   need(f.resolve()==f and not f.is_symlink() and (f.is_file()or f.is_dir()),'unapproved path '+str(f));relative=f.relative_to(w).as_posix()
   if f.is_file():files[relative]=f
 need(set(files)==set(expect),'unlisted/missing file inside selected folder')
 if args.isolated:need({p.name for p in ds.iterdir()}==names and {p.name for p in w.iterdir()}=={'manuscript-drafts'},'unexpected workspace input or nested checkout')
 ids={};total=0
 for name,f in sorted(files.items()):
  git,sz,sha=expect[name];info=f.stat();need(stat.S_ISREG(info.st_mode)and not(info.st_mode&0o111)and info.st_size==sz,'wrong file size/mode');g=hashlib.sha1(b'blob '+str(sz).encode()+b'\0');h=hashlib.sha256()
  with f.open('rb')as stream:
   while b:=stream.read(131072):g.update(b);h.update(b)
  need(g.hexdigest()==git and h.hexdigest()==sha,'wrong scientific file '+name);ids[name]=git;total+=sz
 def tree(p):
  terms=[]
  for f in p.iterdir():
   n=os.fsencode(f.name);t=f.is_dir();k=n+b'/'if t else n;d=tree(f)if t else bytes.fromhex(ids[f.relative_to(w).as_posix()]);terms.append((k,(b'40000'if t else b'100644')+b' '+n+b'\0'+d))
  raw=b''.join(x for _,x in sorted(terms));return hashlib.sha1(b'tree '+str(len(raw)).encode()+b'\0'+raw).digest()
 M=ds/master;s=tree(M).hex();need(s=='96b51b48222bb70ee23edd08cda60b782fcb3e70','different master');cfg=json.loads((M/'component-index.json').read_bytes());need(not(M/'components').exists()and len(cfg['components'])==len(cfg['mounts'])==44,'ambiguous component relative paths');t={k:tree(ds/v['sibling']).hex()for k,v in cfg['mounts'].items()};need(t=={k:v['tree']for k,v in cfg['mounts'].items()}and all((ds/v['sibling']).is_dir()for v in cfg['mounts'].values()),'source root mismatch');pv=json.loads((M/'component-proof-record.json').read_bytes());grp={r['id']:r for r in cfg['components']};a=sorted(K([k,p['file'],p['count'],p['keys_sha256'],p['selector']])for k,r in grp.items()for p in r['fresh_outputs']);need(len(a)==46 and pv['returned_projections']==46,'unexpected output contract');need(O.parent.exists(),'new output parent is required')
 # Invoke the unmodified real entrypoint inside the master directory with true relative sibling discovery; no --only, no native execution.
 out=O.absolute();v=subprocess.run([sys.executable,'-ISB','replay-w54.py',str(out),'--check-inputs'],cwd=M,capture_output=True);need(v.returncode==0 and not v.stderr and v.stdout==b'44 intact components; no native proof was run\n','rejected original input entrypoint: '+str(v.stderr[-600:]));inv=(out/'inventory.json').read_bytes();need(json.loads(inv)==t and {p.name for p in out.iterdir()}=={'positive','logs','inventory.json'}and not any((out/'positive').iterdir())and not any((out/'logs').iterdir()),'incomplete input-only run or unexpected native output')
 print(K(dict(grade='Whole W54 source-input acceptance on actual ordinary files; no price replay and no publication decision.',master=s,source_trees=len(t),matched_files=len(ids),distinct_blobs=len(set(ids.values())),logical_bytes=total,distinct_bytes=sum({v[0]:v[1] for v in expect.values()}.values()),input_selector_count=len(a),source_sidepins_sha256=H(pin),actual_inventory_sha256=H(inv),entry_stdout=v.stdout.decode().rstrip(),fresh_numerical_results=0,isolated_environment_checks=args.isolated)).decode(),end='')
if __name__=='__main__':main()
