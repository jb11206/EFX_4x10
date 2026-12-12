"""Readback inside a trusted new supervisor execution. No standalone verdicts and no receipt-as-input command."""
from pathlib import Path as P
import hashlib,json,os,re,runpy,stat
H=lambda b:hashlib.sha256(b).hexdigest();E=lambda j:(json.dumps(j,sort_keys=True,separators=(',',':'),allow_nan=False)+'\n').encode()
EXPECTED={'G92':'4e4390b99637fc8330f41d87964a747d2d9eb2bf256396c37dc2e53e5721a4b2','G137':'28e405da8bb656ab987b52b753e6c1cc6717801336c38efa79ea33f9ec6572fd','G145':'b5f651f4fdff56b79a8f610709a7b786e10f0b3475012afa53d97999b3cf00be','M3':'bca2c9de4a7ea0efe636b5d7aa0e0beec1fb5b57012225bf88bdf4bac28ed59c'}
COUNTS={'G92':1279,'G137':244,'G145':788,'M3':305}
def ck(x,m):
 if not x:raise ValueError(m)
def raw(p):
 ck(p.is_file()and not p.is_symlink(),'need new ordinary report '+p.name)
 with os.fdopen(os.open(p,os.O_RDONLY|os.O_NOFOLLOW),'rb')as f:return f.read()
def J(p):
 def u(kv):
  d=dict(kv);ck(len(d)==len(kv),'duplicate field');return d
 return json.loads(raw(p),object_pairs_hook=u)
def sh(p):return H(raw(p))
def same(x,y):return E(x)==E(y)
def roster(stage,observed,expected):
 ck(same(observed,expected)and len(observed)==COUNTS[stage]and H(E(observed))==EXPECTED[stage],'wrong actual row set '+stage);return H(E(observed))
