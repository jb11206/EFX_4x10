from pathlib import Path
from collections import Counter
import sys,runpy,tempfile,subprocess,hashlib,json,lzma,base64
R=Path(__file__).absolute().parent;sys.path.insert(0,str(R));from geometry import sources,signed,offers,eq
S,raw=sources();stats=Counter();seen={};m=json.loads((R/'manifest.json').read_bytes());sha=lambda b:hashlib.sha256(b).hexdigest();parts=[]
for n,h in m['parts']:
 assert n==Path(n).name;b=(R/n).read_bytes();assert sha(b)==h;parts.append(base64.b64decode(b.strip(),validate=True))
data=lzma.decompress(b''.join(parts));assert sha(data)==m['sha256'];bodies=json.loads(data);menu=runpy.run_path(str(R/'cold-author-menu-fast.py'))['verify'];jobs=[]
with tempfile.TemporaryDirectory()as tm:
 q=Path(tm)
 for f,n in [('cold-menu-rows.cpp','menu'),('cold-rup.cpp','rup'),('cold-rows-tier.cpp','rows')]:subprocess.run(['c++','-std=c++17','-O2',R/f,'-o',q/n],check=True)
 for body in bodies:
  j=body['j'];assert type(j)is int and 0<=j<len(S);s=S[j];cy=(body['c'],body['y']);assert cy not in seen.setdefault(j,set()) and (cy==(0,0)or cy in offers(s));seen[j].add(cy)
  assert tuple(body['s'])==s
  r,cl=signed(s,cy);assert all(a!=b for i,a,b in r) and all(a!=b for clause in cl for i,a,b in clause);u=s[3];pf=body['proof']
  if set(pf)=={'menu'}:
   rs=[{(a,b)for k,a,b in r if k==i}for i in range(4)];n,h,a=menu([j,*cy],u,rs,cl,pf['menu'],q/'menu');stats.update(signed_bodies=1,signed_words=n,signed_deletions=h,signed_fees=a)
  else:
   assert set(pf)=={'steps'};ss=pf['steps'];assert all(l.startswith('ADD ')for l in ss[:-1])and ss[-1].split()[0] in ('END','CYCLE')
   jobs.append(f'1 0 {u} {len(r)} {len(ss)}\n'+''.join(f'{i} {a} {b}\n'for i,a,b in r)+'\n'.join(ss)+'\n')
 z=list(map(int,subprocess.check_output([q/'rows'],input=(str(len(jobs))+'\n'+''.join(jobs)).encode()).split()));assert z[0]==len(jobs)==z[3]+z[7];stats.update(additive_bodies=z[0],additive_words=z[1],additive_deletions=z[2])
assert set(seen)==set(m['ids'])
for j,v in seen.items():
 if v=={(0,0)}:continue
 assert (0,0)not in v and all(any(c==d and eq(S[j],y,b)for d,b in v)for c,y in offers(S[j]))
whole=len(seen)==len(S)
if '--partial' not in sys.argv:assert whole
print(json.dumps(dict(worksheet=113,physical_support='true centre payer W: width 224; union 01 + seven/six spokes (6 common, one 0-private)',actual_core_paid_at_W=3,price_sector='at least one actually funded exterior triple; no identification with W',whole_T_hot_original_224=whole,whole_worksheet=False,all_hot_source_widths=False,source_charts=len(S),complete_charts=len(seen),unsplit=sum(q=={(0,0)}for q in seen.values()),original_offer_addresses=sum(len(offers(s))for s in S),labelled_placements=sum(raw.values()),stats=stats,sha256=sha(data),status='PASS'),sort_keys=True,separators=(',',':')))
