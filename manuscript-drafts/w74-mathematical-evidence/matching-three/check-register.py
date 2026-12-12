"""Check an evidence-translation index. Never launches a price checker or returns a whole-worksheet verdict."""
import sys
if not (__debug__ and sys.flags.isolated and sys.flags.no_site and sys.dont_write_bytecode):raise SystemExit('use unoptimised python3 -IBS')
import hashlib,json,os,stat
from pathlib import Path as P
def ck(v,m):
 if not v:raise ValueError(m)
H=lambda b:hashlib.sha256(b).hexdigest()
E=lambda x:(json.dumps(x,sort_keys=True,separators=(',',':'),allow_nan=False)+'\n').encode()
PINS={'recorded-equivalence.jsonl':'7a7e4571545dd4cffe212bbc1c0afc26569194d6609e9ac90f1259131839e91e','scope.json':'80f3b273f51dd8a5b4dd141d7b67320653ef3e418f6dc09cdb6ce7a3a5704497','source-semantics.json':'743128ae99cd8d6b33e50826d9fabc9bbf9e0981ed19f8a462afa277b340ead1'}
def check(root):
 ck(root==root.resolve(),'noncanonical directory')
 ck({p.name for p in root.iterdir()}==set(PINS)|{'README.md','check-register.py'},'unexpected object')
 raw={}
 for p in root.iterdir():
  st=p.lstat();ck(stat.S_ISREG(st.st_mode)and st.st_nlink==1 and st.st_size<650000,'need independent regular file')
  if p.name in PINS:
   b=p.read_bytes();ck(H(b)==PINS[p.name],'different record');raw[p.name]=b
 z=json.loads(raw['scope.json']);old={};new={};tot=[0,0,0]
 ls=raw['recorded-equivalence.jsonl'].splitlines(keepends=True);ck(len(ls)==305,'incomplete original set')
 for i,b in enumerate(ls):
  x=json.loads(b);r=x['row'];n=f'{i:03d}';old[n]=x['old_row_digest'];new[n]=H(E(r));ck(E(x)==b and x['evidence_grade']=='transported_original'and type(x['index'])is int and type(r['original_index'])is int and i==x['index']==r['original_index']==r['physical_source_licence']['index'] and new[n]==x['selected_row_digest'],'wrong index or grade')
  e=r['native_exact_result'];g=r['physical_source_licence'];ck(e['result']=='exact proof checked'and e['all_forty_positive_price_premises_verified']is True and set(r['true_input_sha256'])=={'.proof.smt2','.smt2','.farkas.json','.cuts.json','.status.json'},'wrong price or licence')
  tot=[tot[0]+e['unique_arithmetic_certificates'],tot[1]+g['literal_cut_guards'],tot[2]+('propositional_extension_pins'in e)]
 ck(H(E(old))==z['original']['original_mathematical_fingerprint']and H(E(new))==z['prepared']['source_mapped_mathematical_fingerprint']and tot==[775033,304164,135]and z['prepared_full_reader_success_claimed']is False and z['whole_W74_verdict_emitted']is False,'changed scope')
 return {'earlier_original_price_checks':305,'source_equivalent_prepared_cases':305,'fresh_prepared_price_checks_in_this_comparison':0,'exact_worksheet_verdict':False}
if __name__=='__main__':
 try:
  ck(sys.argv[1:]==['inspect'],'only inspect is supported; no supplied proof or receipt');sys.stdout.buffer.write(E(check(P(__file__).absolute().parent)))
 except (ValueError,OSError,KeyError,TypeError)as e:sys.exit('Refused: '+str(e))
