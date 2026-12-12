"""Rebuild W73's ten original graph authorities. The 29 nested author receipts cannot be supplied by the reader."""
from pathlib import Path
import sys,os,json,hashlib,subprocess,concurrent.futures,base64,lzma,tarfile,itertools,shutil,re
def ck(b,s):
 if not b:raise ValueError(s)
I=Path(__file__).resolve().parent;O=Path(sys.argv[1]).resolve();jobs=int(sys.argv[2]);ck(not O.exists()and not sys.flags.optimize and 1<=jobs<=8,'use a new output with 1..8 jobs');O.mkdir();L=O/'logs';L.mkdir();rr=O/'receipts';rr.mkdir()
A=I/'continuation-2026-12-09-a-original';B=I/'continuation-2026-12-09-b-prior';C=I/'continuation-2026-12-09-c-banks';D=I/'continuation-2026-12-09-d';E=I/'continuation-2026-12-09-e-licences';F=I/'continuation-2026-12-09-f-originals'
def H(b):return hashlib.sha256(b).hexdigest()
def J(p):return json.loads(p.read_bytes())
def enc(v):return (json.dumps(v,sort_keys=True,separators=(',',':'))+'\n').encode()
official={i['type']:i['native_sha256']for i in J(I/'verification-final/authorities.json')};role5={v['mask']:v for v in J(D/'T5-TWENTY-IMMUTABLE-AUTHORITIES.json')};role6={m:h for m,c,p,h in J(D/'T6-NINE-IMMUTABLE-AUTHORITIES.json')};partial=O/'role-receipts';partial.mkdir();env={'PATH':os.defpath,'HOME':'/nonexistent','LC_ALL':'C'}
def run(name,script,*args,sha=None,cwd=None):
 log=L/(name+'.err');r=L/(name+'.out')
 with log.open('wb')as z:
  v=subprocess.run([sys.executable,'-ISB',str(script),*map(str,args)],cwd=cwd or O,env=env,stdout=subprocess.PIPE,stderr=z)
 r.write_bytes(v.stdout);ck(v.returncode==0,name+' failed; see '+str(log));ck(sha is None or H(v.stdout)==sha,name+' produced a different receipt');return v.stdout
def fresh(f,v):
 ck(not f.exists(),str(f)+' is not fresh');f.parent.mkdir(parents=True,exist_ok=True);f.write_bytes(v)
def publish(t,v):ck(H(v)==official[t],'T%d native digest'%t);fresh(rr/('T%d.json'%t),v)
def section(n,m):
 pre=D/('X%d-%d'%(n,m));p=next(f for f in [pre/'cold-fixed-fast.py',pre/'cold-fixed.py']if f.is_file());v=run('T%d-role%d'%(n,m),p,pre/'originals/manifest.json',sha=role5[m]['sha256']if n==5 else role6[m]);fresh(partial/f'{n}-{m}.json',v)
def t1and2(t):
 if t==1:
  m=J(C/'C73-T1-MANIFEST.json');z=[]
  for n,h in m['parts']:
   ck(Path(n).name==n,'T1 filename');u=(C/n).read_bytes();ck(H(u)==h,'T1 part');z.append(base64.b64decode(u.strip(),validate=True))
  raw=lzma.decompress(b''.join(z));ck(H(raw)==m['body_sha256']and m['native_sha256']==official[1],'T1 capsule')
  pack=json.loads(raw);src=O/'source-T1';src.mkdir()
  for n,v in pack.items():
   q=Path(n);ck(not q.is_absolute()and '..'not in q.parts,'unsafe embedded T1 path')
   # Historical expected-output fixture is not an input to the physical verifier.
   if n!='NATIVE-T1.json':fresh(src/q,v.encode())
  manifest=src/'originals/manifest.json'
 else:src=F/'T2';manifest=src/'manifest.json'
 # Same Boolean kernel used in the authentic neighbouring T3 certificate. Only the RUP inner loop is ported.
 ck((src/'cold-author-menu.py').read_bytes()==(F/'T3/cold-author-menu.py').read_bytes(),'incompatible signed menu')
 orig=(src/'cold-fixed.py').read_text();old="cmds=[('cold-menu-rows.cpp','menu'),('cold-rows-tier.cpp','rows')]"
 ck(orig.count(old)==1 and orig.count("'cold-author-menu.py'")==1,'unexpected native verifier')
 v=orig.replace("'cold-author-menu.py'","'cold-fast-menu.py'").replace(old,"cmds=[('fast-rup.cpp','rup'),('cold-menu-rows.cpp','menu'),('cold-rows-tier.cpp','rows')]")
 fresh(src/'verified-fast-port.py',v.encode());fresh(src/'cold-fast-menu.py',(F/'T3/cold-fast-menu.py').read_bytes());fresh(src/'fast-rup.cpp',(F/'T3/fast-rup.cpp').read_bytes())
 publish(t,run('T%d'%t,src/'verified-fast-port.py',manifest))
