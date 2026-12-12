"""True original F82 offer pricing, one complete labelled source per process. All original kernels are used unchanged."""
from pathlib import Path as P
import hashlib,sys,subprocess,gzip,base64,json,tempfile,collections
H=lambda b:hashlib.sha256(b).hexdigest();J=lambda p:json.loads(p.read_bytes())
keys=[36,37,38,39,40,41,42,43,45];packs=['first-geometry','projected-early','two-more','last37']
def single(n,j):
 assert j in keys;rows=[]
 for group in packs:
  p=n/group/'manifest.json';m=J(p)
  if j not in m['completed_actual_sources']:continue
  z=[]
  for name,h in m['parts']:
   assert P(name).name==name;x=(p.parent/name).read_bytes();assert H(x)==h;z.append(base64.b64decode(x.strip(),validate=True))
  raw=gzip.decompress(b''.join(z));assert H(raw)==m['raw_sha256'];allrows=json.loads(raw);assert {r['offer'][0]for r in allrows}==set(m['completed_actual_sources'])and not rows;rows=[r for r in allrows if r['offer'][0]==j]
  del z,raw,allrows
 rows.sort(key=lambda x:x['offer']);assert len(rows)==len({tuple(x['offer'])for x in rows})>0
 raw=(json.dumps(rows,separators=(',',':'))+'\n').encode();del rows
 with tempfile.TemporaryDirectory() as t:
  k=P(t);z=base64.b64encode(gzip.compress(raw,compresslevel=1,mtime=0))+b'\n';(k/'p.b64').write_bytes(z);m={'parts':[['p.b64',H(z)]],'raw_sha256':H(raw),'completed_actual_sources':[j]};fp=k/'manifest.json';fp.write_text(json.dumps(m));del z,raw
  rec=json.loads(subprocess.check_output([sys.executable,'-ISB',n/'replay.py',fp]));assert rec['complete_global_source_ids']==[j] and rec['native_sha256']==m['raw_sha256']and not rec['whole_F_nine']and not rec['whole_worksheet'];return rec
def join(n,parts):
 assert [p['complete_global_source_ids']for p in parts]==[[j]for j in keys];subprocess.run([sys.executable,'-ISB',n/'all-nine.py','--check-packet-only'],check=True,stdout=subprocess.DEVNULL)
 totals=collections.Counter()
 for p in parts:totals.update(p['checked_counts'])
 e=J(n/'FINAL-COLD.json');assert e['whole_F_nine'] and not e['whole_worksheet']and e['complete_global_source_ids']==keys
 assert dict(totals)==e['checked_counts']and e['unsplit']==sum([p['unsplit']for p in parts],[])and e['original_price_bodies']==sum(p['original_price_bodies']for p in parts)==121
 return H((n/'FINAL-COLD.json').read_bytes())
