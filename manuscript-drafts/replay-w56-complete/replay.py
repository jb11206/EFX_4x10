"""Offline W56: exact finite graph census, authentic physical source imports, original numerical proofs and negative controls."""
from pathlib import Path
import sys,os,io,hashlib,tarfile,subprocess,json,argparse,tempfile
if not __debug__:raise RuntimeError('assertions required')
D=Path(__file__).resolve().parent;H=lambda b:hashlib.sha256(b).hexdigest()
G=lambda b:hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
get=lambda p:json.loads(p.read_bytes())
a=argparse.ArgumentParser(description=__doc__);a.add_argument('--w38',type=Path,default=D.parent/'replay-w38-complete',help='sibling W38 code/data directory supplying the exact G01 graph, not the six-star conclusion')
a.add_argument('--only',metavar='Gxx',help='replay this native graph only');a.add_argument('--check-bindings',action='store_true',help='authenticate all delivered sources, do not execute graph archives');a.add_argument('--controls',action='store_true',help='replay the physical, arithmetic and catalogue mutations only');o=a.parse_args()
assert sum([bool(o.only),o.check_bindings,o.controls])<=1
index=D/'dispatch';gh=index/'source-map.json';assert G(gh.read_bytes())=='a91226abb688b619176f11819f738f7da0dd5747';graphs={v['id']:v for v in get(gh)['graphs']};assert set(graphs)=={'G%02d'%v for v in range(1,31)}
hand=D/'hand';assert G((hand/'PROOF.md').read_bytes())=='6fa3ca6824e042de035fde0b2a640aa30bb20bf7'
assert H((hand/'SOURCE_AUDIT.md').read_bytes())=='555f164e38e9e491e617c5840bfa0658c6f18264534fff130adc5828c08dcdc8'
assert H((hand/'G27-SHARED-EDGE-PENDANT-FAMILY.md').read_bytes())=='88f722903d9818fc19d0296a167efb97e83ebb3c59bea9c146b044f36896c204'
f=hand/'foundations.json';assert H(f.read_bytes())=='3a4c8b617fb71fc7a3e2b49f8ad73fc29b8b9155914fac3dbe267253e0760087'
for u in get(f):assert u['ref']=='4338dc5e56544ada3b3bd8ded03838e0b2d7b6aa'and G((hand/u['file']).read_bytes())==u['object']
stm=get(hand/'source-objects.json');assert set(stm)==set(graphs)
for n,g in graphs.items():
 s=stm[n];assert s['git_blob']==g['source_blob_sha']==G((hand/s['path']).read_bytes()) and s['source_ref']==g['source_ref']
def run(c,**kw):return subprocess.run(c,check=True,**kw)
def census():
 for nm,js,ans in [('census','6f9db78ba265f963f367211dd7cac7900b3f96ecf0a6320829a8d8bbbbdd3461','e7d47353f18dfb159c34af1d11c63c23108237bbd4a95a7192eb59ca3565452b'),('census-independent','a9076aecf5a9d26d1ec6ab518c974f5268dddda7e26040ea617637a08c8c4b2b','3238e9c5e29305da451cba2a70ce3908e75644bf3795db8a013c0961b48fc7b8')]:
  p=index/(nm+'.js');b=(index/(nm+'-output.json')).read_bytes();assert H(p.read_bytes())==js and H(b)==ans
  with tempfile.TemporaryDirectory()as t:assert run(['node',str(p)],cwd=t,stdout=subprocess.PIPE).stdout==b
 vals=get(index/'census-output.json');assert vals['graph_counts'][-1]==148 and vals['covered_triangle_graphs']==40 and vals['task_graphs']==38 and vals['hand_excluded_graphs']==8
 rows=vals['publication_bijections'];assert len(rows)==len(graphs)==len({r['representative'] for r in rows})
 for row in rows:
  g,=[g for g in graphs.values()if g['key']==row['key']];m=row['map'];assert sorted(m)==list(range(9)) and g['minimum_cover']==row['cover']
  assert {'%d%d'%tuple(sorted([m[int(a)],m[int(b)]]))for a,b in row['representative'].split()}==set(g['key'].split())
 print('Both independent catalogues pass, including 30 complete nine-good physical relabellings; 38 = 8 hand + 30 imported.',flush=True)
