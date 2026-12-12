"""Check every actual original E price address using the authentic E numerical code in separate processes. No search, modified inference or assumed cached verdict."""
from pathlib import Path as P
from collections import Counter
import json,sys,subprocess,tempfile,hashlib,lzma,base64,os,shutil
H=lambda raw:hashlib.sha256(raw).hexdigest();J=lambda p:json.loads(p.read_bytes());encode=lambda x:(json.dumps(x,sort_keys=True,separators=(',',':'))+'\n').encode()
def items(raw):
 # Source archives are canonical compact JSON arrays. Parse each untouched item with the standard decoder, do not retain adjacent proofs.
 text=raw.decode('utf-8');dec=json.JSONDecoder();assert text.startswith('[');i=1
 while i<len(text) and text[i]!=']':
  entry,j=dec.raw_decode(text,i);yield entry;i=j
  if text[i]==']':break
  assert text[i]==',';i+=1
 assert text[i:].strip()==']'
def chosen(raw,target):
 b=[];seen=set()
 for p in items(raw):
  k=tuple(p[x]for x in ('j','c','y'));assert k not in seen;seen.add(k)
  b.append(p if k==target else {x:p[x]for x in ('j','c','y')})
 assert target in seen;return b
def check(n,sc,m,official,named,pilot=False):
 original=n/'replay-plus.py';oh=H(original.read_bytes());assert oh=='d3dd7b2b4ef2101ff05bf415c1246074710a7f005656c33bbd773117d1cc7900';nom=J(official);manifest=J(m);mh=H(m.read_bytes());assert nom['manifest_sha256']==[mh];packed=[]
 for p,sha in manifest['parts']:
  assert P(p).name==p;b=(m.parent/p).read_bytes();assert H(b)==sha;packed.append(base64.b64decode(b.strip(),validate=True))
 raw=lzma.decompress(b''.join(packed));assert H(raw)==manifest['raw_sha256'];inputs={};cost={}
 for p in items(raw):
  a=tuple(p[x]for x in ('j','c','y'));v=encode(p);assert a not in inputs;inputs[a]=H(v);cost[a]=len(v)
 keys=sorted(inputs);assert list(map(list,keys))==nom['independently_paid_roots_or_actual_offers'];del p,v,raw,packed
 import gc;gc.collect()
 # Only this private resumed *named* group may obtain genuine earlier individual stdout.
 # A clean default reader does not resume: all numeric operands must run.
 vault=P(os.environ['W82_E_NUMERIC_RESUME'])/mh if named and 'W82_E_NUMERIC_RESUME'in os.environ else None
 if vault:vault.mkdir(parents=True,exist_ok=True)
 code=original.read_text();mk=" for f,n in [('cold-menu-rows.cpp','menu'),('cold-rup.cpp','rup'),('cold-rows-tier.cpp','rows'),('graph-rup.cpp','graph-rup')]:subprocess.run(['c++','-O2','-std=c++17',D/f,'-o',t/n],check=True)";assert code.count(mk)==1
 # The original C++ programs are compiled once per group, from the same authenticated source, flags, and compiler.
 with tempfile.TemporaryDirectory()as tmp:
  dest=P(tmp);pp={}
  for name,binary in [('cold-menu-rows.cpp','menu'),('cold-rup.cpp','rup'),('cold-rows-tier.cpp','rows'),('graph-rup.cpp','graph-rup')]:
   target=dest/binary;subprocess.run(['c++','-O2','-std=c++17',n/name,'-o',target],check=True);pp[binary]=H(target.read_bytes())
  k="seen.add((j,c,y));M,bs,cc,old,z=k.source(j)";assert code.count(k)==1;pre=''
  template=code.replace(mk," import shutil\n binpath=Path("+repr(str(dest))+")\n for nm,hh in "+repr(pp)+".items():\n  q=binpath/nm;assert H(q.read_bytes())==hh;shutil.copyfile(q,t/nm);(t/nm).chmod(0o700)")
  import inspect
  oldbody="body=json.loads(u)";assert template.count(oldbody)==1;template=template.replace(oldbody,"body=chosen(u,TARGET);del u,raw")
  template="import json\n"+inspect.getsource(items)+inspect.getsource(chosen)+template
  template=template.replace(k,"seen.add((j,c,y))\n   if (j,c,y)!=TARGET:continue\n   matched.append([j,c,y]);chosen_input=H((json.dumps(p,sort_keys=True,separators=(',',':'))+'\\n').encode());M,bs,cc,old,z=k.source(j)")
  for dest0,name in [('  for p in body:', 'authenticate all actual original addresses'),('   matched.append([j,c,y]);','matched real original offer, reconstruct the actual agent market'),("   if p.get('strong_stock') is", 'original market rebuilt, verify signed and strong physical guards'),("    cl,count=module('gv'", 'check original graph'),('    n,e,f=ver([j,c,y]', 'check original physical words and exact prices')]:
   assert dest0 in template;indent=dest0[:len(dest0)-len(dest0.lstrip())];template=template.replace(dest0,indent+"print('NATIVE E PHASE',"+repr(name)+",flush=True,file=sys.stderr)"+chr(10)+dest0,1)
  cut=template.index('print(json.dumps(dict(worksheet=82');template=template[:cut]+"""assert matched==[list(TARGET)]
print(json.dumps(dict(only_priced=matched[0],chosen_original_body_sha256=chosen_input,all_checked_native_port_addresses=sorted(seen),native_original_ids=sorted(ids),source_archive_sha256=H(archive.read_bytes()),manifest_sha256=man,individual_original_numerical_check=stats),sort_keys=True,separators=(',',':')))
"""
  counts=Counter();failed=[];accepted=[]
  for a in sorted(keys,key=lambda a:(cost[a],a)):
   nm='-'.join(map(str,a))+'.json';vp=(vault/nm)if vault else None
   if vp and vp.is_file():
    pay=J(vp);s=pay['stdout'].encode();assert pay['zero_exit']and pay['sha256']==H(s)and pay['native_script_sha256']==oh and pay['manifest_sha256']==mh
   else:
    script=n/'one-actual-e-offer.py';script.write_text('TARGET='+repr(a)+';matched=[]\n'+template)
    result=subprocess.run([sys.executable,'-IBS',str(script),str(sc),str(m)],cwd=n,stdout=subprocess.PIPE,stderr=subprocess.PIPE)
    if result.returncode:
     if result.returncode in(-9,137)or any(x in result.stderr for x in(b'MemoryError',b'cannot allocate memory',b'bad_alloc',b'SIGKILL')):
      print('Bounded E price memory stop for original offer',a,result.stderr[-1200:].decode(errors='replace'),flush=True);failed.append(a)
      if pilot:break
      continue
     print(result.stderr[-1600:].decode(errors='replace'),file=sys.stderr);raise AssertionError(('genuine original E offer',a,result.returncode))
    s=result.stdout
   z=json.loads(s);assert z['only_priced']==list(a)and z['chosen_original_body_sha256']==inputs[a]and z['all_checked_native_port_addresses']==list(map(list,keys))and z['native_original_ids']==nom['complete_original_chart_ids']and z['manifest_sha256']==[mh]and z['source_archive_sha256']==nom['authenticated_source_archive_sha256']
   if vp and not vp.exists():
    q=vp.with_suffix('.part');q.write_bytes(encode({'native_script_sha256':oh,'manifest_sha256':mh,'zero_exit':True,'stdout':s.decode(),'sha256':H(s)}));q.replace(vp)
   counts.update(z['individual_original_numerical_check']);accepted.append(list(a));print('W82 true E price address',a,H(s),flush=True)
   if pilot:return H(s)
  if failed:raise MemoryError('genuine original E operands still outstanding: '+repr(failed))
  accepted.sort();assert accepted==nom['independently_paid_roots_or_actual_offers']and dict(counts)==nom['original_numerical_check']
  out={'worksheet':82,'complete_original_chart_ids':z['native_original_ids'],'number_complete':len(z['native_original_ids']),'independently_paid_roots_or_actual_offers':accepted,'original_numerical_check':dict(counts),'authenticated_source_archive_sha256':z['source_archive_sha256'],'manifest_sha256':[mh],'whole_worksheet':False}
  v=encode(out);assert v==official.read_bytes();return v
