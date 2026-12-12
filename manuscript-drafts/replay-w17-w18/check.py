"""Independently check the two lower-height source domains, then replay without any high-height conclusion."""
import ast,collections,hashlib,itertools,json,re,runpy,shutil,subprocess,sys,tarfile,tempfile
from pathlib import Path
home=Path(__file__).resolve().parent
arc=['two-active-same-centre-complete.tgz','exact-five-TSL-whole-graph.tgz','exact-five-TSL-height4-book15-card19-independent.tgz']
digest=['1eca25298a2221ce40bb4358eed5e91858279ddbae533fe72806c1a9ce4b7de1','0a317b7565b9d13a2e10c4258fb2ae59601867175b5f429f31bae995dfe14a2d','14ef2204ae50643f999c662b3adf2ac90c9b8c3e9fb54af9309a70488eefd037']
def ok(y):
 if not y:raise ValueError('source coverage/price evidence wrong')
def sha(f):return hashlib.sha256(f.read_bytes()).hexdigest()
def extract(ar,p):
 with tarfile.open(ar)as tar:
  seen=set()
  for m in tar:
   q=Path(m.name);ok(not q.is_absolute() and '..'not in q.parts and q not in seen);seen.add(q)
   if m.isdir():continue
   ok(m.isfile());dst=p/q;dst.parent.mkdir(parents=True,exist_ok=True);dst.write_bytes(tar.extractfile(m).read())
def checks(p,mf):
 for l in (p/mf).read_text().splitlines():
  s,n=l.split(maxsplit=1);ok(s==sha(p/n))
def true_books():
 E=('01','02','03','04','12');V='01234'
 def ng(A,i):return {j for j in V if ''.join(sorted((i,j)))in A}
 def threshold(A):return all(ng(A,i)-{j}<=ng(A,j)-{i} or ng(A,j)-{i}<=ng(A,i)-{j}for i,j in itertools.combinations(V,2))
 def tr(A,p):return {''.join(sorted(p[int(i)]for i in e))for e in A}
 def mask(A):return sum(1<<E.index(e)for e in A)
 aut=[p for p in itertools.permutations(V)if tr(E,p)==set(E)];T=collections.defaultdict(set)
 for z in itertools.product((1,2,3),repeat=5):
  A={e for e,k in zip(E,z)if k&1};B={e for e,k in zip(E,z)if k&2}
  if not A or not B or not threshold(A) or not threshold(B):continue
  if not any(not set(i)&set(j)for i in A for j in B):continue
  T[max(len(A),len(B))].add(min(tuple(sorted((mask(tr(A,p)),mask(tr(B,p)))))for p in aut))
 ok({h:len(s)for h,s in T.items()}=={3:3,4:10,5:11});return T
def run(s,argv):
 c="import sys,runpy;from pathlib import Path;p=Path(sys.argv[1]);sys.path.insert(0,str(p.parent));sys.argv=sys.argv[1:];runpy.run_path(str(p),run_name='__main__')"
 return subprocess.run([sys.executable,'-I','-B','-S','-c',c,str(s),*map(str,argv)],cwd=s.parent,stdout=subprocess.PIPE,check=True).stdout.decode()
def main():
 exp=true_books()
 with tempfile.TemporaryDirectory() as td:
  p=Path(td);a=p/'two';a.mkdir();root=p/'historical';root.mkdir()
  for name,hash_ in zip(arc,digest):ok(sha(home/'evidence'/name)==hash_)
  extract(home/'evidence'/arc[0],a);checks(a,'SHA256SUMS-ALL')
  for name in arc[1:]:extract(home/'evidence'/name,root)
  whole=root/arc[1][:-4];checks(whole,'SHA256SUMS');checks(root/arc[2][:-4],'SHA256SUMS')
  for hh in (3,4):
   n='exact-five-TSL-complete-actual-height'+str(hh);extract(whole/'stages'/(n+'.tgz'),root);checks(root/n,'SHA256SUMS')
  rooms=runpy.run_path(str(a/'rooms.py'));books=rooms['getbooks'](str(a/'orbits.json'))
  for hh in (3,4):
   ids={};fresh=collections.Counter();tot=collections.Counter()
   for k in books:
    if max(t.bit_count()for t in k)!=hh:continue
    w,d=rooms['preferred'](*k);rr,h,live=rooms['rooms'](w,d)
    ok((w,d)not in ids);ids[w,d]=k;fresh['hand']+=len(h);fresh['live']+=len(live)
   ok(set(ids.values())==exp[hh]);seen=set()
   for w in sorted({w for w,d in ids}):
    t=run(a/'verify_lower.py',(w,root,a/'orbits.json',a/'actual-lrat','-'))
    for ln in t.splitlines():
     z=re.fullmatch(r'PASS W,D (\d+) (\d+) raw (\d+) live (\d+) (\{.*\})',ln)
     if not z:continue
     key=(int(z[1]),int(z[2]));ok(key in ids and key not in seen);seen.add(key)
     counts=ast.literal_eval(z[5]);roll=sum(counts.get(k,0)for k in ('base','alt','shared-hand','separate-terminal'))
     actual=rooms['rooms'](*key);ok((int(z[3]),int(z[4]),roll,counts['bank-hand'])==(actual[0],len(actual[2]),len(actual[2]),len(actual[1])))
     tot.update(counts)
   ok(set(ids)==seen);cols=['bank-hand','base','alt','shared-hand','separate-terminal','RUP']
   checks_={3:(13,100,1,0,0,38927),4:(126,167,2,1,2,198986)}
   ok(tuple(tot[c]for c in cols)==checks_[hh])
   print('W'+str(14+hh),'original books',len(seen),'exact source totals',dict(zip(cols,checks_[hh])),flush=True)
  last=run(a/'verify_final.py',())
  for d in (17,23):
   lines=[l for l in last.splitlines()if l.startswith(f'PASS W15 D{d} ')]
   ok(len(lines)==1 and lines[0]==(a/f'VERIFIED-FINAL-{d}.txt').read_text().strip().splitlines()[-1]);print(lines[0])
 print('Both lower heights at two genuine authors; no H5 or three-author result counted.')
if __name__=='__main__':main()
