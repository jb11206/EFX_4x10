"""W82 original same-nominee native proof. Python 3 / C++17, no solver. Run in an empty directory."""
import json,sys,hashlib,subprocess,tempfile,tarfile,io,os,shutil
from pathlib import Path as P
D=P(__file__).resolve().parent
H=lambda b:hashlib.sha256(b).hexdigest()
G=lambda b:hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
J=lambda p:json.loads(p.read_bytes())
def origin(root):
 x=(D/'BANK.json').read_bytes();assert H(x)=='d4d5cc4899fb88799fc3542569ca0f70a961525a4184a327b32ca5faf2bcd4a5';a=json.loads(x);b=bytearray()
 for n,k,h in a['parts']:
  assert P(n).name==n;v=(D/'parts'/n).read_bytes();assert len(v)==k and H(v)==h;b.extend(v)
 assert H(b)==a['archive_sha256'];fs=a['files'];seen=set()
 with tarfile.open(fileobj=io.BytesIO(b),mode='r|gz')as t:
  for m in t:
   n=m.name;assert n in fs and n not in seen and not P(n).is_absolute()and '..'not in P(n).parts and m.isfile()and fs[n][0]==m.size
   raw=t.extractfile(m).read();assert G(raw)==fs[n][1];p=root/n;p.parent.mkdir(exist_ok=True,parents=True);p.write_bytes(raw);seen.add(n)
 assert seen==set(fs)