def single(t):
 p=F/f'T{t}';publish(t,run('T%d'%t,p/'cold-fast.py',p/'manifest.json'))
def t4():
 b=run('four-native',B/'B73-T4-READER.py',B/'B73-T4-MANIFEST.json',O/'T4-warehouse');z=b.split(b'B73-T4-ENTRY.json ',1);ck(len(z)==2,'T4'),publish(4,z[1])
def t7():
 d=A/'t7-130';m=d/'lower400/manifest.json';m2=B/'B73-T7-UPPER-MANIFEST.json'
 fresh(d/'ORIGINAL-ACTUAL-PAYER-DISPATCH.json',run('seven-labelled',d/'lift7.py',sha='149f663d46fb33e79d78d4b8cc4dfaec23f423a3287bf6e69f338981397fda4c'))
 u=run('seven-lower',d/'cold-a7.py',m,sha='2cbd0999a845cd87aced55c62c8143d27c94201ffea012d04c3f435a0e3f6e28');fresh(m.parent/'REPLAY.json',u);run('seven-upper',B/'B73-T7-UPPER-READER.py',m2,O/'seven-upper');publish(7,run('seven-join',d/'join7.py',m,m2))
def war(n,script,m,out,sha,inner_script):
 # Restore the frozen capsule, discard any historical output, run original code, and compare actual fresh stdout with the hash in its manifest.
 z=J(m);parts=[]
 for name,dig in z['parts']:
  ck(Path(name).name==name,'unsafe capsule part');b=(m.parent/name).read_bytes();ck(H(b)==dig,'incorrect capsule part');parts.append(base64.b64decode(b.strip(),validate=True))
 raw=lzma.decompress(b''.join(parts));body=json.loads(raw);key='body_sha256' if 'body_sha256'in z else 'interior_sha256';ck(H(raw)==z[key]and z['cold_sha256']==sha,'bad source capsule')
 out.mkdir()
 for name,s in body.items():
  path=Path(name);ck(not path.is_absolute() and '..'not in path.parts,'bad interior capsule path');fresh(out/path,s.encode())
 b=run(n,out/inner_script,*([out/'scope/manifest.json'] if (out/'scope/manifest.json').exists() else []),sha=sha);# Pin and run same underlying marked proof, without requiring a prepopulated COLD.json from a previous run.
 return b
def t10():
 first=A/'native-a22';m=first/'recovery22/manifest.json';m2=C/'T10-final-C21/MANIFEST.json';m3=C/'T10-final-10/MANIFEST.json';mz=A/'zero-native/MANIFEST.json';run('ten-core22',first/'cold-t10-fast.py',m)
 for k,code,p in [('C21',C/'warehouse-t10-c.py',m2),('C10',C/'warehouse-t10-c10.py',m3)]:
  # The official outer wrappers validate the actual signed stdout against their expected-output fixtures.
  war('ten-'+k,code,p,O/('ten-'+k),J(p)['cold_sha256'],'cold-t10.py' if k=='C21'else 'cold-extra10.py')
 run('ten-zero',A/'warehouse-zero.py','check',mz,O/'ten-zero');publish(10,run('ten-joined',A/'join-t10.py',m,m2,m3,mz))
def r128():
 x=D/'X5-128';y=F/'T5-128';p=x/'pretransfer/D-PRETRANSFER.json';q=x/'F-10-ORIGINAL-OFFERS.json';v=run('128-pretransfer',x/'cold-pretransfer.py',x/'pretransfer/manifest.json',sha='3bef14d819d258a6f7322f316d4ca92ae5f67cf5dd979c83f9a222f3f2f4c9e6');fresh(p,v)
 v=run('128-last10',y/'cold-ten.py',y/'manifest.json',sha='7155a7ba1e7ea82d052dcc337057132687c5f1e928f69cdcd5e2465b3bb0f9b5');fresh(q,v)
 run('128-price-join',D/'final-128.py','4862e6fea91b12316328cf2c46db14584bae5ecc','c923cc963b77734275b60cc8a6f6fc9bc71b3205');v=(x/'originals/WHOLE.json').read_bytes();ck(H(v)==role5[128]['sha256'],'128 whole');fresh(partial/'5-128.json',v)
