"""Fully offline. The source and graph precede price evidence; no optimisation, former worksheet's signs, or black-box satisfiability oracle."""
from pathlib import Path
import tempfile,subprocess,runpy,sys,json,base64,lzma,hashlib
from collections import Counter
D=Path(__file__).absolute().parent;sys.path.insert(0,str(D));from source_local import strengthened,sources,offers
from independent import census
s=sources();domain=census();tor=domain['source_table'];assert len(tor)==7 and all(o['id']==j and o['old']==[t[3],t[1],t[2],512]and o['spare']==t[4]for j,(o,t)in enumerate(zip(tor,s))) and len(s)==7;saw=set();byroot={j:set()for j in range(len(s))};jobs=[];counts=Counter();menus=runpy.run_path(str(D/'cold-author-menu-fast.py'))['verify']
def sha(b):return hashlib.sha256(b).hexdigest()
M=json.loads((D/'manifest.json').read_bytes());rt=b''
for fn,h in M['parts']:
 assert Path(fn).name==fn;b=(D/fn).read_bytes();assert sha(b)==h;rt+=base64.b64decode(b.strip(),validate=True)
assert M["worksheet"]==113 and M["exact_union"]==14
body=lzma.decompress(rt);assert sha(body)==M['raw_sha256']
with tempfile.TemporaryDirectory()as tm:
 t=Path(tm)
 for src,n in [('cold-menu-rows.cpp','words'),('cold-rup.cpp','rup'),('cold-rows-tier.cpp','add')]:subprocess.run(['c++','-std=c++17','-O2',D/src,'-o',t/n],check=True)
 for q in json.loads(body):
  assert len(sys.argv)==1
  j=q['j'];c=q['c'];y=q['y'];assert type(j)is int and 0<=j<len(s)and (j,c,y)not in saw and q['s']==list(s[j]) and (c,y)==(0,0);saw.add((j,c,y));byroot[j].add((c,y))
  rr,cls=strengthened(s[j],(c,y));rows=[set()for _ in range(4)]
  for i,a,b in rr:rows[i].add((a,b))
  p=q['proof'];assert len(p)==1
  if 'steps' in p:
   a=p['steps'];assert a and a[-1].split()[0] in ('END','CYCLE')and all(z.split()[0]=='ADD'for z in a[:-1])
   jobs.append(f'1 0 {s[j][3]} {len(rr)} {len(a)}\n'+''.join(f'{i} {a} {b}\n'for i,a,b in rr)+'\n'.join(a)+'\n')
  else:
   n,h,f=menus([j,c,y],s[j][3],rows,cls,p['menu'],t/'words');counts.update(dict(menus=1,menu_words=n,menu_deletions=h,integer_cancellations=f))
 a=list(map(int,subprocess.check_output([t/'add'],input=(str(len(jobs))+'\n'+''.join(jobs)).encode()).split()))
 assert len(a)==8 and a[0]==len(jobs)==a[3]+a[7];counts.update(dict(additive_bodies=a[0],additive_words=a[1],additive_deletions=a[2]))
assert {sj[3].bit_count()for sj in s}=={2}
assert all(v=={(0,0)} for v in byroot.values())
print(json.dumps(dict(worksheet=113,exact_union=14,graph='01; all seven 0 spokes; six 1 spokes, absent 1+8',nominee='actual W paying disjoint opposite spokes',sector='all actual exterior tripods cold; actual W deficient width two',**domain,number_unconditional_sources=len(byroot),possible_claimant_addresses=sum(len(offers(v))for v in s),proof=counts,whole_cold_disjoint_width_two=True,whole_worksheet=False),sort_keys=True,indent=2))