def go(root,tag):
 a,b,c,d,e,f=[next(root.glob('*-'+v+'-*'))for v in ('a','b','c','d','e','f')];z=a/'final';sc=root/'PRO082-COVER-CHARTS05-07-EXACT.tar.xz';fc=root/'PRO082-FULLCORE-DIAMOND-EXACT.tar.xz'
 def run(path,*args,eq=None,end=None,cwd=None):
  cmd=[sys.executable,'-ISB',str(path),*map(str,args)];proc=subprocess.run(cmd,cwd=cwd or path.parent,stdout=subprocess.PIPE);x=proc.stdout
  if proc.returncode:print(x[-2000:].decode(errors="replace"),file=sys.stderr,flush=True);raise AssertionError((path,proc.returncode))
  if eq is not None:assert x==eq.read_bytes(),(path,eq,H(x))
  if end:assert end in x,(path,x[-1000:])
  return x
 def untar(tar,target):
  target.mkdir(parents=True,exist_ok=True)
  with tarfile.open(tar,'r|xz')as t:
   seen=set()
   for m in t:
    n=P(m.name);assert not n.is_absolute()and '..'not in n.parts and n not in seen and(m.isdir()or m.isfile());seen.add(n);q=target/n
    if m.isdir():q.mkdir(exist_ok=True,parents=True)
    else:q.parent.mkdir(parents=True,exist_ok=True);q.write_bytes(t.extractfile(m).read())
 if tag=='physical':
  out=root/'assessment';out.mkdir();x=run(z/'whole48.py',eq=z/'cut-48/DISPATCH.json');(out/'48-root.json').write_bytes(x)
  raw=run(b/'domain.py');assert H(raw)=='e46a1f6c39bd1b60512d66bf75b9c9422677c7f35a26ecbbea76f14f6909f68f';(out/'graph-domain.json').write_bytes(raw)
  run(root/'check-physical-placements.py',out,end=b'48 9375 48 9375');run(root/'check-m2-cover.py',out,end=b'144');run(c/'m2-physical.py',out/'graph-domain.json',eq=c/'M2-PHYSICAL.json');return H(x)
 if tag=='historical' or tag.startswith('history-src-') or tag=='history-bind':
  from collections import Counter
  corp=root/'historical-native';old=J(c/'PRIOR-19-OF-48.json');sel=old['prior_authority_complete_ids']
  pick=int(tag.rsplit('-',1)[-1])if tag.startswith('history-src-')else None;assert pick is None or pick in sel
  complete=[];sums=Counter()
  for rec in old['input_archives']:
   if pick is not None and pick not in rec['completed_ids']:continue
   tar=root/rec['archive'];assert H(tar.read_bytes())==rec['sha256'];untar(tar,corp);loc=corp/rec['folder'];T=loc/'ORIGINAL-SOURCE-TREES.json';A=loc/'EXACT-REPLAY-SUMMARY.json';assert H(T.read_bytes())==rec['source_tree_sha256'] and H(A.read_bytes())==rec['historical_offline_receipt_sha256'];m=J(T);nom=J(A);found=[];subtotal=Counter()
   if tag=='history-bind':continue
   src=loc/'replay_cover_splits.py';assert H(src.read_bytes())=='a032a10599b4aecf472161e7d4c0cbf6831be3ede95b72b24a00be697faf4cc2'
   for entry in m['charts']:
    j=entry['case']
    if pick is not None and j!=pick:continue
    assert j in rec['completed_ids'];sm=loc/'one-original.json';summary=loc/'one-fresh.json';sm.write_text(json.dumps({'schema':m['schema'],'charts':[entry]}));driver=src
    if j in (5,22,26,44,46):
     # Same original generator and exact signed kernels; compare the *entire*
     # canonical JSON stream, not hashes or an approximation, and free the
     # reconstruction before loading the certificate.
     code=src.read_text();a0='    require(encoded(actual) == encoded(expected),';a1="    certificate = artifact(directory, node['certificate'], node['certificate_sha256'])";assert code.count(a0)==code.count(a1)==1
     fn='''    import tempfile, gc
    def same_json(left, right):
        with tempfile.TemporaryFile() as one, tempfile.TemporaryFile() as two:
            for obj,out in [(left,one),(right,two)]:
                for piece in json.JSONEncoder(separators=(',', ':'),sort_keys=True).iterencode(obj):
                    out.write(piece.encode('ascii'))
                out.seek(0)
            while True:
                u=one.read(131072);v=two.read(131072)
                if u!=v:return False
                if not u:return True
    require(same_json(actual,expected),'''
     code=code.replace(a0,fn).replace(a1,"    del expected, actual;gc.collect()\n"+a1)
     for nm,line in [('physical reconstruction',"    expected = construction.root_record"),('original certificate',"    certificate = artifact"),('exact price proof',"    if certificate.get('schema')")]:
      assert line in code;code=code.replace(line,"    print('NATIVE PHASE',"+repr(nm)+",flush=True)\n"+line,1)
     if j in (22,26,44):
      src0=src.read_text();first=src0.index('    expected = construction.root_record');last=src0.index(a1,first);orig=src0[first:last];assert "actual = {key: data[key] for key in expected_keys}"in orig and "require(encoded(actual) == encoded(expected)"in orig
      with_disk="""    import tempfile,gc
    def emit_to_disk(value, sink):
        encoder=json.JSONEncoder(separators=(',', ':'),sort_keys=True)
        for word in encoder.iterencode(value):sink.write(word.encode('ascii'))
        sink.seek(0)
    with tempfile.TemporaryFile() as actual_bytes, tempfile.TemporaryFile() as expected_bytes:
        emit_to_disk({key:data[key]for key in expected_keys},actual_bytes)
        del data;gc.collect()
        print('NATIVE PHASE original generator (source temporarily released)',flush=True)
        expected=construction.root_record(entry['module'],entry['case'],words,assumptions)
        emit_to_disk(expected,expected_bytes);del expected;gc.collect()
        while True:
            a=actual_bytes.read(131072);b=expected_bytes.read(131072)
            require(a==b,'original source reconstructed canonical bytes differ')
            if not a:break
    print('NATIVE PHASE reload identical source, exact signed arithmetic',flush=True)
    data=artifact(directory,node['source'],node['source_sha256'])
"""
      code=src0[:first]+with_disk+src0[last:]
      marker='def read_json_bytes(raw):';assert code.count(marker)==1;code=code.replace(marker,"# Resource-bounded representation only. The original frozen builder, signed checker,\n# coverage, arithmetic and RUP code remain unchanged.\nimport itertools\ndef _compact_json(value):\n    globals0=json\n    def convert(x):\n        tp=type(x)\n        if tp in (list,tuple):return [convert(y)for y in x]\n        if tp is dict:\n            parsed={}\n            for k,y in x.items():\n                kk=k if type(k)is str else next(iter(globals0.loads(globals0.dumps({k:None}))))\n                if kk in parsed:raise ValueError('duplicate JSON-canonical dictionary key')\n                parsed[kk]=convert(y)\n            return parsed\n        if tp in (str,bool,int,float)or x is None:return x\n        raise TypeError('not standard physical JSON: '+str(tp))\n    def chunks(x):\n        buf=bytearray()\n        for token in globals0.JSONEncoder().iterencode(x):\n            buf.extend(token.encode('ascii'))\n            if len(buf)>=65536:\n                n=len(buf)//65536*65536\n                for i in range(0,n,65536):yield bytes(buf[i:i+65536])\n                del buf[:n]\n        if buf:yield bytes(buf)\n    result=convert(value)\n    if any(u!=v for u,v in itertools.zip_longest(chunks(value),chunks(result))):raise ValueError('canonical physical representation changed')\n    return result\nassert _compact_json({'x':(7,True,None),3:{4:'p'}})==json.loads(json.dumps({'x':(7,True,None),3:{4:'p'}}))\nconstruction.canonical=_compact_json\n"+'\n'+marker)
      for anch in ('        descriptor = construction.base_descriptor','    data = artifact(directory, node[','        emit_to_disk({key:data[key]','        expected=construction.root_record'):
       assert anch in code;indent=anch[:len(anch)-len(anch.lstrip())];code=code.replace(anch,indent+"print('W82 exact phase',"+repr(anch.strip())+',flush=True)\n'+anch,1)
     if j in (22,26,44):
      bb=loc/'research/exact_engine/replay_forms_bool.py';btext=bb.read_text();assert "raw=json.dumps(normalise_source(data),separators=(',',':'),sort_keys=True).encode()"in btext and 'return hashlib.sha256(raw).hexdigest()'in btext
      marker='def read_json_bytes(raw):';assert code.count(marker)==1;code=code.replace(marker,"# Keep the original validation of all scalar forms and clause indices. Emit precisely the same canonical JSON bytes to hashlib (without a single giant string and its encoded copy). This changes representation only.\nimport importlib\nold_digest=construction.source_digest\nnormalise_native=old_digest.__globals__['normalise_source']\ndef streaming_source_digest(data):\n    normal=normalise_native(data);d=hashlib.sha256();chunk=bytearray()\n    for part in json.JSONEncoder(sort_keys=True,separators=(',',':')).iterencode(normal):\n        chunk.extend(part.encode('ascii'))\n        if len(chunk)>=65536:d.update(chunk);chunk.clear()\n    d.update(chunk)\n    return d.hexdigest()\nassert streaming_source_digest({'forms':[None],'clauses':[[1],[-1]]})==old_digest({'forms':[None],'clauses':[[1],[-1]]})\nconstruction.source_digest=streaming_source_digest\n"+'\n'+marker)
     # The physical comparison has finished before the price checker starts. Release only its dead metadata; the original price/Boolean kernels receive exactly the same forms, clauses and certificate.
     marker="    certificate = artifact(directory, node['certificate'], node['certificate_sha256'])";old="    source = {'forms': data['forms'], 'clauses': data['clauses']}"
     assert code.count(marker)==code.count(old)==1
     code=code.replace(old,"    source = {'forms': forms_kept, 'clauses': clauses_kept}").replace("in data['forms']), 'real-only","in forms_kept), 'real-only")
     code=code.replace(marker,"    import gc\n    forms_kept=data['forms'];clauses_kept=data['clauses'];del data\n    construction._base.cache_clear();gc.collect()\n"+marker)
     if j==44 and pick==44 and os.environ.get('W82_SEPARATELY_CHECKED_44_POSITIVE')=='yes':
      evidence=P('/out/stages/history-signed-leaves/44-r-plus.json').read_bytes();assert H(evidence)=='97e47d87da4959c7ff9a3fcfcde86fcdeacd326f8f84be886ea6fedf06500091';ev=json.loads(evidence);node44=entry['tree']['positive'];assert ev['archive']==rec['sha256']and ev['source_tree']==rec['source_tree_sha256']and ev['source']==node44['source_sha256']and ev['certificate']==node44['certificate_sha256']and H((loc/node44['source']).read_bytes())==ev['source']and H((loc/node44['certificate']).read_bytes())==ev['certificate']
      line44=ev['positive_raw_line'];assert H(line44.encode())=='77f1786c17361a5e620c0682964e9913d3a725627990e216fe663f6363aaa978';row44=json.loads(line44.split('PASS LEAF ')[1]);assert row44 in nom['records']and (row44['case'],row44['module'],row44['tree_address'],row44['assumptions'])==(44,entry['module'],'r+',[50])and node44['assumptions']==[50]and entry['tree']['negative']['assumptions']==[-50]
      mark44='                stats = check_leaf(manifest.parent, entry, node, assumptions)';assert code.count(mark44)==1;keep44={k:v for k,v in row44.items()if k not in ('case','module','tree_address')}
      code=code.replace(mark44,"                if case==44 and address=='r+':\n                    require(assumptions==[50] and node=="+repr(node44)+",'previous positive signed source mismatch');stats="+repr(keep44)+"\n                else:\n    "+mark44)
     driver=loc/'native-stream-check.py';driver.write_text(code)
    log=run(driver,sm,'--summary',summary,end=('PASS ORIGINAL CHART '+str(j)+' leaves ').encode());v=J(summary);want=[x for x in nom['records'] if x['case']==j];assert not v['complete_all_48'] and v['records']==want and want and v['remaining_charts']==[i for i in range(48)if i!=j];q=v['totals'];assert q['charts']==1 and q['certified_leaves']==len(want) and q['split_nodes']==len(want)-1
    found.extend(v['records']);subtotal.update(q);complete.append(j)
    if pick is not None:
     ack={'case':j,'archive_sha256':rec['sha256'],'all_source_tree_sha256':rec['source_tree_sha256'],'original_entry_sha256':H(json.dumps(entry,sort_keys=True,separators=(',',':')).encode()),'fresh_records':v['records'],'totals':q,'stdout_sha256':H(log)}
     if j==44 and os.environ.get('W82_SEPARATELY_CHECKED_44_POSITIVE')=='yes':ack['resumed_separate_native_leaf_receipt']={'r+':'97e47d87da4959c7ff9a3fcfcde86fcdeacd326f8f84be886ea6fedf06500091','r-':'freshly_run_here'}
     raw=(json.dumps(ack,sort_keys=True,separators=(',',':'))+'\n').encode();print('W82 HISTORICAL ORIGINAL DATA '+raw.decode().strip(),flush=True);return H(raw)
   assert found==nom['records']and dict(subtotal)==nom['totals'];sums.update(subtotal)
  assert pick is None
  if tag=='historical':assert sorted(complete)==sel and dict(sums)==old['historically_verified_arithmetic_totals']
  run(c/'audit.py',root,eq=c/'PRIOR-19-OF-48.json');return H(run(c/'entry.py',corp,e/'PAID-ANCHOR-ENTRY.md',eq=c/'ENTRY-19-OF-48.json'))
 if tag=='m2-prior':
  run(root/'replay_matching_two_base.py',end=b'"checked_charts": 271');d0=root/'m2-historical';untar(fc,d0);loc=next(d0.iterdir());run(loc/'audit_fullcore_chart_exhaustion.py');return H(run(loc/'replay_fullcore_sources.py',end=b'PASS ALL REMAINING FULL-CORE SOURCE CHARTS'))
 if tag=='m2-diamond':return H(run(c/'join-m2.py','diamond',root,fc,'--cold',eq=c/'DIAMOND-WHOLE.json'))
 if tag=='m2-k4':
  from collections import Counter
  n=c/'k4';recv=J(n/'K4-NEW.json');ids=[];bodies=unsplit=0;cnt=Counter()
  for group,expected,manifest in J(n/'NATIVE-ARCHIVES.json')['disjoint_manifests']:
   q=n/group;m=q/'manifest.json';assert H(m.read_bytes())==manifest;raw=run(n/'cold-fast.py',m,eq=q/'COLD.json');assert H(raw)==expected;v=json.loads(raw);ids+=v['completed_actual_source_ids'];bodies+=v['source_price_portfolio_bodies'];unsplit+=v['completed_before_offer_split'];cnt.update(v['checked_counts'])
   assert all(v[k]==recv[k]for k in ('worksheet','remaining_native_originals','aggregate_physical_edges','only_asserted_W_paid_pairs','possible_genuine_shortest_offers'));print('W82 original M2 K4 price subset',group,H(raw),flush=True)
  assert sorted(ids)==recv['completed_actual_source_ids']==list(range(261)) and dict(cnt)==recv['checked_counts']and bodies==recv['source_price_portfolio_bodies']and unsplit==recv['completed_before_offer_split']
  return H(run(c/'join-m2.py','k4',root,fc,eq=c/'K4-WHOLE.json'))
 if tag=='m2-join':return H(run(c/'join-all-m2.py',root,fc,eq=c/'M2-FULL.json'))
 if tag=='six-a':
  ms=[a/f'native-chart-{j}/PACK.json'for j in (0,1,2,3,4,8)];raw=run(a/'portable.py',sc,*ms);assert len([l for l in raw.splitlines() if l.startswith(b'VERIFIED ')])==6;return H(run(a/'six-whole.py',eq=a/'A-SIX-WHOLE.json'))
 if tag=='pilot-e35':
  import runpy
  n=e/'native';g='35-graph';return runpy.run_path(str(D/'small-e.py'))['check'](n,sc,n/('stage-'+g)/'manifest.json',n/('STAGE-'+g.upper()+'-COLD.json'),True,True)
 if tag=='seven-e-bind':return H(run(e/'native/join-seven.py',eq=e/'native/ORIGINAL-SEVEN.json'))
 if tag=='seven-e' or tag.startswith('seven-e-'):
  from collections import Counter
  n=e/'native';acc=Counter();ids=[];seats=[];man=[];cold=J(n/'NATIVE-SEVEN-COLD.json')
  for g in ('29-graph','30-graph','3132','33','34-graph','35-graph'):
   if tag!='seven-e'and tag!='seven-e-'+g:continue
   m=n/('stage-'+g)/'manifest.json';q=n/('STAGE-'+g.upper()+'-COLD.json')
   if g.endswith('-graph'):
    import runpy
    raw=runpy.run_path(str(D/'small-e.py'))['check'](n,sc,m,q,tag!='seven-e')
   else:raw=run(n/'replay-plus.py',sc,m,eq=q)
   v=json.loads(raw);acc.update(v['original_numerical_check']);ids+=v['complete_original_chart_ids'];seats+=v['independently_paid_roots_or_actual_offers'];man+=v['manifest_sha256']
   print('W82 original E subset',g,H(raw),flush=True)
   if tag!='seven-e':return H(raw)
  assert len(ids)==len(set(ids)) and len(seats)==len(set(map(tuple,seats))) and sorted(ids)==cold['complete_original_chart_ids'] and sorted(seats)==cold['independently_paid_roots_or_actual_offers'] and dict(acc)==cold['original_numerical_check'] and man==cold['manifest_sha256']
  return H(run(n/'join-seven.py',eq=n/'ORIGINAL-SEVEN.json'))
 if tag=='nine-f' or tag.startswith('nine-f-'):
  import runpy
  x=runpy.run_path(str(D/'small-f.py'));n=f/'native82'
  if tag=='nine-f':return x['join'](n,[x['single'](n,j)for j in x['keys']])
  j=int(tag.rsplit('-',1)[-1]);p=x['single'](n,j);raw=(json.dumps(p,sort_keys=True,separators=(',',':'))+'\n').encode();print('W82 F ORIGINAL DATA '+raw.decode().strip(),flush=True);return H(raw)
 if tag=='four-d' or tag.startswith('four-d-'):
  ids=(17,19,27,28)if tag=='four-d'else (int(tag.rsplit('-',1)[-1]),);raw=b''.join(run(d/'cold/offline.py',sc,d/f'whole/pack-{j}/MANIFEST.json',end=('WHOLE '+str(j)+' ').encode())for j in ids);rows=[l.split()for l in raw.splitlines()if l.startswith(b'WHOLE ')];assert [int(l[1])for l in rows]==list(ids);hs=[H((d/f'whole/CHART-{j}-WHOLE.json').read_bytes())for j in ids];assert [l[-1].decode()for l in rows]==hs;return H((json.dumps(list(zip(ids,hs)),separators=(',',':'))+'\n').encode())
 if tag=='supplier-16':return H(run(a/'d16/portable19.py',sc,end=b'19 physical signed cases verified'))
 if tag=='supplier-18a' or tag.startswith('supplier-18a-'):
  from collections import Counter
  d=f/'from-d-18-k9';orig=d/'replay-one.py';assert H(orig.read_bytes())=='270f4021387938516ba2eb991a3a37e20531f8a8fd57ea06fb6fb715008bfab2'
  names=('2-3-512_2-5-512','2-3-512_2-512-5','2-512-3_2-5-512','2-512-3_2-512-5');q=orig.read_text();mark='  terms,cs=project(18,2,9';assert q.count(mark)==1
  nom_file=d/'OFFER-18-K9-COLD.json';nom=J(nom_file);assert H(nom_file.read_bytes())=='a954ceb0ad674a921e4d42e8115503b4a43e8c5270e00896d57df7430b7e7a68';tot=Counter()
  # Check all original tree signs in each run, then reconstruct precisely the assigned unmodified numerical leaf.
  for i,key in enumerate(names):
   if tag!='supplier-18a' and int(tag.rsplit('-',1)[-1])!=i:continue
   s=q.replace(mark,"  if k!="+repr(key)+":return\n"+mark);mark2=" walk([]);assert seen==set(body)";assert s.count(mark2)==1;s=s.replace(mark2,mark2+" and {k for k,v in body.items()if 'physical_sign'not in v}=="+repr(set(names)))
   # Keep the entire signed-tree incidence and both orientations. Do not retain unselected multi-megabyte proofs when the native walk is checking a single real leaf.
   old_body='body=json.loads(z)';old_end='all_leaf_inputs_sha256=h(z)';assert s.count(old_body)==s.count(old_end)==1;s="def selected_signed_body(raw,selected):\n text=raw.decode('utf-8');decoder=json.JSONDecoder();i=0;assert text[i]=='{';i+=1;members={}\n while text[i]!='}':\n  key,i=decoder.raw_decode(text,i);assert type(key)is str and key not in members and text[i]==':';entry,i=decoder.raw_decode(text,i+1)\n  if key==selected or 'physical_sign' in entry:members[key]=entry\n  else:members[key]={'assumptions':entry['assumptions']}\n  del entry\n  if text[i]=='}':break\n  assert text[i]==',';i+=1\n assert text[i:].strip()=='}' and selected in members\n return members\n"+s.replace(old_body,"packed_sha=h(z);body=selected_signed_body(z,"+repr(key)+");del z,b").replace(old_end,'all_leaf_inputs_sha256=packed_sha')
   a=d/'one-bound-signed-leaf.py';a.write_text(s);raw=run(a);v=json.loads(raw);counts=v.pop('verified_counts');assert v=={k:z for k,z in nom.items()if k!='verified_counts'} and counts.pop('two_way_literal_price_splits')==3 and counts['signed_leaves']==1;tot.update(counts)
   if tag!='supplier-18a':
    r=(json.dumps({'index':i,'axis':key,'math':counts,'tree_sha256':v['all_leaf_inputs_sha256']},sort_keys=True,separators=(',',':'))+'\n').encode();print('W82 K9 LEAF DATA '+r.decode().strip(),flush=True);return H(r)
  tot['two_way_literal_price_splits']=3;assert dict(tot)==nom['verified_counts'];return H(nom_file.read_bytes())
 if tag=='supplier-18b' or tag.startswith('supplier-18b-'):
  from collections import Counter
  d=f/'from-d-18-k257';orig=d/'replay.py';whole=d/'whole-offer.py';nomfile=d/'HOT-ALL-COLD.json';nom=J(nomfile);routes=nom['original_conditional_axes'];results=[]
  assert H(orig.read_bytes())=='24064fc09b7201a198d8fd8eab5078bdc6e4cad751fec9f84a3129d2511e3bc8' and H(whole.read_bytes())=='d08b68d692748c3c95fa9679394013026fc25014ab4297f018dc27aaac6be2a8' and H(nomfile.read_bytes())=='f05139c6e94943f492e33f5b729af4bbdd52e70583cda41dac2181c602138939' and len(routes)==3
  q=orig.read_text();mark='axes.append(ax);r,cl=project';assert q.count(mark)==1
  if tag!='supplier-18b-bind':
   for i,route in enumerate(routes):
    if tag!='supplier-18b'and int(tag.rsplit('-',1)[-1])!=i:continue
    # Read the same original three hot signed arms; retain the full numerical payload of precisely the arm being priced.
    original_body='body=json.loads(z)';original_end='packed_raw_sha256=h(z)';assert q.count(original_body)==q.count(original_end)==1
    small='def selected_hot(raw,route):\n text=raw.decode(\'utf-8\');dec=json.JSONDecoder();assert text.startswith(\'{"hot":[\');i=len(\'{"hot":[\');arr=[];matched=0\n while text[i]!=\']\':\n  row,i=dec.raw_decode(text,i);assert isinstance(row,list)and len(row)==2 and isinstance(row[0],dict)and isinstance(row[0][\'guards\'],list)\n  if row[0][\'guards\']==route:arr.append(row);matched+=1\n  else:arr.append([{\'guards\':row[0][\'guards\']},[]])\n  del row\n  if text[i]==\']\':break\n  assert text[i]==\',\';i+=1\n assert text[i:].strip()==\']}\' and matched==1\n return {\'hot\':arr}\n'+q.replace(original_body,'packed_sha=h(z);body=selected_hot(z,'+repr(route)+');del z,b').replace(original_end,'packed_raw_sha256=packed_sha')
    ap=d/'one-hot-branch.py';ap.write_text(small.replace(mark,"axes.append(ax);\n   if [list(x)for x in ax]!="+repr(route)+":continue\n   r,cl=project"));raw=run(ap,'hot-all');v=json.loads(raw);counts=v.pop('counts');assert v=={k:x for k,x in nom.items()if k!='counts'}and counts['backbone_RUP_additions']>0 and counts['exact_zero_sum_lemma_instances']>0;results.append(counts)
    if tag!='supplier-18b':
     rr=(json.dumps({'index':i,'axis':route,'math':counts,'tree_sha256':v['packed_raw_sha256']},sort_keys=True,separators=(',',':'))+'\n').encode();print('W82 K257 AXIS DATA '+rr.decode().strip(),flush=True);return H(rr)
   agg=Counter()
   for c0 in results:agg.update(c0)
   assert len(results)==3 and dict(agg)==nom['counts'];output_hot=dict(nom,counts=dict(agg))
  else:
   # A resumed external join must give us the three genuine checked leaf summaries as input.
   rr0=J(P('/out/stages/k257-arms/fresh-all.json'));assert rr0==nom;output_hot=rr0
  joined=d/'verified-hot-local.json';joined.write_bytes((json.dumps(output_hot,sort_keys=True,separators=(',',':'))+'\n').encode());w=whole.read_text();start="raw=subprocess.check_output([sys.executable,'-ISB',D/'replay.py','hot-all'])";assert w.count(start)==1;ap=d/'bind-fresh-hot.py';ap.write_text(w.replace(start,"raw=(D/'verified-hot-local.json').read_bytes()"));return H(run(ap,eq=d/'ORIGINAL-18-K257-WHOLE-OFFER.json'))
 if tag=='supplier-20':return H(run(c/'d20/offline.py',sc,c/'M2-FULL.json',eq=c/'d20/D20-J12-WHOLE.json'))
 if tag.startswith('d-local-'):
  j=tag.rsplit('-',1)[-1];assert j in ('16','18','20');r=run(d/'cold/offline-stages.py',sc,j,end=b'COLD TRUE ORIGINAL '+j.encode());nom=d/'whole'/('CHART-'+j+'-WHOLE.json');val=H(nom.read_bytes());assert r.splitlines()[-1].decode()=='COLD TRUE ORIGINAL '+j+' '+val;return val
 if tag=='d-bind' or tag.startswith('d-bind-'):
  loc=root/'d-bind-source';untar(sc,loc);os.environ['W82_VERIFIED_ORIGINAL_SOURCE']=str(next(loc.iterdir()));run(d/'cold/verify-suppliers.py');core=d/'cold/seven.py';source=core.read_text();nomfile=d/'whole/D-SEVEN-ORIGINALS.json';nom=J(nomfile);alljs=[16,17,18,19,20,27,28];want=[int(tag.split('-')[-1])]if tag!='d-bind'else alljs;fresh=[]
  for j in want:
   mark=" j=o['index'];_,_,_,old,z=k.source(j)";assert source.count(mark)==1;one=source.replace(mark, " j=o['index']\n if j!="+str(j)+":continue\n _,_,_,old,z=k.source(j)");piece=one.index('out=dict(worksheet=82,complete_original_chart_ids=');one=one[:piece]+"assert len(items)==1;print(json.dumps(items[0],sort_keys=True,separators=(',',':')))\n"
   ap=d/'cold/one-real-source-bind.py';ap.write_text(one);raw=run(ap);v=json.loads(raw);assert v==next(i for i in nom['originals_with_sources']if i['chart']==j);fresh.append(v)
   if tag!='d-bind':return H(raw)
  assert fresh==nom['originals_with_sources']and sum(v['true_veto_offer_count']for v in fresh)==nom['number_of_independently_addressed_offers']==52 and alljs==nom['complete_original_chart_ids'];return H(nomfile.read_bytes())
 raise ValueError(tag)
