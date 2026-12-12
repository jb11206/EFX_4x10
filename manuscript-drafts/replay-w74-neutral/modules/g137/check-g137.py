#!/usr/bin/env python3
"""One local mathematical component. Use a separately authenticated isolated assembly for release acceptance. No cached receipts or remote inputs."""
import argparse,hashlib,json,os,stat,subprocess,sys,tempfile,zipfile
from collections import Counter
from pathlib import Path as P
D=P(__file__).resolve().parent
PIN='9e802551d5b3f284bac6ad31fdd7042ea227d8df1943634c48dd407ac5215d54'
H=lambda b:hashlib.sha256(b).hexdigest();E=lambda x:(json.dumps(x,sort_keys=True,separators=(',',':'))+'\n').encode()
EXT=('.smt2','.proof.smt2','.cuts.json','.farkas.json','.status.json')
def ck(b,m):
 if not b:raise ValueError(m)
def read(p):
 ck(stat.S_ISREG(p.lstat().st_mode),'not a regular file '+p.name)
 with os.fdopen(os.open(p,os.O_RDONLY|os.O_NOFOLLOW),'rb')as f:return f.read()
def publish(p,b):
 with tempfile.NamedTemporaryFile(dir=p.parent,delete=False)as f:f.write(b);f.flush();os.fsync(f.fileno());name=f.name
 try:os.link(name,p)
 finally:os.unlink(name)
def hh(p):
 ck(stat.S_ISREG(p.lstat().st_mode),'not a regular file '+p.name)
 with os.fdopen(os.open(p,os.O_RDONLY|os.O_NOFOLLOW),'rb')as f:return hashlib.file_digest(f,'sha256').hexdigest()
def J(raw):
 def exact(kv):
  x=dict(kv);ck(len(x)==len(kv),'duplicate JSON key');return x
 return json.loads(raw,object_pairs_hook=exact)
def put(p,b):
 with p.open('xb')as f:f.write(b);f.flush();os.fsync(f.fileno())
def material(child=False):
 raw=read(D/'INPUTS.json');ck(H(raw)==PIN,'wrong authority');m=J(raw);expected=set(m['files'])|{'INPUTS.json','check-g137.py'}
 found=set()
 for p in D.rglob('*'):
  mode=p.lstat().st_mode
  if stat.S_ISDIR(mode):continue
  ck(stat.S_ISREG(mode),'foreign or indirect source');found.add(str(p.relative_to(D)))
 ck(found==expected,'source extent differs')
 for n,(size,h)in m['files'].items():
  p=D/n;ck(p.stat().st_size==size,'wrong length '+n)
  if child and (n=='charts.zip'or n.startswith('general-k4/')):continue # Parent binds entire immutable isolated kit; child binds its own input bytes below.
  ck(hh(p)==h,'wrong source '+n)
 ck(len(m['source_files'])==244 and len(m['projected_expected_source_sha256'])==244,'wrong denominator')
 for n,h in {'graph0/source/PROOF.md':'deb9a150396e6ab8453828169daa479166b4561aefd6468ea0b9e80383c6823a','graph0/source/MIXED-ALTERNATIVE.md':'3811c63ab3967db14492d2cd78c020a8717a101cd7d0cb603a43551c3699fd67','first-clique/check-clique.py':'a611b7ddd1a8f12efd5e4c23afb7f7d9827a62a92bfa9ec5e024d629a6626643','first-clique/LOCAL-LICENCE.json':'436f17f3c90887097cc2f186e97bab493531d6a4b358a279024602c820b8b576','first-clique/README.md':'d1aec89cb8c034f476835cfbbd97ba4973ef957f38a23425f6ce81dfb30c0102','first-clique/single-k4-five-exact.tar.xz':'76c8c7f34ad7d7bf9a6b0165de7bb8fc4af23f25b965ea5d319b2d98269600d1'}.items():
  p=D.parent/n;ck(p.resolve()==p and hh(p)==h,'wrong common mathematical import '+n)
 return m
