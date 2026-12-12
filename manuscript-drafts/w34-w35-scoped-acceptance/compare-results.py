"""Compare stored numerical output bytes. This never runs a proof or attests how a directory was produced."""
from pathlib import Path
import hashlib,json,sys
def check(v,t):
 if not v:raise ValueError(t)
def ident(b):return {'sha256':hashlib.sha256(b).hexdigest(),'git_blob':hashlib.sha1(b'blob %d\0'%len(b)+b).hexdigest(),'bytes':len(b)}
def read(root,n):
 p=root/n;check(not p.is_symlink()and not any(q.is_symlink()for q in p.parents)and p.is_file(),'missing or linked '+n)
 return p.read_bytes()
def main():
 S=Path(__file__).resolve().parent;raw=read(S,'measured-results.json');check(ident(raw)['sha256']=='12fc05dcc8942a1614b639efa5827b333f5c0c0a02cb382182dde086cc7ef490','wrong measured result contract')
 check(ident(read(S,'prior-seven-sources.json'))['sha256']=='900ab606e3b8e24cab6b8f5c9b8224a018590b250f50941f87f61a265ce54ca5','wrong seven-key provenance')
 r=json.loads(raw);q=r['same_edition_six_native_stages'];check(len(q)==6,'six distinct stages required')
 for k,b in q.items():check(ident(read(S,'outputs/'+k+'.txt'))==b['original_stdout'],'wrong supplied output: '+k)
 check(ident(read(S,'summary.json'))==r['final_source_report']['summary.json'],'wrong canonical summary')
 check(len(sys.argv)<=2,'supply at most one output directory')
 if len(sys.argv)==2:
  F=Path(sys.argv[1]);check(F.is_dir(),'comparison directory not found')
  for k,b in q.items():check(ident(read(F,k+'.log'))==b['original_stdout'],'different execution output: '+k)
  for n,b in r['final_source_report'].items():check(ident(read(F,n))==b,'different terminal product: '+n)
  print('The six supplied comparison logs, rebuilt W34 product and canonical summary match. This was a byte comparison only.')
 else:print('The six stored numerical outputs and the canonical summary match. No mathematical computation was executed.')
if __name__=='__main__':
 try:main()
 except (ValueError,OSError,KeyError)as e:sys.exit('REFUSED: '+str(e))