STAGES=['physical','historical','m2-prior','m2-diamond','m2-k4','m2-join','six-a','seven-e','nine-f','four-d','supplier-16','supplier-18a','supplier-18b','supplier-20','d-local-16','d-local-18','d-local-20','d-bind']

def canonical_summary(passed):
 assert set(passed)==set(STAGES) and all(isinstance(x,str)and len(x)==64 for x in passed.values())
 expected={'physical':'58eda75b79a2d564a3393b339bad5a74f38183fc56dcf4aeb37073e7a01840ef','historical':'6dec4867cf7855b90b1a6d1925fe53dfc84a7ea4d331cf78cb4385d7f22a8ca7','m2-diamond':'d7d770098dd2b1a6891dfedfe8aa9902a41a179a5531da90d91d04e41e9ebfe5','m2-k4':'274ef76f1aeef8a5e6ab1dae3e962f4d61111076ab23a5b1933ac19852463a82','m2-join':'2cc73cf7d416cbe5b71631959c776b6cd4a9be2058d43f6ba05ac35c98a33670','six-a':'829406b7cbf6126196831719942b147a9ced1374c242afadb3d3091f8a0605d1','seven-e':'fefee8b6e9da240ed3864d4d396834e7c087044071bfb8ca5986b19eff19bcce','nine-f':'a35ef733d29d1757cc15a60698e89bc076b1aa0326f4968d7341c82760ceb99b'}
 assert all(passed[k]==v for k,v in expected.items())
 return {'worksheet':82,'all_original_price_checks':True,'scope':'exactly ten funded physical pairs, triangle, minimum cover three, at least three pair-active rows; unchanged selected payer at her original marker','selected_source_orbits':48,'relative_labelled_source_position_weight':9375,'prior_signed_sources':19,'prior_signed_leaves':23,'new_native_source_orbits':29,'source_orbits_whose_whole_root_was_proved_directly':4,'source_orbits_whose_every_actual_offer_was_proved':25,'matching_two_auxiliary_labelled_graphs':4032,'matching_two_native_bd_positions':624,'additional_matched_full_core_cases':22,'stage_roster':STAGES,'immutable_canonical_math_joins':expected,'all_eighteen_original_stage_receipts':dict(sorted(passed.items())),'lean':False}

