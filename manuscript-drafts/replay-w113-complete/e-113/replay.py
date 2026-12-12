"""Recompute the original physical roster, same-price stock and all offer ports; no solver, network or price proposer imports."""
import subprocess,tempfile,sys,json,base64,lzma,hashlib,runpy
from pathlib import Path
from collections import defaultdict,Counter
D=Path(__file__).absolute().parent;Q=D/'q';sys.path[:0]=[str(Q),str(D)]
from physical import physical
from source_local import strengthened,offers,census
r=physical();assert r==census();ss=sorted(r);assert len(r)==22 and sum(r.values())==1960
# Verify the old theorem's exact entry on real selected source: W pays the bank, J actually holds/funds it, K holds/funds the pure other tripod, and U is pure.
core=[j for j,s in enumerate(ss)if s[1]==3];assert core==[0,1,2]
for j in core:
 _,p,t,u,z=ss[j];assert p==3 and t.bit_count()==u.bit_count()==3 and z.bit_count()==1 and t|u|z==508 and not(t&u or t&z or u&z)
b=(Q/'core-bidirectional.txt').read_bytes();assert hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()=='39fbe75c3b8f53278dfceaaa916d7d7ddc44d009'
# Second offer enumerator starts with every named wanted physical subset, then maps it under only within-room common-mate permutations with the hubs and continuing roles fixed.
def ports(s):
 typ,p,t,u,z=s;x=u|z;d=set()
 for y in range(x+1):
  if y&~x or not 1<y.bit_count()<x.bit_count()or y.bit_count()==2 and not(y==3 or y==257 or y&3 and y&252):continue
  out=y&~252
  for room in (p,t,u,z):
   bs=[1<<k for k in range(2,8)if room>>k&1];out|=sum(bs[:(room&y&252).bit_count()])
  for k,o in [(1,p),(2,t)]:
   if o!=3:d.add((k,out))
 return sorted(d)
files=sys.argv[1:]or ['first/manifest.json','last/manifest.json'];groups={};rec=[]
for f in files:
 path=D/f;m=json.loads(path.read_bytes());b=b''.join(base64.b64decode((path.parent/p).read_bytes().strip(),validate=True)for p in m['files'])
 assert hashlib.sha256(b).hexdigest()==m['xz_sha256'];rr=json.loads(lzma.decompress(b));assert len(rr)==m['native_bodies']
 buckets=defaultdict(list)
 for v in rr:buckets[v['j']].append(v)
 assert sorted(buckets)==m['charts'];assert not set(buckets)&groups.keys();groups.update(buckets)
assert not set(groups)&set(core)
if len(sys.argv)==1: assert set(groups)|set(core)==set(range(22))
menu=runpy.run_path(str(Q/'cold-author-menu-fast.py'))['verify'];W=H=F=R=M=A=0;unsplit=[];split=[];todo=[]
with tempfile.TemporaryDirectory()as tm:
 t=Path(tm)
 for src,n in [('cold-rows-tier.cpp','rows'),('cold-menu-rows.cpp','menu'),('cold-rup.cpp','rup')]:subprocess.run(['c++','-std=c++17','-O2',Q/src,'-o',t/n],check=True)
 for j,bucket in sorted(groups.items()):
  s=ss[j];assert all(tuple(v['s'])==s for v in bucket);cy=[(v['c'],v['y'])for v in bucket];assert len(cy)==len(set(cy))
  if cy==[(0,0)]:unsplit.append(j)
  else:assert ports(s)==sorted(offers(s))==sorted(cy);split.append(j)
  for v in bucket:
   c,y=v['c'],v['y'];rr,cl=strengthened(s,(c,y));p=v['proof']
   if set(p)=={'menu'}:
    vals=[{(a,b)for i,a,b in rr if i==k}for k in range(4)]
    w,h,f=menu([j,c,y],s[3],vals,cl,p['menu'],t/'menu');W+=w;H+=h;F+=f;M+=1;R+=sum(not l.startswith('d ')for l in p['menu']['drup'])
   else:
    assert set(p)=={'steps'};st=p['steps'];assert st[-1].split()[0] in ('END','CYCLE')and all(l.startswith('ADD ')for l in st[:-1])
    todo.append(f'1 0 {s[3]} {len(rr)} {len(st)}\n'+''.join(f'{i} {a} {b}\n'for i,a,b in rr)+'\n'.join(st)+'\n')
 vals=list(map(int,subprocess.check_output([t/'rows'],input=(str(len(todo))+'\n'+''.join(todo)).encode()).split()));assert len(todo)==vals[0]==vals[3]+vals[7]
 print(json.dumps(dict(worksheet=113,scope='actual centre payer of original 7/6 fan; its deficient width three; some actual exterior triple funds',archived_core_ids=core,archived_core_labelled=sum(r[ss[j]]for j in core),all_proved_chart_count=len(core)+len(groups),all_proved_labelled=sum(r[ss[j]]for j in core)+sum(r[ss[j]]for j in groups),charts=sorted(groups),labelled_boards=sum(r[ss[j]]for j in groups),unsplit=unsplit,split=split,native_bodies=vals[0]+M,additive=vals[0],signed=M,physical_words=W+vals[1],literal_foreign_deletions=H+vals[2],integer_bills=F,rup_additions=R,whole_sector=len(groups)==19,whole_worksheet=False,status='PASS'),sort_keys=True,separators=(',',':')))
