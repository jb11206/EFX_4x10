"""Run the same proof components in fresh, bounded parallel shards and join exactly the outputs of those successful subprocesses. Never resumes from or imports a stored verdict."""
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor,as_completed
import argparse,sys,json,hashlib,subprocess,runpy
D=Path(__file__).resolve().parent;H=lambda z:hashlib.sha256(z).hexdigest();J=lambda f:json.loads(f.read_bytes());K=lambda z:(json.dumps(z,sort_keys=True,separators=(',',':'))+'\n').encode()
if not __debug__ or sys.version_info<(3,12):raise SystemExit('Python 3.12+ without -O is required')
a=argparse.ArgumentParser(description=__doc__);a.add_argument('output',type=Path);a.add_argument('--jobs',type=int,default=2,choices=range(1,9));a.add_argument('--only',action='append',default=[]);a=a.parse_args();O=a.output.resolve();cfg=J(D/'component-index.json')
assert not O.exists()and not O.is_relative_to(D)and not D.is_relative_to(O);assert all(not O.is_relative_to(D.parent/v['sibling'])for v in cfg['mounts'].values());O.mkdir(parents=True);groups=[g['id']for g in cfg['components']];assert len(groups)==len(set(groups)) and set(a.only)<=set(groups);select=[q for q in groups if not a.only or q in a.only];assert select
base=[sys.executable,'-ISB',str(D/'replay-w54.py')];args=[t for q in select for t in ('--only',q)]if a.only else []
with (O/'inventory.log').open('xb')as f:subprocess.run([*base,'--check-inputs',*args,str(O/'inventory')],stdout=f,stderr=subprocess.STDOUT,check=True)
s=O/'shards';s.mkdir()
def check(label):
 dest=s/label
 with (s/(label+'.log')).open('xb')as log:subprocess.run([*base,'--only',label,str(dest)],stdout=log,stderr=subprocess.STDOUT,check=True)
 j=J(dest/'summary.json');z=J(dest/'verified-originals.json');assert j['separately_verified_components']==1 and j['provenance_sha256']==H(K(z));assert all(l==[label]for b,l in z)
 ks=set(map(tuple,J(dest/'positive'/(label+'.json'))['originals']));assert ks==set(tuple(b)for b,l in z)and len(ks)==len(z)==j['verified_originals']and j['whole_key_sha256']==H(K(sorted(ks)));return label,ks
proven={};completed=set()
with ThreadPoolExecutor(max_workers=a.jobs)as e:
 ff=[e.submit(check,l)for l in select]
 for future in as_completed(ff):
  l,ks=future.result();assert l not in completed;completed.add(l)
  for b in ks:proven.setdefault(b,set()).add(l)
  print(l,len(ks),'originals;',len(proven),'in union',flush=True)
assert completed==set(select);d=runpy.run_path(str(D/'domain54.py'));domain=set.union(*d['R'].values(),*d['X'].values());assert len(domain)==65384 and H(K(sorted(domain)))=='f4376a61cc6c3b5cd45fb752bc2b22a845b33c8aa4004294cc247545a49a7db6'and set(proven)<=domain
if not a.only:assert set(proven)==domain
ledger=[[list(b),sorted(l)]for b,l in sorted(proven.items())];(O/'verified-originals.json').write_bytes(K(ledger));j=dict(separately_verified_components=len(completed),full_worksheet_original_prices=(set(proven)==domain),verified_originals=len(proven),by_height={str(h):sum(max(map(int.bit_count,b))==h for b in proven)for h in range(2,8)},whole_key_sha256=H(K(sorted(proven))),provenance_sha256=H(K(ledger)),end_to_end_lean=False);(O/'summary.json').write_bytes(K(j));print(json.dumps(j,sort_keys=True))
