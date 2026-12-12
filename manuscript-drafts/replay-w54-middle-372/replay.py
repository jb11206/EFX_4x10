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
W=P/'continuation-2026-12-08-b-height4/guarded-warm-b';A=P/'continuation-2026-12-08-b-rotated';T=P/'continuation-2026-12-08-d-audit';R=P/'b-rosters'
for dr in ('input','inputs'):
 for v in (2,3):
  q=W/dr/f'source-cold-packet-v{v}-research.json.gz.b64'; assert gzip.decompress(base64.b64decode(q.read_bytes()))==(I/f'source-cold-packet-v{v}-research.json').read_bytes()
for f in ['continuation-frontier-2026-12-07.json','source-cold-packet-v3-research.json.gz.b64']:
 link(W/'inputs'/f,T/'inputs'/f)
for tag,fn,roster in J(P/'jobs.json'):
 raw=run(A/fn,A/(tag+'-physical-owner-words.json'),W,R/roster);z=json.loads(raw);assert raw==(A/('REPLAY-'+tag+'.json')).read_bytes()and z['verdict']=='PASS'
 bs=z['deduplicated_whole_books'];assert len(bs)==z['whole_books'];accept('physical-funding-'+tag,bs)
for proposal,reader,gold in J(P/'multi-jobs.json'):
 raw=run(T/reader,T/proposal);assert raw==(T/gold).read_bytes();z=json.loads(raw);assert z['verdict']=='PASS' and z['proposal_sha256']==H((T/proposal).read_bytes());bs=[]
 for row in z['results']:
  cl=row['closed_by'];assert 'still_unproved_chart' not in row and sum(cl.values())==row['orbits']and 0<row['orbits']<=row['fully_labelled_charts']and row['multicold_new_head_inequalities']>0
  if not cl.get('F-Hall',0):bs.append(row['book'])
 accept(proposal.split('-proposals')[0],bs)
records=[[h,b,sorted(l)]for (h,b),l in sorted(by.items())];(O/'verified-keys.json').write_bytes(K(records));out=dict(scope='W54 exact partial original physical funding and multicold portfolio, not a whole worksheet',by_height=dict(Counter(h for h,b in by)),key_ledger_sha256=H(K(records)));(O/'summary.json').write_bytes(K(out));print(json.dumps(out))
