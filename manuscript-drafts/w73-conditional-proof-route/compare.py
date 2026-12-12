"""Compare previously earned results. This reader does not run a native programme or infer an original result from a forecast."""
import hashlib,json,os,stat,sys
from pathlib import Path
D=Path(__file__).resolve().parent
def need(x,msg):
 if not x:raise ValueError(msg)
def H(b):return hashlib.sha256(b).hexdigest()
def C(x):return(json.dumps(x,sort_keys=True,separators=(',',':'),allow_nan=False)+'\n').encode()
def read(p,limit=300000):
 need(p.resolve()==p and not p.is_symlink(),'ordinary unlinked path required')
 with os.fdopen(os.open(p,os.O_RDONLY|os.O_NOFOLLOW|os.O_NONBLOCK),'rb')as f:
  s=os.fstat(f.fileno());need(stat.S_ISREG(s.st_mode)and 0<s.st_size<=limit,'empty or oversized record');v=f.read(limit+1);need(len(v)==s.st_size,'readback size');return v
def req(p,h):v=read(p);need(H(v)==h,'wrong record bytes: '+p.name);return json.loads(v)
def run(shelf,donor=None):
 m=req(D/'PROOF-TO-SOURCE.json','0b81a09af9c906c78bdd8f19ef63ab6a3fb66d8d8f0f8f453f4cb0a3c09d0511');reg=req(shelf/'registers/types.json','ba9fbaab12abdfde21661b0e225cb1347546b017ac056973512653e165c517b8')
 out=[];rolecount=0;ch={};shelf_fields={};rec={}
 for r in m['ten_type_routes']:
  t=r['type'];need(reg[t-1]['type']==t and reg[t-1]['native_sha256']==r['selected_record_sha256'],'mismatched type register')
  if t not in (5,6):
   q=req(shelf/r['evidence_file'],r['historically_checked_type_sha256']);need(q[r['original_whole_flag']]is True,'missing original conditional result')
   if t==4:
    n=r['inner_native_representation']['authentic_emitted_sha256'];inner=req(D/'T4-ORIGINAL-LAYOUT-RESULT.json',n);need(n==q['native_source_sha256']and inner['whole_graph']is True,'wrong T4 physical supplier');ids=inner['completed_actual_source_ids']
   elif t in (7,10):
    tab=r['per_layout_native_address_table'];x=q[tab['field']];need(H(C(x))==tab['sha256'],'changed source table');ids=[z[0]if t==7 else z['index']for z in x]
   else:ids=q['completed_actual_source_ids']
   need(sorted(ids)==list(range(r['source_layouts']))and H(C(ids))==r['layout_id_list_sha256'],'missing original source IDs');finger={'native_digest':r['historically_checked_type_sha256'],'qualified_ids_sha256':H(C(ids))}
  else:
   fields=json.loads(read(shelf/f'type-fields/t{t}.json'));need(fields['original_body_sha256']==r['historically_checked_type_sha256'],'wrong old graph identity');shelf_fields[t]=f=fields['historical_mathematical_fields'];treg=json.loads(read(shelf/f'registers/t{t}.json'));tr=[];fr=[];refs={}
   for w,z in zip(r['per_mask'],treg,strict=True):
    k=w['mask'];n=w['recipient_evidence'];need(z=={'mask':k,'receipt':'generated/'+n,'sha256':w['selected_sha256']},'wrong mask address')
    raw=req(shelf/n,z['sha256']);ids=raw[w['scope_id_field']];ids=[v[0]for v in ids]if(t,k)==(5,131)else ids;ct=w['source_layouts'];of=w['possible_offers']
    need(sorted(ids)==list(range(ct))and len(ids)==len(set(ids)) and H(C(ids))==w['qualified_source_indices']['array_sha256']and raw['possible_offers']==of,'wrong mask-specific physical source IDs')
    if(t,k)==(5,128):
     for wj in raw['native_membership']:
      req((shelf/n).parent/wj['receipt'],wj['sha256']);del wj['receipt']
    mh=H(C(raw));need(mh==w['retained_mathematical_record_sha256'],'price or physical field differs');fr.append([k,mh,ct,of]);refs[k]=[w['historical_sha256'],ct,of]
    tr.append({**z,'physical_sources':ct,'possible_offers':of}if t==5 else {'original_author':k,'receipt':z['receipt'],'sha256':z['sha256'],'source_orbits':ct,'admissible_offers':of});rolecount+=1
   need(H(C({**f,'native_receipts':tr}))==r['selected_record_sha256'],'typed input representation differs');rec[t]=refs;ch[t]=r;finger={'source_fields':H(C(f)),'scope_price_records':fr}
  out.append([t,finger])
 need(len(out)==10 and rolecount==29,'incomplete output scope')
 v={'selector':73,'ten_type_evidence_files_or_scientific_projections_compared':10,'masked_role_records_compared':29,'four_full_historical_documents_compared':False,'current_edition_new_whole_native_result':None,'new_price_work':False}
 if donor:
  d5,d6,d128,dwhole=donor
  for t,p in [(5,d5),(6,d6)]:
   q=req(p,ch[t]['historically_checked_type_sha256']);rs=q.pop('native_receipts');need(q==shelf_fields[t] and len(rs)==len(rec[t]),'original scientific type field mismatch');got={}
   for z in rs:
    k=z['mask'if t==5 else 'original_author'];need(k not in got,'duplicate historical role');got[k]=[z['sha256'],z['physical_sources'if t==5 else 'source_orbits'],z['possible_offers'if t==5 else 'admissible_offers']]
   need(got==rec[t],'historical role or source range differs')
  mask=ch[5]['per_mask'][0];need(mask['mask']==128,'missing mask 128');q=req(d128,mask['historical_sha256'])
  for val in q['native_membership']:del val['commit'];del val['receipt']
  need(H(C(q))==mask['retained_mathematical_record_sha256'],'changed original 128 pricing or physical evidence')
  h=req(dwhole,m['genuine_original_scoped_whole_record_sha256']);need(len(h['types'])==10 and h['uncovered_types']==[],'wrong original whole result')
  original_files=[x['historically_checked_type_sha256']for x in m['ten_type_routes']]
  import copy
  selected=copy.deepcopy(h)
  for (t,fp),ref,item,j in zip(out,reg,h['types'],selected['types'],strict=True):
   need(ref['type']==item['type']==t and item['native']['native_sha256']==original_files[t-1]and item['native']['whole_flag']==ref['whole_flag'],'wrong source identity or whole-flag')
   item['native']={'type':t,'claim_flag':ref['whole_flag'],'bound_scientific_source_identity':fp};j['native']=ref
  sha=H(C(h));need(sha==m['same_mathematical_record_sha256'],'original mathematical join differs')
  forecast=H((json.dumps({'format':'w73-native-result/v2','mathematical_result':selected},sort_keys=True,indent=2)+'\n').encode());need(forecast==m['selected_new_format_projection_sha256_not_a_run'],'wrong selected mathematical/representation projection');v.update(four_full_historical_documents_compared=True,original_and_selected_scientific_record_sha256=sha)
 return v
if __name__=='__main__':
 a=sys.argv[1:];need((len(a)==2 and a[0]=='shelf')or(len(a)==6 and a[0]=='originals'),'shelf SHELF | originals SHELF OLD_T5 OLD_T6 OLD_128 OLD_FINAL')
 print(C(run(Path(a[1]).absolute(),[Path(p).absolute()for p in a[2:]]or None)).decode(),end='')
