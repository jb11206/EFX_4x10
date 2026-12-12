"""One global census and exact original price-pack bind (no market/solver). Arguments: optional independent local roots B C E F; defaults to sibling private repository folders."""
from itertools import product,combinations
from collections import Counter,defaultdict
from pathlib import Path
import sys,json,hashlib,lzma,base64
here=Path(__file__).resolve().parent
b,c,e,f=map(Path,sys.argv[1:])if len(sys.argv)==5 else [here.parents[1]/(v+'-113')for v in ['b','c','e','f']]
if not (b/'manifest.json').exists():b=b/'final'
if not(f/'DOMAIN.json').exists():f=f/'final'
get=lambda p:json.loads(p.read_bytes());sha=lambda x:hashlib.sha256(x).hexdigest()
M=252;E={3}|{1|1<<j for j in range(2,9)}|{2|1<<j for j in range(2,8)}
def canon(r):
 a=2;out=[]
 for y in r:
  k=(y&M).bit_count();out.append((y&259)+((1<<k)-1)*(1<<a));a+=k
 assert a==8;return tuple(out)
maps={z:Counter()for z in 'BCEF'};label=Counter()
for owners in product(range(4),repeat=9):
 w=tuple(owners.count(k)for k in range(4))
 if w[3]!=1 or min(w[:3])<2:continue
 u,j,k,z=[sum(1<<g for g,o in enumerate(owners)if o==idx)for idx in range(4)]
 S=u|z
 if (S&3)==3:continue
 if any(l.bit_count()==2 and l not in E or l.bit_count()>2 and l&3==3 for l in(j,k)):continue
 if w[0]==2 and all(v&~S for v in E):continue
 if w[0]==2:
  lane='C'if w[1]==w[2]else'B'
 elif w[0]==3:lane='E'
 else:assert w[0]==4 and w[1:3]==(2,2);lane='F'
 label[lane]+=1
 if lane in 'BE'and w[1]>w[2]:continue       # actual exact-pair keeper takes J name
 if lane=='C'and j&3==0:continue           # actual hub-bank keeper takes J name
 t=canon((j,k,u,z))
 if lane=='F':t=min(t,canon((k,j,u,z)))   # F retains BOTH physical keeper orders in its count
 maps[lane][t]+=1
assert {i:(len(d),sum(d.values()),label[i])for i,d in maps.items()}=={'B':(12,585,1170),'C':(14,1260,2520),'E':(22,1960,3920),'F':(3,360,360)}
q=get(c/'ROSTER.json');assert {tuple(s[1:]):n for s,n,_ in q['charts']}==maps['C']
q=get(e/'SOURCES.json');assert {tuple(v['s'][1:]):v['count']for v in q['sources']}==maps['E']
assert all((v['route']=='archived core-bank theorem')==(v['s'][1]==3)for v in q['sources'])
q=get(f/'DOMAIN.json');assert {tuple(v['original'][i]for i in(1,2,0,4)):v['labelled']for v in q['rows']}==maps['F']
# Read the actual B sealed bodies, not an unsourced tally. The other three lanes use the independent exact source tables their physical readers already bound to bodies.
bm=get(b/'manifest.json');data=[]
for fn,h in bm['parts']:
 assert Path(fn).name==fn;v=(b/fn).read_bytes();assert sha(v)==h;data.append(base64.b64decode(v.strip(),validate=True))
data=lzma.decompress(b''.join(data));assert sha(data)==bm['sha256']
seen=defaultdict(set);assign={}
for row in json.loads(data):
 j=row['j'];r=tuple(row['s'][1:]);assert j not in assign or assign[j]==r;assign[j]=r
 o=(row['c'],row['y']);assert o not in seen[j];seen[j].add(o)
assert set(assign)==set(bm['ids'])==set(range(12))and set(assign.values())==set(maps['B'])
assert all(set(v)=={(0,0)}or (0,0)not in v for v in seen.values())
qb,qc,qe,qf=(get(x/'COLD.json')for x in(b,c,e,f))
assert qb['status']==qc['status']==qe['status']==qf['status']=='PASS'
assert qb['whole_T_hot_original_224']and qb['complete_charts']==12 and qb['sha256']==bm['sha256']
assert qc['whole_hot_233']and qc['number_complete']==14
assert qe['whole_sector']and qe['all_proved_chart_count']==22 and qe['archived_core_ids']==[0,1,2]
assert qf['all_original_sector']and qf['complete_charts']==3
Etheorem=(e/'q'/'core-bidirectional.txt').read_bytes();assert hashlib.sha1(b'blob '+str(len(Etheorem)).encode()+b'\0'+Etheorem).hexdigest()=='39fbe75c3b8f53278dfceaaa916d7d7ddc44d009'
# No cross-arm equality of chosen labels/old rooms: bind the four exclusive width types of ONE universally chosen real W source.
print(json.dumps(dict(worksheet=113,sector='some actual row funds an exterior triple; independent actual centre payer W; one common pre-dispatch peer refinement',whole_hot=True,whole_worksheet=False,source_orbits=51,all_ordered_keeper_positions=sum(label.values()),meanings={'B':'224','C':'233','E':'323','F':'422'},lanes={v:dict(source_orbits=len(d),named_keeper_convention_positions=sum(d.values()),both_original_keeper_orders=label[v],cold_sha256=sha((p/'COLD.json').read_bytes()))for(v,d),p in zip(maps.items(),(b,c,e,f))},old_hand_theorem_E_core_positions=140,status='PASS'),sort_keys=True,separators=(',',':')))
