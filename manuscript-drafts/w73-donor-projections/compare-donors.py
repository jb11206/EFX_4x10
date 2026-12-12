"""Compare static records and the previously checked source identities. No price engine, verdict issuer or Git operations."""
import hashlib,os,stat,sys
from pathlib import Path
D=Path(__file__).resolve().parent
def ck(ok,s):
 if not ok:raise ValueError(s)
def H(b):return hashlib.sha256(b).hexdigest()
def read(p,h=None,n=300000):
 ck(p.resolve()==p,'noncanonical or symlinked source')
 with os.fdopen(os.open(p,os.O_RDONLY|os.O_NOFOLLOW|os.O_NONBLOCK),'rb')as f:
  s=os.fstat(f.fileno());ck(stat.S_ISREG(s.st_mode)and 0<s.st_size<=n,'not an ordinary bounded source');b=f.read(n+1);ck(len(b)==s.st_size,'truncated read')
 ck(h is None or H(b)==h,'incorrect bytes: '+p.name);return b
def util(p,h):
 # Only reviewed data-comparison code is interpreted, from these precise captured bytes. Never import workbook or donor code.
 b=read(p,h);env={'__file__':str(p),'__name__':'w73_data_comparison'};exec(compile(b,str(p),'exec'),env);return env
T=util(D/'transform.py','d6949e42ad2f5ba258283dc0514a5049c2d8279aedb5f6e4254b4bb4119de9fe');C=T['canon'];J=T['parse'];RAW=T['RAW']
PIN={'type-5':'cf6ff2db63375cf817fb81d27cb3039b59dd38667b128c53899516fcf53f252d','type-6':'2d325d9c54dbd2173860938bb2b6f70091bba57cb219e1329a55daf4f57f021b','mask-128':'3e4aaec7a8bb571715be155b944c1ec668768f7b0b5d1db3981a6d0b69f4f009','whole':'5fc18d1ff45da32bf584a56e258c5a8ebaed5f4a705f3bd62e316a2780395ad3'}
SCI='860a797f51affad60c775a0d3ddcbefa10d7e76d98e0bb4c173775b7c7a21541'
def annotation(row,addr):
 ck(C(row.pop('comparison_evidence',None))==C(addr),'wrong or missing evidence edge')
def join(docs,m,shelf):
 # This is a foreign-key and literal field equality check on records, not an evaluation of mathematical proofs.
 quoted={}
 for k,z in docs.items():
  ck(set(z)=={'format','kind','original_document_sha256','quoted_original_fields'}and z['format']==T['FORMAT']and z['kind']==k and z['original_document_sha256']==RAW[k],'wrong historical envelope; claims of fresh success or provenance are not accepted');quoted[k]=z['quoted_original_fields']
 ck(set(quoted)==set(RAW),'not all four projections')
 original=quoted['whole'];types=m['ten_type_routes'];data128=quoted['mask-128'];snap={};reg=J(read(shelf/'registers/types.json','ba9fbaab12abdfde21661b0e225cb1347546b017ac056973512653e165c517b8'))
 old128={}
 for ix,z in enumerate(data128['native_membership']):
  task=('prior-price-supplier','complementary-price-supplier')[ix];annotation(z,{'kind':task,'type':5,'mask':128});ck(z['owner']==('D','F')[ix],'swapped true 128 supplier');old128[task]=z['sha256']
 selected128=J(read(shelf/'roles/t5/128/role.json','8b979ce765ab61a7f25cd0cf5e5d1cf6f37b10d423f5e2ba0d8a21b5022b1cdd'))
 for ix,row in enumerate(selected128['native_membership']):
  addr=row.pop('receipt');role=('prior-price-supplier','complementary-price-supplier')[ix];ck(row['sha256']==old128[role],'changed 128 supplier digest');read(shelf/'roles/t5/128'/addr,row['sha256'])
 ck(C(data128)==C(selected128),'128 retained physical, pricing, membership or owner fields differ')
 for tt,rr,n in zip(types,original['types'],reg,strict=True):
  t=tt['type'];ck(t==rr['type']==n['type'],'misordered whole-type edges');don=rr['native'];annotation(don,{'kind':'graph-type','type':t})
  ck(set(don)=={'native_sha256','type','whole_flag'}and don['native_sha256']==tt['historically_checked_type_sha256']and tt['selected_record_sha256']==n['native_sha256']and don['type']==t and don['whole_flag']==n['whole_flag'],'wrong historical type binding')
  if t not in (5,6):finger={'native_digest':don['native_sha256'],'qualified_ids_sha256':tt['layout_id_list_sha256']}
  else:
   z=quoted['type-'+str(t)];origin=z.pop('native_receipts');fields=J(read(shelf/f'type-fields/t{t}.json'));ck(C(fields['historical_mathematical_fields'])==C(z)and fields['original_body_sha256']==don['native_sha256'],'type scientific fields differ')
   regmask=J(read(shelf/f'registers/t{t}.json'));newrefs=[];fold=[]
   for leaf,previous,new in zip(tt['per_mask'],origin,regmask,strict=True):
    k=leaf['mask'];annotation(previous,{'kind':'payer-mask','type':t,'mask':k});ct=leaf['source_layouts'];off=leaf['possible_offers']
    expected={'mask':k,'physical_sources':ct,'possible_offers':off,'sha256':leaf['historical_sha256']}if t==5 else {'original_author':k,'source_orbits':ct,'admissible_offers':off,'sha256':leaf['historical_sha256']}
    ck(C(expected)==C(previous),'wrong historical mask, price digest, source population or offers')
    ck(new['mask']==k and new['sha256']==leaf['selected_sha256'],'wrong target selected role')
    if (t,k)==(5,128):ck(previous['sha256']==RAW['mask-128']and H(C(data128))==leaf['retained_mathematical_record_sha256'],'lost historical link to actual changed role')
    else:ck(leaf['historical_sha256']==leaf['selected_sha256'],'unexpected changed role')
    newrefs.append({**new,'physical_sources':ct,'possible_offers':off}if t==5 else {'original_author':k,'receipt':new['receipt'],'sha256':new['sha256'],'source_orbits':ct,'admissible_offers':off})
    fold.append([k,leaf['retained_mathematical_record_sha256'],ct,off])
   ck(H(C({**z,'native_receipts':newrefs}))==n['native_sha256'],'wrong new type representation');finger={'source_fields':H(C(z)),'scope_price_records':fold}
  snap[t]=finger;rr['native']={'type':t,'claim_flag':don['whole_flag'],'bound_scientific_source_identity':finger}
 ck(H(C(original))==SCI==m['same_mathematical_record_sha256'],'historical whole scientific fields or graph-to-donor relations differ')
