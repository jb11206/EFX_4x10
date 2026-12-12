"""Accelerate five expensive historical RUP searches: each hint is checked by the original, unmodified Python verifier. Candidate hints themselves are not trusted."""
from pathlib import Path
import sys,subprocess,json,tempfile,lzma,hashlib,argparse
assert __debug__;D=Path(__file__).resolve().parent;I=D/'checked-rup';H=lambda p:hashlib.sha256(p.read_bytes()).hexdigest();J=lambda p:json.loads(p.read_bytes());assert H(I/'index.json')=='feecfaa14352b55b1355a5c5bc2c63e75e6da8d6050d18d1860ee7c2ad4c5789';idx=J(I/'index.json');arg=argparse.ArgumentParser();arg.add_argument('--only',choices=sorted(idx));arg.add_argument('--controls',action='store_true');a=arg.parse_args();assert not(a.only and a.controls)
with tempfile.TemporaryDirectory()as t:
 t=Path(t);R=t/'reader';subprocess.run([sys.executable,'-ISB',D/'replay.py','--extract',R],check=True);subprocess.run([sys.executable,'-ISB',R/'inlet.py'],cwd=R,check=True)
 s=J(R/'solo.json');T=J(R/'targets.json');seen=set()
 if a.controls:
  import gzip,base64
  k='C-h5-direct-shared-8-30-41-43';j=s[k][0];v=idx[k][0];N=R/'native';p=I/v['compact_name'];assert H(p)==v['compressed_sha256'];h=t/'corrupt-chain.txt';h.write_bytes(lzma.decompress(p.read_bytes()));assert H(h)==v['checked_chain_sha256']
  lines=h.read_text().splitlines();ix=next(i for i,line in enumerate(lines)if len(line.split())>=3);ls=lines[ix].split();lines[ix]=' '.join([ls[0],*ls]);h.write_text('\n'.join(lines)+'\n')
  z=subprocess.run([sys.executable,'-ISB',R/'pinned-json.py',N/j['script'],N/j['files'][0],'hints',h],cwd=t,capture_output=True);e=z.stderr.decode();assert z.returncode and 'hint clause is already true' in e and 'AssertionError'in e,e[-1400:];print('Rejected in-range but false unit-propagation step in original native checker.',flush=True)
  p=N/'word-cover-0-1-42-124.integer.json.gz.b64';raw=json.loads(gzip.decompress(base64.b64decode(p.read_bytes())));i,g=next(x for x in raw['base']if x[1].count(1)==1 and x[1].count(0)==9);g[g.index(1)]=-1;bad=t/p.name;bad.write_bytes(base64.b64encode(gzip.compress(json.dumps(raw).encode(),mtime=0)))
  z=subprocess.run([sys.executable,'-ISB',R/'pinned-json.py',N/'verify-word-cover-integer.py',bad],cwd=t,capture_output=True);e=z.stderr.decode();assert z.returncode and 'tuple(G) in legal_base[i]'in e and 'AssertionError'in e,e[-1400:];print('Rejected unauthorised reversed original price premise at the actual native book-licence check.',flush=True);raise SystemExit(0)
 for k in [a.only]if a.only else sorted(idx):
  assert len(s[k])==len(idx[k]);bs=set()
  for j,v in zip(s[k],idx[k]):
   p=I/v['compact_name'];assert H(p)==v['compressed_sha256'];hint=t/'chain.txt';hint.write_bytes(lzma.decompress(p.read_bytes()));assert H(hint)==v['checked_chain_sha256'];N=R/'native';pf=N/j['files'][0];assert H(pf)==v['actual_native_price_sha256']
   z=subprocess.run([sys.executable,'-ISB',R/'pinned-json.py',N/j['script'],pf,'hints',hint],cwd=t,capture_output=True);assert not z.returncode,z.stderr.decode()[-1600:];gold=N/j['gold'];assert z.stdout==gold.read_bytes()and H(gold)==v['historical_output_sha256'];r=json.loads(z.stdout);assert r['verdict']=='PASS'and r['RUP_steps']==v['freshly_checked_non_deletion_RUP_steps'];bs|=set(map(tuple,r['books']))
  req=set(map(tuple,T[k]['keys']));assert req<=bs and not req&seen;seen|=req;print('PASS',k,len(req),'originals; every propagation independently checked',flush=True)
 print(len(seen),'distinct credited original books across this optional checked-hint path.')
