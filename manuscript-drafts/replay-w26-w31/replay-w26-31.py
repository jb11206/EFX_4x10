"""Extract the exact physical proof sources or replay with only Python's standard library."""
from pathlib import Path
import hashlib,tarfile,io,sys,tempfile,subprocess,argparse
D=Path(__file__).resolve().parent/'mathematics'/'five-spoke-star'
PARTS=[['source-00.xzpart', 'a10abe849ee403c80c26d07006a6fec90d2537bcd1dbfc7267c440ad42c1cd8a'], ['source-01.xzpart', '055384adab69930629deb936a890cdbe71134a7053da1e1ab907a737aef81894'], ['source-02.xzpart', '59d1be80a13deb07c311e707085f3f2a911bfe0d050181e690973ee5ba8eca34'], ['source-03.xzpart', '22d401e75c3511e27152b572f009c4593be59c606df397261eae1c23b0f58be2'], ['source-04.xzpart', 'fc113c3e90a0ed0d6e4b1ceb9b02bcd22345f0bac2171dcc7cb1ba9282c6d00c'], ['source-05.xzpart', '6e067295ebcb1753968b3910affcfc21792a97646cfab41efb5a2237c3603aaf'], ['source-06.xzpart', '12442324c212418208b5fd35299e22782b5d94212f8c9142b565ae5b9940eec3'], ['source-07.xzpart', '073f84d8134fc5de2b5b92647345922731ad7d80e8fe5276326dac971395cf73']]
if not __debug__:raise SystemExit('do not disable assertions')
a=argparse.ArgumentParser();a.add_argument('--extract',type=Path,help='extract to a new directory, without running');o=a.parse_args()
B=bytearray()
for n,h in PARTS:
 b=(D/n).read_bytes()
 if hashlib.sha256(b).hexdigest()!=h:raise ValueError('damaged piece '+n)
 B.extend(b)
if hashlib.sha256(B).hexdigest()!='c870440fb42fcb464aa43b41147f134216919084c6ff66d339671bfb22b0c9a0':raise ValueError('wrong assembled source')
with tempfile.TemporaryDirectory() as tmp:
 target=Path(tmp) if o.extract is None else o.extract
 if o.extract is not None:target.mkdir(parents=True,exist_ok=False)
 seen=set()
 with tarfile.open(fileobj=io.BytesIO(B),mode='r:xz') as f:
  for m in f:
   p=Path(m.name)
   if not m.isfile() or p.is_absolute() or '..' in p.parts or p in seen:raise ValueError('unsafe archive member')
   seen.add(p); dest=target/p;dest.parent.mkdir(parents=True,exist_ok=True);dest.write_bytes(f.extractfile(m).read())
 if o.extract is None:subprocess.run([sys.executable,'-I','-S','-B',str(target/'replay.py')],cwd=target,check=True)
 else:print('Extracted',len(seen),'authenticated proof files:',target)
