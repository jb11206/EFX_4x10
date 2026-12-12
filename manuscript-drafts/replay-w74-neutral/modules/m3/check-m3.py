"""Bind the physical and price inputs, or check genuine matching-three proofs one at a time."""
import sys
if not __debug__ or sys.flags.optimize or not (sys.flags.isolated and sys.flags.no_site and sys.dont_write_bytecode):
 raise SystemExit('M3 requires unoptimised Python with -IBS; no input was checked.')
from pathlib import Path as P
import hashlib,json,os,runpy,subprocess,tempfile,zlib
from itertools import combinations
D=P(__file__).resolve().parent;ROOT=D.parent;PIN='6d2669be0b25c420a802fc06c53d513a7c17e8268586d2eb075c5f084163b559';E=('smt2','proof.smt2','cuts.json','farkas.json','status.json')
H=lambda b:hashlib.sha256(b).hexdigest()
def bytes_(x):
 assert x.is_file() and x.resolve()==x;return x.read_bytes()
def enc(x):return (json.dumps(x,separators=(',',':'),sort_keys=True)+'\n').encode()
def J(b):
 def unique(k):v=dict(k);assert len(v)==len(k);return v
 return json.loads(b,object_pairs_hook=unique)
def check_const():
 b=bytes_(D/'INPUTS.json');assert H(b)==PIN;q=J(b)
 for n,s in q['reader_files'].items():
  b=bytes_(D/n);assert [len(b),H(b)]==s,n
 for n,s in q['upstream_files'].items():
  b=bytes_(ROOT/n);assert [len(b),H(b)]==s,n
 return q
def unpack(z,rec):
 assert len(z)==rec[0]and H(z)==rec[1]
 d=zlib.decompressobj();b=d.decompress(z);assert d.eof and not d.unused_data and not d.unconsumed_tail and len(b)==rec[2]and H(b)==rec[3];return b
def inspect(q,only=None):
 src=J(bytes_(D/'inventory.json'));xs=src['source_orbits'];assert len(xs)==305 and src['master']=='three-cover-matching-paw' and src['nominee_true_native']==0 and xs==q['boards']
 clique=runpy.run_path(str(ROOT/'first-clique/check-clique.py'));clique['material'](ROOT/'first-clique')
 indices=range(305)if only is None else (only,)
 for i in indices:
  n=f'{i:03d}';r=q['rows'][n];v=q['selectors'][n];assert set(r)==set(E)
  s=J(unpack(bytes_(D/'bank'/n/'status.json.z'),r['status.json']));assert type(s['index'])is int and s['index']==i and s['strict_source']is True and s['terminal_source']is True and s['status']=='unsat' and s['master']==src['master'] and dict(board=s['source'],spare=s['spare'])==xs[i]
  assert v==[s['verified_kernel'],s.get('propositional_extension'),clique['selected'](s,'M3')] and v[2]==(i not in {*range(11),50,100,150,200})
  assert not any(s.get(k) for k in ('pair_floor','pure_pairs','lex_peer','max_row_size','pareto_exits'))
  if only is None:
   for e in E[:-1]:unpack(bytes_(D/'bank'/n/(e+'.z')),r[e])
 return src
def physical(src):
 from verify_variable_master_source_inventories import verify
 cd={frozenset(p)for p in combinations(range(9),2)if set(p)&{0,1,2}};req={frozenset(p)for p in ((0,1),(0,3),(1,3),(0,4))}
 assert src['ordinary_goods']==list(range(9)) and src['favourite']==9 and src['physical_cover']==[0,1,2]and set(map(frozenset,src['candidate_pairs']))==cd and set(map(frozenset,src['required_nominee_pairs']))==req and src['third_matching_candidates']==[[2,i]for i in range(5,9)]
 v=verify(D/'inventory.json',cd,req,0,dict(automorphisms=24,orbits=305));assert (v['full_named_continuer_sources'],v['physical_sources_up_to_continuing_swap'],v['source_orbits'])==(4900,2450,305) and v['complete_owner_word_set_matched'];return {k:a for k,a in v.items()if k!='inventory'}
def cmd(p,*args,check=True):
 return subprocess.run([sys.executable,'-IBS',str(p),*map(str,args)],stdin=subprocess.DEVNULL,stdout=subprocess.PIPE,stderr=None,env={'HOME':os.devnull,'LC_ALL':'C','PATH':os.defpath},check=check)
