"""Independent reproducible original-price partial portfolio at heights four and five."""
from pathlib import Path
from collections import defaultdict,Counter
import base64,contextlib,gzip,hashlib,importlib.util,io,itertools,json,os,re,runpy,shutil,subprocess,sys,tarfile
D=Path(__file__).resolve().parent;O=Path(sys.argv[1]).resolve();O.mkdir(exist_ok=False,parents=True);P=O/'materials';P.mkdir()
J=lambda x:json.loads(x.read_bytes());H=lambda b:hashlib.sha256(b).hexdigest();K=lambda v:(json.dumps(v,sort_keys=True,separators=(',',':'))+'\n').encode();assert __debug__
def audit(ev,args):
 if ev.startswith('socket.'):raise RuntimeError('no network')
sys.addaudithook(audit)
seen=set()
for n,sha in J(D/'SHA256.json').items():
 q=D/n;assert q.parent==D and H(q.read_bytes())==sha
 with tarfile.open(q)as f:
  for e in f:
   r=Path(e.name);assert e.isfile()and not r.is_absolute()and '..'not in r.parts and str(r)not in seen and not e.pax_headers and e.mtime==e.uid==e.gid==0 and e.mode==0o644;seen.add(str(r));t=P/r;t.parent.mkdir(parents=True,exist_ok=True);t.write_bytes(f.extractfile(e).read())
def run(q,*args):
 hook="import sys,runpy;sys.addaudithook(lambda e,a: (_ for _ in ()).throw(RuntimeError('no network')) if e.startswith('socket.') else None);sys.argv=sys.argv[1:];runpy.run_path(sys.argv[0],run_name='__main__')"
 p=O/'native-receipts';p.mkdir(exist_ok=True);n=H(K([str(Path(q).relative_to(P)),*[str(a).replace(str(P),'MATERIAL') for a in args]]));receipt=p/(n+'.json');print('checking',q.name,flush=True)
 z=subprocess.run([sys.executable,'-ISB','-c',hook,str(q),*map(str,args)],capture_output=True);assert z.returncode==0,(q.name,z.returncode,z.stderr.decode()[-1200:]);receipt.write_bytes(K({'input':str(Path(q).relative_to(P)),'sha256':H(z.stdout),'stdout':base64.b64encode(z.stdout).decode()}));return z.stdout
def link(p,q):q.parent.mkdir(parents=True,exist_ok=True);os.link(p,q)
s=importlib.util.spec_from_file_location('domain',P/'domain.py');dom=importlib.util.module_from_spec(s);s.loader.exec_module(dom);assert [len(dom.R[h])for h in (4,5)]==[11648,22360];by=defaultdict(set)
def accept(lane,bs):
 bs=list(map(tuple,bs));assert len(bs)==len(set(bs))
 for b in bs:
  h=max(m.bit_count()for m in b);assert b in dom.R[h]
  if h in (4,5):by[h,b].add(lane)
 print('verified',lane,len(bs),'cumulative H4/H5',len(by),flush=True)
I=P/'source'
for v in (2,3):
 n=f'source-cold-packet-v{v}-research.json';z=json.loads(run(I/f'verify-source-cold-packet-v{v}.py',I/n));assert z['verdict']=='PASS';(I/(n+'.gz.b64')).write_bytes(base64.b64encode(gzip.compress((I/n).read_bytes(),mtime=0)))
V=P/'c-physical/deps';T=P/'trees-d';Q=T/'d-stock-stream';S=T/'d-rotated';(T/'pass').mkdir(exist_ok=True);base=T/'pro054-b-height4';shutil.copytree(base,T/'pro-prompt-054/continuation-2026-12-08-b-height4');shutil.copytree(V,T/'w54-c-height5-original')
for f in ['source-cold-packet-v2-research.json','source-cold-packet-v3-research.json']:
 n=2 if 'v2'in f else 3;b=(V/('input'if n==2 else'inputs')/(f+'.gz.b64')).read_bytes();assert gzip.decompress(base64.b64decode(b))==(I/f).read_bytes()
for d in [T/'continuation-2026-12-08-d-audit/inputs',base/'guarded-warm-b/inputs']:
 assert gzip.decompress(base64.b64decode((d/'source-cold-packet-v3-research.json.gz.b64').read_bytes()))==(I/'source-cold-packet-v3-research.json').read_bytes()
for n,v,args in [('first','verify-first.py',[]),('second','verify-ordinary.py',[Q/'neighbour-77.json'])]:
 z=run(P/'bounded-native-json.py',Q/v,*args);assert z==(Q/('H5-THREE-ACTIVE-'+n.upper()+'-REPLAY.json')).read_bytes();j=json.loads(z);assert j['verdict']=='PASS'and len(j['deduplicated_whole_books'])==1;accept('pilot-'+n,j['deduplicated_whole_books'])
for i in range(32):
 old=len(list((T/'pass').glob('*.json')))
 try:out=run(P/'bounded-native-json.py',Q/'replay-chunks.py')
 except AssertionError:
  assert len(list((T/'pass').glob('*.json')))>old;continue
 if len(list((T/'pass').glob('*.json')))==78:
  if b'fully reconstructed CHARGED-H5-FIRST-WHOLE-REPLAY.json'in out:break
 else:assert len(list((T/'pass').glob('*.json')))>old
else:raise AssertionError('incomplete original physical portfolio')
for x in sorted((T/'pass').glob('*.json')):
 z=J(x);assert len(z['originals'])==1;accept(x.name,z['originals'])
assert len(by)==80
records=[[h,b,sorted(l)]for (h,b),l in sorted(by.items())];(O/'verified-keys.json').write_bytes(K(records));out=dict(scope='W54 exact named eighty physical and price originals, not a whole worksheet',by_height=dict(Counter(h for h,b in by)),key_ledger_sha256=H(K(records)));(O/'summary.json').write_bytes(K(out));print(json.dumps(out))
