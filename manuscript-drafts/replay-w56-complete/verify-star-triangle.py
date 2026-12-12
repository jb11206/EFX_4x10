"""Invoke the genuine seven-edge star/triangle graph programme, not the six-star W38 theorem or its unrelated other successors."""
from pathlib import Path
import hashlib,argparse,sys,tempfile,subprocess,json
if not __debug__:raise RuntimeError('assertions required')
a=argparse.ArgumentParser();a.add_argument('w38',type=Path);a.add_argument('--verify-sources',action='store_true');a.add_argument('--only',help='run just one original role tag');o=a.parse_args();w=o.w38.resolve();H=lambda b:hashlib.sha256(b).hexdigest();src=w/'replay-w38-original.py';shim=w/'lowcache.py'
assert H(src.read_bytes())=='cd65b24f3f212fdd7c80cf5c403f2afdace362680cecc79a1d3195d7ef7f3235'
assert H(shim.read_bytes())=='861aaac9e944155a8459264e054acdcfa2f400405b8e1395014f8debf8b9ef22'
with tempfile.TemporaryDirectory()as td:
 p=Path(td)/'bundle';subprocess.run([sys.executable,'-B','-I','-S',str(src),'--extract',str(p)],check=True)
 body=p/'replay.py';s=body.read_bytes();assert H(s)=='01d65eb01b22c4fa444014b0775ade858ffd3b1a13c7a463310db4157a04b292'
 # Reuse verbatim the authenticated role declarations, their expects and exhaustive-key assertion. Do not execute its six-star inlet.
 t=s.decode();q={'D':p,'S':p/'spoke-triangle'};exec(compile(t[t.index('jobs='):t.index('def run(job)')],str(body),'exec'),q)
 js=[(n,x,argv)for n,x,argv in q['jobs']if n!='adjacent'];assert len(js)==19 and all(x.is_relative_to(p/'spoke-triangle')for _,x,_ in js)
 ev=(w/'NATIVE-EVIDENCE.json').read_bytes();assert H(ev)=='10178327df64a0fcfa09f47e9e17c500d8ee71273a9e152077b38980783688b2';ev=json.loads(ev)
 regions={x.relative_to(p/'spoke-triangle').parts[0] for _,x,_ in js};count=0
 for r in sorted(regions):
  fdir=p/'spoke-triangle'/r
  actual={str(f.relative_to(fdir)):H(f.read_bytes()) for f in fdir.rglob('*') if f.is_file()and f.suffix.lower()!='.md'}
  assert actual==ev['native_source_files_exactly_equal_to_reader'][r],r;count+=len(actual)
  assert any(v['source_region']==r for v in ev['original_output_objects'].values()),r
 print('Bound all',len(js),'named G01 jobs across',len(regions),'original height/role portfolios and',count,'native machine files.',flush=True)
 if o.verify_sources:raise SystemExit(0)
 if o.only:js=[v for v in js if v[0]==o.only];assert len(js)==1
 for n,x,argv in js:
  z=subprocess.run([sys.executable,'-I','-B','-S',str(shim),str(x),*map(str,argv)],cwd=x.parent,capture_output=True,check=True)
  assert z.stdout.decode().splitlines()[-1]==q['expected'][n]
  if n=='h7':assert H(z.stdout)=='f93f7378882eb38b35ca6ed6ca5ad8cf1b50057f9364e40c769b57da23eafe74'
  print(n,q['expected'][n],flush=True)
 if not o.only:print('PASS G01 all 39,105 true physical books across six heights and actual literal correction portfolios')