def prereq(out,q):
 g=ROOT/'g137/general-k4';t=g/'original-k4-105-exact.tar.xz';a=cmd(g/'check_admission.py',t).stdout
 for mut in ('swap-role','reuse-common'):assert cmd(g/'check_admission.py',t,'--mutation',mut,check=False).returncode!=0
 (out/'general-admission.log').write_bytes(a);cmd(g/'replay.py',t,out/'general-k4')
 for k,l in [('summary.json','fresh_summary_sha256'),('replay.log','fresh_raw_output_sha256')]:assert H(bytes_(out/'general-k4'/k))==q['general_k4'][l]
 cmd(ROOT/'first-clique/check-clique.py','fresh',out/'first-clique.json');fc=J(bytes_(out/'first-clique.json'))
 assert fc['five_chart_prices_replayed_here']is True and fc['fresh_chart_outputs_sha256']=='74f590a73b4b2c3f244e29858d35fc532cbf1087ac54dbbea6dfa4c5de43ad97'
def one(q,i):
 assert 0<=i<305;n=f'{i:03d}';src=inspect(q,i)
 from check_z3_lra_proof_extended import Checker as Frozen,COUNTS
 from check_z3_lra_proof_master import Checker as Context
 from check_z3_lra_proof_clause import FrozenClauseChecker,ContextClauseChecker,EXTENSION,PINS as EP
 from audit_cover3_master_atlas import audit
 from bounded_bdd_replay import install
 install()
 assert not ({'z3','numpy','scipy','sympy'}&set(sys.modules))
 with tempfile.TemporaryDirectory()as tmp:
  px=P(tmp)/('atlas-'+n)
  for e,r in q['rows'][n].items():px.with_suffix('.'+e).write_bytes(unpack(bytes_(D/'bank'/n/(e+'.z')),r))
  st=J(px.with_suffix('.status.json').read_bytes());k,ex,_=q['selectors'][n]
  gate=audit(px,D/'inventory.json');assert gate['index']==i and gate['smt_sha256']==q['rows'][n]['smt2'][3] and gate['result']=='every retained master premise licensed; every physical word exactly reconstructed'
  COUNTS.clear();cls={(None,'frozen'):Frozen,(None,'explicit-unit-context'):Context,(EXTENSION,'frozen'):FrozenClauseChecker,(EXTENSION,'explicit-unit-context'):ContextClauseChecker}[ex,k]
  exact=cls(px.with_suffix('.farkas.json'),False).run(px.with_suffix('.smt2'),px.with_suffix('.proof.smt2'));assert exact['result']=='exact proof checked'and exact['all_forty_positive_price_premises_verified'] is True
  if k=='explicit-unit-context':assert exact['explicit_unit_context_checked_against_actual_input']is True
  if ex is not None:assert exact['propositional_extension']==ex and exact['propositional_extension_pins']==EP and exact['propositional_extension_restored_after_run']is True
  else:assert exact.get('propositional_extension')is None
  assert all(H(px.with_suffix('.'+e).read_bytes())==r[3]for e,r in q['rows'][n].items());gate.pop('prefix')
  return dict(original_index=i,native_exact_result=exact,physical_source_licence=gate,true_input_sha256={'.'+e:r[3] for e,r in q['rows'][n].items()},canonical_physical_source=src['source_orbits'][i])
def main():
 q=check_const();sys.path.insert(0,str(D/'code'))
 if len(sys.argv)==3 and sys.argv[1]=='_chart_unjoined':
  print(enc(one(q,int(sys.argv[2]))).decode(),end='');return
 assert len(sys.argv)in (2,3)and sys.argv[1]in ('bind','prices','full')
 names={p.relative_to(D).as_posix()for p in D.rglob('*')if p.is_file()}
 assert not any(p.is_symlink()for p in D.rglob('*'))and names==set(q['reader_files'])|{'check-m3.py','INPUTS.json'}|{f'bank/{n}/{e}.z'for n,row in q['rows'].items()for e in row}
 src=inspect(q)
 if sys.argv[1]=='bind':assert len(sys.argv)==2;print('All 1,525 declared matching-three materials bound; no numerical or physical replay.');return
 assert len(sys.argv)==3;out=P(sys.argv[2]);assert out.is_absolute()and out.resolve()==out and out.parent.is_dir()and not out.exists()and ROOT!=out and ROOT not in out.parents;out.mkdir()
 v=physical(src);complete=sys.argv[1]=='full'
 if complete:prereq(out,q)
 rows={}
 for i in range(305):
  n=f'{i:03d}';b=cmd(P(__file__).resolve(),'_chart_unjoined',i).stdout;z=J(b);assert z['original_index']==i and z['canonical_physical_source']==src['source_orbits'][i];h=H(enc(z));assert h==q['expected_source_hashes'][n],n
  (out/(n+'.json')).write_bytes(enc(z));rows[n]=h
 assert H(enc(rows))==q['expected_source_roster'];(out/'source-roster.json').write_bytes(enc(rows));(out/'result.json').write_bytes(enc(dict(component='M3',mode=sys.argv[1],all_305_prices_reran=True,upstream_priced_here=complete,conditional_component_only=not complete,general_k4_reran=105 if complete else 0,first_clique_reran=5 if complete else 0,physical_cover=v,source_roster_sha256=H(enc(rows)),whole_worksheet=False)))
if __name__=='__main__':main()
