"""Replay one original funded-pair worksheet from its local reader. No network, cache, Python dependencies or solver."""
from pathlib import Path
from itertools import combinations
import argparse,hashlib,lzma,json,tempfile,subprocess,os,sys,tarfile,io,shutil
from collections import Counter
if not __debug__:raise SystemExit('Do not disable assertions.')
D=Path(__file__).resolve().parent;H=lambda b:hashlib.sha256(b).hexdigest()
WORK=40
original={'G05': 'ba510594ee17c6361c2a2b0abc84c61566300ec97fac8d2d02ef3059500f128a', 'G17': '037c1464803bb9d7cc3ab0fc76ed1f76300cea47c75af135ab0f3598e014c014', 'G20': 'f684df225d5861e66d7f42129efcba9975de61c95279c74a57b5f0d098e3732f', 'G37': 'b464dd54fa0ccad04d866af250968536ff9715d9cf3d111e4ce2fc9a688df17f', 'G38': '3535504c10e11ce884426b1c2584d4920deb1cdd8641faf1791835e4a7d8beba', 'G39': '036f100930e0e1c86908bfed7ed806241c7b08d5782e973d2ccd8ac806df4ad5', 'G40': 'c93a10821acd662153b38226808fd14a9b917217c50147a864d2075cac923159', 'G50': '4bfc25c846f6d8ce91b80bf35d2582909b08d2936c9c6e4ea22c6b0d6627e38e', 'G53': '8a2a056072b1d409ca3912aceedfd326d4fc751e1e3bb5567ab44c7eac5375f9', 'G56': '95e80be01db9fc30436b5574c3e8d2c0217441b8bcf57ac8bf789d13042c4d7b'} 
def atlas(t):
 t.mkdir(); env={'LC_ALL':'C','PATH':os.defpath}
 p=subprocess.run([sys.executable,'-I','-B','-S',str(D/'census.py')],cwd=t,capture_output=True,env=env,check=True)
 assert p.stdout==(D/'six-census.audit').read_bytes()
 assert H((t/'ledger.json').read_bytes())=='cf3d789ff5da0964d560459a68523e26cfada737791514b3ee4f5248c06ccfda'
 q=subprocess.run([sys.executable,'-I','-B','-S',str(D/'check-structure.py'),str(D/'six-census.audit')],cwd=t,capture_output=True,env=env,check=True)
 assert q.stdout.decode().splitlines()[-1]=='PASS: 11 cover descriptions give exactly 10 graph types; exact keys agree with the 63-row census.'
 assert {l.split()[1] for l in q.stdout.decode().splitlines() if l.startswith('CENSUS ')}==set(original)
 print(q.stdout.decode().strip(),flush=True)
def reconstitute(tmp):
 S=D/'data';man=json.loads((S/'manifest.json').read_text());assert H((S/'layout.xz').read_bytes())==man['layout']
 m=json.loads(lzma.decompress((S/'layout.xz').read_bytes()));assert {k:v[1]for k,v in m['roots'].items()}==original
 with (tmp/'compressed').open('wb')as out:
  hh=hashlib.sha256()
  for name,dig,size in man['parts']:
   b=(S/name).read_bytes();assert len(b)==size and H(b)==dig;hh.update(b);out.write(b)
  assert hh.hexdigest()==man['whole']
 with lzma.open(tmp/'compressed','rb')as src,(tmp/'pool').open('wb')as dest:shutil.copyfileobj(src,dest,1024*1024)
 f=(tmp/'pool').open('rb');pos={}
 for h,n in m['blocks']:
  j=f.tell();b=f.read(n);assert len(b)==n and H(b)==h;pos[h]=(j,n)
 assert not f.read(1)
 def material(h):
  if h in pos:j,n=pos[h];f.seek(j);return f.read(n)
  z=m['recipes'][h]
  if z[0]=='t':v=b''.join(material(i)for i in z[1])
  elif z[0]=='g':v=subprocess.run(['gzip','-n','-'+str(z[1]),'-c'],input=material(z[2]),capture_output=True,check=True).stdout
  elif z[0]=='z':
   import zlib
   v=zlib.compress(material(z[2]),z[1])
  else:raise ValueError('bad reconstitution opcode')
  assert H(v)==h;return v
 for k,(name,h)in m['roots'].items():
  p=tmp/name;p.write_bytes(material(h));assert H(p.read_bytes())==original[k];print('Restored mathematical record',k,h,flush=True);yield k,p
 f.close()
def main():
 a=argparse.ArgumentParser();a.add_argument('--extract',type=Path,help='restore every original archive byte-for-byte to a new directory without running it');o=a.parse_args()
 if o.extract:o.extract.mkdir(parents=True,exist_ok=False)
 with tempfile.TemporaryDirectory()as temp:
  tmp=Path(temp);atlas(tmp/'atlas')
  for k,p in reconstitute(tmp):
   if o.extract:shutil.copyfile(p,o.extract/p.name);continue
   out=tmp/('root-'+k);out.mkdir()
   with tarfile.open(p)as t:
    for f in t:
     n=Path(f.name);assert not n.is_absolute() and '..'not in n.parts and (f.isdir()or f.isfile())
    t.extractall(out,filter='data')
   root=next(q for q in out.iterdir()if q.is_dir());scratch=tmp/('temp-'+k);scratch.mkdir()
   env={'PATH':os.defpath,'TMPDIR':str(scratch),'TAR_OPTIONS':'--no-same-owner','LC_ALL':'C','PYTHONDONTWRITEBYTECODE':'1'}
   subprocess.run(['sha256sum','-c','--quiet','SHA256SUMS'],cwd=root,env=env,check=True)
   argv=['bash','replay.sh']if(root/'replay.sh').exists()else [sys.executable,'-B','replay-all.py']+(['510']if k=='G28'else[])
   log=tmp/(k+'.log')
   with log.open('wb')as f:subprocess.run(argv,cwd=root,env=env,stdout=f,check=True)
   if argv[0]!='bash':assert log.read_bytes()==(root/'replay.audit').read_bytes()
   if k in receipts:assert H(log.read_bytes())==receipts[k],(k,H(log.read_bytes()))
   print(k,log.read_bytes().decode().strip().splitlines()[-1],flush=True)
   if k=='G50':subprocess.run([sys.executable,'-I','-B','-S',str(D/'negative.py'),str(root)],env=env,check=True)
 if not o.extract:print('PASS original W'+str(WORK)+'; exact connected and disconnected keys and all genuine original-source/price joins.',flush=True)
receipts={}  # Original stage checks and nested manifests remain mandatory.
if __name__=='__main__':main()
