"""Numerical proof consumer. No pricing, witness search, solver or existing source census."""
from pathlib import Path
from collections import Counter
import sys,json,lzma,base64,hashlib,subprocess,tempfile,runpy
R=Path(__file__).resolve().parent;sys.path.insert(0,str(R));from independent import verify
from source_local import sources,offers as offers0,strengthened
dom=verify();assert dom==__import__('source_local').census()
offers=lambda s:set(offers0(s))
def stock(s,cy):
 r,cl=strengthened(s,cy)
 return [{(a,b)for i,a,b in r if k==i}for k in range(4)],cl
menu=runpy.run_path(str(R/'cold-author-menu-fast.py'))['verify'];S=sources();assert len(S)>0;h=lambda b:hashlib.sha256(b).hexdigest();g=dict();seen=set();count=Counter();jobs=[];ids=set();manifests=[]
with tempfile.TemporaryDirectory()as tm:
 t=Path(tm)
 for k,n in [('cold-rows-tier.cpp','rows'),('cold-menu-rows.cpp','menu'),('cold-rup.cpp','rup')]:subprocess.run(['c++','-O2','-std=c++17',R/k,'-o',t/n],check=True)
 for a in sys.argv[1:]:
  f=Path(a);m=json.loads(f.read_bytes());manifests.append(h(f.read_bytes()));assert m['shape']=='centre-W-hot-233'and m['worksheet']==113 and len(set(m['ids']))==len(m['ids'])and not set(m['ids'])&ids;ids.update(m['ids']);data=[]
  for fn,sha in m['parts']:
   assert fn==Path(fn).name;v=(f.parent/fn).read_bytes();assert h(v)==sha;data.append(base64.b64decode(v.strip(),validate=True))
  b=lzma.decompress(b''.join(data));assert h(b)==m['body_sha256']
  for v in json.loads(b):
   j,c,y=v['j'],v['c'],v['y'];assert(type(j),type(c),type(y))==(int,int,int)and 0<=j<len(S) and j in m['ids'] and v['s']==list(S[j]) and (j,c,y)not in seen and ((c,y)==(0,0)or(c,y)in offers(S[j]));seen.add((j,c,y));g.setdefault(j,set()).add((c,y));rr,cl=stock(S[j],(c,y));p=v['proof'];u=S[j][3]
   if set(p)=={'menu'}:
    n,k,a=menu([j,c,y],u,rr,cl,p['menu'],t/'menu');count.update(signed_bodies=1,signed_paid_words=n,signed_literal_checks=k,signed_integer_cancellations=a)
   else:
    assert set(p)=={'steps'};steps=p['steps'];assert all(l.startswith('ADD ')for l in steps[:-1])and steps[-1].split()[0] in ('END','CYCLE')
    r=sorted((i,a,b)for i,vv in enumerate(rr)for a,b in vv);jobs.append(f'1 0 {u} {len(r)} {len(steps)}\n'+''.join(f'{i} {a} {b}\n'for i,a,b in r)+'\n'.join(steps)+'\n')
  for j in m['ids']:assert g.get(j,set())=={(0,0)}or g.get(j,set())==offers(S[j])
 z=list(map(int,subprocess.check_output([t/'rows'],input=(str(len(jobs))+'\n'+''.join(jobs)).encode()).split()));assert z[0]==len(jobs)==z[3]+z[7];count.update(additive_bodies=z[0],additive_paid_words=z[1],additive_literal_checks=z[2])
complete=ids==set(range(len(S)));print(json.dumps(dict(worksheet=113,shape='centre-W-hot-233',status='PASS',whole_hot_233=complete,whole_worksheet=False,original_labelled=sum(dom.values()),original_source_count=len(S),genuine_offer_count=sum(len(offers(s))for s in S),source_ids=sorted(ids),number_complete=len(ids),paid_unsplit=sum(v=={(0,0)}for v in g.values()),signed_and_additive=count,manifest_sha256=manifests),sort_keys=True,separators=(',',':')))
