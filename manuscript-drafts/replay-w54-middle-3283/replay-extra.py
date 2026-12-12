"""Extend the checked source-budget portfolio by original native physical and arithmetic proof evidence."""
from pathlib import Path
import json,gzip,base64,sys,tarfile,runpy,os,hashlib,contextlib,io,importlib.util
def audit(ev,args):
 if ev.startswith('socket.'):raise RuntimeError('no network')
sys.addaudithook(audit)
assert __debug__
D=Path(__file__).resolve().parent;O=Path(sys.argv[1]).resolve();B=D/'original-mixed-stock-and-words.tar.xz';W=O/'work';P=O/'native-extension';P.mkdir();H=lambda b:hashlib.sha256(b).hexdigest();J=lambda p:json.loads(p.read_bytes());K=lambda x:json.dumps(x,sort_keys=True,separators=(',',':')).encode()+b'\n';assert H(B.read_bytes())=='b43a18c4720cb3ebe1e66163b450c79afa1309c8efa0bf9d217f9043b8caca7e'
assert H((O/'keys.json').read_bytes())=='8847e32df8af51c6276b947eb113dfd2bcc6bf6ad3cea64b75c3b7398627cea8'
with tarfile.open(B,'r:xz') as archive:
 seen=set()
 for m in archive:
  n=Path(m.name);assert not n.is_absolute()and '..'not in n.parts and str(n)not in seen and m.isfile()and m.mode==0o644 and m.uid==m.gid==m.mtime==0 and not m.pax_headers;seen.add(str(n));(P/n).parent.mkdir(parents=True,exist_ok=True);(P/n).write_bytes(archive.extractfile(m).read())
def run(file,args):
 old=sys.argv;sys.argv=[str(file),*[str(x)for x in args]];b=io.StringIO()
 try:
  with contextlib.redirect_stdout(b):runpy.run_path(str(file),run_name='__main__')
 finally:sys.argv=old
 return json.loads(b.getvalue())
N=P/'native';I=N/'inputs';I.mkdir()
for q in ('source-cold-packet-v3-research.json.gz.b64','continuation-frontier-2026-12-07.json','verify-source-cold-packet-v2.py'):os.link(W/'fifteen/inputs'/q,I/q)
for q in ('source-cold-packet-v2-research.json','SOURCE-COLD-V2-INDEPENDENT-REPLAY.json'):os.link(W/q,W/'fifteen/inputs'/q)
for q in (P/'cases').iterdir():
 os.link(q,N/q.name)
 if q.name.endswith('witnesses.json'):(N/(q.name+'.gz.b64')).write_bytes(base64.b64encode(gzip.compress(q.read_bytes(),mtime=0)))
Gspec=importlib.util.spec_from_file_location('G2',W/'geometry.py');G=importlib.util.module_from_spec(Gspec);Gspec.loader.exec_module(G)
record=run(W/'fifteen/inputs/verify-word-cover-integer.py',[P/'word-cover-0-6-9-112.integer.json']);assert record['verdict']=='PASS' and record['book']==[0,6,9,112] and tuple(record['book']) in G.R[3] and record['physical_words']==18 and record['integer_theory_cancellations']==828 and record['RUP_additions']==96 and record['empty_clause_derived'] is True
proven={(h,tuple(b)):{lab} for h,b,lab in J(O/'keys.json')};proven.setdefault((3,tuple(record['book'])),set()).add('original-fixed-word');groups={};observed=set()
for tag,f,args in [('mixed','verify_mixed_stock.py',[]),('fused','verify_fused_stock_charts.py',[])]+[(f'source-{i:02}','replay_source.py',[]if i==1 else[f'{i:02}'])for i in range(1,9)]:
 r=run(N/f,args);keys=list(map(tuple,r['deduplicated_whole_books']));assert len(keys)==len(set(keys)) and set(keys)<=G.R[4];groups[tag]=len(keys);observed.update(keys);print(tag,len(keys),flush=True)
 for b in keys:proven.setdefault((4,b),set()).add('original-'+tag)
assert len(observed)==641 and groups=={'mixed':301,'fused':21,'source-01':33,'source-02':23,'source-03':22,'source-04':35,'source-05':28,'source-06':47,'source-07':87,'source-08':50}
keys=[[h,list(b),sorted(x)]for (h,b),x in sorted(proven.items())];counts=[sum(k[0]==h for k in keys)for h in (3,4,5)];assert counts==[68,666,2549]
(O/'middle-exact-keys.json').write_bytes(K(keys));out={'scope':'actual complete original-book proofs for part of W54; no whole worksheet','height_3_4_5':counts,'total':len(keys),'keys_sha256':H(K(keys)),'native_h4_distinct':641,'new_shared_h4_and_native_overlap':3,'native_h4_groups':groups,'h3_additional_original':record['book']};(O/'middle-summary.json').write_bytes(K(out));print(json.dumps(out),flush=True)

