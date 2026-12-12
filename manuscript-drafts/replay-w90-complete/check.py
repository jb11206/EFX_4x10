"""Restore the exact portable reader and, by default, replay it."""
import argparse,base64,hashlib,io,json,subprocess,sys,tarfile,tempfile
from pathlib import Path,PurePosixPath
P=Path(__file__).resolve().parent
def demand(test,why):
 if not test: raise ValueError(why)
def work(dst,run):
 pieces=[]
 for basename,size,digest in [('W90-reader.part-0', 7600000, '332faf7ee5c0bf11e88610ea8663f267ddac1d020724d3a7e45dc25c00572dec'), ('W90-reader.part-1', 7551256, '451c59b3b45da2731738e62f2e0203a68a10cafd2fbd9b0445a990f90c6c88d4')]:
  piece=(P/basename).read_bytes();demand(len(piece)==size and hashlib.sha256(piece).hexdigest()==digest,'incorrect original archive part '+basename);pieces.append(piece)
 data=b''.join(pieces)
 demand(len(data)==15151256 and hashlib.sha256(data).hexdigest()=='8f07ddc1a5ad4676d74517cd1178249e7235b02472195c946cfe45be7f469616','incorrect portable archive')
 m={'expanded_bytes': 21269101, 'expanded_files': 929}
 dst.mkdir(); seen=set();n=0;total=0
 with tarfile.open(fileobj=io.BytesIO(data),mode='r:xz') as t:
  for z in t:
   a=PurePosixPath(z.name)
   demand(not a.is_absolute() and '..' not in a.parts and z.name not in seen and not (z.issym() or z.islnk()),'bad archive path')
   seen.add(z.name);f=dst/a
   if z.isdir():f.mkdir(parents=True,exist_ok=True);continue
   demand(z.isfile() and z.size>=0,'special archive entry');total+=z.size;n+=1;demand(total<=m['expanded_bytes'] and n<=m['expanded_files'],'expansion bound')
   f.parent.mkdir(parents=True,exist_ok=True)
   with f.open('xb')as g:g.write(t.extractfile(z).read())
 demand(total==m['expanded_bytes'] and n==m['expanded_files'],'expanded manifest mismatch')
 print('Restored authenticated W90 reader:',n,'files; the original graph and price inputs are intact.',flush=True)
 if run:subprocess.run([sys.executable,'-I','-B','-S',str(dst/'check.py')],cwd=dst,check=True)
if __name__=='__main__':
 ap=argparse.ArgumentParser();ap.add_argument('--directory',type=Path,help='new directory to keep the restored reader');ap.add_argument('--restore-only',action='store_true');o=ap.parse_args()
 if o.directory:work(o.directory.resolve(),not o.restore_only)
 elif o.restore_only:ap.error('--restore-only requires --directory PATH')
 else:
  with tempfile.TemporaryDirectory(prefix='efx-w90-')as folder:work(Path(folder)/'reader',True)
