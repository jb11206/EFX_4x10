"""Read source and recorded chart identities. Does not execute the W56 census, a price checker or Lean."""
import ast, io, json, re, sys, tarfile, stat, hashlib
from pathlib import Path
if not __debug__ or not(sys.flags.isolated and sys.flags.no_site and sys.dont_write_bytecode):raise SystemExit('use python3 -IBS')
def need(ok,s):
 if not ok:raise ValueError(s)
def h(b):return hashlib.sha256(b).hexdigest()
def enc(x):return(json.dumps(x,sort_keys=True,separators=(',',':'))+'\n').encode()
def pin(p,sha):
 need(p.resolve()==p and stat.S_ISREG(p.stat().st_mode),'not an ordinary checked file');b=p.read_bytes();need(h(b)==sha,'wrong '+p.name);return b
wires={'G02':['de760721a83530224e7d387bb4f66c3d14a8a9380c69f1e1d50832afe3d21c6f','42704a12c507c20ffad8c80b40bd458f7069cc459b1ea2f90e62e1e0cb737c9f'],'G08':['1bf2ab76e99844e350b75997b540e1332f0d5e2d620dbb83ae0b56c27dee9247','73b7457f8ef53064bc09cda096bf16caa61c16aafeab58bbf83fe21543960788'],'G12':['2bfca5c88e3e8af8a0f61c6b3b47547d7d61996d27b704153c872754d61dd748','10fc67137681ed5a468ad1aaf234a8665ddc479ae61d9edf3194f727775be20f']}
def get(root,g):
 p=root/'graphs'/g;parts=sorted(p.glob('part-*'));need([x.name for x in parts]==['part-%03d'%i for i in range(len(parts))]and all(x==x.resolve() and x.is_file() for x in parts),'wrong part location');z=b''.join(x.read_bytes()for x in parts);need(h(z)in wires[g],'unknown graph bytes')
 out={}
 with tarfile.open(fileobj=io.BytesIO(z),mode='r|*')as t:
  for m in t:
   if m.isdir():continue
   n=m.name.removeprefix('./');need(m.isreg()and not m.issparse()and n not in out and not Path(n).is_absolute()and '..'not in Path(n).parts and m.size<1500000,'wrong graph member');out[n]=t.extractfile(m).read()
 return out
def one(f,last):
 xs=[k for k in f if k.endswith(last)];need(len(xs)==1,'ambiguous source '+last);return f[xs[0]]
def has(b,*patterns):
 for p in patterns:need(p.encode()in b,'missing recorded source clause')
