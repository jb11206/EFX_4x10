"""Deterministic mathematical projection of four fixed original documents; no file or network operations."""
import hashlib,json
FORMAT='w73-archival-scientific-projection/v1'
RAW={'type-5':'89c2f2e465d026d6b901959eb9dc312a747d04eb0f0cdb6ed108c65307e8f6e0','type-6':'5041f7b1acdc77ac49d7368eded2518787382ce31151114993356b0b79e0dd7e','mask-128':'63deba86ed80699a581bed56e21c517894053e9d084df27208b7e3b5ba42447b','whole':'28b5632f75c116795646d41fd0eb38941cbfef927cbef2924027a93a46d6623f'}
def bad(v,s):
 if not v:raise ValueError(s)
def H(b):return hashlib.sha256(b).hexdigest()
def canon(x):return(json.dumps(x,sort_keys=True,separators=(',',':'),allow_nan=False)+'\n').encode()
def pairs(items):
 d={}
 for k,v in items:bad(k not in d,'duplicate key');d[k]=v
 return d
def parse(b):return json.loads(b.decode('utf8'),object_pairs_hook=pairs,parse_constant=lambda _:(_ for _ in ()).throw(ValueError('non-finite JSON')))
def readdress(row,oldkeys,address):
 bad(set(row)==set(oldkeys) and 'comparison_evidence'not in row,'wrong historical reference fields')
 for k in ('commit','mirror','path','pin','receipt','relative_from_worksheet'):
  if k in row:
   v=row.pop(k);bad(type(v)is str and v,'invalid old custody locator')
 row['comparison_evidence']=address
def transform(k,b):
 bad(k in RAW and H(b)==RAW[k],'not the fixed genuine original '+str(k));o=parse(b)
 if k in ('type-5','type-6'):
  t=5 if k=='type-5'else 6;rr=o['native_receipts'];bad(len(rr)==(20 if t==5 else 9),'original mask set')
  for row in rr:
   keys=('commit','mask','mirror','path','physical_sources','possible_offers','sha256') if t==5 else ('admissible_offers','original_author','pin','receipt','sha256','source_orbits')
   m=row['mask'if t==5 else 'original_author'];readdress(row,keys,{'kind':'payer-mask','type':t,'mask':m})
 elif k=='mask-128':
  rows=o['native_membership'];bad([z['owner']for z in rows]==['D','F'],'original partial/complement order')
  for pos,row in enumerate(rows):
   typ=('prior-price-supplier','complementary-price-supplier')[pos];keys=('commit','owner','prior_whole_sources','receipt','remaining_partial_members','sha256')if pos==0 else ('additional_offer_members','commit','owner','receipt','sha256')
   readdress(row,keys,{'kind':typ,'type':5,'mask':128})
 else:
  for item in o['types']:
   row=item['native'];bad(row['type']==item['type'],'graph/source type mismatch')
   readdress(row,('commit','native_sha256','relative_from_worksheet','type','whole_flag'),{'kind':'graph-type','type':item['type']})
 return canon({'format':FORMAT,'kind':k,'original_document_sha256':RAW[k],'quoted_original_fields':o})
