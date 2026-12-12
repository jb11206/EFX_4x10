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
T=P/'joint'
for n in ['verify-source-cold-packet-v2.py','source-cold-packet-v2-research.json','SOURCE-COLD-V2-INDEPENDENT-REPLAY.json']:link(I/n,T/n)
z=json.loads(run(T/'verify-joint-repeat-funding.py'));assert z['verdict']=='PASS';raw=gzip.decompress(base64.b64decode((T/'joint-repeat-funding-research.json.gz.b64').read_bytes()));assert H(raw)==z['joint_payload_sha256'];xs=[r['book']for r in json.loads(raw)['results']if r['excluded_designation']is not None];assert len(xs)==317 and H(K(sorted(xs))[:-1])==z['excluded_books_sha256'];accept('joint-funding',xs)
C=P/'c-direct'
for n in ['continuation-frontier-2026-12-07.json','source-cold-packet-v2-research.json.gz.b64']:link(I/n,C/'input'/n)
for f,v,n,charts in [('verify-budget-direct.py','height5-direct-book-exclusions.json',267,14152),('verify-budget-trials.py','height5-source-book-exclusions.json',121,2979)]:
 z=json.loads(run(C/f,C/v));assert z['verdict']=='PASS'and (z['books'],z['charts'])==(n,charts);accept(f,[r['book']for r in J(C/v)['exclusions']])
T=P/'append';assert run(T/'replay-claimed-append-veto-h5.py',I).decode().strip()=='All 202 advertised true designations checked 1399 ordered-role stock choices 10578 old/wanted/spare chart sheets';accept('append-veto',[r[0]for r in J(T/'append-veto-h5-scope.json')['excluded']])
B=P/'old-freeze';z=json.loads(run(B/'verify-flex-freeze-order-splits.py',I/'continuation-frontier-2026-12-07.json'));assert z['closed_without_split']=={'5':114}and z['additional_closed_with_exhaustive_one_row_split']=={'5':92}
for n in ['pure-freeze-witnesses','one-row-order-witnesses']:accept(n,[r[0]for r in J(B/(n+'.json'))])
for f,n,args,total in [('actual-source-starters','actual-source-starter-witnesses',[],49),('row-bank-caps','row-bank-cap-witnesses',[B/'pinned-v3-frontier.json',I/'source-cold-packet-v3-research.json.gz.b64'],17),('v3-source-starters','v3-source-starter-witnesses',[B/'pinned-v3-frontier.json',I/'source-cold-packet-v3-research.json.gz.b64'],94)]:
 z=json.loads(run(B/('verify-'+f+'.py'),*args));bs=[r[0]for r in J(B/(n+'.json'))];assert sum(z.get('additional_closed',z.get('closed')).values())==len(bs)==total;accept(n,bs)
for h,n in [(4,37),(5,49)]:
 bs=json.loads(run(P/'extra/verify.py',h));assert len(bs)==n;accept('combined-physical-recuts',bs)
hist=P/'historic';N=hist/'continuation-2026-12-08-d-audit';F=hist/'continuation-2026-12-08-f-outlets'
for name in ['source-cold-packet-v3-research.json.gz.b64','continuation-frontier-2026-12-07.json']:link(I/name,N/'inputs'/name)
# F may have historical Hall chart receipts; disallow all cases that actually use this unexpanded authority.
for T in (hist/'stock').iterdir():
 front=next(T.glob('frontier-*.json'));bs=[]
 for v in sorted(T.rglob('verify-h4-shortest-mixed.py')):
  f=next(p for p in v.parent.glob('*.json')if p.name!='pure-whole-replay.json'and not p.name.startswith('frontier-'));assert all(not row[3]for row in J(f)['proposals_only']);z=json.loads(run(v,f,N,front,v.parent));assert z==J(v.parent/'pure-whole-replay.json')and z['verdict']=='PASS'
  for rec in z['results']:
   cl=rec['closed_by'];assert 'still_unproved_chart' not in rec and rec['orbits']==sum(cl.values())and 0<rec['orbits']<=rec['fully_labelled_charts'];assert not(cl.get('F-exact-word-cover',0)or cl.get('F-Hall',0));bs.append(rec['book'])
 accept(T.name,bs)
V=I/'source-cold-packet-v3-research.json.gz.b64';old=sys.argv;sys.argv=[str(F/'verify-append-slice-panel-file.py'),str(V)];check=runpy.run_path(sys.argv[0])['audit'];sys.argv=old
for v in sorted(list(N.glob('verify-direct-mixed-*.py'))+list(N.glob('verify-mixed-cold-slice-panel*.py'))):
 z=json.loads(run(v));assert z['verdict']=='PASS';n=re.search("panel=fd/'([^']+)'",v.read_text())[1];panel={tuple(b):(a,{tuple(c):terms for c,terms in xs})for b,a,xs,_ in J(F/n)['proposed']};bs=[]
 for row in z['results']:
  b=tuple(row['book']);a,local=panel[b];cl=row['closed_by'];assert a==row['actual_designation'] and 'still_unproved_chart' not in row and sum(cl.values())==row['orbits']and 0<row['orbits']<=row['fully_labelled_charts']and set(map(tuple,row['F_shared_chart']))==set(local)
  if cl.get('F-Hall',0):continue
  for c,t in local.items():assert c[0]==a and check(b,c,t)==30
  bs.append(b)
 accept(v.stem,bs)
records=[[h,b,sorted(l)]for (h,b),l in sorted(by.items())];(O/'verified-keys.json').write_bytes(K(records));out=dict(scope='W54 exact partial native stock and price portfolio, not a whole worksheet',by_height=dict(Counter(h for h,b in by)),key_ledger_sha256=H(K(records)));(O/'summary.json').write_bytes(K(out));print(json.dumps(out))