def run(w56,w74):
 sources={}; proj={}; cuts={}; hist={}
 marker='original-single-marker-aperture-weak-badness-full-proof-2026-12-05.md';cyclic='original-real-marked-reserve-family-cyclic-exchange-2026-12-05.md'
 names={marker:('4d710f895e3be6f45853799297e6658e59e90cf75f580c304eb69a7a32129770',17,'finite-gap.md'),cyclic:('bad379d16da4b2975f94b6314d4c7ed8551e0c85c57e9b86eef9e5fb665711c4',16,'cyclic-family.md')}
 for g in ('G08','G12'):
  f=get(w56,g)
  for k,(sha,num,local)in names.items():
   b=one(f,'/'+k);need(h(b)==sha,'wrong full hand source');piece=b''.join(b.splitlines(keepends=True)[:num]);need(local not in proj or proj[local]==piece,'neighbouring hand source differs');proj[local]=piece;sources[local]=[sha,num,h(piece)]
  if g=='G08':
   hist['G08']={};driver=f['export/replay.sh'];has(driver,'"$p/checker.py" lib all "$p/capsules.json"','$(cat "$p/expected")','sha256sum -c SHA256SUMS')
   for n,b in f.items():
    if not n.endswith('/source-map.md'):continue
    d=n.removesuffix('source-map.md');sha=h(f[d+'checker.py']);ph=h(f[d+'capsules.json']);expected=f[d+'expected'].decode().strip()
    has(b,sha,ph,expected); need(re.search(r'\bExtract signed first Python fence',b.decode()),'different source-map mode')
    hist[g][d.split('/')[-2]]=[sha,ph,expected]
   need(len(hist[g])==11,'source-map domain')
  else:
   driver=f['export/replay.sh'];has(driver,'cat data/w113.payload','sources/w113.py lib all -','6de287294509a639af415cbe197630101920bc4ea50f506a654ae8f4f1d4fbc6','sha256sum -c SHA256SUMS')
   sh=h(f['export/data/w113.payload']);need(sh=='47fc387f12f1e589d7eda334bf6ae0813a6cf838c588478af6e52a43444a61fa','wrong W113 bytes');has(one(f,'h4-complete-original-role-join-2026-12-05.md'),sh,'Read source first Python fence');hist[g]={'w113':[h(f['export/sources/w113.py']),sh]}
 w3=pin(w74/'modules/graph0/source/PROOF.md','deb9a150396e6ab8453828169daa479166b4561aefd6468ea0b9e80383c6823a')
 has(w3,'Among the maximisers, maximise the sum of own utilities','m_W < w_W(U) = η_W < f_W','same f and ordinary price rows apply to all nominations')
 f=get(w56,'G02');s=f['library/seven_actual.py'];need(h(s)=='6098a766d6df1a90a53f0178babc71fa6b6fcde3297ce0629764220a2c29fe74','board basis')
 has(s,'COLD=tuple(P for P in subsets(ORD,2)if P not in BOOK)','R=old[0]','for n in range(3,S.bit_count()+1):U.update(subsets(S,n))','U.update(x for x in old[1:]if x!=H and x.bit_count()>2)','if Z==R:continue','[f(0,Z,H), f(0,R,Z),*[f(0,P,Z)for P in COLD]]')
 has(f['library/boards.py'],'from abstract import Forms,goods,heads,subsets,H,ORD','ROWPERMS=tuple((0,)+p','old=CARDS[k]','if old[i]==H:M[i].update','C0.append([Fm.strict(i,q,old[i])for q in heads(S)for i in (1,2,3)if old[i]!=H])')
 has(f['library/eta_discounted_stock_base.py'],'if R[0]==old[0]:continue','veto=[f(0,old[0],R[0])]','veto.extend(-f(r,R[r],H)for r in eye if r)')
 for name,sh,ph,lh,ans,geom,hand in [('ids23','6ef0a02ae714c80d0843e5f62762ff8460621191fdde97cde4e94cbfaa095468','0c0906a9120098dc3089df4828f3c34eb64459d518a3a1e46ea83f021889e9c0','2f31e6b55be8af4348c67c468c30d580120039cc1c871545b61032332bd45964','be2e933eb70f53f2ba8e9a3c5b0525f85c93d3c4dc16fe9483268fba25b11216',36,[49,28,31,24]),('ids711','49092242d47a7146a27dc4e6ee6476a4e5089dc27c7c942669f8d7c329e35525','5cd1e420ac7bf5d0d5024dcde0f70cd1044a88d7a70e7143ce38d0485f8ee5dc','e02844d4a398b624aa0811af7e4e4569e95fbd7b1232a6bfda765414f25bb631','4401cdd325170d032dd88695604d2e02ef754236112b3650d5f0eb796ffeaaec',126,[49,21,32,30])]:
  d='cases/h2-w96-'+name+'/';ch=f[d+'checker.py'];pay=f[d+'capsules.json'];log=f[d+'ROOT-COLD.log'];need([h(ch),h(pay),h(log)]==[sh,ph,lh],'changed W96 role')
  has(ch,'W=96','d.remove(W)','supports.add((W,*v))','for j,k in combinations((t for t in A if t!=i),2)','if any(x>>p&1 and y>>q&1','if F>>k&1 and all(D[b[i],k]&D0[i]&F for i in A)','if Z==F:return I0,F','D={(m,i):sum(1<<j for j,Y in enumerate(M)if has_rank(G[m],X-Y,Y-X))','assert all(row[1]&96==row[2]&96==row[3]&96==0','F,C=validate(m.board(i,Z')
  has(log,'fixed and cyclic hand 0 10','30408ad1de6fd02a932f1893b5610430cb7c396d62e9549baa2b90313623e85b','1f15eb01d0dc9ce1c5390ac5a2d32e5a4ea2eb1fc3cfc9f93685bd47297f3351',str(geom)+' 132 0a76d013f1e8a255a607e97bc9316da83c2b62c004fe2f26947acca6684589e7',ans)
  ff=[l for l in log.splitlines()if l.startswith(b'FRESH ')];need(len(ff)==1 and ff[0].endswith(ans.encode()),'wrong saved outcome')
  has(ff[0],"'original true spare swap': "+str(hand[0]),"'original stock from actual retained trio': "+str(hand[1]),"'original strict eta gain from actual old quiet trio': "+str(hand[2]),"'plain actual source': "+str(hand[3]))
  rows=json.loads(pay);ids=[]
  for i,s,pack in rows:
   need(h(pack.encode())==s and json.loads(pack)[0]==i,'mismatched chart row');ids.append(i)
  lr=next(n for n in ast.walk(ast.parse(ch))if isinstance(n,ast.Assert)and isinstance(n.test,ast.Compare)and isinstance(n.test.left,ast.Name)and n.test.left.id=='RS')
  need(ids==ast.literal_eval(lr.test.comparators[0]) and len(ids)==len(set(ids))==hand[3],'wrong residual scope')
  cuts[name]={'labelled_supports':geom,'source_rooms':132,'spare_swap_retained_stock_eta_gain_exact':hand,'price_chart_ids':ids,'historical_output':ans,'checker_sha256':sh,'price_input_sha256':ph,'log_sha256':lh}
 return proj,{'note':'source comparison only; historical values are not fresh numerical results','physical_graph':'01 02 03 04 05 12 16','required_strict_profile':'positive ordinary subset-generic prices; fixed strict common h and no complete EFX or four-funded EFX partial','w3_every_row_input_sha256':h(w3),'source_excerpts':sources,'distinct_h2_roles':cuts,'cyclic_hand_books':10,'fence_description_records':hist,'current_numeric_runs':0}
def main():
 need(len(sys.argv)==3,'inspect.py W56-reader W74-reader');here=Path(__file__).resolve().parent;p,r=run(*(Path(x).resolve()for x in sys.argv[1:]))
 for n,b in p.items():need((here/n).read_bytes()==b,'altered hand extract')
 need((here/'source.json').read_bytes()==enc(r),'wrong source table');print('G02 height two: the two W96 source inlets and the separate cyclic rank-family inlet match. No graph proof was run.')
if __name__=='__main__':
 try:main()
 except (ValueError,OSError,KeyError,IndexError,StopIteration,tarfile.TarError)as e:raise SystemExit('REFUSED: '+str(e))