def r129():
 m=C/'T5-C129-whole/MANIFEST.json';v=war('129-price-whole',C/'warehouse-t5-c.py',m,O/'T5-129',role5[129]['sha256'],'cold-fixed.py');fresh(partial/'5-129.json',v)
def r130():
 p=E/'t5-130';v=run('130-price-whole',p/'replay-e130.py',p/'originals/manifest.json',sha=role5[130]['sha256']);fresh(partial/'5-130.json',v)
def r131():
 p=A/'t5-131';e=E/'t5-131';sm=p/'lower111/manifest.json';tm=e/'upper/manifest.json';one=partial/'131-lower.json';two=partial/'131-upper.json';lock=J(p/'131-INPUTS.json')['sha256']
 fresh(one,run('131-lower',p/'cold131.py',sm,sha=lock[2]));fresh(two,run('131-upper',e/'replay-e131.py',tm,sha=lock[3]));fresh(partial/'5-131.json',run('131-join',p/'join131.py',sm,tm,one,two,sha=role5[131]['sha256']))
def r135():
 p=B/'x5-135';run('135-cross-check-last-four',p/'replay-four.py');section(5,135)
def eligibility():
 for t in (2,3):
  r=run('nominate%d'%t,F/'physical-nomination.py',t);ck(json.loads(r)['physical_graphs']==({2:3024,3:7560}[t]) and json.loads(r)['single_payer_exists_per_chosen_edge_by_original_union'],'wrong nominee T2/3')
 for t in (8,9):
  q=F/f'T{t}';r=run('nominate%d'%t,q/'nomination.py');x=json.loads(r);ck(x.get('physical_graphs',x.get('physical_shapes'))==15120 and x.get('private_edge_choices',x.get('private_side_transports'))==30240,'wrong nominee T8/9')
 run('support-outer',C/'support-count-T1.py');ck(H((C/'C73-T1-SUPPORT-COUNT.json').read_bytes())=='00583c36bee5a8071b2eb7185d3af924d2568347d4b5bb9f3f2ecf2af7568e62','wrong physical T1 support');run('five-nomination',F/'T5-nomination/audit.py')
def prior():
 base=I/'allkey';args={'a2-exact9-53-allkey-large-spoke8':[],'a2-exact9-62-allkey-0145':['0','1','4','5'],'a2-exact9-62-allkey-23':['2','3'],'a2-exact9-71-allkey-mixed4':[]}
 for n,argv in args.items():
  d=O/n;d.mkdir()
  with tarfile.open(base/(n+'.tgz'))as t:
   for v in t.getmembers():ck((v.isfile()or v.isdir())and not Path(v.name).is_absolute()and '..'not in Path(v.name).parts,'unsafe historic price capsule')
   t.extractall(d,filter='data')
  at=next(d.rglob('SHA256SUMS')).parent;su=subprocess.run(['sha256sum','-c','SHA256SUMS'],cwd=at,stdout=subprocess.PIPE,check=True,env=env);run(n,at/'verify.py',*argv,cwd=at)
todo=[lambda:t1and2(1),lambda:t1and2(2),lambda:single(3),t4,lambda:single(8),lambda:single(9),t7,t10,eligibility,prior,r128,r129,r130,r131,r135]
for k,f in [(5,role5),(6,role6)]:
 for m in f:
  if k!=5 or m not in (128,129,130,131,135):todo.append(lambda k=k,m=m:section(k,m))
with concurrent.futures.ThreadPoolExecutor(max_workers=jobs)as pool:
 futures=[pool.submit(f)for f in todo];results=concurrent.futures.wait(futures)
 failed=[str(v.exception())for v in futures if v.exception()];ck(not failed,repr(failed))
for m,info in role5.items():fresh(D/info['mirror'],(partial/f'5-{m}.json').read_bytes())
for m,h in role6.items():fresh(D/f'X6-{m}/originals/WHOLE.json',(partial/f'6-{m}.json').read_bytes())
publish(5,run('T5-join',D/'t5-original-join.py'));publish(6,run('T6-join',D/'source-author-join.py','6',D/'T6-NINE-IMMUTABLE-AUTHORITIES.json'))
for f in ('baseline.json','authorities.json'):fresh(rr/f,(I/'verification-final'/f).read_bytes())
final=run('whole-W73',I/'verification-final/verify.py',rr,sha='28b5632f75c116795646d41fd0eb38941cbfef927cbef2924027a93a46d6623f');fresh(O/'W73-summary.json',final);print('W73',H(final));print('10 freshly bound types; 107856 physical union graphs; 4175386 necessary canonical books. No global existence or proof-assistant claim.')
