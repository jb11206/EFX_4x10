"""Mathematical negative controls, all deliberately inside the archive/hash boundary."""
from pathlib import Path as P
import copy,hashlib,sys,runpy,subprocess,tempfile,json,lzma
b=runpy.run_path(str(P(__file__).resolve().parent/'replay-w82.py'))
with tempfile.TemporaryDirectory()as tmp:
 root=P(tmp);b['origin'](root);D=next(root.glob('*a-scope'))/'final';J=lambda p:json.loads(p.read_bytes())
 k=runpy.run_path(str(root/'research/exact_engine/replay_forms.py'))['check'];rr=J if False else json.loads(lzma.decompress((root/'MATCHING-TWO-BASE-CERTIFICATES.json.xz').read_bytes()))['records'][0];F,CL,M=runpy.run_path(str(root/'matching_two_strong_source.py'))['build'](rr['case'],());s={'forms':list(map(list,F)),'clauses':CL};q=rr['certificate'];assert k(s,q)['arithmetic_clauses']>0
 def reject(q,needle):
  try:k(s,q)
  except (AssertionError,ValueError)as e:assert needle in str(e),str(e);return
  raise AssertionError('false original arithmetic accepted')
 v=copy.deepcopy(q);v['arithmetic'][0]['weights'][0]+=1;reject(v,'strict cancellation');v=copy.deepcopy(q);v['boolean']['steps'].pop();reject(v,'refutation' if not v['boolean']['steps'] else 'empty')
 p=D/'cut-48/inputs';f=p/'index.json';i=J(f);o=next(x for x in i['native']if x['owner']=='A');a=p/o['file'];v=J(a);assert v['same_real_nominated_source'][0]!=v['same_real_nominated_source'][1];v['same_real_nominated_source'][0],v['same_real_nominated_source'][1]=v['same_real_nominated_source'][1],v['same_real_nominated_source'][0];raw=json.dumps(v).encode();a.write_bytes(raw);o['sha256']=hashlib.sha256(raw).hexdigest();f.write_text(json.dumps(i));z=subprocess.run([sys.executable,'-ISB',D/'join.py',p],capture_output=True);assert z.returncode!=0 and b'same_real_nominated_source' in z.stderr
 print('W82: genuine original price control passed; signed integer alteration, missing final RUP contradiction and switched actual nominee rooms all rejected after authenticated intake.')
