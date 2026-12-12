"""Offline W73 evidence comparison only. Never reconstructs a price, executes a source receipt or accepts a whole-worksheet result."""
from pathlib import Path
import hashlib,json,sys
D=Path(__file__).resolve().parent; H=lambda b:hashlib.sha256(b).hexdigest()
def need(v,s):
 if not v:raise ValueError(s)
def co(v):return(json.dumps(v,sort_keys=True,separators=(',',':'),allow_nan=False)+'\n').encode()
def pairs(z):
 d={}
 for k,v in z:need(k not in d,'duplicate field');d[k]=v
 return d
def j(n):return json.loads((D/n).read_bytes(),object_pairs_hook=pairs)
def run():
 m=j('FILES.json');wanted=set(m);nodes=list(D.rglob('*'));files={x.relative_to(D).as_posix():x for x in nodes if x.is_file()};need(not any(x.is_symlink()for x in nodes)and set(files)==wanted|{'FILES.json'},'unexpected, linked or missing file')
 for n,x in m.items():
  p=files[n];st=p.stat();need(st.st_nlink==1 and not st.st_mode&0o7111 and st.st_size==x['bytes'] and H(p.read_bytes())==x['sha256'],'wrong ordinary file: '+n)
 v=j('EVIDENCE.json');reg=j('registers/types.json');need([r['type']for r in reg]==list(range(1,11))and v['fresh_native_result'] is None,'ten original roles only');treg={r['type']:r for r in reg}
 for t in(5,6):
  rows=j('registers/t%d.json'%t);refs=[]
  for r in rows:
   k=r['mask'];p='roles/t%d/%d/role.json'%(t,k);need(r['receipt']=='generated/'+p and H(files[p].read_bytes())==r['sha256'],'wrong authentic role');q=j(p);out=next(x for x in v['members']if(x['type'],x['mask'])==(t,k));ss=q.get('paid_source_orbits')if(t,k)==(5,131)else q['source_orbits'];off=q['possible_offers']
   if(t,k)==(5,128):
    for pos,owner in enumerate(('D','F')):
     a=q['native_membership'][pos];n=p.rsplit('/',1)[0]+'/'+a['receipt'];need(a['owner']==owner and H(files[n].read_bytes())==a['sha256'],'wrong complementary body')
    A=j(p.rsplit('/',1)[0]+'/'+q['native_membership'][0]['receipt']);B=j(p.rsplit('/',1)[0]+'/'+q['native_membership'][1]['receipt']);a={tuple(s)for s in A['fully_paid_actual_source_offers']};b={tuple(s)for s in B['admitted_original_source_offers']}
    need((len(a),len(b),len(a|b),len(A['complete_actual_source_ids']),len(B['true_source_ids']))==(601,10,611,238,9)and q['native_membership'][1]['additional_offer_members']==B['admitted_original_source_offers'],'source union')
    for a in q['native_membership']:del a['receipt']
   need(H(co(q))==out['semantic_sha256'] and q['whole_worksheet']is False,'typed native evidence')
   if t==5:refs.append({**r,'physical_sources':ss,'possible_offers':off})
   else:refs.append({'original_author':k,'receipt':r['receipt'],'sha256':r['sha256'],'source_orbits':ss,'admissible_offers':off})
  need(len(refs)==({5:20,6:9}[t])==len({r['mask']for r in rows}),'wrong roster')
  base=j('type-fields/t%d.json'%t)['historical_mathematical_fields'];need(H(co({**base,'native_receipts':refs}))==treg[t]['native_sha256'],'custody projection of graph type')
 for r in reg:
  n=r['type']
  if n not in(5,6):
   p='recorded-types/t%d.json'%n;need(H(files[p].read_bytes())==r['native_sha256']and j(p)[r['whole_flag']]is True,'old native proof scope')
 ll=j('support/131-four-hashes.json')['sha256'];x=j('support/131-lower.json');y=j('support/131-upper.json');need(H(files['support/131-lower.json'].read_bytes())==ll[2]and H(files['support/131-upper.json'].read_bytes())==ll[3] and x['completed_actual_source_ids']==list(range(111))and y['completed_actual_source_ids']==list(range(111,174)),'original split')
 q=j('roles/t5/131/role.json')['genuinely_priced_source_positions'];need(len(q)==174 and all(all((a[2]=='E'if i>=111 else a[2]in('A','D'))for a in ops)for i,b,ops in q),'physical price-source identity')
 q=j('support/135-four-offers.json');need(q['whole_T5']is False and {(x['source_index'],*x['original_offer'])for x in q['checked']}=={(16,1,10),(16,2,10),(19,1,10),(19,2,10)},'supplement not substitution')
 need(j('support/t10-selector.json')=={'representative':1,'height':8},'different T10')
 print('Matched 29 original row scopes and the ten graph-type identities. Eight graph-type records are unchanged; two were compared in their new documentary form. No price replay or new worksheet verdict.')
if __name__=='__main__':
 if sys.argv[1:]!=['compare']:raise SystemExit('usage: python3 -IBS verify.py compare')
 run()
