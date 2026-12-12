#!/usr/bin/env python3
"""Bind exact physical and rational inputs or replay the eight price families sequentially."""
import argparse,collections,hashlib,json,os,shutil,stat,subprocess,sys,tempfile,zipfile
from pathlib import Path as P
ROOT=P(__file__).resolve().parent
ROWS=(499,498,474,496,467,466,346,464)
COUNTS=(40,67,70,51,128,158,91,183)
EXT=('.cuts.json','.farkas.json','.proof.smt2','.smt2','.status.json')
INPUT='834f156e69596b1ab38405ae4a603402566d7ed8534aa0826e842983512bfb6c'
LOCK='2b41c5eed6b9923841029608850df44cfcdc285bbeee824e4e87312f869e5621'
OLD='7eb1bfcd87a21bf1a7b93dad8bd3bcbfff1871757279ae96eeda7617395cd182'
def ck(v,msg):
 if not v:raise ValueError(msg)
def unique(p):
 d=dict(p);ck(len(d)==len(p),'duplicate JSON key');return d
def read(p):return json.loads(p.read_bytes(),object_pairs_hook=unique)
def C(v):return (json.dumps(v,sort_keys=True,separators=(',',':'))+'\n').encode()
def H(b):return hashlib.sha256(b).hexdigest()
def hashfile(p):
 with p.open('rb')as f:return hashlib.file_digest(f,'sha256').hexdigest()
def dump(p,v):
 with p.open('xb')as o:o.write(C(v))
def roster():
 ck(hashfile(ROOT/'release-files.json')==LOCK,'component file list changed')
 fs=read(ROOT/'release-files.json')
 wanted=set(fs)|{'check-g145.py','release-files.json'}
 dirs={ROOT}
 for f in wanted:
  p=ROOT/f;ck(not P(f).is_absolute() and '..' not in P(f).parts,'invalid package path')
  dirs.update(p.parents)
 for p in ROOT.rglob('*'):
  ck(not p.is_symlink(),'unexpected symbolic link')
  if p.is_dir(): ck(p in dirs,'unrecognised input directory')
  else:ck(p.is_file() and str(p.relative_to(ROOT))in wanted,'unrecognised input file')
 for f,h in fs.items():ck(hashfile(ROOT/f)==h,'input file differs: '+f)
 ck(hashfile(ROOT/'scope.json')==INPUT,'scope manifest mismatch')
 return read(ROOT/'scope.json')
def process_family(row,n,o,where=None):
 # The byte-identical SMT, proof, Farkas and physical cut files are non-optional.
 # If where is omitted, stream-authenticate only; do not evaluate predicates.
 inventory=ROOT/'inputs'/f'{row}-inventory.json';audit=ROOT/'inputs'/f'{row}-audit.json';zpath=ROOT/'inputs'/f'{row}.zip'
 ck(o['count']==n and o['kernel']==('r499' if row==499 else 'general') and hashfile(inventory)==o['inventory_sha256'] and hashfile(audit)==o['audit_sha256'] and hashfile(zpath)==o['zip_sha256'],'family authority')
 inv=read(inventory);a=read(audit);boards=[{k:s[k]for k in ('board','spare')}for s in inv['source_orbits']]
 ck(inv['graph']==a['graph']==145 and inv['row0_book']==a['row0_book']==row and inv['books'] is a['books'] is None and a['source_orbits']==boards and len(boards)==len({(tuple(x['board']),x['spare'])for x in boards})==n,'original source roster')
 names={f'atlas-{i:03d}{e}':(i,e)for i in range(n)for e in EXT}
 ck(set(names)==set(o['members']) and set(o['original_status_sha256'])=={str(i)for i in range(n)},'incomplete input authority')
 if where is not None:where.mkdir()
 with zipfile.ZipFile(zpath)as z:
  infos=z.infolist();ck(len(infos)==len(names) and {v.filename for v in infos}==set(names),'unknown, duplicate or absent archive member')
  for v in infos:
   k=v.filename;i,e=names[k];size,h=o['members'][k]
   ck(v.file_size==size and not v.is_dir()and stat.S_ISREG(v.external_attr>>16) and not (v.flag_bits&1),'member type or size')
   sh=hashlib.sha256();length=0;status=bytearray()
   dest=None if where is None else (where/k).open('xb')
   try:
    with z.open(v)as s:
     for b in iter(lambda:s.read(1<<16),b''):
      length+=len(b);sh.update(b)
      if dest:dest.write(b)
      if e=='.status.json':status.extend(b)
   finally:
    if dest:dest.close()
   ck(length==size and sh.hexdigest()==h,'input member differs')
   if e=='.status.json':
    st=json.loads(status,object_pairs_hook=unique);source=boards[i]
    ck(st['status']=='unsat' and st['graph']==145 and st['row0_book']==row and st['books'] is None and st['source']==source['board'] and st['spare']==source['spare'] and st['allow_other_pair_ties'] is True and not any(st.get(q) for q in ('pair_floor','pure_pairs','lex_peer','terminal_source','pareto_exits','max_row_size')),'source/price descriptor mismatch')
 return boards
