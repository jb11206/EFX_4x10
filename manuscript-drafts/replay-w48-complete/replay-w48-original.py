"""Extract the exact physical proof sources or replay with only Python's standard library."""
from pathlib import Path
import hashlib,tarfile,io,sys,tempfile,subprocess,argparse
D=Path(__file__).resolve().parent/'mathematics'/'full-seven-spoke'
PARTS=[['source-00.xzpart', 'd6f420ecacaa871520c4d51babc6108bbbe79e3efe716e3e2988f2b571dada27'], ['source-01.xzpart', '4d91e1253d62ee420bcfcd2d6f245406ab4be67aed563fac84cca80ec258d709'], ['source-02.xzpart', 'e7d8ea4fe84aed464f26c1883cc0263977cbf772ae4df567471401c0260e28d0'], ['source-03.xzpart', '45073a4e747cff7bca11a3722dee3b35c1a017ed48c35c49c07ae6bc90f53a85'], ['source-04.xzpart', '24bbfa7cda40df957da488a26040a26f21635b5ec3cf7ec066b54b22d5fa8fdc'], ['source-05.xzpart', '02f0199aae2b3f561746e1fadf08d5a9f3b9da6a8c67321ceea2812f6ccf3a6c'], ['source-06.xzpart', '367b515c02879a427aab7fe0ab4542c619b41f8c121d88e51b136bfdf7288505'], ['source-07.xzpart', 'c2775cdbc365f11ad10b3f1dab1db001501d6dbda68ddaea9aa735f4f5961fef'], ['source-08.xzpart', '78544ca13ee5347c95ec35cd80a9f2c6be794fbab25616b80923fa531ef29b12'], ['source-09.xzpart', 'efb3958a6c75706250031204c5ea711d51ecd342437294ba83c73d8eedb7515f'], ['source-10.xzpart', '3adc3e6a1b7af3207405c71c2b754213ab837832176a5beac4d7cc70d57d135a'], ['source-11.xzpart', '11c1c70b26c7716ebc31c62b050deace8a5a02d75acd24b020dd190d7097f894'], ['source-12.xzpart', '63d090cc65393e41a4b6cea1b7edb19325bd5e3610f9592abbd8954d82fa6072']]
if not __debug__:raise SystemExit('do not disable assertions')
a=argparse.ArgumentParser();a.add_argument('--extract',type=Path,help='extract to a new directory, without running');o=a.parse_args()
B=bytearray()
for n,h in PARTS:
 b=(D/n).read_bytes()
 if hashlib.sha256(b).hexdigest()!=h:raise ValueError('damaged piece '+n)
 B.extend(b)
if hashlib.sha256(B).hexdigest()!='3e68801ee8818e0a99452a90b19c64d3f91a8fec934f65d4a72ec09d6a18eb1a':raise ValueError('wrong assembled source')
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
