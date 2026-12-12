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
T=P/'h4-original-f/continuation-2026-12-08-d-audit'
for n in ['source-cold-packet-v3-research.json.gz.b64','continuation-frontier-2026-12-07.json']:link(I/n,T/'inputs'/n)
V=P/'c-physical/deps'
assert (V/'input/continuation-frontier-2026-12-07.json').read_bytes()==(I/'continuation-frontier-2026-12-07.json').read_bytes()
for n,dr in ((2,'input'),(3,'inputs')):
 f='source-cold-packet-v'+str(n)+'-research.json';assert (I/f).read_bytes()==gzip.decompress(base64.b64decode((V/dr/(f+'.gz.b64')).read_bytes()))
groups=J(P/'batches.json');root=P/'c0745'
(P/'bounded-native-json.py').write_bytes(b'"""A bounded, exact read-only view of two well-identified original JSON source arrays. No candidate or data fields are filtered; every key and every row is retained."""\nimport json,hashlib,collections.abc,functools,sys,runpy\nloads0=json.loads;pins={8007661:\'ef3c9f6d51b6269a123775a2dc3d69857aac6673d420c1172765af3a4261dea4\',6455375:\'bc8973548626d35785f79d085bb8806c5f3eed7936be21cb2fc6dd04292dc1b6\'};cache={}\nclass Row(collections.abc.Mapping):\n __slots__=(\'data\',\'start\',\'stop\',\'fields\')\n def __init__(self,text,l,r):self.data=text;self.start=l;self.stop=r;self.fields={}\n def raw(self):return loads0(self.data[self.start:self.stop])\n def __getitem__(self,k):\n  if k not in self.fields:self.fields[k]=self.raw()[k]\n  return self.fields[k]\n def __iter__(self):return iter(self.raw())\n def __len__(self):return len(self.raw())\ndef dec(s,*args,**kw):\n if args or kw or len(s) not in pins:return loads0(s,*args,**kw)\n b=s.encode()if isinstance(s,str)else s;h=hashlib.sha256(b).hexdigest()\n if h!=pins[len(s)]:return loads0(s)\n if h in cache:return cache[h]\n st=b.decode();D=json.JSONDecoder();N=len(st);out={}\n def gap(i):\n  while i<N and st[i].isspace():i+=1\n  return i\n i=gap(0);assert st[i]==\'{\';i=gap(i+1)\n while st[i]!=\'}\':\n  k,i=D.raw_decode(st,i);assert type(k)is str and k not in out;i=gap(i);assert st[i]==\':\';i=gap(i+1)\n  if k!=\'results\':out[k],i=D.raw_decode(st,i)\n  else:\n   rows=[];assert st[i]==\'[\';i=gap(i+1)\n   while st[i]!=\']\':\n    v,j=D.raw_decode(st,i);assert isinstance(v,dict);rows.append(Row(st,i,j));i=gap(j)\n    if st[i]==\']\':break\n    assert st[i]==\',\';i=gap(i+1)\n   i+=1;out[k]=rows\n  i=gap(i)\n  if st[i]==\'}\':break\n  assert st[i]==\',\';i=gap(i+1)\n assert gap(i+1)==N and \'results\'in out;cache[h]=out;return out\njson.loads=dec\nlru=functools.lru_cache;functools.lru_cache=lambda maxsize=128,typed=False:(lru(maxsize,typed) if callable(maxsize) else lru(96 if maxsize is None else min(96,maxsize),typed))\ndef check():\n for v in cache.values():\n  for row in v[\'results\']:\n   if row.fields:assert all(row.raw()[k]==x for k,x in row.fields.items())\nif __name__==\'__main__\':\n sys.argv=sys.argv[1:];runpy.run_path(sys.argv[0],run_name=\'__main__\');check()\n')
(root/'price-batch.py').write_text('"""Independent named terminal replay with source modules shared within a single cold process."""\nfrom pathlib import Path\nimport sys,json,base64,gzip,hashlib,importlib.util\nnames=sys.argv[1:];sys.argv=sys.argv[:1];D=Path(__file__).resolve().parent;spec=importlib.util.spec_from_file_location(\'paid\',D/\'refill-priced-leaves.py\');P=importlib.util.module_from_spec(spec);spec.loader.exec_module(P);L=P.L;J=P.J;H=P.H;up=D/\'pass\'\ndef whole(j):\n n=j[\'id\'];Q=D/\'tranches\'/n;m=J(Q/j[\'lock\']);O=D/\'positive-outer\'/j[\'outer\'];o=J(O);g=J(Q/j[\'proof\']);assert O.read_bytes()==(D/\'outers\'/j[\'outer\']).read_bytes() and H(O.read_bytes())==m[\'sha256\']==g[\'outer_sha256\'] and g[\'verdict\']==o[\'verdict\']==\'PASS\' and o[\'whole_original_books_closed_here\']==0\n by={tuple(r[\'book\']):r for r in o[\'results\']};assert len(by)==len(o[\'results\']) and all(r[\'closed_by\'][\'open-for-C-exact-pair-composition\']==len(r[\'exact_residual_original_charts\']) and sum(r[\'closed_by\'].values())==r[\'orbits\'] for r in by.values());nbytes=sum(int.from_bytes(base64.b64decode((Q/f).read_bytes())[-4:],\'little\')for f in m[\'proof_files\'])\n if nbytes>1800000:return P.execute(n)\n parts=[]\n for f in m[\'proof_files\']:parts.extend(json.loads(gzip.decompress(base64.b64decode((Q/f).read_bytes()))))\n blob=P.K0(parts);assert H(blob)==g[\'proof_sha256\'];vv=P.model(j[\'reader\']).main(blob,O.read_bytes(),L,m);rr=(json.dumps(vv,indent=2)+\'\\n\').encode();assert rr==(Q/j[\'proof\']).read_bytes();bs=set(map(tuple,g[\'new_whole_books\']));assert len(bs)==len(g[\'new_whole_books\'])==m[\'whole_books\']>0 and bs<=by.keys();held={b for b in bs if by[b][\'closed_by\'].get(\'F-Hall\',0)};(up/(n+\'.json\')).write_bytes(P.K0(dict(originals=sorted(bs-held),held=sorted(held),price_summary_sha256=H(rr),original_outer_sha256=H(O.read_bytes()))));print(n,len(bs-held),\'held\',len(held),flush=True)\n\nup.mkdir(exist_ok=True)\nfor n in names:\n if not(up/(n+\'.json\')).exists():whole(J(D/\'tranches\'/n/\'job.json\'))\n')
def scoped(q,*args,required):
 pending=lambda:sum(1 for z in root.rglob('*.json')if ('pass' in z.parts or 'native-fragments' in z.parts or 'positive_steps' in z.parts))
 for attempt in range(32):
  before=pending()
  try:
   run(P/'bounded-native-json.py',q,*args)
   if all(f.is_file()for f in required):return
  except AssertionError:
   if pending()<=before:raise
  assert pending()>before,('no completed original proof for',args)
 raise RuntimeError('native proof has not reached its terminal original-key result')

run(P/'bounded-native-json.py',root/'bulk-original-exteriors.py')
names=sorted(groups)
for i in range(0,len(names),5):
 chunk=names[i:i+5];scoped(root/'price-batch.py',*chunk,required=[root/'pass'/n for a in chunk for n in groups[a]])
for group,files in groups.items():
 for n in files:
  z=J(root/'pass'/n);assert not (set(map(tuple,z['originals']))&set(map(tuple,z['held'])))
  accept(n,z['originals'])
assert {x.name for x in (root/'pass').glob('*.json')}=={n for v in groups.values()for n in v}
records=[[h,b,sorted(l)]for (h,b),l in sorted(by.items())];(O/'verified-keys.json').write_bytes(K(records));out=dict(scope='W54 exact c0745 partial original price portfolio, not a whole worksheet',by_height=dict(Counter(h for h,b in by)),key_ledger_sha256=H(K(records)));(O/'summary.json').write_bytes(K(out));print(json.dumps(out))
