"""Exercise the selected physical-panel receiver and its real pre-extraction emitter gate; no native price execution."""
import argparse,ast,copy,json,runpy,sys,tempfile
from pathlib import Path as P
S=runpy.run_path(str(P(__file__).resolve().parent/'bind.py'));need=S['need'];H=S['H'];K=S['K'];J=S['J'];TAG=S['TAG'];MASTER='ed8c6c8dcff6007443d9558a99360ebc73185479'
def check(m):
 m=m.absolute();need(S['tree'](m).hex()==MASTER,'incorrect three-component master');lock=J(m/'INPUT-SHA256.json');need(all(H((m/n).read_bytes())==h for n,h in lock.items()),'stale metadata');cf=J(m/'component-index.json');f=m/'replay-w54.py';ctx=runpy.run_path(str(f),run_name='tree_gate_only');main,=[n for n in ast.parse(f.read_bytes()).body if isinstance(n,ast.FunctionDef)and n.name=='main'];fn,=[n for n in main.body if isinstance(n,ast.FunctionDef)and n.name=='source'];code=compile(ast.Module([fn],[]),'component-receiver','exec')
 def mount(cfg):
  e=dict(ctx,cfg=cfg,mounts={});exec(code,e);return e['source'](TAG)
 r=mount(cf);pk=S['sources'](r);s=(m/'emit-a.py').read_text();sp=S['spec'](s);tx=s[s.index('info=spec[c];'):s.index('with tempfile.TemporaryDirectory()as w:')];need('subprocess'not in tx and tx.count("info['pack_manifest']")==1 and tx.count("info['wrapper']")==1 and 'not out.exists()'in tx,'changed pre-price controls')
 def intake(z,o):exec(compile(tx,'actual-emitter-intake','exec'),{'spec':z,'c':'D0817','H':lambda p:H(p.read_bytes()),'P':r,'a':argparse.Namespace(output=o)})
 controls=[]
 def refuses(k,fn):
  try:fn()
  except (ValueError,AssertionError):controls.append(k);return
  raise ValueError('failed to reject '+k)
 with tempfile.TemporaryDirectory()as dd:
  o=P(dd)/'out.json';intake(sp,o)
  for k,uid in [('stale component tree',S['BASE']),('rotated component substituted',cf['mounts']['h5-c-rotated']['tree'])]:
   v=copy.deepcopy(cf);v['mounts'][TAG]['tree']=uid;refuses(k,lambda:mount(v))
  w=copy.deepcopy(cf);w['mounts'][TAG]['sibling']='replay-w54-missing';refuses('missing selected folder',lambda:mount(w))
  for k,orig in [('pack_manifest',S['P0']),('wrapper',S['W0'])]:
   t=copy.deepcopy(sp);t['D0817'][k]=orig;refuses('stale '+k,lambda:intake(t,o))
  o.write_text('{}');refuses('pre-existing result',lambda:intake(sp,o))
 return {'admitted_component':S['TREE'],'admitted_carrier':pk['sha256'],'observed_complete_stored_file_id':True,'native_run':False,'new_positives':0,'mutations_refused':controls}
if __name__=='__main__':print(json.dumps(check(P(sys.argv[1])),sort_keys=True))
