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
 hook="import sys,runpy,functools;memo=functools.lru_cache;functools.lru_cache=lambda maxsize=128,typed=False:(memo(maxsize,typed) if callable(maxsize) else memo(768 if maxsize is None else min(768,maxsize),typed));sys.addaudithook(lambda e,a: (_ for _ in ()).throw(RuntimeError('no network')) if e.startswith('socket.') else None);sys.argv=sys.argv[1:];runpy.run_path(sys.argv[0],run_name='__main__')"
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
T=P/'continuation-2026-12-08-d-audit';R=P/'outer';C=P/'price';V=C/'deps'
for p in ['source-cold-packet-v3-research.json.gz.b64','continuation-frontier-2026-12-07.json']:link(I/p,T/'inputs'/p)
assert H((V/'verify-budget-context.py').read_bytes())=='adc235842af4a7f302f8e84b6dc16baca306c9ff4529f00f2de3db6776267ff0'
assert (V/'input/continuation-frontier-2026-12-07.json').read_bytes()==(I/'continuation-frontier-2026-12-07.json').read_bytes()
for n,dr in ((2,'input'),(3,'inputs')):
 f='source-cold-packet-v'+str(n)+'-research.json';assert (I/f).read_bytes()==gzip.decompress(base64.b64decode((V/dr/(f+'.gz.b64')).read_bytes()))
def load(f):
 spec=importlib.util.spec_from_file_location('price_proof',f);m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);return m
(P/'verify-price.py').write_text("from pathlib import Path\nimport sys,base64,json,hashlib,gzip,importlib.util\nP=Path(__file__).resolve().parent\nC=P/'price';V=C/'deps';orig=Path(sys.argv[1]).read_bytes();mode=sys.argv[2]\nH=lambda b:hashlib.sha256(b).hexdigest()\nJ=lambda p:json.loads(p.read_bytes())\ndef load(f):\n spec=importlib.util.spec_from_file_location('price_proof',f);m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);return m\nprice=load(C/('verify-'+('u2' if mode.startswith('u2')else mode)+'.py'))\nif mode.startswith('u2'):manifest=J(C/(mode+'-lock.json'));files=[C/n for n in manifest['proof_files']];args=[manifest]\nelif mode=='g94':files=[C/'eight-g94-proofs.json.gz.b64'];args=[]\nelse:files=sorted(C.glob(mode+'-proof-slice-*.json.gz.b64'));args=[H(orig),int(mode[1:])]if mode in ('g69','g62','g26')else[]\nraws=[gzip.decompress(base64.b64decode(q.read_bytes())) for q in files];data=raws[0]if mode=='g94'else(json.dumps([y for x in raws for y in json.loads(x)],separators=(',',':'))+'\\n').encode();out=price.main(data,orig,V,*args)\nprint(json.dumps(out,indent=2))\n")
jobs=[('u2-rest','U2-REST79','u2-rest79','U2-REST79'),('geometry69','GEOMETRY69','g69','REPEATED112'),('geometry62','GEOMETRY62','g62','S3-112'),('role49','A3-ROLE49','g49','FORTY-NINE-ROLE'),('94-next32','A3-NEXT32','g32','THIRTY-TWO-TWOSPARE'),('geometry26','GEOMETRY26','g26','GEOMETRY26'),('u2-first24','U2-FIRST24','u2-first24','U2-FIRST24'),('94-eight','A3-MIDDLE94-EIGHT','g94','EIGHT-G94')]
for a,outer,mode,tag in jobs:
 scope=R/('scope-c-'+a+'.json');prop=R/('JOINT-C-REMAINDER-H5-'+scope.stem+'-proposals.json');orig=run(T/'verify-original-chart-remainders.py',prop,scope);assert orig==(R/('D-C-'+outer+'-OUTER-REPLAY.json')).read_bytes();full=json.loads(orig);assert full['verdict']=='PASS'and full['whole_original_books_closed_here']==0;excluded={tuple(rb['book'])for rb in full['results']if rb['closed_by'].get('F-Hall',0)};gold=C/(tag+'-WHOLE-REPLAY.json');response=run(P/'verify-price.py',R/('D-C-'+outer+'-OUTER-REPLAY.json'),mode);out=json.loads(response)
 assert response==gold.read_bytes() and out['verdict']=='PASS' and out['outer_sha256']==H(orig);bs=set(map(tuple,out['new_whole_books']));assert bs=={tuple(r['book'])for r in full['results']};accept(a,sorted(bs-excluded))
records=[[h,b,sorted(l)]for (h,b),l in sorted(by.items())];(O/'verified-keys.json').write_bytes(K(records));out=dict(scope='W54 exact partial exact appointed-source price portfolio, not a whole worksheet',by_height=dict(Counter(h for h,b in by)),key_ledger_sha256=H(K(records)));(O/'summary.json').write_bytes(K(out));print(json.dumps(out))
