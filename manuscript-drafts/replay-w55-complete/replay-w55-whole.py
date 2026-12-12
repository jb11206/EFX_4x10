#!/usr/bin/env python3
"""Portable six-height reader. Reconstitute the historical archive from readable inputs, then run original frozen native code."""
import base64,gzip,hashlib,io,json,os,re,shutil,subprocess,sys,tarfile
from pathlib import Path,PurePosixPath
if not __debug__ or sys.version_info<(3,12)or len(sys.argv)!=2:raise SystemExit('Use python3 -ISB replay-w55-whole.py NEW-OUTPUT (Python 3.12+, xz and C++17)')
src=Path(__file__).resolve().parent;out=Path(sys.argv[1]).resolve()
if out.exists()or out.is_relative_to(src):raise ValueError('New output outside the reader required')
out.mkdir(parents=True,mode=0o700);rd=out/'reconstructed-reader';rd.mkdir();H=lambda b:hashlib.sha256(b).hexdigest();q=src/'manuscript-drafts/replay-w55-whole';f=q/'frozen-components.json';driver=q/'native-six.py';assert H(f.read_bytes())=='6bd536a0d786ac6f503471db2e610fb450a933689b8e9e3ef63307adbbedd8c5' and H(driver.read_bytes())=='702d45e23d8dd7d741ff64d0f36693da73a0ab12e069c49ab7ac0b28df113604'
mem='manuscript-drafts/replay-w55-membership/w55-membership.tar.xz';index=json.loads(f.read_bytes());assert index[mem]=='dfc44b691762f113ea9aca3fb5428a4c32db8db2ca1ded6d54c9d56119f63484'
for name,sha in index.items():
 p=PurePosixPath(name);assert not p.is_absolute() and all(re.fullmatch(r'[A-Za-z0-9][A-Za-z0-9_.-]*',s)for s in p.parts);dest=rd.joinpath(*p.parts);dest.parent.mkdir(parents=True,exist_ok=True)
 if name==mem:continue
 original=src.joinpath(*p.parts);assert H(original.read_bytes())==sha;shutil.copyfile(original,dest)
qq=rd/'manuscript-drafts/replay-w55-whole';qq.mkdir(parents=True,exist_ok=True);shutil.copyfile(f,qq/'frozen-components.json');shutil.copyfile(driver,rd/'replay-w55-whole.py')
a=q/'membership-readable-inputs.tar.xz';assert H(a.read_bytes())=='cc26e96fa72a645dd49106b3cc32ff163d15dac01ef234e68e5ba51072cf8f1f'
files={}
with tarfile.open(a,'r:xz')as t:
 for m in t:
  n=m.name;assert m.isreg()and n not in files and re.fullmatch(r'check-W55-real-six-heights\.py|inputs-native/[A-Za-z0-9_.-]+\.json|registry-v17/(INPUTS\.json|STATUS\.json|ALL-ORIGINALS\.json\.gz)',n)
  b=t.extractfile(m).read()
  if n.endswith('.json.gz'):json.loads(gzip.decompress(b));n+='.b64';b=base64.b64encode(b)+b'\n'
  files[n]=b
assert len(files)==113 and 'registry-v17/ALL-ORIGINALS.json.gz.b64'in files
raw=io.BytesIO()
with tarfile.open(fileobj=raw,mode='w',format=tarfile.GNU_FORMAT)as t:
 for n in sorted(list(files)+['inputs-native','registry-v17']):
  r=tarfile.TarInfo(n);r.uid=r.gid=r.mtime=0;r.uname=r.gname='';r.mode=0o644 if n in files else 0o755
  if n in files:r.size=len(files[n]);t.addfile(r,io.BytesIO(files[n]))
  else:r.type=tarfile.DIRTYPE;t.addfile(r)
z=subprocess.check_output(['xz','-T2','-6','-c'],input=raw.getvalue(),env={'LC_ALL':'C','PATH':os.environ.get('PATH',os.defpath)});assert H(z)==index[mem],'historical stream not reproduced';(rd/mem).write_bytes(z)
for p in rd.rglob('*'):p.chmod(0o555 if p.is_dir()else 0o444)
rd.chmod(0o555);run=out/'native-results';p=subprocess.run([sys.executable,'-ISB',rd/'replay-w55-whole.py',run],cwd=rd);assert p.returncode==0
s=json.loads((run/'summary.json').read_bytes());assert s['whole_original_domain_cold_replayed'] and s['disjoint_original_keys']==84920
s['membership_canonical_container_sha256']=H(a.read_bytes());s['membership_recreated_historical_container_sha256']=H(z)
(out/'summary.json').write_text(json.dumps(s,indent=2)+'\n');print(json.dumps(s,sort_keys=True))