if __name__=='__main__':
 seq=sys.argv[1:]or STAGES;assert set(seq)<=set(STAGES)|{'seven-e-bind','pilot-e35'}|{'seven-e-'+g for g in ('29-graph','30-graph','3132','33','34-graph','35-graph')}|{'four-d-'+str(i)for i in (17,19,27,28)}|{'d-bind-'+str(i)for i in (16,17,18,19,20,27,28)}|{'supplier-18b-bind'}|{'supplier-18b-'+str(i)for i in range(3)}|{'supplier-18a-'+str(i)for i in range(4)}|{'history-bind'}|{'history-src-'+str(j)for j in (5,6,7,9,10,11,12,13,14,15,21,22,23,24,25,26,44,46,47)}|{'nine-f-'+str(j)for j in (36,37,38,39,40,41,42,43,45)}and len(seq)==len(set(seq));results={}
 for tag in seq:
  with tempfile.TemporaryDirectory()as tmp:
   root=P(tmp);origin(root);results[tag]=go(root,tag)
  print('W82 original native PASS',tag,results[tag],flush=True)
 if seq==STAGES:
  summary=canonical_summary(results);raw=(json.dumps(summary,sort_keys=True,separators=(',',':'))+'\n').encode();expected=(D/'EXPECTED-NATIVE-SUMMARY.json').read_bytes();assert H(expected)=='17e9627b9b4331caf23c5ba95d85917d8503e5d5535254515377da6f307da1f1' and raw==expected;print('W82 all authentic native stages passed; standalone receipt SHA256 '+H(raw),flush=True);sys.stdout.buffer.write(raw);sys.stdout.flush()