def verify(route,shelf,paths=()):
 # Pin and invoke the existing purely documentary shelf checker: eight unchanged types, all real 29 role files,
 # the genuinely emitted T4 physical record, and the 7/10 ordered layout addresses. This does not execute a native price or accept a PASS.
 r=util(route/'compare.py','fe3c9bc9d4dd5dd8e11acb1efcbdc2cfd2528d93f5c559a75319533e47a2eef7');s=r['run'](shelf,None)
 ck(s['four_full_historical_documents_compared']is False and s['current_edition_new_whole_native_result']is None and s['new_price_work']is False,'unexpected shelf grade')
 m=J(read(route/'PROOF-TO-SOURCE.json','0b81a09af9c906c78bdd8f19ef63ab6a3fb66d8d8f0f8f453f4cb0a3c09d0511'))
 stock=D/'records';ck(stock.resolve()==stock and stock.is_dir() and set(x.name for x in stock.iterdir())=={k+'.json'for k in PIN},'unexpected or missing documentary member')
 encoded={k:read(stock/(k+'.json'),h)for k,h in PIN.items()};docs={k:J(b)for k,b in encoded.items()};ck(all(C(docs[k])==b for k,b in encoded.items()),'not exact canonical neutral records')
 join(docs,m,shelf);actual=False
 if paths:
  ck(len(paths)==4,'all four authentic underlying documents required for origin comparison')
  for k,p in zip(('type-5','type-6','mask-128','whole'),paths,strict=True):
   b=read(p,RAW[k]);ck(T['transform'](k,b)==encoded[k],'actual original does not produce this neutral edition')
  actual=True
 return {'format':'w73-documentary-comparison/v1','neutral_archival_projections_compared':4,'historical_raw_documents_read_on_this_invocation':4 if actual else 0,'actual_raw_to_neutral_transforms_verified_on_this_invocation':4 if actual else 0,'conditional_types_compared':10,'qualified_mask_roles_compared':29,'retained_scientific_fields_and_price_links_sha256':SCI,'chain_of_custody_or_execution_attested':False,'fresh_price_work':False,'fresh_worksheet_verdict':None}
if __name__=='__main__':
 args=sys.argv[1:];ck((len(args)==3 and args[0]=='records')or(len(args)==7 and args[0]=='compare-originals'),'records ROUTE SHELF | compare-originals ROUTE SHELF OLD_T5 OLD_T6 OLD_128 OLD_WHOLE; no result or attestation mode')
 print(C(verify(Path(args[1]).absolute(),Path(args[2]).absolute(),[Path(p).absolute()for p in args[3:]])).decode(),end='')
