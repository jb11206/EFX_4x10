"""Reconstruct all six original marked graph proofs without taking graph verdicts from the source bank."""
from pathlib import Path as P
import sys,hashlib,shutil,subprocess,json,tarfile,os,io
def ck(x,t):
 if not x:raise ValueError(t)
H=lambda b:hashlib.sha256(b).hexdigest();G=lambda b:hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest();P0=P(__file__).resolve().parent
ck(len(sys.argv)==2 and __debug__,'usage: python3 -IBS replay-w81.py NEW_OUTPUT');w=P(sys.argv[1]).resolve();ck(not w.exists()and not w.is_relative_to(P0),'a new output outside the reader is required');w.mkdir();src=w/'source';src.mkdir();logs=w/'logs';logs.mkdir()
def fresh(p,b):
 ck(not p.exists(),str(p)+' not fresh');p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(b)
def safe(n):
 p=P(n);ck(not p.is_absolute()and '..'not in p.parts and p.parts,n);return p
z=(P0/'BANK.json').read_bytes();ck(H(z)=='18a737f0cd6b3e187a28b09c03d9ada6ff3e143b6b2e5987598021e6df12de40','W81 source and physical price manifests');m=json.loads(z);raw=[]
for n,l,h in m['parts']:
 b=(P0/'parts'/safe(n)).read_bytes();ck(len(b)==l and H(b)==h,n);raw.append(b)
raw=b''.join(raw);ck(H(raw)==m['archive_sha256'],'complete source bank')
with tarfile.open(fileobj=io.BytesIO(raw),mode='r:gz')as t:
 seen=set()
 for q in t:
  n=q.name;ck(q.isfile()and n not in seen and n in m['files'],n);v=t.extractfile(q).read();l,git=m['files'][n];ck(len(v)==l and G(v)==git,n);fresh(src/safe(n),v);seen.add(n)
 ck(seen==set(m['files']),'incomplete input')
J=lambda p:json.loads(p.read_bytes())
A=next(src.glob('*a-scope'));B=next(src.glob('*b-shape542'));C=next(src.glob('*c-shape5'));D=next(src.glob('*d-633'));E=next(src.glob('*e-543'));F=next(src.glob('*f-632'))
L=A/'final/NATIVE-SIX.json';keys={k:(path,g,h)for k,_,path,_,g,h in J(L)};ck(set(keys)=={'722','544','542','632','633','543'},'six price cases')
def run(name,script,*args,expected=None):
 print(name,flush=True);f=logs/(name+'.out');e=logs/(name+'.err')
 with f.open('xb')as oo,e.open('xb')as ee:v=subprocess.run(([sys.executable,'-ISB','-c',"import sys,runpy;from pathlib import Path;p=Path(sys.argv[1]).resolve();sys.argv=sys.argv[1:];sys.path.insert(0,str(p.parent));runpy.run_path(str(p),run_name='__main__')",str(script),*map(str,args)] if name.startswith('633-price-') else [sys.executable,'-ISB',str(script),*map(str,args)]),cwd=script.parent,stdout=oo,stderr=ee,env={'PATH':os.defpath,'HOME':'/nonexistent','LC_ALL':'C'})
 ck(v.returncode==0,str(e));b=f.read_bytes();ck(expected is None or H(b)==expected,name+' unexpected output');return b
def make(name,script,p,*args):
 path=p.relative_to(src).as_posix();b=run(name,script,*args);ck(G(b)==m['expected_git'][path],name+' changed from native result');fresh(p,b);return b
def record(k,b,already=False):
 path,g,h=keys[k];p=src/path;ck(G(b)==g and H(b)==h,'uncertified '+k)
 if already:ck(p.read_bytes()==b,'fresh result changed')
 else:fresh(p,b)
 fresh(w/('graph-'+k+'.json'),b);print('Passed whole original graph '+k,flush=True)
make('original-roster',A/'roster.py',A/'SIX-ORIGINALS-AND-CUSTODY.json',src);make('original-graph-lift',A/'physical-graph-lift.py',A/'PHYSICAL-GRAPH-LIFT.json')
for k,sub,nom in [('544','shape5','physical.py'),('722','dual722','nomination.py')]:
 d=C/sub;make(k+'-nominee',d/nom,d/'NOMINATION.json');record(k,run(k+'-whole',d/'whole.py'))
make('542-domain',B/'original-domain.py',B/'ORIGINAL-DOMAIN.json');make('542-nominee',B/'nomination.py',B/'NOMINATION.json');record('542',run('542-whole',B/'single/cold.py',B/'single/final/manifest.json'))
d=F/'private-q';v=run('632-nominee',d/'entry.py','--write');ck(v==(d/'NOMINATION.json').read_bytes()and G(v)==m['expected_git'][(d/'NOMINATION.json').relative_to(src).as_posix()],'632 nominee')
make('632-price',d/'replay.py',d/'REPLAY.json',d/'final/manifest.json');record('632',run('632-whole',d/'bind.py','--write'),True)
make('543-domain',E/'census.py',E/'ORIGINAL-CENSUS.json');d=E/'q';make('543-price',d/'replay.py',E/'COLD.json',d/'spine/manifest.json',d/'crown/manifest.json')
run('543-whole',E/'finish-record.py');record('543',(src/keys['543'][0]).read_bytes(),True)
make('633-domain',D/'scope633.py',D/'ORIGINAL-DOMAIN-633.json');d=D/'true-q'
for token,ckr in [('first','check.py'),('second','check-funded.py'),('third','check-funded.py'),('fourth','check-matched.py'),('final','check-matched.py')]:
 p=d/(token+'-stage');make('633-price-'+token,d/ckr,p/'COLD.json',p)
record('633',run('633-whole',d/'join633.py'));v=run('whole-W81',A/'final/whole-six.py',L,src,expected='e09b8d8e74b278dc1fd4656e829fe9dbe44e08100eb0a851569ce5b1c5936e7e');j=json.loads(v);ck(j['physical_graphs']==72072 and j['graph_orbits_proved']==6 and j['complete_original']and not j['missing_geometries'],'full original scope');fresh(w/'W81-summary.json',v);print('whole W81',H(v),flush=True)
