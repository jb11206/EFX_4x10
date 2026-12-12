from pathlib import Path
import hashlib,tarfile,tempfile,subprocess,sys,collections,json,itertools,os
root=Path(__file__).resolve().parent
names={'connected-trianglefree':'317a4c91354fe2e2533c7ad2f6798caa98719a69258f2981e9aec2c6a2f1730d','cover-three-other':'5d0c766acc557a56ec753bbe50b3294aaf7b86dcaca1f312605cc71404ac6788','cover-two-merged-all':'9eedff0d5898af0065ecfb658488005092146470fb2ee2b9efc9e5a480c347e4','inlet-and-detached':'5853dd952cfff09aa088d594b9936b3f0b6a560a46aaaccc482bc0a4205974b3','k4-tail':'5f16798e9b80367ee8965808ff3f9eda665f3fbccea564d1f260bcb77e34527d','star-047':'f326088f7dda051b0ec2cc1059eabec6a5cd7abac3bbfb705748e68c84515042','six':'76f7feb313d75c269212b6236385da05e51c09ab8b14a297f5e5802aa13955f2'}
def ok(y,m='price tape or original inlet mismatch'):
 if not y:raise ValueError(m)
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def load(f):return json.loads(f.read_bytes())
def extract(f,p):
 with tarfile.open(f)as t:
  seen=set()
  for m in t:
   q=Path(m.name);ok(not q.is_absolute()and '..'not in q.parts and q not in seen);seen.add(q)
   if m.isdir():continue
   ok(m.isfile());dst=p/q;dst.parent.mkdir(parents=True,exist_ok=True);dst.write_bytes(t.extractfile(m).read())
def txt(p):return p.read_text().strip()
def run(s,args,r):
 c="import sys,runpy;from pathlib import Path;p=Path(sys.argv[1]);sys.path.insert(0,str(p.parent));sys.argv=sys.argv[1:];runpy.run_path(str(p),run_name='__main__')"
 out=subprocess.run([sys.executable,'-I','-B','-S','-c',c,str(s),*map(str,args)],cwd=s.parent,check=True,stdout=subprocess.PIPE).stdout.decode().strip()
 ok(out==txt(s.parent/r),f'unfaithful live replay: {s.name}')
 print(s.name+': '+out.splitlines()[-1],flush=True)
def rout(n,k,cv):
 es={tuple(map(int,t))for t in k.split()};ok(len(es)==n);nodes=sorted({g for t in es for g in t})
 c=next(i for i in range(1,9)if any(all(set(p)&set(e)for e in es)for p in itertools.combinations(nodes,i)));ok(c==cv)
 triangle=any(all(e in es for e in itertools.combinations(t,2))for t in itertools.combinations(nodes,3))
 if c==1:ok(not triangle);return {6:37,7:47}[n]
 if not triangle:return {6:39,7:49}[n]
 return ({2:41,3:42,4:43}if n==6 else{2:51,3:52,4:53})[c]
def ky(k,A,B):return(k,tuple(sorted((tuple(map(tuple,A)),tuple(map(tuple,B))))))
def sources(p,name):
 return {ky(k,orient[0][0],orient[0][1])for k,orient in load(p/name)}
def checkproject(D,n):
 field='seven'if n==7 else 'six';base=D['inlet-and-detached'if n==7 else'six'];f=base/(field+'-retained-ledger.json');data=load(f)
 seen=set();openbooks=set();shapes=collections.defaultdict(collections.Counter)
 for k,A,B,c,nA,nB,status in data:
  key=ky(k,A,B);ok(key not in seen);seen.add(key);sh=rout(n,k,c);shapes[sh][status]+=1
  if status=='open after previous tests':openbooks.add(key)
 if n==6:
  checks={37:(15,9),39:(14,13),41:(106,103),42:(47,20),43:(1,0)}
  ok(sources(base,'all-rooms.json')==openbooks)
  sc={k:rout(n,k,c)for k,A,B,c,*_ in data};racks=collections.defaultdict(collections.Counter)
  for k,room,roster in load(base/'ALL-SOURCE-MERGE.json'):v=racks[sc[k]];v['racks']+=1;v['incidences']+=len(roster)
  gold={37:(8,105),39:(177,193),41:(168,1796),42:(21,171)}
  ok(set(racks)==set(gold)and all(tuple(racks[k][x]for x in ('racks','incidences'))==q for k,q in gold.items()))
 else:
  checks={47:(19,12),49:(16,11),51:(230,221),52:(143,56),53:(3,0)}
  ks=[sources(D[k],fn)for k,fn in (('connected-trianglefree','triangle-free-rooms.json'),('star-047','star-rooms.json'),('cover-three-other','cover-three-rooms.json'),('cover-two-merged-all','cover-two-rooms.json'))]
  delta=openbooks-set.union(*ks);ok(len(delta)==1 and len(set.union(*ks))==sum(map(len,ks))==299 and all(a<=openbooks for a in ks))
  # The single extra physical book must be two connected components K1,4 and K1,3, each with its true payer.
  (key,A),=delta;R,S=map(set,A);ok(sorted(map(len,A))==[3,4]);ok(not set.union(*(set(e)for e in R))&set.union(*(set(e)for e in S)));ok(all(len(set.intersection(*(set(e)for e in book)))==1 for book in (R,S)))
 for sh,k in checks.items():
  cnt=shapes[sh];ok((sum(cnt.values()),cnt['open after previous tests'])==k)
  print('W'+str(sh),'actual two-author books',sum(cnt.values()),dict(cnt),flush=True)