def archive(n):
 g=graphs[n];d=D/'graphs'/n;v=get(d/'authority.json');assert v['id']==n and v['physical_key']==g['key']and v['graph_name']==g['name'] and v['original_upstream_archive_sha256']==g['archive_sha256']
 seq=v['parts'];assert [x['file']for x in seq]==['part-%03d'%i for i in range(len(seq))] and sorted(p.name for p in d.iterdir())==['authority.json']+[x['file']for x in seq]
 raw=bytearray()
 for x in seq:
  b=(d/x['file']).read_bytes();assert H(b)==x['sha256']and len(b)==x['bytes'];raw.extend(b)
 assert H(raw)==v['mathematical_archive_sha256']
 p=D/'evidence/editorial-archives.json';assert H(p.read_bytes())=='76c14d610ce0cb690df1301488f70c08049965d61c52d07aeeaef8d6c833f6d5';ed=get(p)
 source_digest=H(raw)
 if n in ed:
  x=ed[n];assert x['projected']==source_digest and x['new_authority_sha256']==H((d/'authority.json').read_bytes())
  assert (x['physical_key'],x['original_upstream'],x['expected_stdout'])==(v['physical_key'],v['original_upstream_archive_sha256'],v['stdout_sha256'])
  source_digest=x['earlier_selected']
 if n not in ['G03','G04','G24','G14','G21','G27']:assert source_digest==g['archive_sha256']
 else:
  gp=D/'evidence/grouped-objects.json';assert H(gp.read_bytes())=='d4bf7856c49bfb4cfff9e9f6bdec501b9521b9a12463d435175bb13f0e2a370e';w=get(gp)[n]
  assert w['physical_key']==g['key'] and w['outer_sha256']==g['archive_sha256'] and w['inner_sha256']==source_digest and w['native_log_sha256']==v['stdout_sha256']
  m=(D/'evidence'/(w['outer_archive']+'.manifest')).read_bytes();assert H(m)==w['manifest_sha256'];table={s.split(maxsplit=1)[1]:s.split(maxsplit=1)[0]for s in m.decode().splitlines()}
  assert table['stages/'+Path(w['inner_path']).name]==source_digest and table[Path(w['native_log_path']).name]==v['stdout_sha256']
 return v,raw
def native(n,v,raw):
 with tempfile.TemporaryDirectory()as tmp:
  t=Path(tmp);out=t/'body';out.mkdir();scratch=t/'work';scratch.mkdir()
  with tarfile.open(fileobj=io.BytesIO(raw))as f:
   paths=set()
   for m in f:
    p=Path(m.name);assert not p.is_absolute()and '..'not in p.parts and p not in paths and (m.isfile()or m.isdir());paths.add(p)
   f.extractall(out,filter='data')
  q=out if any((out/b).is_file()for b in ['replay.py','replay.sh','verify.py'])else next(p for p in out.iterdir()if p.is_dir())
  env={'PATH':os.defpath,'TMPDIR':str(scratch),'TAR_OPTIONS':'--no-same-owner','PYTHONDONTWRITEBYTECODE':'1','LC_ALL':'C'}
  if (q/'SHA256SUMS').is_file():run(['sha256sum','--quiet','-c','SHA256SUMS'],cwd=q,env=env)
  if n=='G07':cs=[['python3','-I','-B','verify.py','bundle','lib']]
  elif n in ('G02','G09','G15','G17','G21','G23'):cs=[['python3','-I','-B','replay.py']]
  elif n=='G06':cs=[['sh','replay.sh'],['python3','-I','-B','-S','@reader/g06-support.py','.','@tmp','all']]
  else:cs=[['bash','replay.sh']]
  assert v['command_stages']==cs
  out=b''
  for c in cs:
   real=[sys.executable]+c[1:]if c[0]=='python3'else c
   real=[str(D/'g06-support.py')if x=='@reader/g06-support.py'else str(scratch/'G06-state')if x=='@tmp'else x for x in real]
   z=run(real,cwd=q,env=env,stdout=subprocess.PIPE).stdout
   if n=='G06'and c==['sh','replay.sh']:assert H(z)=='51e1a7b8a4139caa18f491142ccdb020259275c884f5caec0eae3e82708b4f2b'
   out+=z
  if n=='G07'and 'stdout_kind'in v:
   rows=out.splitlines(keepends=True);assert rows[-1]==b'VERIFIED 18 whole geometry and all literal roles\n' and len(rows)==37
   verifiable=b''.join(rows[:-1]);assert H(verifiable)==v['stdout_sha256'],(n,H(verifiable),v['stdout_sha256'])
  else:assert H(out)==v['stdout_sha256'],(n,H(out),v['stdout_sha256'])
  print(n,'PASS',v['physical_key'],'stdout',H(out),flush=True)
def controls():
 _,data=archive('G05')
 with tempfile.TemporaryDirectory()as tmp:
  p=Path(tmp)/'G05.archive';p.write_bytes(data);run([sys.executable,'-I','-B','-S',str(D/'controls.py'),str(p)])
if o.controls:controls();raise SystemExit(0)
if not o.only:census()
for n in ([o.only]if o.only else sorted(graphs)):
 assert n in graphs
 if n=='G01':
  run([sys.executable,'-I','-S','-B',str(D/'verify-star-triangle.py'),str(o.w38)]+(['--verify-sources']if o.check_bindings else []));continue
 v,raw=archive(n)
 if not o.check_bindings:native(n,v,raw)
if not o.only and not o.check_bindings:
 controls();print('PASS complete W56 at its attained-source inlet (38 assigned physical graph classes).')
elif o.check_bindings:print('Bindings pass; this transport check alone is not a numerical replay.')