def unpack(z,m,i,dest=None):
 files={}
 for ext in EXT:
  n=f'{i:03d}/chart'+ext;b=z.read(n);v=H(b);ck(v==m['source_files'][i][ext],'changed chart member');files[ext]=v
  if dest is not None:put(dest/('chart'+ext),b)
 return files
def allbytes(m):
 with zipfile.ZipFile(D/'charts.zip')as z:
  li=z.infolist();wanted=[f'{i:03d}/chart'+e for i in range(244)for e in EXT];ck([q.filename for q in li]==wanted and all((q.external_attr>>16)==0o100644 and q.file_size<100_000_000 for q in li),'wrong members or roles')
  for i in range(244):unpack(z,m,i)
def leaf(m,i,work):
 ck(0<=i<244 and work.is_absolute()and not work.exists(),'single new original only');work.mkdir()
 with zipfile.ZipFile(D/'charts.zip')as z:files=unpack(z,m,i,work)
 os.chdir(work);sys.path.insert(0,str(D/'kernel'));from check_z3_lra_proof_extended import Checker,COUNTS
 from bounded_bdd_replay import install
 from audit_spokes import audit
 ck(not ({'z3','numpy','scipy','sympy'}&sys.modules.keys()),'search or numerical solver not allowed')
 inv=J(read(D/'inventory.json'));src=inv['source_orbits'][i];p=P('chart');st=J(read(p.with_suffix('.status.json')))
 ck(type(i)is int and st['status']=='unsat'and st['graph']==137 and st['row0_book']==128 and st['row0_required']is True and st['books']is None and E(src)==E({'board':st['source'],'spare':st['spare']}) and src['board'][3]==512,'historical physical scope')
 ck(st['strict_source']is True and st['allow_other_pair_ties']is True and not any(st.get(k)for k in('pair_floor','pure_pairs','lex_peer','max_row_size','pareto_exits','proved_large_book_bound','large_book_theorem_bound')),'unlicensed source assumption')
 ck(type(st['terminal_source'])is bool and type(st.get('minimal_gift_source',False))is bool and type(st.get('first_clique_cash',False))is bool,'untyped selector')
 ck(st.get('first_clique_cash',False)is (i in m['upstream']['isolated_first_clique_eta']['applies_only_to']) and st.get('minimal_gift_source',False)is (i==222),'unapproved conditional inlet')
 cuts=J(read(p.with_suffix('.cuts.json')));kinds=Counter(r['kind']for r in cuts);ck(set(kinds)<=set(('complete','funded','improvement','ordinary_stock','ordinary_improvement','terminal_pareto')),'unknown exit')
 if kinds['terminal_pareto']:ck(st.get('terminal_pareto_cuts')is True and st['terminal_source']is True,'unlicensed terminal source')
 install();COUNTS.clear();e=Checker(p.with_suffix('.farkas.json'),False).run(p.with_suffix('.smt2'),p.with_suffix('.proof.smt2'))
 ck(e['result']=='exact proof checked'and e['all_forty_positive_price_premises_verified']is True,'not original price proof');g=audit(p,D/'inventory.json');ck(g['prefix']=='chart'and g['smt_sha256']==files['.smt2']and E(g['exit_kinds'])==E(dict(kinds)),'source/price mismatch')
 ck(all(hh(p.with_suffix(k))==v for k,v in files.items()),'original chart changed during verification')
 result={'original_index':i,'native_exact_result':e,'physical_source_licence':{k:v for k,v in g.items()if k!='prefix'},'true_input_sha256':files}
 ck(H(E(result))==m['projected_expected_source_sha256'][f'{i:03d}'],'actual typed original differs from independent target')
 print(E(result).decode(),end='')
def cmd(*args,check=True):
 return subprocess.run([sys.executable,'-IBS',*map(str,args)],env={'HOME':'/nonexistent','LC_ALL':'C','PATH':os.defpath},stdin=subprocess.DEVNULL,stdout=subprocess.PIPE,stderr=None,check=check)
def zeros(m):
 return {'scope':'G137 only','originals_repriced':0,'whole_W74':False,'all_244_canonical_sources_repriced':False,'input_manifest_sha256':PIN}
