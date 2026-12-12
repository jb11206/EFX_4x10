"""Restore the exact portable reader and, by default, replay it."""
import argparse,base64,hashlib,io,json,subprocess,sys,tarfile,tempfile
from pathlib import Path,PurePosixPath
P=Path(__file__).resolve().parent
def demand(test,why):
 if not test: raise ValueError(why)
def work(dst,run):
 data=(P/'W106-reader.tar.xz').read_bytes()
 demand(len(data)==12397160 and hashlib.sha256(data).hexdigest()=='9903627a83430da3d91f7475f7a14097ea786dc6f8f5939b8f0e4fce5e6bb515','incorrect portable archive')
 m={'expanded_bytes': 15371358, 'expanded_files': 503}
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
 print('Restored authenticated W106 reader:',n,'files; the original physical and price inputs are intact.',flush=True)
 if run:subprocess.run([sys.executable,'-I','-B','-S',str(dst/'check.py')],cwd=dst,check=True)
if __name__=='__main__':
 ap=argparse.ArgumentParser();ap.add_argument('--directory',type=Path,help='new directory to keep the restored reader');ap.add_argument('--restore-only',action='store_true');o=ap.parse_args()
 if o.directory:work(o.directory.resolve(),not o.restore_only)
 elif o.restore_only:ap.error('--restore-only requires --directory PATH')
 else:
  with tempfile.TemporaryDirectory(prefix='efx-w106-')as folder:work(Path(folder)/'reader',True)
