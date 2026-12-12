"""Check the source-equivalence records without a worksheet master or a numerical replay."""
import argparse,hashlib,json,stat
from pathlib import Path
if not __debug__:raise ValueError('Do not use -O')
D=Path(__file__).resolve().parent
H=lambda b:hashlib.sha256(b).hexdigest()
K=lambda o:(json.dumps(o,sort_keys=True,separators=(',',':'))+'\n').encode()
def require(v,s):
 if not v:raise ValueError(s)
def read(d,n):
 p=d/n
 require(d.resolve()==d and p.resolve()==p and p.is_file()and not p.is_symlink(),'not an ordinary source')
 return p.read_bytes()
def orig(v,h):
 require(type(v)is list and len(v)==4 and all(type(i)is int and 0<=i<128 for i in v)and v==sorted(v)and max(i.bit_count()for i in v)==h,'misplaced original')
 return tuple(v)
def main(c):
 b=read(D,'index.json');require(H(b)=='736f69c0d7e6df722b9ca028fe5c3ded020494bd26aef319242d7f2cc6fc8afe','unexpected edition');j=json.loads(b)
 for n,h in j['records'].items():require(H(read(D,n))==h,'record changed')
 rows=[json.loads(s)for s in read(D,'price-rows.jsonl').splitlines()];o=json.loads(read(D,'operands.json'));p=o['physical_sources'];xs=o['price_bindings']
 require([r['authority_number']for r in rows]==[v['ordinal'] for v in xs]==list(range(1,58))and len(p)==len({v['reproduced_sha256']for v in p})==52,'incomplete or repeated source')
 rs=set()
 for r,x in zip(rows,xs):
  require(r['unchanged_stock_output_sha256']==p[x['exterior']-1]['reproduced_sha256']and 1<=x['exterior']<=52 and (x['additional_tape_sha256']is not None)==(r['shape']=='ordinary'),'price/physical source mismatch')
  bs=[orig(v,5)for v in r['originals']];require(bs and not rs.intersection(bs)and len(set(bs))==len(bs),'overlapping price scope');rs.update(bs)
 require(len(rs)==420 and H(K(sorted(rs)))==j['originals_sha256']and H(K(dict(originals=sorted(rs),proof_projections=1)))==j['prior_positive_output_sha256'],'exact price scope mismatch')
 gs=[orig(v,4) for v in json.loads(read(D,'separate-height-four-keys.json'))];require(len(gs)==len(set(gs))==505 and H(K(sorted(gs)))==j['separate_height_four_sha256']and not rs.intersection(gs)and H(K(sorted(set(gs)|rs)))==j['combined_disjoint_sha256'],'guarded and rotated scopes not as advertised')
 if c:
  c=c.absolute();require(set(j['stored_files'])=={p.relative_to(c).as_posix()for p in c.rglob('*')if not p.is_dir()}and all(not p.is_symlink()for p in c.rglob('*')),'unexpected component file or link')
  # Part contents are already bound by the manifest. Do not decompress or read them here.
  pk=read(c,'data/pack.json');w=read(c,'replay.py');au=read(c,'independent-audit.json');f=j['stored_files']
  for n,v in [('data/pack.json',pk),('replay.py',w),('independent-audit.json',au),('README.md',read(c,'README.md'))]:require(H(v)==f[n]['sha256'],'incorrect stored metadata')
  m=json.loads(pk);a=json.loads(au);avail=set(m['inventory'].values());require(m['sha256']==j['stored_archive_sha256']and all(f['data/'+n]=={'bytes':(c/'data'/n).stat().st_size,'sha256':h}for n,h in m['files'].items())and len(m['inventory'])==492 and all(x[1]in avail and x[0]not in avail for x in o['changed_source_contents'].values()),'changed member or part identity')
  for r,x,z in zip(rows,xs,[a['original_price_portfolio'][n]for n in sorted(a['original_price_portfolio'])],strict=True):
   require(not z['held']and z['originals']==r['originals']and z['native_price_result']==r['original_price_output_sha256']in avail and z['price_checker_sha256']==r['price_checker_sha256']in avail and z['original_source_sha256']==r['unchanged_stock_output_sha256']in avail and x['additional_tape_sha256']==z.get('original_proof_sha256'),'component contradicts recorded priced result')
  require(sorted(rs)==sorted(orig(v,5)for v in a['visible_original_books'])and set((v['physical_original_rows'],v['proposal_sha256'],v['reproduced_sha256'])for v in p)==set((v['physical_original_rows'],v['proposal_sha256'],v['reproduced_sha256'])for v in a['original_exteriors'].values()),'recorded physical output disagreement')
 print('420 previously priced height-five originals; 57 price receipts, 52 physical outputs; disjoint from 505 height-four originals. New prices: 0.')
if __name__=='__main__':
 q=argparse.ArgumentParser(description=__doc__);q.add_argument('--component',type=Path);main(q.parse_args().component)