def collect(k,stage,o,g92=None):
 if stage=='physical':
  a=J(o/'graph-partition.json');ck(same(a['qualified_by_matching'],{'2':22,'3':954})and same(a['classes_by_matching'],{'2':4,'3':142}) and a['labelled_deletion_permutation_identities']==112640,'physical route');return {'phys_sha256':sh(o/'graph-partition.json')}
 if stage=='G0':
  a=J(o/'graph0.json');ck(a['physical_enumeration_replayed']is True and a['whole_W74']is False and a['hand_files_bound']==14 and a['checks']['literal_head_comparisons_in_conditional_stocks']==119340,'not the whole hand corroboration');return {'hand_physical_result_sha256':sh(o/'graph0.json'),'hand_manifest_sha256':a['hand_manifest_sha256']}
 if stage=='G137':
  z=J(o/'data/RESULT.json');ck(z['all_244_canonical_sources_repriced']is True and z['whole_W74']is False and z['originals_repriced']==244 and z['general_no_individual_k4_fresh_charts']==105 and z['conditional_first_clique_fresh_charts']==5,'absent native G137')
  x=o/'data';ck(sh(x/'general-k4/replay.log')=='e81c32afa0ed60413ebf0c487900b2752b360a486b2c0bca6099f49a5c44e973' and sh(x/'general-k4/summary.json')=='354082a712bfd30916188e17173135028d90becc2f19e4bfc299abbe38313b87' and J(x/'general-k4/summary.json')['chart_count']==105,'absent general 105')
  c=J(x/'first-clique.json');ck(c['five_chart_prices_replayed_here']is True and c['fresh_chart_outputs_sha256']=='74f590a73b4b2c3f244e29858d35fc532cbf1087ac54dbbea6dfa4c5de43ad97' and c['whole_worksheet']is False,'absent isolated five')
  mut=J(o/'role-controls.json');why={'swap-role':'physical scope mismatch: common','reuse-common':'remote terminal is not a disjoint funded physical stock'}
  ck(set(mut)==set(why),'actual role controls absent')
  for tag,msg in why.items():
   st=o/(tag+'.stderr');out=o/(tag+'.log');lines=raw(st).splitlines()
   ck(lines[:1]==[b'Traceback (most recent call last):'] and lines[-1:]==[('ValueError: '+msg).encode()] and same(mut[tag],{'exit_code':1,'expected_ValueError':msg,'stdout_sha256':sh(out),'stderr_sha256':sh(st)}),'wrong original physical-role refusal')
  cv=J(x/'G137-physical-domain.json');ck((cv['physical_sources'],cv['automorphisms'],cv['orbits'])==(2307,24,244),'source domain')
  native=x/'native';dom={f'{i:03d}'for i in range(244)};ck({p.name for p in native.iterdir()}=={s+'.json'for s in dom},'G137 raw census');a={}
  for s in sorted(dom):
   b=raw(native/(s+'.json'));p=J(native/(s+'.json'));ck(same(p['original_index'],int(s))and b==E(p)and p['native_exact_result']['all_forty_positive_price_premises_verified']is True,'wrong G137 original');a[s]=H(b)
  sig=roster(stage,a,J(x/'roster.json'));ck(z['source_sha256']==sig,'stale G137 final return');return {'source_sha256':sig,'raw_count':len(a),'general_no_k4_105':sh(x/'general-k4/summary.json'),'general_physical_admission':sh(x/'general-k4-hand.log'),'role_refusals':sh(o/'role-controls.json'),'isolated_eta_five':c['fresh_chart_outputs_sha256']}
 if stage=='G92':
  x=o/'data';q=J(x/'result.json');ck(q['price_checks_ran']is True and q['original_charts']==1279 and q['physical_admissions']==2 and q['uncovered']==0,'G92 scope')
  pri=J(x/'primary.json');sec=J(x/'independent.json')
  ck(pri['pending_family_proofs']==[]and pri['hand_remainder']==sec['hand_remainder']==0 and pri['all_original_necessary_sorted_books']==sec['all_necessary_sorted_tuples']==310415 and pri['books_covered_by_universal_families']==sec['universal_family_tuples']==302017 and pri['outside_universal_families']==sec['hand_tuples']==8398,'two current physical admissions')
  ck(pri['row_books_from_all_512_masks']==sec['all_mask_necessary_rows']==98 and pri['physical_automorphisms']==sec['physical_automorphisms']==48,'regenerated physical books')
  for z in (pri['hand_stages'],sec['hand_stages']):
   ck(len(z)==3,'missing hand stage')
  ck([s['input_records']for s in pri['hand_stages']]==[8398,229,189]and [s['remaining']for s in pri['hand_stages']]==[229,189,0],'wrong ordered physical residues')
  fam=J(g92/'families.json');a={};counts=[0,0,0]
  for f,spec in fam.items():
   r=J(x/(f+'.json'));xs=J(g92/'families'/f/'sources.json')['source_orbits'];ck(r['family']==f and len(xs)==len(r['checked'])and same(r['totals'],spec['totals']),'family report')
   for i,(row,src)in enumerate(zip(r['checked'],xs,strict=True)):
    e=row['exact'];g=row['gate'];digest=sh(g92/'families'/f/f'atlas-{i:03d}.smt2');ck(same(row['index'],i)and e['result']=='exact proof checked'and e['all_forty_positive_price_premises_verified']is True and g['smt_sha256']==digest,'native G92 price licence')
    counts=[counts[0]+g['cut_count'],counts[1]+g['literal_cut_guards'],counts[2]+e['unique_arithmetic_certificates']]
    a[f+'-'+f'{i:03d}']=H(E({'original_index':i,'native_exact_result':e,'physical_source_licence':{k:v for k,v in g.items()if k!='prefix'},'true_input_sha256':{'.smt2':digest},'canonical_physical_source':src}))
  ck(counts==[3590,68788,109998],'G92 physical/price totals');sig=roster(stage,a,J(x/'source-roster.json'));ck(sig==q['source_sha256'],'G92 result arrived before verifiable source roster');return {'source_sha256':sig,'raw_count':len(a),'actual_input_licence':sh(x/'primary.json'),'independent_physical_admission':sh(x/'independent.json')}
 if stage=='G145':
  x=o/'data';q=J(x/'full.json');scope=J(k/'graph145/scope.json');ck(q['new_native_proofs_run']is True and q['completed_all_eight_fresh_families']is True and q['input_members']==3940,'G145 scope')
  u=runpy.run_path(str(k/'graph145/check-g145.py'));old={};a={}
  for row,n in zip(u['ROWS'],u['COUNTS'],strict=True):
   r=scope['families'][str(row)];p=x/f'family-{row}.json';ck(sh(p)==q['family_report_sha256'][str(row)],'stale family');i=J(k/f'graph145/inputs/{row}-inventory.json');boards=[{n:s[n]for n in ('board','spare')}for s in i['source_orbits']]
   u['compare'](row,n,r,boards,J(p),old,a)
  phys=J(x/'physical-join.json');ck(same(phys,scope['physical_comparison'])and sh(x/'physical-join.json')==q['native_physical_join_sha256']and phys['hand_remainder']==0,'G145 missing physical residual')
  sig=roster(stage,a,q['source_key_to_positive_mathematical_sha256']['neutral']);ck(same(old,q['source_key_to_positive_mathematical_sha256']['original_comparison'])and H(E(old))==q['original_graph_roster_sha256']=='7eb1bfcd87a21bf1a7b93dad8bd3bcbfff1871757279ae96eeda7617395cd182' and q['neutral_graph_roster_sha256']==sig,'old/new exact rebind');return {'source_sha256':sig,'raw_count':len(a),'physical_join_sha256':sh(x/'physical-join.json')}
 if stage=='M3':
  x=o/'data';q=J(x/'result.json');ck(q['component']=='M3'and q['mode']=='prices'and q['conditional_component_only']is True and q['all_305_prices_reran']is True and q['upstream_priced_here']is False and (q['general_k4_reran'],q['first_clique_reran'])==(0,0),'must combine only separately run conditional M3');v=q['physical_cover'];ck((v['full_named_continuer_sources'],v['physical_sources_up_to_continuing_swap'],v['source_orbits'])==(4900,2450,305)and v['complete_owner_word_set_matched']is True,'incomplete physical cover')
  m=J(k/'m3/INPUTS.json');a={};tot=[0,0];inputs=0
  ck({p.name for p in x.iterdir()}=={f'{i:03d}.json'for i in range(305)}|{'result.json','source-roster.json'},'extra/missing M3 report')
  for i,src in enumerate(m['boards']):
   n=f'{i:03d}';p=x/(n+'.json');b=raw(p);y=J(p);e=y['native_exact_result'];g=y['physical_source_licence'];ck(b==E(y)and same(y['original_index'],i)and same(src,y['canonical_physical_source'])and e['result']=='exact proof checked'and e['all_forty_positive_price_premises_verified']is True and H(b)==m['expected_source_hashes'][n],'M3 native price/board mismatch');a[n]=H(b);tot=[tot[0]+e['unique_arithmetic_certificates'],tot[1]+g['literal_cut_guards']];inputs+=len(y['true_input_sha256'])
  ck(tot==[775033,304164]and inputs==1525,'wrong M3 totals');sig=roster(stage,a,J(x/'source-roster.json'));ck(q['source_roster_sha256']==sig,'M3 join mismatch');return {'source_sha256':sig,'raw_count':len(a),'actual_source_cover':v,'conditionally_priced':True}
 raise ValueError('unknown result class')
