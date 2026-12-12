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
 hook='# Narrow source deserialisation memo by pinned original SHA, guarded against alteration.\nimport json,hashlib,functools,runpy,sys,os\norig=json.loads\nmemo={}\npins={8007661:\'ef3c9f6d51b6269a123775a2dc3d69857aac6673d420c1172765af3a4261dea4\',6455375:\'bc8973548626d35785f79d085bb8806c5f3eed7936be21cb2fc6dd04292dc1b6\'}\ndef digest(o):\n    return hashlib.sha256(json.dumps(o,separators=(\',\',\':\'),sort_keys=True).encode()).hexdigest()\ndef decode(s,*a,**k):\n    if not a and not k and len(s) in pins:\n        b=s.encode() if isinstance(s,str) else s\n        h=hashlib.sha256(b).hexdigest()\n        if pins[len(s)]==h:\n            if h not in memo:\n                o=orig(s);memo[h]=o,digest(o)\n            return memo[h][0]\n    return orig(s,*a,**k)\njson.loads=decode\nlru=functools.lru_cache\nfunctools.lru_cache=lambda maxsize=128,typed=False:(lru(maxsize,typed) if callable(maxsize) else lru(96 if maxsize is None else min(96,maxsize),typed))\nsys.addaudithook(lambda e,a: (_ for _ in ()).throw(RuntimeError("no network")) if e.startswith("socket.") else None);sys.argv=sys.argv[1:];runpy.run_path(sys.argv[0],run_name=\'__main__\')\nassert all(digest(o)==h for o,h in memo.values())\n'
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
T=P/'historic/continuation-2026-12-08-d-audit'
for n in ['source-cold-packet-v3-research.json.gz.b64','continuation-frontier-2026-12-07.json']:link(I/n,T/'inputs'/n)
(P/'verify-each.py').write_text("from pathlib import Path\nimport contextlib,io,json,functools,sys,importlib.util\nD=Path(sys.argv[1]).resolve();sys.path.insert(0,str(D))\nimport source_recut_core as S\nS.read=functools.lru_cache(1)(S.read)\nsp=importlib.util.spec_from_file_location('proof',D/'verify_chart_word.py');V=importlib.util.module_from_spec(sp);sp.loader.exec_module(V)\nks=[]\nfor p in sorted((D/'chart-word-work').glob('*/proof.integer.json.gz.b64')):\n sys.argv=[str(D/'verify_chart_word.py'),str(p)];o=io.StringIO()\n with contextlib.redirect_stdout(o):V.main()\n x=json.loads(o.getvalue());assert x['verdict']=='PASS'and x['empty_clause_derived']and 'original_chart_scope' in x;rp=p.parent/'proof.integer.replay.json';rp.write_text(o.getvalue());ks.append([x['book'],x['original_chart_scope']])\nassert len(ks)==len(set(map(str,ks)));print(len(ks))\n")
for n in J(P/'jobs.json'):
 Q=P/n
 for f in ['source-cold-packet-v2-research.json.gz.b64','source-cold-packet-v3-research.json.gz.b64','continuation-frontier-2026-12-07.json','verify-source-cold-packet-v2.py','remaining-h3-h5-books.json','SOURCE-COLD-V2-INDEPENDENT-REPLAY.json','SOURCE-COLD-V3-INDEPENDENT-REPLAY.json']:link(I/f,Q/'inputs'/f)
 assert int(run(P/'verify-each.py',Q))==sum(len(r[3])for r in J(Q/'scope.json')['proposals_only'])
 raw=run(Q/'verify-outer.py',Q/'scope.json',T,Q/'frontier.json',Q/'chart-word-work');assert raw==(Q/'expected.json').read_bytes();z=json.loads(raw);assert z['verdict']=='PASS';xs=[]
 for row in z['results']:
  c=row['closed_by'];assert 'still_unproved_chart'not in row and sum(c.values())==row['orbits'] and 0<row['orbits']<=row['fully_labelled_charts']
  if not c.get('F-Hall',0):xs.append(row['book'])
 accept(n,xs)
records=[[h,b,sorted(l)]for (h,b),l in sorted(by.items())];(O/'verified-keys.json').write_bytes(K(records));out=dict(scope='W54 exact partial original physical-word portfolio, not a whole worksheet',by_height=dict(Counter(h for h,b in by)),key_ledger_sha256=H(K(records)));(O/'summary.json').write_bytes(K(out));print(json.dumps(out))
