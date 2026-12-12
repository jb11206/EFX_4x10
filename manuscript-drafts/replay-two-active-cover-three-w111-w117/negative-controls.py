import tempfile,pathlib,sys,subprocess,runpy,json,tarfile,io,gzip
import hashlib
P=pathlib.Path
archive=P(__file__).resolve().with_name('W111-W117-original-reader.tar.xz')
if hashlib.sha256(archive.read_bytes()).hexdigest()!='df096449387e70be5312f881d9ead4d2c1425426bcd2312e8ed2e30f88d9859d':raise ValueError('archive hash mismatch')
context=tempfile.TemporaryDirectory();R=P(context.name)
with tarfile.open(archive,'r:xz') as f:f.extractall(R,filter='data')
def rejects(cmd,d,needle):
 o=subprocess.run([sys.executable,'-ISB',*cmd],cwd=d,stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
 if o.returncode==0 or needle not in o.stdout:raise SystemExit('did not reject expected guard: '+str((cmd,o.returncode,o.stdout[-400:])))
with tempfile.TemporaryDirectory() as tmp:
 d=P(tmp).resolve()
 checks=runpy.run_path(str(R/'replay.py'))
 # Change the first genuine B source slot in the literal two-word final; keep both support books.
 f=R/'W117';ar,=f.glob('*.tgz');w=d/'117';checks['unpack'](ar,w)
 p=w/'survivors_extended.json';a=json.loads(p.read_bytes());a[0]['sourceB'].pop();p.write_text(json.dumps(a))
 rejects(['verify_final_words.py'],w,b'AssertionError')
 print('PASS W117: removing one of two B-source slots while preserving both final signed books was rejected by the source-to-word check.')
 # Change the real B subslot on 5583, preserve all twelve keys.
 xs=json.loads(gzip.decompress((R/'W111-terminal/pro111-original-cold-fixed-point.json.gz').read_bytes()))
 u=next(r for r in xs if r[0]==5583);u[4][1]=u[4][0]
 try:runpy.run_path(str(R/'guards5583.py'))['check'](xs)
 except ValueError as e:
  if str(e)!='5583 original guard':raise
 else:raise ValueError('bad original 5583 not rejected')
 print('PASS W111: duplicating one B-source slot in place of a different slot in 5583 (unchanged support and record counts) failed the actual-label check.')
 # W111 terminal dispatch matches regenerated sections to atlas; mutate an oriented 5738 slot without changing group cardinality.
 a=next(r for r in xs if r[0]==5738);a[4][1]=a[4][0]
 z=d/'5738';checks['unpack'](R/'W111-terminal/PRO111-5738-5926-ORIGINAL-HAND.tgz',z)
 g=json.loads((z/'pro111-5738-5926-actual-projections.json').read_bytes())
 try:checks['need'](g==[r for r in xs if r[0] in (5738,5926)],'original physical records and both source orientations')
 except ValueError as e:
  if 'original physical records and both source orientations'!=str(e):raise
 else:raise ValueError('5738 join did not reject mutation')
 print('PASS W111: count-preserving substitution of one genuine B-source entry on 5738 failed the original signed atlas to terminal merge.')
 # Independent unchanged common guards.
 o=R/'common/original-clique';cap=R/'common/cap';capdir=d/'cap';checks['unpack'](cap/'row-cap-hand.tar.xz',capdir);hand=capdir/'mathematics/row-cap'
 for mode in ('swap-role','reuse-common'):
  rejects([str(o/'check_admission.py'),str(o/'original-k4-105-exact.tar.xz'),'--mutation',mode],d,b'physical scope mismatch: common' if mode=='swap-role' else b'remote terminal is not a disjoint funded physical stock')
 a=d/'con';a.mkdir()
 with tarfile.open(cap/'individual-cap-ten-replay.tgz') as t,tarfile.open(cap/'single-k4-five-exact.tar.xz') as t1:
  for sel,h in json.loads((hand/'constructors.json').read_bytes()).items():
   k,n=sel.split('/',1)
   if k=='first':b=checks['member'](t1,n)
   else:
    with tarfile.open(fileobj=io.BytesIO(checks['member'](t,'efx-root-cap-ten-package/evidence/'+k+'.tar.xz')),mode='r:xz') as w:b=checks['member'](w,n)
   assert checks['sha'](b)==h
   f=a/sel;f.parent.mkdir(parents=True,exist_ok=True);f.write_bytes(b)
 for mode in ('wrong-keeper','lost-hole','paid-split'):
  rejects([str(hand/'check_admission.py'),str(a),'--mutation',mode],d,b'AssertionError')
 print('PASS shared original physical admissions: swap-role, reuse-common, wrong-keeper, lost-hole and paid-split were all rejected.')

context.cleanup()
