"""Two chart-level counterchecks after the release run. These alter proof bodies after unpacking; equal outer hashes are not an admission."""
import sys,subprocess,json,hashlib,base64,gzip,copy,os,tempfile
from pathlib import Path as P
if not __debug__:raise SystemExit('run without -O')
src=P(sys.argv[1]).resolve()/'source';d=next(src.glob('*f-632'))/'private-q';m=json.loads((d/'final/manifest.json').read_bytes());hv=lambda b:hashlib.sha256(b).hexdigest();parts=[]
for n,h in m['parts']:
 b=(d/'final'/n).read_bytes();assert hv(b)==h;parts.append(base64.b64decode(b.strip(),validate=True))
v=gzip.decompress(b''.join(parts));assert hv(v)==m['raw_sha256'];portfolio=json.loads(v)
j=next(i for i,z in enumerate(portfolio)if z['offer'][1:]==[0,0]and 'market_menu' in z['proof']and z['proof']['market_menu']['fees'])
old=portfolio[j];srcid=old['offer'][0]
# Use one complete, captured unsplit source; compare to the known positive before the deliberate damage.
def one(which):
 row=copy.deepcopy(old);menu=row['proof']['market_menu']
 if which=='changed integer multiplier':menu['fees'][0][1][0]+=1
 elif which=='no RUP empty conclusion':menu['drup']=[s for s in menu['drup']if s.strip()!='0']
 elif which=='wrong actual source':row['source'][1]^=1
 with tempfile.TemporaryDirectory()as t:
  p=P(t);b=(json.dumps([row],separators=(',',':'))+'\n').encode();f=base64.b64encode(gzip.compress(b,mtime=0))+b'\n';(p/'one.b64').write_bytes(f);(p/'manifest.json').write_text(json.dumps({'completed_actual_sources':[srcid],'parts':[['one.b64',hv(f)]],'raw_sha256':hv(b)}))
  q=subprocess.run([sys.executable,'-IBS',str(d/'replay.py'),str(p/'manifest.json')],capture_output=True)
  if which=='unchanged':
   assert q.returncode==0,q.stderr[-500:];z=json.loads(q.stdout);assert z['completed_actual_source_ids']==[srcid]and z['whole_graph_type']is False
  else:
   assert q.returncode!=0 and b'AssertionError' in q.stderr and b'FileNotFoundError'not in q.stderr and not q.stdout,(which,q.stderr[-500:])
  print(which,'passed'if which=='unchanged'else 'rejected',flush=True)
for x in ('unchanged','changed integer multiplier','no RUP empty conclusion','wrong actual source'):one(x)
