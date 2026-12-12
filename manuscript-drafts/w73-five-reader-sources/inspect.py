"""Read bounded ordinary files and report source identities only. Does not import or execute a W73 programme."""
from pathlib import Path
import hashlib,json,re,stat,sys
D=Path(__file__).resolve().parent
PIN='41491b258bd4951f5322e955d04041c7a094f83cb13a5f78c75bcaaaa8390139'
H=lambda b:hashlib.sha256(b).hexdigest()
G=lambda b:hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
def need(x,s):
 if not x:raise ValueError(s)
def canon(x):return(json.dumps(x,sort_keys=True,separators=(',',':'),allow_nan=False)+'\n').encode()
def pairs(v):
 x={}
 for k,w in v:need(k not in x,'duplicate JSON field');x[k]=w
 return x
def J(b):return json.loads(b,object_pairs_hook=pairs,parse_constant=lambda _:(_ for _ in()).throw(ValueError('non-finite JSON')))
def read(p,limit=350000):
 s=p.lstat();need(stat.S_ISREG(s.st_mode)and s.st_nlink==1 and 0<s.st_size<=limit and not any(q.is_symlink()for q in p.parents),'nonordinary, linked, empty or oversized input')
 return p.read_bytes()
def safe(n):
 return isinstance(n,str) and n.isascii() and all(re.fullmatch(r'[A-Za-z0-9_][A-Za-z0-9_.+-]*',x)for x in n.split('/'))
def schemas(a,docs):
 z=a['input_roles']
 for t,k in [(5,'join-type-5'),(6,'join-type-6')]:
  sc=z[k];rows=docs[sc['shelf']];need(type(rows)is list and len(rows)==len(sc['masks']),'wrong number of role rows')
  for i,r in enumerate(rows):
   need(type(r)is dict and set(r)==set(sc['keys']),'wrong role row schema')
   m=r['mask'];need(type(m)is int and m==sc['masks'][i]and r['receipt']==f'generated/roles/t{t}/{m}/role.json'and re.fullmatch(r'[0-9a-f]{64}',r['sha256']),'wrong role, order or generated address')
 sr=z['verify-types'];rv=docs[sr['registry_shelf']];need(type(rv)is list and len(rv)==10,'wrong type count')
 for t,v in enumerate(rv,1):
  need(set(v)==set(sr['keys'])and type(v['type'])is int and v['type']==t and v['receipt']==f'T{t}.json' and v['whole_flag']==sr['complete_type_field_by_id'][str(t)] and re.fullmatch(r'[0-9a-f]{64}',v['native_sha256']),'wrong type or type receipts schema')
 xr=z['run-native'];sel=docs[xr['separate_runtime_selector']['shelf']];need(canon(sel)==canon({'representative':1,'height':8}),'wrong type-10 selector or typed values')
 lock=docs[xr['lower_and_upper_131']['shelf']];need(set(lock)=={'sha256'}and type(lock['sha256'])is list and len(lock['sha256'])==len(set(lock['sha256']))==4 and all(re.fullmatch(r'[0-9a-f]{64}',w)for w in lock['sha256']),'missing 131 commitments')
 j=z['join-128'];p=docs[j['prior_supplier']['shelf']];c=docs[j['complementary_supplier']['shelf']]
 need(set(p)==set(j['prior_supplier']['keys'])and set(c)==set(j['complementary_supplier']['keys']),'swapped or missing genuine 128 inputs')
 need((p['worksheet'],p['T'],p['original_W_exact_mask'])==(73,5,128)and(c['worksheet'],c['T'],c['mask'])==(73,5,128)and c['all_original_sources_in_author']==247 and c['only_W_funded_pair']==6 and p['whole_W_class']is False and c['whole_author_by_this_ten_alone']is False,'wrong 128 geometry, subreceipt or credit')
 def triples(v):
  need(type(v)is list and all(type(w)is list and len(w)==3 and all(type(n)is int for n in w)for w in v),'nonphysical offer triple')
  return set(map(tuple,v))
 u=triples(p['fully_paid_actual_source_offers']);v=triples(c['admitted_original_source_offers']);need((len(u),len(v),len(u|v))==(601,10,611)and not u&v,'not the disjoint original 128 offers')
 need(set(p['complete_actual_source_ids'])|set(c['true_source_ids'])==set(range(247)) and set(p['complete_actual_source_ids']).isdisjoint(c['true_source_ids']),'wrong real source orbit union')