def main():
 with tempfile.TemporaryDirectory()as tmp:
  Z=Path(tmp);D={}
  for k,hs in names.items():
   f=root/'evidence'/(('seven-two-active-'+k if k!='six' else'six-two-active-all-grouped')+'.tgz');ok(sha(f)==hs);p=Z/k;p.mkdir();D[k]=p;extract(f,p)
   mf,=p.glob('SHA256SUMS*')
   for l in mf.read_text().splitlines():
    h,n=l.split(maxsplit=1);ok(sha(p/n)==h)
  star=subprocess.run([sys.executable,'-I','-B','-S',str(root/'hand/star-inlets/check.py')],cwd=root/'hand/star-inlets',stdout=subprocess.PIPE,check=True)
  print(star.stdout.decode().strip(),flush=True)
  # One source-only no-K4 gateway works at both prices without transplanting either witness.
  ar=root/'evidence/original-k4-105-exact.tar.xz';ok(sha(ar)=='3c1f3c29497150c2e746fd6ece7e2039be51440fef36cd8eb9ef3f892bed3fc2')
  kk=Z/'original-k4';kk.mkdir();extract(ar,kk)
  for l in (kk/'SHA256SUMS').read_text().splitlines():
   h,n=l.split(maxsplit=1);ok(sha(kk/n)==h)
  aa=subprocess.run([sys.executable,'-I','-B','-S',str(root/'hand/original-clique/check_admission.py'),str(ar)],cwd=kk,check=True,stdout=subprocess.PIPE)
  print(aa.stdout.decode().strip().splitlines()[-1],flush=True)
  out=subprocess.run([sys.executable,'-I','-B','-S',str(kk/'replay_all.py')],cwd=kk,stdout=subprocess.PIPE,check=True).stdout
  ok(hashlib.sha256(out).hexdigest()=='e81c32afa0ed60413ebf0c487900b2752b360a486b2c0bca6099f49a5c44e973','unfaithful no-K4 tape')
  print('Original personal no-K4: 105/105 original-price charts, pinned replay receipt.',flush=True)
  i=D['inlet-and-detached'];seven=i/'seven-retained-ledger.json';hp=sha(seven)
  run(i/'census-top-two.py',('--out',i/'seven-top-two.json'),'VERIFIED-TOP-TWO.txt');run(i/'census.py',(),'VERIFIED-CENSUS.txt');ok(sha(seven)==hp)
  for k,p in D.items():
   if k!='six':ok(sha(p/'seven-retained-ledger.json')==hp)
  run(i/'detached-43/verify_final.py',(1,),'VERIFIED-1.txt')
  for k,f,r in [('connected-trianglefree','verify_connected.py','VERIFIED-CONNECTED.txt'),('star-047','verify_star.py','VERIFIED-STAR.txt'),('cover-three-other','verify_smaller_cover_three.py','VERIFIED-COVER-THREE-OTHER.txt'),('k4-tail','verify_k4_tail_two.py','VERIFIED-K4-TAIL-TWO.txt')]:run(D[k]/f,(),r)
  p=D['cover-two-merged-all'];ks=sorted({x[0]for x in load(p/'COVER-TWO-SOURCE-MERGE.json')});ok(len(ks)==6);run(p/'verify_merged.py',ks,'VERIFIED-MERGED-FINAL.txt');checkproject(D,7)
  p=D['six'];before=sha(p/'six-retained-ledger.json');run(p/'census.py',(),'VERIFIED-CENSUS.txt');ok(sha(p/'six-retained-ledger.json')==before)
  ks=sorted({x[0]for x in load(p/'ALL-SOURCE-MERGE.json')});ok(len(ks)==16);run(p/'verify_six.py',ks,'VERIFIED-SIX-FINAL.txt');checkproject(D,6)
 print('Whole fixed-price two-author columns 7 then 6, no duplication.')
if __name__=='__main__':main()
