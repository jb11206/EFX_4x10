"""Offline literal-price replay for the W54 shared-budget middle-height subportfolio."""
from pathlib import Path
from collections import Counter
import gzip,base64,hashlib,sys,tarfile,shutil,json,importlib.util,socket,runpy,os
def audit(ev,args):
 if ev.startswith('socket.'):raise RuntimeError('no network')
sys.addaudithook(audit)
assert __debug__, 'no -O'
D=Path(__file__).resolve().parent;O=Path(sys.argv[1]).resolve();O.mkdir(parents=True,exist_ok=False);B=D/'original-proof-data.tar.xz';P=O/'work';P.mkdir();H=lambda b:hashlib.sha256(b).hexdigest();J=lambda p:json.loads(p.read_bytes());K=lambda x:json.dumps(x,sort_keys=True,separators=(',',':')).encode()+b'\n';assert H(B.read_bytes())=='61884ca8b2025d3c2b9d1683714a8f3651c884f25fca4c981fd08e355caf5c48'
with tarfile.open(B,'r:xz') as archive:
 seen=set()
 for m in archive:
  n=Path(m.name);assert not n.is_absolute()and '..'not in n.parts and str(n)not in seen and m.isfile()and m.mode==0o644 and m.uid==m.gid==m.mtime==0 and not m.pax_headers;seen.add(str(n));(P/n).parent.mkdir(parents=True,exist_ok=True);(P/n).write_bytes(archive.extractfile(m).read())
def module(n,file):
 s=importlib.util.spec_from_file_location(n,file);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
def run(file,args):
 old=sys.argv;sys.argv=[str(file),*[str(x)for x in args]]
 try:runpy.run_path(str(file),run_name='__main__')
 finally:sys.argv=old
I=P/'input';I.mkdir();F=P/'fifteen';FI=F/'inputs'
for v in (2,3):
 q=f'source-cold-packet-v{v}-research.json';run(P/f'verify-source-cold-packet-v{v}.py',[P/q])
for q in ('source-cold-packet-v2-research.json','continuation-frontier-2026-12-07.json'):os.link(P/q,I/q)
for q in ('source-cold-packet-v3-research.json','verify-source-cold-packet-v2.py','continuation-frontier-2026-12-07.json','SOURCE-COLD-V3-INDEPENDENT-REPLAY.json'):os.link(P/q,FI/q)
n='source-cold-packet-v3-research.json';(FI/(n+'.gz.b64')).write_bytes(base64.b64encode(gzip.compress((P/n).read_bytes(),mtime=0)))
run(F/'e-review/verify-source-cone-books.py',[F/'source-feasibility-all-frozen.json'])
v15=J(F/'source-feasibility-all-frozen.json');reported=J(F/'e-review/A-HEIGHT3-SOURCE-CONE-INDEPENDENT.json')
assert reported['verdict']=='PASS'and len(v15)==reported['total_independent_exact_books']==15
G=module('G',P/'geometry.py');C=module('C',P/'fast-price.py');R=G.R
assert [len(R[h])+len(G.X[h]) for h in range(2,8)]==[22,892,11648,22360,21582,8880]
historic={3:{tuple(row['book'])for row in v15},4:set(),5:set()};new={3:set(),4:set(),5:set()};physical=Counter()
for tape in sorted((P/'tapes').glob('height*-cone-*.json')):
 height=int(tape.name[6]);domain=R[height];r=C.verify(tape,domain);physical.update(r);local={tuple(row['book'])for row in J(tape)['results']};assert not local&historic[height];historic[height]|=local;print(tape.name,r,flush=True)
assert [len(historic[h])for h in (3,4,5)]==[58,0,2549]
for h in (3,4):
 for b,a,n in J(P/f'tapes/new-height-{h}.json'):
  b=tuple(b);assert b in R[h] and b in C.records and a in range(4) and b not in new[h] and b not in historic[h];f=list(C.allcharts(b,a));assert len(f)==n and len(set(f))==len(f) and all(C.trial(b,a,*frame[:-1])is True for frame in f);new[h].add(b)
assert [len(new[h])for h in (3,4,5)]==[9,28,0];assert physical=={'books':2592,'charts':133813,'exact_row_bills':44913,'positive_integer_terms':208405}
keys=[[h,list(b),kind]for h in (3,4,5)for kind,d in [('original',historic),('shared-budget',new)]for b in sorted(d[h])];(O/'keys.json').write_bytes(K(keys));out={'scope':'W54 middle original subportfolio, not whole W54','original_sourced':[58,0,2549],'new_shared_source':[9,28,0],'keys':len(keys),'keys_sha256':H(K(keys)),'ten_cone_tapes':physical,'other_v3_originals':15,'new_shared_source_charts':259};(O/'summary.json').write_bytes(K(out));print(json.dumps(out),flush=True)