def bank_structure(rows,anchors):
 need(type(rows)is list and len(rows)==1758,'wrong 1,758 source-index row count')
 m={}
 for v in rows:
  need(type(v)is list and len(v)==3 and safe(v[0]) and isinstance(v[1],str) and re.fullmatch(r'[0-9a-f]{40}',v[1]) and isinstance(v[2],str) and re.fullmatch(r'[0-9a-f]{64}',v[2]),'invalid source-index row')
  n,g,d=v;need(n not in m,'duplicate physical input');m[n]=(g,d)
 roots={}
 for tag,q in anchors.items():
  suffix='/'+q['member'];matches=[n[:-len(suffix)]for n,ids in m.items()if n.endswith(suffix)and '/'not in n[:-len(suffix)]and ids==(q['git_blob'],q['sha256'])]
  need(len(matches)==1,'missing, swapped or duplicate authenticated family anchor');roots[tag]=matches[0]
 need(len(roots)==len(set(roots.values()))==6,'source-family roots coincide');return roots,m
def rebind(a,templ,raw):
 rows=J(raw);roots,m=bank_structure(rows,a['six_family_anchors'])
 index=a['bank_index'];need(index['bytes']==len(raw)and canon(rows)==raw and H(raw)==index['sha256'],'source-index byte pin; do not use historical or partially repinned index')
 for tag,root in sorted(roots.items()):
  find=(tag+"=I/'@"+tag+"@'").encode();need(templ.count(find)==1 and templ.count(('@'+tag+'@').encode())==1,'wrong template locator count');templ=templ.replace(find,(tag+"=I/'"+root+"'").encode())
 for key,z in a['programs'].items():
  if key=='run-native':continue
  addr=z['source_target'].replace('@D@',roots['D']);need(addr in m and m[addr][1]==z['exact_bound_source_sha256'],'inner source omitted or repinned')
 z=a['programs']['run-native'];need(len(templ)==z['exact_bound_source_bytes']and H(templ)==z['exact_bound_source_sha256'],'reconstructed driver is not byte-exact')
 return H(templ)
def inspect(shelf,idx=None):
 raw=read(D/'SOURCE-ABI.json');need(H(raw)==PIN,'changed schema manifest');a=J(raw);pg=a['programs']
 # Five inert sources only; no cast of their textual code into executable Python.
 root=D/'programs';need(not root.is_symlink()and all(p.is_file()and not p.is_symlink()for p in root.iterdir()) and {str(p.relative_to(D))for p in root.iterdir()}=={v['file']for v in pg.values()},'unexpected or missing source programme')
 bs={}
 for k,v in pg.items():
  q=read(D/v['file']);need(len(q)==v['bytes_in_folder']and H(q)==v['sha256_in_folder'],'changed programme or template')
  if k!='run-native':need(H(q)==v['exact_bound_source_sha256'],'changed inner programme')
  bs[k]=q
 store={n:read(shelf/n)for n in a['seven_exact_shelf_inputs']};docs={n:J(q)for n,q in store.items()};schemas(a,docs)
 for n,v in a['seven_exact_shelf_inputs'].items():need(H(store[n])==v,'source record digest mismatch')
 for k in ('join-type-5','join-type-6'):
  reg=docs[a['input_roles'][k]['shelf']]
  for v in reg:
   q=read(shelf/v['receipt'].removeprefix('generated/'));need(H(q)==v['sha256'],'real original role missing or wrong')
 result={'format':a['format'],'unchanged_inner_programme_bytes_verified':4,'outer_source_template_verified':True,'three_source_registers_and_29_role_files_verified':True,'bank_index_bound':idx is not None,'driver_recovered_in_memory_sha256':rebind(a,bs['run-native'],read(idx))if idx is not None else None,'bank_members_read_or_authenticated_by_this_command':0,'scientific_replay':False}
 return result
if __name__=='__main__':
 args=sys.argv[1:]
 if args[:1]==['inspect']and len(args)==2:res=inspect(Path(args[1]))
 elif args[:1]==['bind-index']and len(args)==3:res=inspect(Path(args[1]),Path(args[2]))
 else:raise SystemExit('usage: inspect.py inspect SHELF | bind-index SHELF ORIGINAL-FILES.json; no native execution mode')
 print(canon(res).decode(),end='')
