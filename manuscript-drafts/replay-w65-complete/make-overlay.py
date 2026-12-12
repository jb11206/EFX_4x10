"""Package a separately reviewed W107/G4 follow-up without altering the W65 base tree."""
from pathlib import Path
import argparse,json,runpy,stat,tempfile
C=runpy.run_path(str(Path(__file__).resolve().parent/'check.py'))
def assemble(source,dest):
 require=C['require'];m=C['base']();by={r['path']:r for r in m['files']};rows=[];require(source.is_dir()and not source.is_symlink(),'patch inputs must be a directory');total=0
 require(not dest.exists()and not dest.is_symlink()and dest.parent.is_dir(),'overlay destination must be new')
 with tempfile.TemporaryDirectory(dir=dest.parent)as t:
  out=Path(t)/'overlay';data=out/'data';data.mkdir(parents=True)
  for f in sorted(source.rglob('*')):
   require(not f.is_symlink()and (f.is_file()or f.is_dir()),'no special files or links')
   if f.is_dir():continue
   k=C['pathkey'](f.relative_to(source).as_posix());require(k.startswith(('g4/','w107-fallback/'))or k in ('PROOF.md','README.md','replay.py','SHA256.json','negative-controls.py'),'out-of-scope overlay '+k);b=C['regular'](f,32*2**20);h=C['sha'](b);mode=stat.S_IMODE(f.stat().st_mode)
   if k in by and (h,mode)==(by[k]['sha256'],by[k]['mode']):continue
   total+=len(b);require(total<=32*2**20 and len(rows)<128,'overlay size or member-count bound');rows.append(dict(path=k,previous_sha256=by[k]['sha256']if k in by else None,mode=mode,bytes=len(b),sha256=h));(data/h).write_bytes(b)
  obj=dict(format='W65 verified overlay v1',base_sha256=C['BASE_HASH'],files=rows);manifest=(json.dumps(obj,sort_keys=True,indent=2)+'\n').encode()
  (out/'OVERLAY.json').write_bytes(manifest);sh=C['sha'](manifest);C['overlay'](out,sh,by);require(not dest.exists()and not dest.is_symlink(),'overlay destination appeared');out.rename(dest)
 print(sh)
if __name__=='__main__':
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('changed_files',type=Path);p.add_argument('new_overlay',type=Path);a=p.parse_args();assemble(a.changed_files,a.new_overlay)
