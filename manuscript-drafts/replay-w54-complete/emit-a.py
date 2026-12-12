"""Read one pinned component reader from scratch and export only actually verified original-book tuples. Insert output taps immediately after native checks; never modify the proof or replace a check with a comparison."""
from pathlib import Path
import argparse,subprocess,tempfile,sys,json,hashlib
assert __debug__;p=argparse.ArgumentParser();p.add_argument('component',choices=['H4A','C1046','Crot','Brot','B1107','F0752','Cheight','D0817']);p.add_argument('bundle',type=Path);p.add_argument('output',type=Path);p.add_argument('--only');p.add_argument('--prepare-only',action='store_true',help='Verify all tap points without producing a positive export.');a=p.parse_args();c=a.component;P=a.bundle.resolve();J=lambda p:json.loads(p.read_bytes());H=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
spec={'H4A': {'pack_manifest': '7f1a5bd08e8ef1aae63ed9ceafe62bd91b232f5cbd9568fe747bbcc2b13ef33b', 'wrapper': '078a8c1af3ceb72db8f4036e416728b9dbb7f5ffb45f48c4fa340dace01e9242', 'field': 'fully_reproduced_actual_originals', 'n': 75}, 'C1046': {'pack_manifest': '8afdc4bd23c595386a715494006f5bf87816116e10516f5a4a47a5030288fd1e', 'wrapper': 'c20f77e35f2202c9db64fadd31573347e8eba01bd0dd3108eecc80ca4d6433d2', 'field': 'unique_originals_positively_joined', 'n': 167}, 'Crot': {'pack_manifest': '12bb95bb7f363036836ff471bf9abbf55644bf94384700defa047e749ec2aaec', 'wrapper': '62b04ab00d5b15bcd4779e42e3d1be168730b1eaab71cf5fa0318e4f07cf6c70', 'field': 'visible_original_books', 'n': 57}, 'Brot': {'pack_manifest': 'f0e0c2693ad9d62aaa848d97a691527e81bbbc57e04624671ba1a5229ca0ed09', 'wrapper': 'a8243eb839454eafcc3d4765ac330e4effc1df4708085186b08a533ef9a38716', 'field': 'distinct_canonical_books', 'n': 14}, 'B1107': {'pack_manifest': '76a42c1601dff1bc5270e99b3be8f4317d063ec14bf53f63a69c1abf2c38978e', 'wrapper': '59207cb635724969792401628a0fab632e66378b2aab41804fb2483eca106419', 'field': 'distinct_original_books', 'n': 61}, 'F0752': {'pack_manifest': 'c9cf999675b04e0ef55a4c1bfcb34d8507ee3c9082e87ea8b2d65b6cbf30a23d', 'wrapper': '3af4af6e224476a769c9ba524bae03493d2d54bca0401655d65a455b3cf57074', 'field': 'distinct_original_books', 'n': 29}, 'Cheight': {'pack_manifest': 'c487bed4cb188e0e34a5bc0cfabcf1a64f4264ba46a9813949ac66b6554dc362', 'wrapper': '6c06cf3e74b68f302201649d7db7322fb491460f95703add94156d60758d56f6', 'field': 'distinct_original_books', 'n': 26}, 'D0817': {'pack_manifest': '11cf7993bd701a49a49274c405952b3cb3d19eae4c50c3146c92ce17851c87cb', 'wrapper': 'd419acf43696772f14e240af3e5c3966f9bc27031983abe6ae55c027e17423bd', 'field': 'distinct_original_books', 'n': 24}}
info=spec[c];H4=c=='H4A';assert H(P/'data/pack.json')==info['pack_manifest'];assert H(P/'replay.py')==info['wrapper'];out=a.output.resolve();assert not out.exists()
with tempfile.TemporaryDirectory()as w:
 w=Path(w);R=w/'reader';O=w/'positives';O.mkdir();L=w/'live';L.mkdir();subprocess.run([sys.executable,'-ISB',P/'replay.py','--extract',R],check=True);mp=J(P/'data/pack.json')['inventory'];assert all(H(R/n)==h for n,h in mp.items())
 def inject(fn,anchor,insert,after=False):
  f=R/fn;s=f.read_text();assert s.count(anchor)==1,(c,fn,anchor);s=s.replace(anchor,anchor+insert if after else insert+anchor);f.write_text(s)
 def tap(anchor,stmt):
  inject('replay.py',anchor,stmt+'\n')
 # One entry is written from each scope once the original replay has passed all physical and price checks on this scope; the final export is suppressed unless the whole selected run exits zero.
 # Native stdout is kept in raw where the original checker returns a single JSON object.
 init="""\nimport json as _J,hashlib as _H\nfrom pathlib import Path as _P\ndef _emit(k,live,scope,evidence,source='native scope output'):\n assert isinstance(k,str) and _P(k).name==k\n whole=set(map(tuple,live));sel=set(map(tuple,scope));assert sel and sel<=whole\n assert all(len(b)==4 and all(type(n)is int for n in b) for b in whole)\n q=_P(OUTDIR)/(k+'.json');assert not q.exists();q.write_text(_J.dumps(dict(authority=k,paid=sorted(whole&sel),live_native_source_extent=sorted(whole),native_evidence=evidence,source=source),sort_keys=True)+'\\n')\n""".replace('OUTDIR',repr(str(O)))
 f=R/'replay.py';f.write_text(init+f.read_text());h=lambda n:repr(str(L/n))
 if c=='H4A':
  tap(' if z.only:raise SystemExit', "  _emit(k,v['native_originals'],new,v['native_stdout_sha256'])")
 elif c=='C1046':
  # The original transfer replayer captures fresh join-family.py stdout v, checks its bytes, and parses z. Observe those bytes without changing its pinned source or any premise.
  needle="  print('PASS: independent cold actual original prices/marker,'"; assert (R/'stock-check.py').read_text().count(needle)==1
  plus="  (Path("+repr(str(L)) +")/(hashlib.sha256(v).hexdigest()+'.json')).write_bytes(v)\n"
  inject('stock-bounded.py','sys.argv[0]=str(f)',"assert text.count("+repr(needle)+")==1;text=text.replace("+repr(needle)+","+repr(plus+needle)+")\n")
  tap('  seen|=new;', "  if k in jobs:_emit(k,r['new_whole_books'],new,H(o.read_bytes()))\n  else:\n   live=_P("+repr(str(L))+")/(H((S/n).read_bytes())+'.json');assert H(live.read_bytes())==H((S/n).read_bytes());_emit(k,J(live)['whole_original_books'],new,H(live.read_bytes()))")
 elif c=='Crot':
  tap('  seen|=bs;', "  _emit(k,set(map(tuple,gold['new_whole_books']))&set(rows),bs,H(p.read_bytes()))")
 elif c=='Brot':
  tap(' if not v.only:assert len(seen)==139', "  _emit(k,set(map(tuple,p['new_whole_books']))&set(rs),bs,_H.sha256((price/(k+'.json')).read_bytes()).hexdigest())")
 elif c=='B1107':
  tap(' if not v.only:assert len(seen)==142', "  _emit(k,set(map(tuple,p['new_whole_books']))&covered,bs,H((pr/(k+'.json')).read_bytes()))")
 elif c=='F0752':
  # Observe the actual native join bytes or, for the one repeated mask, parse its explicit physical four-tuple printed by the native checker *after* its exact x.stdout comparison.
  inject('check-native.py','   return q.stdout', "   if mode in ('join','one-native'):(Path("+repr(str(L))+")/(k+'.'+mode)).write_bytes(q.stdout)\n")
  tap('  seen|=bs', r"""  mode='join'if j['top']else'one-native';raw=(_P(LIVEDIR)/(k+'.'+mode)).read_bytes();assert H(raw)==log[mode]
  if j['top']:actual=json.loads(raw)[a['key']]
  else:
   import re
   mm=re.search(rb'^PASS: \((\d+),(\d+),(\d+),(\d+)\)',raw,re.M);assert mm;actual=[list(map(int,mm.groups()))]
  _emit(k,actual,bs,H(raw))""".replace('LIVEDIR',repr(str(L))))
 elif c=='Cheight':
  tap(' assert a.only or len(seen)==112',"""  if k in C:
   stage=C[k]['steps'][-1];f=O/'compound-prices'/stage['gold'];assert _H.sha256(f.read_bytes()).hexdigest()==r['price_reproduced'];rb=json.loads(f.read_bytes())['whole_original_books'];ev=r['price_reproduced']
  else:
   rb=set().union(*(set(map(tuple,x['real_book_roster'])) for x in r['native_checks']));ev=[x['reproduced_native_sha256']for x in r['native_checks']]
  _emit(k,rb,s,ev,'native checked proof input roster bound to its fresh output' if k in ('C-cone-42','C-cross-source-2')else'native scope output')""")
 elif c=='D0817':
  inject('native.py',"q=o/(k+'.positive.json')","(Path("+repr(str(L))+")/(k+'.raw')).write_bytes(raw);")
  tap(' assert a.only or len(seen)==44', "  ff=_P("+repr(str(L))+")/(k+'.raw');assert _H.sha256(ff.read_bytes()).hexdigest()==r['replayed_native_sha256'];_emit(k,json.loads(ff.read_bytes())[T[k]['source']['key']],bs,r['replayed_native_sha256'])")
 for q in R.glob('*.py'):compile(q.read_bytes(),str(q),'exec')
 if a.prepare_only:print('Prepared all observations; no positive export and no price proof.');raise SystemExit
 args=['--only',a.only] if a.only else [];subprocess.run([sys.executable,'-ISB',f,*args],cwd=R,check=True)
 rows=sorted((J(p)for p in O.glob('*.json')),key=lambda r:r['authority']);keys={r['authority']for r in rows};assert len(keys)==len(rows)and((keys=={a.only})if a.only else len(rows)==info['n'])
 seen=set()
 for row in rows:
  b=set(map(tuple,row['paid']));assert not b&seen;seen|=b
 # Compare to the prior checked projection only AFTER independently collecting the new proof witnesses.
 prior=J(P/'independent-audit.json');expected=set(map(tuple,prior[info['field']]));assert seen<=expected and(a.only or seen==expected)
 data=dict(component=c,mode='one selector'if a.only else'full fresh replay',positive_originals=sorted(seen),native_scopes=rows,reference_positive_audit_sha256=H(P/'independent-audit.json'),original_pack_manifest_sha256=info['pack_manifest']);out.parent.mkdir(parents=True,exist_ok=True);out.write_text(json.dumps(data,sort_keys=True,separators=(',',':'))+'\n');print('Wrote',len(seen),'genuine positive originals and',len(rows),'native scope receipts.')
