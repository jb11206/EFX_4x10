"""Check the three reuse rules, the original recorded output lines and all signed fingerprint translations. No pricing."""
from pathlib import Path
from collections import Counter
import argparse,copy,hashlib,json,re
D=Path(__file__).resolve().parent;H=lambda b:hashlib.sha256(b).hexdigest();pack=lambda obj:(json.dumps(obj,sort_keys=True,separators=(',',':'))+'\n').encode()
class Refused(ValueError):pass
def need(v,e):
 if not v:raise Refused(e)
def file(n):
 p=D/n;need(p.is_file()and p.resolve()==p and p.parent==D,'not a direct ordinary evidence file');return p.read_bytes()
def data():
 raw=file('index.json');need(H(raw)=='a68434ac002bafcdc068c0d38aafd3ea91bb2f76a43d905c2f881b7b37ffd808','different index edition');idx=json.loads(raw);parts={}
 for n,[size,h]in idx['files'].items():
  b=file(n);need(len(b)==size and H(b)==h,'changed '+n);parts[n]=b
 pair=json.loads(parts['operands.json']);recipes=list(map(json.loads,parts['recipes.jsonl'].splitlines()));texts=list(map(json.loads,parts['recorded-signed-text.jsonl'].splitlines()));return idx,pair,recipes,texts
def verify(idx,ops,recipes,texts):
 h=lambda k:isinstance(k,str)and bool(re.fullmatch('[0-9a-f]{64}',k))
 eq=lambda p:p[0]==p[1];arr=[(x,x)if type(x)is str else tuple(x)for x in ops['identities']];need(len(arr)==1937 and all(len(x)==2 and h(x[0])and h(x[1])for x in arr),'invalid operand position');common=ops['common_to_every_unit'];need(len(common)==len(set(common))==22 and all(eq(arr[i])for i in common),'changed common mathematical source')
 need(idx['height_five_q08_included']is False and idx['candidate_physical_reader_accepted']is False,'claim expanded beyond evidence');need(len(recipes)==382 and len(texts)==66 and [r['unit']for r in recipes]==list(range(382)),'incomplete source registry');cold={r['unit']:r['recorded_text'].encode()for r in texts};need(len(cold)==66,'duplicate signed record');objects=set();visited=set();ns=Counter();bs=Counter();signed=set()
 for r in recipes:
  i=r['unit'];k=r['kind'];before=r['old_output'];after=r['expected_output'];books=list(map(tuple,r['originals']));need(h(before)and h(after)and all(len(b)==4 and tuple(sorted(b))==b and all(type(x)is int and 0<=x<128 for x in b)and max(x.bit_count()for x in b)==4 for b in books),'non-height-four or invalid source book')
  need(len(books)==len(set(books))and books and not objects.intersection(books),'repeated original');objects.update(books);ids=r['operand_positions'];need(ids==sorted(set(ids))and all(type(j)is int and 0<=j<len(arr)for j in ids)and r['scope_operand']in ids,'changed role coverage');visited.update(ids);ns[k]+=1;bs[k]+=len(books);need(H(f'{i} PASS {len(books)} {before}\n'.encode())==r['recorded_line'],'not the recorded baseline return')
  if k=='unchanged':
   need(i not in cold and before==after and h(r['unchanged_input_set'])and all(eq(arr[t])for t in ids),'ordinary checker or input changed')
  elif k=='physical-census':
   need(i not in cold and h(r['candidate_input_set'])and before==after and len({r['census_operand'],r['result_operand'],r['checker_operand']})==3 and all(x in ids and eq(arr[x])for x in [r['census_operand'],r['result_operand'],r['checker_operand']])and arr[r['result_operand']][0]==before and type(r['nominee'])is int and 0<=r['nominee']<4,'changed actual physical censuses or nomination')
  else:
   need(k=='signed'and i in cold and h(r['mathematical_payload'])and h(r['candidate_input_set']),'unknown signed recipe');signed.add(i);p0,p1=arr[r['payload_operand']];o0,o1=p0.encode(),p1.encode();need(r['payload_operand']in ids and r['hint_operand']in ids and r['checker_operand']in ids and r['stored_comparison_operand']in ids and p0!=p1 and before!=after and eq(arr[r['hint_operand']])and list(arr[r['checker_operand']])in [p[:2]for p in idx['checked_programme_pairs']],'signed checker or hint not covered')
   b=cold[i];need(H(b)==before and b.count(o0)==1,'prior signed report fails');v=json.loads(b);need(v['verdict']=='PASS'and v['payload_sha256']==p0,'old report refers to wrong input');new=b.replace(o0,o1);w=json.loads(new);need(H(new)==after and w['payload_sha256']==p1 and {a:b for a,b in v.items()if a!='payload_sha256'}=={a:b for a,b in w.items()if a!='payload_sha256'},'translated report changes more than the input fingerprint')
 need({k:[ns[k],bs[k]]for k in ns}==idx['counts']=={'unchanged':[307,395],'physical-census':[9,22],'signed':[66,88]} and signed==set(cold),'wrong split');need(visited|set(common)==set(range(1937))and len(objects)==idx['source_rows']==505 and H(pack(sorted(objects)))==idx['roster_sha256']=='22bcfa7e860fdad2265df7a9e2d7a0ca8f2a7a4d8984a46b0d078933f61a09b2','wrong original-key union')
 return {'observed_previous_originals':505,'candidate_originals_mathematically_transported':505,'fresh_numerical_runs':0,'new_download_accepted':False,'height_five_q08_counted':False}
def main():
 p=argparse.ArgumentParser();p.add_argument('--controls',action='store_true');a=p.parse_args();base=data();out=verify(*base)
 if a.controls:
  rejected=[]
  def no(name,f):
   d=copy.deepcopy(base);f(*d)
   try:verify(*d)
   except Refused:rejected.append(name);return
   raise RuntimeError('unexpected acceptance: '+name)
  def sel(r,k):return next(x for x in r if x['kind']==k)
  no('changed common input',lambda idx,op,r,t:op['identities'].__setitem__(op['common_to_every_unit'][0],['0'*64,'1'*64]))
  no('altered unchanged result',lambda idx,op,r,t:sel(r,'unchanged').update(expected_output='2'*64))
  no('changed physical checker result',lambda idx,op,r,t:sel(r,'physical-census').update(expected_output='3'*64))
  no('reuse old hash for new signed payload',lambda idx,op,r,t:sel(r,'signed').update(expected_output=sel(r,'signed')['old_output']))
  no('other signed text of same size',lambda idx,op,r,t:t[0].update(recorded_text=t[0]['recorded_text'].replace('PASS','FAIL',1)))
  no('declare new download passed',lambda idx,op,r,t:idx.update(candidate_physical_reader_accepted=True))
  no('include separate height-five pilot',lambda idx,op,r,t:idx.update(height_five_q08_included=True))
  out['controls_refused']=rejected
 print(json.dumps(out,sort_keys=True))
if __name__=='__main__':main()
