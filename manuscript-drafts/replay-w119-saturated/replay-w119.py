"""Run from the release checkout; provide a NEW empty-work path and Python 3.12+, with assertions on."""
from pathlib import Path
import base64,sys,subprocess,json,hashlib,tarfile,io,os,itertools,concurrent.futures
D=Path(__file__).resolve().parent; C=D.parent/'replay-shared-cap-ten'
def must(v,msg):
 if not v: raise ValueError(msg)
def sha(b):return hashlib.sha256(b).hexdigest()
def git(b):return hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
def untar(p,d,limit):
 with tarfile.open(p)as t:
  mm=t.getmembers();nm=[Path(x.name)for x in mm];must(len(set(nm))==len(nm) and sum(x.size for x in mm)<=limit and all((x.isfile()or x.isdir()) and not Path(x.name).is_absolute() and '..' not in Path(x.name).parts for x in mm),'unsafe archive')
  t.extractall(d,filter='data')
def member(t,n):
 mm=[x for x in t if str(Path(x.name))==n];must(len(mm)==1 and mm[0].isfile(),'missing/duplicate '+n);return t.extractfile(mm[0]).read()
def run(n,*args):
 with (logs/(n+'.log')).open('wb')as f:
  z=subprocess.run([sys.executable,'-IBS',*map(str,args)],cwd=out,env={'PATH':os.defpath,'LC_ALL':'C','HOME':'/nonexistent'},stdout=f,stderr=subprocess.STDOUT)
 must(z.returncode==0,'failed '+n+' (read '+str(logs/(n+'.log'))+')')
must(sys.version_info>=(3,12) and not sys.flags.optimize and len(sys.argv)==2,'usage: python3 -IBS replay-w119.py NEW_DIRECTORY')
out=Path(sys.argv[1]).resolve();must(not out.exists() and not out.is_relative_to(D.parent.parent),'fresh directory outside checkout required');out.mkdir();logs=out/'logs';logs.mkdir();s=out/'sources';s.mkdir()
pt=D/'parts';names=['w119.part%02d.b64'%i for i in range(13)];must(set(names)=={p.name for p in pt.iterdir()},'W119 source-part roster changed');a=out/'original-sources.tar.xz';a.write_bytes(b''.join(base64.b64decode((pt/n).read_bytes().strip(),validate=True)for n in names));must(sha(a.read_bytes())=='d3c2b910b37b54243191d01f37cf0c5302ed816ab3b7568e6edfd013e9c947a5','W119 original source bytes changed');untar(a,s,12*1024**2)
srcs=json.loads((s/'ORIGINAL-SOURCES.json').read_bytes())['required_original_program_and_price_files']
must(len(srcs)==74 and len({f['reader_path'] for f in srcs})==len(srcs),'wrong original file list')
for z in srcs:must(git((s/z['reader_path']).read_bytes())==z['original_git_blob'],z['reader_path'])
def cap():
 bs={'assemble.py':'80b333e4b79174767b09c39f3a84615029717b94','replay.py':'7f0d238b493da795ee7b4f97053ac10ba44fea53','row-cap-hand.tar.xz':'ac91209669f6c6e76948cf3e2f86b3c11e9f4dbe','single-k4-five-exact.tar.xz':'f4a72b20166a2c05fc968d089b2f44c62970b847','HAND-LICENCE.md':'35e6cd2d452d4cff1f9bed2543bca026964fc869'}
 for n,h in bs.items():must(git((C/n).read_bytes())==h,'wrong shared original '+n)
 big=out/'cap-ten.tgz';run('cap-assemble',C/'assemble.py',big);want=out/'cap-math';want.mkdir();untar(C/'row-cap-hand.tar.xz',want,1024**2);hand=want/'mathematics/row-cap';pins=json.loads((hand/'constructors.json').read_bytes());proj=out/'cap-constructors';proj.mkdir();first=C/'single-k4-five-exact.tar.xz'
 with tarfile.open(big)as b:
  for selector,h in pins.items():
   name,rest=selector.split('/',1)
   if name=='first':
    with tarfile.open(first)as v:code=member(v,rest)
   else:
    lib=member(b,'efx-root-cap-ten-package/evidence/'+name+'.tar.xz')
    with tarfile.open(fileobj=io.BytesIO(lib),mode='r:xz')as v:code=member(v,rest)
   must(sha(code)==h,'wrong constructor '+selector);z=proj/selector;z.parent.mkdir(parents=True,exist_ok=True);z.write_bytes(code)
 run('cap-hand',hand/'check_admission.py',proj);run('cap-numerical',C/'replay.py',big,first,out/'cap-numerical')