def main():
 ck(__debug__ and sys.flags.isolated and sys.flags.no_site and sys.dont_write_bytecode,'invoke python3 -IBS')
 if len(sys.argv)==4 and sys.argv[1]=='_price_one':
  m=material(True);leaf(m,int(sys.argv[2]),P(sys.argv[3]));return
 ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('mode',choices=('bind','full'));ap.add_argument('absolute_new_directory',type=P);ns=ap.parse_args()
 new=ns.absolute_new_directory;ck(new.is_absolute() and new.resolve()==new and new.parent.is_dir() and not new.exists()and not new.is_symlink()and not new.is_relative_to(D.parent),'new unshared external absolute output required')
 m=material();new.mkdir();allbytes(m);out=zeros(m)
 if ns.mode=='full':
  # Execute all prerequisites in this same new namespace. Never read caller-supplied receipts.
  g=D/'general-k4';a=g/'original-k4-105-exact.tar.xz';hand=cmd(g/'check_admission.py',a).stdout
  for mut in ('swap-role','reuse-common'):ck(cmd(g/'check_admission.py',a,'--mutation',mut,check=False).returncode!=0,'hand licence accepts '+mut)
  put(new/'general-k4-hand.log',hand);cmd(g/'replay.py',a,new/'general-k4')
  ck(hh(new/'general-k4/summary.json')==m['upstream']['general_no_individual_k4']['fresh_summary_sha256']and hh(new/'general-k4/replay.log')==m['upstream']['general_no_individual_k4']['fresh_raw_output_sha256'],'105-case general prerequisite failed')
  cmd(D.parent/'first-clique/check-clique.py','fresh',new/'first-clique.json');cl=J(read(new/'first-clique.json'));ck(cl['five_chart_prices_replayed_here']is True and cl['fresh_chart_outputs_sha256']==m['upstream']['isolated_first_clique_eta']['raw_output_sha256'],'scoped eta prerequisite failed')
  sys.path.insert(0,str(D/'kernel'));from verify_source_inventory import verify
  inv=J(read(D/'inventory.json'));cc=J(read(D/'graph-catalogue.json'))[137]
  ck(inv['graph']==137 and inv['row0_book']==128 and inv['row0_required']is True and inv['books']is None and cc['id']==137 and cc['edges']==[[0,1],[0,2],[0,8],[1,2],[1,8],[2,5],[2,6],[2,7],[2,8]],'physical graph mismatch')
  cov=verify(D/'inventory.json');ck(cov['physical_sources']==2307 and cov['orbits']==244 and cov['automorphisms']==24,'physical coverage');cov.pop('inventory');put(new/'G137-physical-domain.json',E(cov))
  roster={};tot=Counter();kinds=Counter();receipts=new/'native';receipts.mkdir()
  for i in range(244):
   with tempfile.TemporaryDirectory(dir=new)as scratch:
    raw=cmd(P(__file__).resolve(),'_price_one',str(i),P(scratch)/'work').stdout
   y=J(raw);s=f'{i:03d}';ck(type(y['original_index'])is int and y['original_index']==i and E(y)==raw and H(raw)==m['projected_expected_source_sha256'][s],'wrong original report');put(receipts/(s+'.json'),raw);roster[s]=H(raw)
   gate=y['physical_source_licence'];tot.update(source_charts=1,physical_maps=gate['cut_count'],literal_head_guards=gate['literal_cut_guards'],arithmetic_certificates_with_chart_multiplicity=y['native_exact_result']['unique_arithmetic_certificates']);kinds.update(gate['exit_kinds'])
  counts=dict(tot,exit_kinds=dict(kinds));ck(E(counts)==E(m['expected_totals']) and H(E(roster))==m['projected_expected_roster_sha256'],'full comparison failed')
  material();put(new/'roster.json',E(roster));out.update(originals_repriced=244,all_244_canonical_sources_repriced=True,source_sha256=H(E(roster)),counts=counts,general_no_individual_k4_fresh_charts=105,conditional_first_clique_fresh_charts=5,physical= cov)
 out['mode']=ns.mode;publish(new/'RESULT.json',E(out))
if __name__=='__main__':main()
