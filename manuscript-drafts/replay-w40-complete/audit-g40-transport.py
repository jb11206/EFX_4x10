"""Optional provenance check only. Compare the historical archive and extracted release G40 archive as data; run no archive contents."""
from pathlib import Path
import gzip,tarfile,io,hashlib,json,sys
H=lambda b:hashlib.sha256(b).hexdigest()
root=Path(sys.argv[1]).read_bytes();new=Path(sys.argv[2]).read_bytes()
assert H(root)=='09952b99f19afdee9605b85999b710881f6ba94e9823c1d07c813dcfe17a1c04' and H(new)=='c93a10821acd662153b38226808fd14a9b917217c50147a864d2075cac923159'
counts={'unchanged_regular_files':0,'unchanged_directories':0,'changed_manifests':0,'opaque_attachment_omitted':0,'nested_math_stage_compared':0}
def entries(b):
 with tarfile.open(fileobj=io.BytesIO(b))as t:
  out={}
  for m in t:
   p=Path(m.name);assert not p.is_absolute() and '..' not in p.parts and (m.isfile() or m.isdir()) and m.name not in out
   out[m.name]=(m.mode, None if m.isdir() else t.extractfile(m).read())
  return out
def audit(a,b,stage):
 A,B=entries(a),entries(b)
 omitted='exact-six-G40-complete-max5/actual-eta-shared-scalar-lean.tgz'
 assert set(A)-set(B)==({omitted} if stage=='height5' else set()) and not(set(B)-set(A))
 for n,(m,u) in A.items():
  if n not in B:
   assert n==omitted and H(u)=='71d3a74d64f6859dc5fa0da300a1ab3b369b8bb1c6e52cfde51610f05b8f4086';counts['opaque_attachment_omitted']+=1;continue
  nmode,v=B[n];assert m==nmode
  if u==v:counts['unchanged_directories' if u is None else 'unchanged_regular_files']+=1;continue
  if n.endswith('/SHA256SUMS') and n.count('/')==1:
   def manifest(data,files):
    d={}
    for x in data.decode().splitlines():
     h,k=x.split(None,1);k=k.lstrip('*').removeprefix('./');assert k not in d and H(files[n.split('/')[0]+'/'+k][1])==h;d[k]=h
    return d
   ma,mb=manifest(u,A),manifest(v,B);dm={k for k in set(ma)|set(mb) if ma.get(k)!=mb.get(k)}
   assert dm==({'actual-eta-shared-scalar-lean.tgz'} if stage=='height5' else {'stages/exact-six-G40-complete-max5.tgz'});counts['changed_manifests']+=1
  else:
   assert stage=='outer' and n=='exact-six-G40-whole-graph-join/stages/exact-six-G40-complete-max5.tgz'
   audit(u,v,'height5');counts['nested_math_stage_compared']+=1
audit(root,new,'outer');assert counts['changed_manifests']==2 and counts['opaque_attachment_omitted']==counts['nested_math_stage_compared']==1
print(json.dumps(counts,sort_keys=True))
