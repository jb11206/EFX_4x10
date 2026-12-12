"""Rebuild and prove the original W54 height-two, height-six, and no-individual-clique branches."""
from pathlib import Path,PurePosixPath
import os,tarfile,hashlib,sys,subprocess,json,re,itertools,runpy
if len(sys.argv)!=2 or not __debug__ or sys.version_info<(3,12):raise SystemExit('Use python3 -ISB replay-w54-outer.py NEW-OUTPUT')
here=Path(__file__).resolve().parent;out=Path(sys.argv[1]).resolve()
assert not out.exists()and not out.is_relative_to(here)
out.mkdir(parents=True,mode=0o700);H=lambda b:hashlib.sha256(b).hexdigest();J=lambda x:(json.dumps(x,separators=(',',':'))+'\n').encode()
p=here/'proof/w54-outer-original-evidence.tar.xz';assert H(p.read_bytes())=='cddc238b23db514c33142edb3d3a0b3e3715409ca388c41b0036de05fff7b028'
work=out/'original-native';work.mkdir();seen=set()
with tarfile.open(p)as ar:
 for m in ar:
  k=PurePosixPath(m.name);assert m.isfile()and k not in seen and not k.is_absolute()and '..'not in k.parts and m.size<5000000;seen.add(k);dest=work/k;dest.parent.mkdir(exist_ok=True,parents=True);dest.write_bytes(ar.extractfile(m).read())
assert len(seen)==415
def an(name,path,*args):
 r=subprocess.run([sys.executable,'-ISB',str(path),*args],cwd=path.parent,capture_output=True,text=True);(out/(name+'.txt')).write_text(r.stdout+r.stderr);assert r.returncode==0,(name,r.stderr[-400:]);return r.stdout
l2=work/'height-two';one=an('height-two-forks',l2/'verify_k4_height_two.py');two=an('height-two-real-terminals',l2/'verify_h2_terminals.py')
assert '22 necessary books;'in one and len(re.findall('PASS chamber',two))==3
k4=an('all-four-clique-price-charts',work/'no-clique/native/replay_all.py');nums=re.findall(r'Farkas (\d+) RUP (\d+)',k4);assert(len(nums),sum(int(a)for a,b in nums),sum(int(b)for a,b in nums))==(105,54374,83840)
hi=an('original-six',work/'height-six/replay-w54-height-six.py',out/'height-six');h6=json.loads(hi);assert h6['exact_ordered_orbits']==25 and h6['ordered_original_placements']==356 and h6['corrupted_coefficient_rejected']
fp=here/'domain54.py';data=runpy.run_path(str(fp));R=data['R'];X=data['X'];A=data['A'];lowraw=subprocess.check_output([sys.executable,'-ISB','-c','import runpy,sys,json;print(json.dumps(runpy.run_path(sys.argv[1])["books"]))',l2/'verify_k4_height_two.py'],cwd=l2).decode().splitlines()[-1];assert {tuple(k)for k in json.loads(lowraw)}==R[2]
pool=[];seen=set()
def add(b,h,role,licence):
 assert b not in seen;seen.add(b);pool.append([b,h,role,licence])
for h,r in X.items():
 for b in r:
  i=next(j for j,m in enumerate(b)if m&126==126);assert (b[i]&126)==126;add(b,h,i,'original full four-clique')
for b in R[2]:add(b,2,None,'physical fork-and-three-terminals')
for b in R[6]:
 opts=[(i,n)for i,m in enumerate(b)for n,a in enumerate(A)if a[m]==111];assert opts
 i,n=opts[0];add(b,6,i,['original height-six price-and-hand kernel',n])
assert seen==R[2]|R[6]|set.union(*X.values());ans=[len(R[2]),len(R[6]),len(X[6]),len(X[7])];assert ans==[22,16464,5118,8880]and len(seen)==30484
pay=J(sorted(pool));(out/'original-keys-and-licences.json').write_bytes(pay)
r={'worksheet':54,'raw_originals':sum(map(len,R.values()))+sum(map(len,X.values())),'proven_disjoint_raw_keys':len(pool),'proven_by_raw_height':{'2':22,'6':21582,'7':8880},'source_licences':['W2 no four-funded completeable partial','W3 genuine selected-profile and independently designated saturated attained one-free sources','cyclic reserve, capped three-agent and freeze for the H2 bank','no-clique case licences and 105 original price charts','H6 private repeat and corrected Form III budget'],'still_requires_H3_H4_H5':True,'whole_worksheet':False,'end_to_end_Lean':False,'ledger_sha256':H(pay)};(out/'summary.json').write_bytes(J(r));print(json.dumps(r))
