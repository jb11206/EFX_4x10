#!/usr/bin/env python3
"""Usage: python3 -I -B -S replay-w36-double.py EXCHANGE_OUTPUT NEW_OUTPUT"""
from pathlib import Path
import json,contextlib,io,hashlib,sys,tarfile,subprocess,runpy,itertools,re,os
def req(c,s):
 if not c:raise ValueError(s)
r=Path(__file__).resolve().parent
req(sys.flags.optimize==0 and len(sys.argv)==3 and sys.version_info>=(3,12),'expected EXCHANGE_OUTPUT NEW_OUTPUT; assertions on')
j,o=map(lambda a:Path(a).resolve(),sys.argv[1:])
req(not o.exists() and not o.is_relative_to(r) and not o.is_relative_to(j),'fresh independent output required');o.mkdir()
def hash(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def read(p):return json.loads(p.read_bytes())
p=j/'original-key-sets.json'; req(hash(p)=='19d39df8bbefc76768520d38add4e1153348c2589063c0ab1f1ae761ed59c5f5','incorrect exchange replay')
keys=set(map(tuple,read(p)['double_indispensable_not_covered']));req(len(keys)==46,'wrong domain')
K={'30':'exact-five-diamond-no-full-two-indispensable-all-30-join','14':'exact-five-diamond-all-14-one-full-two-indispensable-physical','2':'exact-five-diamond-two-full-nonready-pure-triple-actual-unpadded'}
expected={'30':[39,1779,6527,179084,228037],'14':[5,102,1922,80058,118830],'2':[1,2,280,13097,20980]}
got={};actual={};inp=r/'inputs'
entry=[s.split() for s in (r/'INPUT-SHA256SUMS').read_text().splitlines()];req(len(entry)==9 and {z for _,z in entry}=={str(p.relative_to(r)) for p in inp.glob('*.tgz')},'unrecognised input archive')
for h,k in entry:req(hash(r/k)==h,'changed source '+k)
for n,b in K.items():
 d=o/('package'+n);d.mkdir()
 with tarfile.open(inp/(b+'.tgz')) as tar:
  mm=tar.getmembers();req(all((v.isfile() or v.isdir()) and not Path(v.name).is_absolute() and '..' not in Path(v.name).parts for v in mm),'unsafe archive');tar.extractall(d,filter='data')
 w=d if n=='30' else d/b
 cmd=['sh','replay-from-directory.sh',str(inp)] if n=='30' else ['sh','replay.sh']
 with (o/(n+'.log')).open('wb') as f:
  proc=subprocess.run(cmd,cwd=w,env={'PATH':os.defpath,'LC_ALL':'C','HOME':'/nonexistent','PYTHONDONTWRITEBYTECODE':'1'},stdout=f,stderr=subprocess.STDOUT)
 req(proc.returncode==0,'original replay failed: '+n)
 rows=[list(map(int,s.groups())) for s in re.finditer(r'(?im)^.*charts, words, integer comparisons, RUP:\s*(\d+)\s+(\d+)\s+(\d+)\s+(\d+)[^\d\n]*$',(o/(n+'.log')).read_text())];tot=[len(rows),*map(sum,zip(*rows))];req(tot==expected[n],'unexpected price reconstruction '+n);got[n]=tot
 if n=='30':
  with contextlib.redirect_stdout(io.StringIO()):x=runpy.run_path(str(w/'PHYSICAL-CENSUS.py'))
  actual[n]=x['actual'];req(list(map(len,x['groups']))==[18,4,2,2,4],'cohort sizes')
 if n=='14':
  with contextlib.redirect_stdout(io.StringIO()):x=runpy.run_path(str(w/'indispensable-full-census.py'))
  for full,label in [(1,'14'),(2,'2')]:
   out=set()
   for C in itertools.combinations_with_replacement(x['options'],4):
    if C.count(31)!=full or C!=min(tuple(sorted(x['ren'](c,t) for c in C)) for t in x['AUT']) or sum(map(bool,C))<3 or not x['possible'](C,x['K']):continue
    bad={i for i in x['K'] if not x['possible'](C,[k for k in x['K'] if k!=i])}
    if len(bad)==2 and any(C[i]==31 for i in bad):out.add(C)
   actual[label]=out
req(actual['2']=={(0,1,31,31),(1,1,31,31)},'two-full actual physical role mismatch')
req(list(map(len,(actual[x] for x in K)))==[30,14,2] and set.union(*actual.values())==keys and len(set.union(*actual.values()))==sum(map(len,actual.values())),'archive family is not exactly the outstanding keys')
(o/'original-key-sets.json').write_text(json.dumps({k:sorted(v) for k,v in actual.items()},sort_keys=True,separators=(',',':'))+'\n')
report={'replayed_double_indispensable_originals':46,'groups':{k:len(v) for k,v in actual.items()},'price_summary':[{'cohort':k,'summaries':v[0],'charts_executed':v[1],'words':v[2],'integer':v[3],'rup':v[4]} for k,v in got.items()],'note':'Occurrence totals. Two D20 both-warm charts already included in the D21 archive are not two additional supports. The two unmatched and non-diamond branches are not a consequence of this matched exit.','full_W36_replayed':False,'release_ready':False}
(o/'summary.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report,indent=2))
