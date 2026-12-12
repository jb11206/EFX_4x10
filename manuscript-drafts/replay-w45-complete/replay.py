"""Replay one original funded-pair worksheet from its local reader. No network, cache, Python dependencies or solver."""
from pathlib import Path
from itertools import combinations
import argparse,hashlib,lzma,json,tempfile,subprocess,os,sys,tarfile,io,shutil
from collections import Counter
if not __debug__:raise SystemExit('Do not disable assertions.')
D=Path(__file__).resolve().parent;H=lambda b:hashlib.sha256(b).hexdigest()
WORK=45
original={'G01': '3afefaef12b015ec7ee929e750dfa47371021b9f429f68b75e6215d0bc6ca3df', 'G02': '477a1d8847511650911ea21f901e2a54ce0589a56477a36a8e01e70e811f32e9', 'G03': 'a33a1a92b0dd1bc2a21cf7ea2a7c14115f63aeaeb2a297b098e7e5805ab40ba2', 'G04': '8528321c1312062bfcbaa096f2976556ec295c52278a275cdb830738d64fa923', 'G07': 'd190ded944c45e06d7163cc0d76de6a2335b0fedbdafc0ce4f25d369247c6dbb', 'G10': 'f0668774896a4aa7b7234c538825208f86d1a4d1269ceb496894f1604ea4c738', 'G12': 'd0da990b6a8cc83ff3a8072b010287a01a89dcbd085ffd08073ec5740360a6b0', 'G13': 'e3e1c1a344ce3a426c939fe9d45bb5a4736940773af315533480d93d602f762b', 'G15': '542e3197fa8c908ee753ce63764d607eafd9a33b70941a56d6838ac77140bf4d', 'G26': '69c5dd623fcf4fc3bc235daa7b9109e1c2ec93dd4e41522e10d82227701c7646', 'G28': '00a5220d6f3a9d9542a11fa7b73a7990b8d81f10cc101165f6e76f388e3ae6e1', 'G30': '75489a3022a57c810a7d819c39e2a4ec185c1c8e2329f3f2b0f784fe2109f7dd'}
def atlas(target):
 target.mkdir();r=subprocess.run([sys.executable,'-I','-S','-B',str(D/'census.py')],cwd=target,capture_output=True,check=True)
 assert r.stdout==(D/'census.audit').read_bytes();p=target/'ledger.json';assert H(p.read_bytes())=='cf3d789ff5da0964d560459a68523e26cfada737791514b3ee4f5248c06ccfda';allgraphs=json.loads(p.read_bytes());assert len(allgraphs)==63
 expected={44:{'G06':20508,'G18':4914,'G21':10707},45:{'G01':6704,'G02':669,'G03':2201,'G04':4228,'G07':5,'G10':26,'G12':48,'G13':126,'G15':573,'G26':10,'G28':20,'G30':69}}[WORK]
 real={};forced=[];k={44:2,45:3}[WORK]
 for z in allgraphs:
  E={tuple(x)for x in z['edges']};assert len(E)==6;assert all(0<=a<b<9 for a,b in E)
  if not any({(a,b),(b,c),(a,c)}<=E for a,b,c in combinations(range(9),3)):continue
  cover=next(t for t in range(10)if any(all(a in s or b in s for a,b in E)for s in combinations(range(9),t)))
  if cover!=k:continue
  if z['reason']=='universal-rainbow':
   def conflict(p,q):
    (a,b),(c,d)=p,q
    if len({a,b,c,d})!=4:return False
    return any(not any(tuple(sorted(v))in E for v in alt)for alt in (((a,c),(b,d)),((a,d),(b,c))))
   assert any(all(conflict(p,q)for p,q in combinations(Q,2))for Q in combinations(E,3));forced.append(z['tag'])
  else:
   assert z['reason']=='open';real[z['tag']]=len(z['orbits'])
 assert real==expected and sorted(forced)==([]if WORK==44 else ['G14','G24']) and set(original)==set(real)
 print('Actual 63-graph census: triangle/cover',k,'matched survivors',real,'universals',forced,'; no-distinct-sponsor exit proven separately.',flush=True)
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
  p=tmp/name;p.write_bytes(material(h));assert H(p.read_bytes())==original[k];print('Restored full original',k,h,flush=True);yield k,p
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
   if k==('G06'if WORK==44 else 'G07'):subprocess.run([sys.executable,'-I','-B','-S',str(D/'negative.py'),str(root)],env=env,check=True)
 if not o.extract:print('PASS original W'+str(WORK)+'; exact connected and disconnected keys and all genuine original-source/price joins.',flush=True)
receipts={}
if __name__=='__main__':main()
