"""Extract the exact physical proof sources or replay with only Python's standard library."""
from pathlib import Path
import hashlib,tarfile,io,sys,tempfile,subprocess,argparse
D=Path(__file__).resolve().parent/'mathematics'/'six-spoke-original'
PARTS=[['source-00.xzpart', 'a2b3beba243b3c06dfaa2816d82d9a639a6e4a3261affbfdcab029f39d9aa606'], ['source-01.xzpart', '4a67c6528912897999b3df1fc6bc5e6dd4ad74a1c38b90e0ee26eb9a9455ccba'], ['source-02.xzpart', '0ffbbab4a8645a44d3e834afdeeb0f6a00c7410bff43302ba075ec0e5a3c3160'], ['source-03.xzpart', '274681d95c0f49135a3dd7d0390fea3ff51bd40ac61879ba6a43e4c18d9b7788'], ['source-04.xzpart', '2d64aa5fdca260d6321ae2b60980289ee3351837a4ab21433f8c5a8f75b31a20'], ['source-05.xzpart', '5a01511adc22ca6cb44552ee5de8b3535127c3938c55578ddae9536166ca6155'], ['source-06.xzpart', 'bb9878f9f9a7bdc07b2b01ec280b6badad1eac2b02dffdb3bd616dc0f22ecb4a'], ['source-07.xzpart', 'e5317c52ab41c4f9621a0363560b06d6d6c80fe741eb1352c4c31dad95ccfec4'], ['source-08.xzpart', '502ce1755ec5c51e548a9f744108c2f4fd55b6e61fa178bf341256eab27b5de5'], ['source-09.xzpart', '230a0576b8cabaafa7ec2fbde85e57eace12c3eab180ebef6943f46a0845a3c4'], ['source-10.xzpart', '4320869cc2a277b11a5eef6c1c1c550713c4e172f6cd75cc2dea61c5ce5fd529'], ['source-11.xzpart', 'a56c13e87a42d906aa926af3ba166b62e82ee2af02fb2e0e2f6d6ffc55fa2b33'], ['source-12.xzpart', '1719673a0bb164708d00323126c40d0e52a82a4167f8286fb9c8a5b392be9491'], ['source-13.xzpart', '36728295a55a07dc56391ea0dd58227004c4fadc49b11956273e0a561f695fcc'], ['source-14.xzpart', '85aafc8f295c12f02f2d915c210a0a024d843c29d2323f2c500c2931505c0f5a'], ['source-15.xzpart', '3e6d87eb9d5b093a2a25b89645dea92304a0762697174ed30a0ecaf8ea4706b5'], ['source-16.xzpart', '16ffc7119cbda413b1d1d2d7fb6348c94b171e099b1ab4592a6da24b962b39ce'], ['source-17.xzpart', '9335ee1d651f4266f7152141a07c718eb7ef2f61d7701dfdcefc8681897099f0'], ['source-18.xzpart', 'c027fddc372c0e183af7be1f45198fb11411ef8fbe13af86d980aec3c2c98847'], ['source-19.xzpart', '5198fea24539a4749480cc9c4880df1fd78428f499ab8efbae4e5dc01ffe3f28'], ['source-20.xzpart', '8eb4f83caaf316d2074bba71a18542ab209a91912cc76ceb545956d068f4e313'], ['source-21.xzpart', 'd551636787d56e05e3341622dd6e0b14da55545d82db8253ef2e26d99693a6b3'], ['source-22.xzpart', '8cc09e7a392a017ded52eb09b302bc19d5cd30a1033785feee219acad127b638'], ['source-23.xzpart', '8e39f9195a0119cd5e076ca240d37d3a7f1e8f67472f198487b8644e395a2d33'], ['source-24.xzpart', '8fda56733a2b454419501be75da3cbe9c7c3d847615b779bdf860b1a72a121d3'], ['source-25.xzpart', 'f442b5bec65e6269d43dfade8f8f8d731423d9ebb5459bea764d0b622da98ac5'], ['source-26.xzpart', '51ca59f40513838394408b46bc8760e6eb3241c8a5c1ed6e6b9954fbadadd9a1'], ['source-27.xzpart', 'a945c75e8ca93a9b50eded84a5680f04f4edc31b8f81e8a817fc558766542b48'], ['source-28.xzpart', 'bbcda8d72b25afc9c2d23606bd8a35f8cb8842b86bb2f09d7681eb6d13a7d6f8'], ['source-29.xzpart', '5b56098987eb3f0e96bedbf90e070a62fb807b8dbfc838bcfaf15af962642a7d'], ['source-30.xzpart', 'a4b7d9855f069c9d3bea95f14032d337dbdeac83cd326ef38aac84f1132fd99f'], ['source-31.xzpart', '6253966c1120c6f1cf1c4ca5be319c097a80a024a47ed852e09bd38572d5f582'], ['source-32.xzpart', '46a78e95d2b5c835f450622915f30d6955e258ccf609fc7d81d0f736f60ef671']]
if not __debug__:raise SystemExit('do not disable assertions')
a=argparse.ArgumentParser();a.add_argument('--extract',type=Path,help='extract to a new directory, without running');a.add_argument('--w48-reader',type=Path,help='override the path of the exact original W48 companion runner');o=a.parse_args()
B=bytearray()
for n,h in PARTS:
 b=(D/n).read_bytes()
 if hashlib.sha256(b).hexdigest()!=h:raise ValueError('damaged piece '+n)
 B.extend(b)
if hashlib.sha256(B).hexdigest()!='3eb7c3c4aa4c3dfdf9ffc48659b5994e28d9d83cd837e787f7e72eac070a46d9':raise ValueError('wrong assembled source')
with tempfile.TemporaryDirectory() as tmp:
 target=Path(tmp) if o.extract is None else o.extract
 if o.extract is not None:target.mkdir(parents=True,exist_ok=False)
 seen=set()
 with tarfile.open(fileobj=io.BytesIO(B),mode='r:xz') as f:
  for m in f:
   p=Path(m.name)
   if not m.isfile() or p.is_absolute() or '..' in p.parts or p in seen:raise ValueError('unsafe archive member')
   seen.add(p); dest=target/p;dest.parent.mkdir(parents=True,exist_ok=True);dest.write_bytes(f.extractfile(m).read())
 if o.extract is None:
  w=o.w48_reader or Path(__file__).resolve().parent.parent/'replay-w48-complete'/'replay-w48-original.py'
  if not w.is_file() or hashlib.sha256(w.read_bytes()).hexdigest()!='dcc7191b9221f00db50d3888a0d94f3592af797bf48fce5e416011188b1d2e7d':raise ValueError('supply the exact W48 release reader via --w48-reader (all its data pieces alongside it)')
  w=w.resolve();res=subprocess.run([sys.executable,'-I','-S','-B',str(w)],cwd=w.parent,check=True,capture_output=True,text=True)
  last=res.stdout.splitlines()[-1];assert last=='WHOLE SEVEN PURE STAR 156 79354 102258 142022';print('W38 first original successor:',last,flush=True)
  subprocess.run([sys.executable,'-I','-S','-B',str(Path(__file__).resolve().parent/'bounded-coordinator.py'),str(target/'replay.py')],cwd=target,check=True)
 else:print('Extracted',len(seen),'authenticated proof files:',target)