def compare(row,n,o,boards,r,old,new):
 profile=ROOT/'kernel'/o['kernel']
 ck(r['result']=='stated graph145 row family exactly replayed' and r['graph']==145 and r['row_book']==row and r['coverage']==o['coverage'] and r['totals']==o['totals'] and len(r['checked'])==n,'fresh family scope or physical coverage')
 ck(r['checker_sha256']==hashfile(profile/'check_z3_lra_proof_extended.py') and r['physical_auditor_sha256']==hashfile(profile/'audit_source_atlases.py') and r['replay_script_sha256']==hashfile(ROOT/'kernel/price_family.py'),'fresh checker identity')
 cs=collections.Counter();cuts=guards=cert=0
 for i,v in enumerate(r['checked']):
  e=v['exact'];g=v['gate'];k=f'{row}-{i}';files={x:o['members'][f'atlas-{i:03d}{x}'][1] for x in EXT}
  ck(type(v['index'])is int and v['index']==i and e['result']=='exact proof checked' and e['all_forty_positive_price_premises_verified']is True and g['smt_sha256']==files['.smt2'] and g['prefix']==f'charts/atlas-{i:03d}' and k not in new,'native positive identity')
  d={'original_index':i,'native_exact_result':e,'physical_source_licence':{k:v for k,v in g.items()if k!='prefix'},'true_input_sha256':files,'canonical_physical_source':boards[i]}
  new[k]=H(C(d))
  # This second comparison changes only the custody digest of status.json;
  # the mathematical positive is the very same freshly checked output.
  files['.status.json']=o['original_status_sha256'][str(i)];old[k]=H(C(d))
  cs.update(g['exit_kinds']);cuts+=g['cut_count'];guards+=g['literal_cut_guards'];cert+=e['unique_arithmetic_certificates']
 ck(r['totals']=={'source_charts':n,'physical_maps':cuts,'literal_head_guards':guards,'arithmetic_certificates_with_chart_multiplicity':cert,'exit_kinds':dict(cs)},'fresh row aggregation')
def child(argv,cwd,log):
 with log.open('xb')as f:subprocess.run([sys.executable,'-IBS',*map(str,argv)],cwd=cwd,stdin=subprocess.DEVNULL,stdout=f,stderr=subprocess.STDOUT,check=True)
def main():
 ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('mode',choices=('bind','full'));ap.add_argument('new_output',type=P);a=ap.parse_args()
 ck(__debug__ and not sys.flags.optimize and sys.flags.isolated and sys.flags.no_site and sys.dont_write_bytecode,'invoke with python3 -IBS and no optimisation')
 out=a.new_output;ck(out.is_absolute()and out==out.resolve()and out.parent.is_dir()and not out.exists()and not out.is_relative_to(ROOT)and ROOT!=out and not ROOT.is_relative_to(out),'absolute new output directory outside kit, below existing real parent, required')
 o=roster();ck(tuple(o['family_order'])==ROWS and o['graph']==145 and set(o['families'])==set(map(str,ROWS)) and o['old_788_comparison_sha256']==OLD,'unrecognised original roster')
 out.mkdir();allfs=0;old={};new={};families={}
 for row,n in zip(ROWS,COUNTS,strict=True):
  f=o['families'][str(row)]
  if a.mode=='bind':process_family(row,n,f)
  else:
   with tempfile.TemporaryDirectory(prefix=f'row-{row}-',dir=out)as td:
    where=P(td);boards=process_family(row,n,f,where/'charts');shutil.copyfile(ROOT/'graph.json',where/'graph.json')
    path=out/f'family-{row}.json';child([ROOT/'kernel/price_family.py',row,'--output',path],where,out/f'family-{row}.log');rep=read(path)
    compare(row,n,f,boards,rep,old,new);families[str(row)]=hashfile(path)
  allfs+=len(f['members'])
 ck(allfs==3940,'original record count')
 result={'mode':a.mode,'graph':145,'family_order':list(ROWS),'original_cases':sum(COUNTS),'input_members':allfs,'input_scope_sha256':INPUT,'new_native_proofs_run':a.mode=='full'}
 if a.mode=='full':
  ck(len(old)==len(new)==788 and H(C(old))==OLD and H(C(new))==o['neutral_788_comparison_sha256'],'fresh mathematical source projection differs')
  direct=out/'physical-join.json';child([ROOT/'kernel/physical_join.py',direct],out,out/'physical-join.log')
  ck(read(direct)==o['physical_comparison'],'direct physical masks, tuple/witness stream, histogram or remainder differs')
  result.update({'completed_all_eight_fresh_families':True,'native_physical_join_sha256':hashfile(direct),'family_report_sha256':families,'original_graph_roster_sha256':H(C(old)),'neutral_graph_roster_sha256':H(C(new)),'source_key_to_positive_mathematical_sha256':{'original_comparison':old,'neutral':new}})
 tmp=out/'.result-writing';dump(tmp,result);os.rename(tmp,out/('bind.json'if a.mode=='bind'else 'full.json'))
if __name__=='__main__':main()
