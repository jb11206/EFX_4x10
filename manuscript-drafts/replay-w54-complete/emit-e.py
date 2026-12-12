"""Emit original tuples returned by the native mathematical verifier, not pre-admitted target projections. Run next to components.json."""
from pathlib import Path
import argparse,contextlib,hashlib,io,json,runpy,sys,tarfile,tempfile
D=Path(__file__).resolve().parent;H=lambda b:hashlib.sha256(b).hexdigest();c=argparse.ArgumentParser(description=__doc__);c.add_argument('family',choices=['e','a','early','assembly','fout','brot','h5e','erot','e1100']);c.add_argument('archive',type=Path);c.add_argument('output',type=Path);c.add_argument('--only');a=c.parse_args();assert __debug__ and not a.output.exists();z=a.archive.read_bytes();h=H(z);tab=json.loads((D/'components.json').read_bytes())['components'];bind,=[x for x in tab if x.get('emit','').startswith('python3 -ISB emit.py '+a.family+' ')];assert h==bind['archive_sha256']
with tempfile.TemporaryDirectory()as td:
 w=Path(td)
 with tarfile.open(fileobj=io.BytesIO(z),mode='r:xz')as t:
  for m in t:
   k=Path(m.name);assert m.isfile()and not k.is_absolute()and'..'not in k.parts;p=w/k;p.parent.mkdir(parents=True,exist_ok=True);assert not p.exists();p.write_bytes(t.extractfile(m).read())
 f=w/bind['source_reader_path'];argv=sys.argv;sys.argv=[str(f),'--list'];lst=io.StringIO()
 try:
  with contextlib.redirect_stdout(lst):g=runpy.run_path(str(f))
 finally:sys.argv=argv
 names=lst.getvalue().splitlines();assert len(set(names))==len(names)==bind['units'];which=[a.only]if a.only else names;assert all(t in names for t in which);seen=set();units=[];fn=g.get('unit',g.get('run'));assert callable(fn)
 for t in which:
  with contextlib.redirect_stdout(sys.stderr):raw=fn(int(t)if a.family in ('a','assembly','fout')else t)
  keys={tuple(b)for b in raw}
  if a.family=='e':
   foreground=set(map(tuple,g['groups'][t]));assert foreground<=keys;keys=keys.intersection(foreground)
  assert keys and all(len(b)==4 and tuple(sorted(b))==b and max(x.bit_count()for x in b)==bind['height']for b in keys)and not(keys&seen);seen.update(keys);units.append(dict(unit=t,originals=sorted(keys)))
 ks=sorted(seen);octets=(json.dumps(ks,sort_keys=True,separators=(',',':'))+'\n').encode()
 if not a.only:assert len(ks)==bind['count']and H(octets)==bind['keys_sha256']
 a.output.write_text(json.dumps(dict(height=bind['height'],originals=ks,units=units),sort_keys=True,separators=(',',':'))+'\n')