def active():
 run('W119-prices',s/'replay-native.py',out/'native')
with concurrent.futures.ThreadPoolExecutor(max_workers=2)as ex:
 a,b=ex.submit(cap),ex.submit(active);a.result();b.result()
def j(p):return json.loads(p.read_bytes())
capr=j(out/'cap-numerical/summary.json');must(capr['necessary_rooted']['charts']==521 and capr['shifted_first_clique']['charts']==5,'cap inputs incomplete')
allpairs={frozenset(x)for x in itertools.combinations(range(9),2)};graphs=[]
for hubs in allpairs:
 g={p for p in allpairs if p&hubs}; must(len(g)==15 and {u for u in allpairs if all(u&p for p in g)}=={hubs},'saturation or physical cover error')
 must(all(any(p not in g for p in allpairs if p<=set(four))for four in itertools.combinations(range(9),4)),'K4 premise failed')
 graphs.append(frozenset(g))
must(len(set(graphs))==36,'wrong distinct physical labelled 15-edge two-cover graphs')
r=out/'native/receipts';A=j(r/'three.json');B=j(r/'four.json');H=j(r/'positive.json')
must(len(A['canonical_original_sources'])==5 and A['possible_offers']==13 and A['source_price_portfolio_bodies']==8 and A['exact_spoke_authors']==3 and A['globally_funded_pure_leaf_tripod']==False,'wrong three author inlet')
must(B['real_spoke_authors']==4 and B['no_funded_all_leaf_triple_at_any_row'] and B['complete_actual_source_ids']==list(range(22)) and B['candidate_offers']==97 and B['price_bodies']==41,'wrong four author inlet')
must(H['W_core_sign_unspecified'] and H['W_guaranteed_funds']==[5,28] and H['whole_three_authors_positive_tripod'] and H['whole_four_authors_positive_tripod'] and H['all_price_bodies']==245 and H['fully_checked_source_orbits']==235,'wrong funded triple inlet')
e=sorted(sum(1<<a for a in p)for p in allpairs if p&{0,1});must(sorted(B['physical_edges'])==sorted(H['original_graph_physical_edges'])==e,'misaligned physical edge set')
receipt={'theorem':'No saturated fifteen-edge two-hub ordinary graph at the genuine W2/W3 marked obstruction; covers the W119 original leaf and reuses the two-author hand at W116.','physical_saturated_graphs_on_nine_labels':36,'W116':'Exactly two pair-active, hence exactly two spoke authors after original cap; hand only. Already separately covered.','W119':'At least three pair-active; exactly two spoke authors permitted, otherwise cold three, cold four or one shared genuinely funded triple.','three_cold':{'sources':5,'candidate_offers':13,'price_bodies':8},'four_cold':{'sources':22,'candidate_offers':97,'price_bodies':41},'three_and_four_hot':{'sources':235,'candidate_offers':1469,'price_bodies':245,'native_runs_credited':1},'shared_cap_actual_mark':{'rooted_necessary':521,'shifted_first_clique':5},'native_receipt_sha256':{p.stem:sha(p.read_bytes())for p in sorted(r.iterdir())},'proof_assistant_run':False,'unrestricted_existence_proved':False}
(o:=out/'W119-summary.json').write_text(json.dumps(receipt,indent=2,sort_keys=True)+'\n');print(o.read_text().strip());print('W119',sha(o.read_bytes()))
