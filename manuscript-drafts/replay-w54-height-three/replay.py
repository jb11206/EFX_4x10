"""Complete offline audit of Worksheet 54, original support height three."""
from pathlib import Path
from collections import Counter,defaultdict
import sys, subprocess, json, tarfile, hashlib, gzip, base64, shutil, contextlib, io, runpy, importlib.util
D=Path(__file__).resolve().parent;O=Path(sys.argv[1]).resolve();O.mkdir(exist_ok=False,parents=True);P=O/'evidence';P.mkdir()
assert __debug__
def audit(event,args):
 if event.startswith('socket.'):raise RuntimeError('no networking')
sys.addaudithook(audit)
J=lambda p:json.loads(p.read_bytes());H=lambda b:hashlib.sha256(b).hexdigest();K=lambda x:(json.dumps(x,sort_keys=True,separators=(',',':'))+'\n').encode();decode=lambda p:json.loads(gzip.decompress(base64.b64decode(p.read_bytes())))
seen=set()
for name,sha in J(D/'SHA256.json').items():
 arc=D/name;assert arc.parent==D and H(arc.read_bytes())==sha
 with tarfile.open(arc)as f:
  for m in f:
   q=Path(m.name);assert m.isfile() and str(q) not in seen and not q.is_absolute()and '..'not in q.parts and not m.pax_headers and m.uid==m.gid==m.mtime==0 and m.mode==0o644;seen.add(str(q));p=P/q;p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(f.extractfile(m).read())
def run(f,*args):
 code="import sys,runpy;sys.addaudithook(lambda e,a: (_ for _ in ()).throw(RuntimeError('no networking')) if e.startswith('socket.') else None);sys.argv=sys.argv[1:];runpy.run_path(sys.argv[0],run_name='__main__')"
 c=subprocess.run([sys.executable,'-ISB','-c',code,str(f),*map(str,args)],capture_output=True);assert c.returncode==0,(str(f),c.returncode,c.stderr.decode()[-3000:]);return c.stdout.decode()
def mod(f):
 s=importlib.util.spec_from_file_location('exact',f);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
def copy(p,q):q.parent.mkdir(exist_ok=True,parents=True);shutil.copyfile(p,q)
B=P/'bank';A=P/'joint';M=O/'middle';dom=mod(P/'domain.py').R[3];assert len(dom)==892 and H(K(sorted(dom))[:-1])=='60009e60026e2a821c1fdd67894763ef92d5d4d8806f58f9bd81278f8d06b719'
authorities=defaultdict(set)
def accept(bs,lane):
 for b in bs:
  if max(v.bit_count()for v in b)==3:
   b=tuple(b);assert b in dom;authorities[b].add(lane)
run(P/'middle/replay-height3.py',M);W=M/'work';I=W/'fifteen/inputs';accept([b for h,b,l in J(M/'middle-exact-keys.json') if h==3],'source budgets and physical words')
for n in ['rank-family-freezes','triangle-star-bank','triangle-star-all-books','other-hub-triangle','four-active-star-author','three-active-star-author','core-rank-certificates','asymmetric-pool-banks']:
 run(B/('verify-'+n+'.py'));print('finite bank',n,flush=True)
for p in B.glob('*witnesses.json*'):
 xs=decode(p)if p.name.endswith('.gz.b64')else J(p);accept([x['book']for x in xs],p.name.split('.')[0])
for v in (2,3):
 x=J(W/f'source-cold-packet-v{v}-research.json');accept([r['book']for r in x['results']if r['excluded_designation']is not None],'source caps '+str(v))
for n in ['verify-source-cold-packet-v2.py','source-cold-packet-v2-research.json','SOURCE-COLD-V2-INDEPENDENT-REPLAY.json']:copy(W/n,A/n)
r=json.loads(run(A/'verify-joint-repeat-funding.py'));assert r['verdict']=='PASS';accept([x['book']for x in decode(A/'joint-repeat-funding-research.json.gz.b64')['results']if x['excluded_designation']is not None],'joint funding')
T=P/'marker';run(T/'explore-marker-chart-dominance-h3-pilot.py',I);q=T/'marker-chart-dominance-h3-pilot-scope.json';assert H(q.read_bytes())=='ab5297668bf538f0d6e56e11a3c22afe3b605a1ab9b894f0a7d576f3a18ad397';accept([b for b,a in J(q)['excluded']],'marker comparison')
print('verified base: ',len(authorities),flush=True);assert len(authorities)==713
for lane in ('group','pair','guard'):
 T=P/lane
 for p in I.iterdir():
  if p.is_file():copy(p,T/'inputs'/p.name)
 (T/'input').mkdir(exist_ok=True);copy(I/'continuation-frontier-2026-12-07.json',T/'input/continuation-frontier-2026-12-07.json');(T/'input/source-cold-packet-v2-research.json.gz.b64').write_bytes(base64.b64encode(gzip.compress((W/'source-cold-packet-v2-research.json').read_bytes(),mtime=0)))
counts=Counter()
for k,row in enumerate(J(P/'proofs/index.json')):
 lane=row['lane'];q=P/row['path'];assert H(q.read_bytes())==row['sha'];data=J(q);bs=set(map(tuple,row['scope']));assert bs and bs<=dom
 if lane=='fixed':
  z=json.loads(run(I/'verify-word-cover-integer.py',q));assert z['base_kind']=='fixed_book' and {tuple(z['book'])}==bs and z['empty_clause_derived']is True and z['proof_payload_sha256']==row['sha']
 elif lane=='group':
  z=json.loads(run(P/'group/verify-ranked-book-group.py',q));assert z['base_kind']=='cnf'and set(map(tuple,z['scope_books']))==bs and z['empty_clause_derived']is True and z['proof_payload_sha256']==row['sha']
 elif lane=='guard':
  hint=P/row['hints'];assert H(hint.read_bytes())==row['hints_sha'];z=json.loads(run(P/'guard/verify-guarded-hinted-profile.py',q,'hints',hint));assert {tuple(z['book'])}==bs and z['payload_sha256']==row['sha']and z['RUP_steps']>0
 else:
  assert lane=='pair';z=json.loads(run(P/'pair/verify-cross-source.py',q));assert z['books']==len(bs)and {tuple(x['book'])for x in data['results']}==bs
 assert z['verdict']=='PASS';accept(bs,lane+':'+str(k));counts[lane]+=1
 if k%15==0:print('original proof',k,len(authorities),flush=True)
assert set(authorities)==dom and counts=={'fixed':82,'guard':37,'group':13,'pair':3}
rows=[[b,sorted(v)]for b,v in sorted(authorities.items())];(O/'original-keys.json').write_bytes(K(rows));summary=dict(scope='Worksheet 54, all original height-three supports, not full worksheet',original_keys=len(dom),canonical_domain_sha256=H(K(sorted(dom))[:-1]),signed_authorities_sha256=H(K(rows)),additional_native_proofs=counts);(O/'summary.json').write_bytes(K(summary));print(json.dumps(summary),flush=True)
