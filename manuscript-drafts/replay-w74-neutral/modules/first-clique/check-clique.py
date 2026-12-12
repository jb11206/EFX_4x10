#!/usr/bin/env python3
"""Local conditional inlet. --bind proves material identity only; --fresh executes all five originals. Do not replace the accompanying mathematical hand argument by a digest."""
from pathlib import Path as P
import argparse,io,hashlib,json,os,re,stat,subprocess,sys,tarfile,tempfile
H=lambda b:hashlib.sha256(b).hexdigest()
MANIFEST='436f17f3c90887097cc2f186e97bab493531d6a4b358a279024602c820b8b576'
OPAQUE_SOURCE='11784ccfad8f0f1427652af727e79ba9126f2b41'
def need(y,m):
 if not y:raise ValueError(m)
def read(p):
 need(stat.S_ISREG(p.lstat().st_mode),'not a plain file: '+p.name)
 with os.fdopen(os.open(p,os.O_NOFOLLOW|os.O_RDONLY),'rb')as f:return f.read()
def material(base):
 base=P(base);need(stat.S_ISDIR(base.lstat().st_mode),'not a plain inlet directory');b=read(base/'LOCAL-LICENCE.json');need(H(b)==MANIFEST,'unrecognised local licence')
 j=json.loads(b);need(j['format']=='local-first-clique-licence-v1'and j['five_native_cases']==[0,1,2,3,4],'unrecognised inlet domain')
 targets={}
 for typ in ('hand_note','archive'):
  spec=j[typ];b=read(base/spec['path']);need(len(b)==spec['bytes']and H(b)==spec['sha256'],'changed '+typ);targets[typ]=b
 members={}
 with tarfile.open(fileobj=io.BytesIO(targets['archive']),mode='r:xz')as t:
  for q in t:
   if q.isdir():need(q.name=='.','unexpected directory');continue
   need(q.isreg()and q.name.startswith('./'),'unsafe archive entry');n=q.name[2:];need(n in j['exact_payloads'] and n not in members and bool(re.fullmatch(r'[a-zA-Z0-9_.]+',n)),'unknown or duplicate member');v=t.extractfile(q).read();need(j['exact_payloads'][n]==[len(v),H(v)],'wrong native input');members[n]=v
 need(set(members)==set(j['exact_payloads'])and len(members)==18,'incomplete local archive');return j,members
def selected(status,domain):
 # Historical status contents may retain their opaque input identifier. It is not a remote location and cannot replace verifying the local statement/proof bytes.
 need(domain in ('M3','G137'),'unknown physical domain');flag=status.get('first_clique_cash',False);need(type(flag)is bool,'invalid mathematical feature flag')
 if flag:need(status.get('first_clique_original_blob'if domain=='M3'else'first_clique_source_blob')==OPAQUE_SOURCE,'wrong conditional source identifier')
 return flag
def main():
 need(__debug__ and sys.flags.isolated and sys.flags.no_site and sys.dont_write_bytecode,'invoke python3 -IBS')
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('mode',choices=['bind','fresh']);p.add_argument('new_result',type=P);a=p.parse_args();base=P(__file__).resolve().parent;out=a.new_result
 need(out.is_absolute()and out.resolve()==out and out.parent.is_dir()and not out.exists()and not out.is_symlink()and not out.is_relative_to(base),'new external result path required')
 j,m=material(base);result={'conditional_licence':j['licence_id'],'local_hand_note_sha256':j['hand_note']['sha256'],'original_archive_sha256':j['archive']['sha256'],'five_chart_prices_replayed_here':False,'whole_worksheet':False}
 if a.mode=='fresh':
  with tempfile.TemporaryDirectory()as td:
   d=P(td)
   for n,b in m.items():
    with (d/n).open('xb')as f:f.write(b)
   raw=subprocess.check_output([sys.executable,'-IBS',str(d/'replay_all.py')],cwd=d,env={'HOME':'/nonexistent','LC_ALL':'C','PATH':os.defpath})
  need(H(raw)==j['raw_five_case_stdout_sha256'],'full five-case fresh result differs');pat=r'case(\d+) base (\d+) complete words (\d+) funded-triple words (\d+) four-funded words (\d+) true-max words (\d+) Farkas (\d+) RUP (\d+) forms (\d+)';rows=[]
  for line in raw.decode().splitlines():
   m0=re.fullmatch(pat,line);need(m0 is not None,'malformed fresh case output');rows.append(list(map(int,m0.groups())))
  need([n[0]for n in rows]==list(range(5))and sum(n[6]for n in rows)==9962 and sum(n[7]for n in rows)==15413,'wrong chart coverage or proof totals');result.update(five_chart_prices_replayed_here=True,fresh_chart_outputs_sha256=H(raw),case_counts=rows)
 data=(json.dumps(result,sort_keys=True,separators=(',',':'))+'\n').encode()
 with tempfile.NamedTemporaryFile(dir=out.parent,delete=False)as f:f.write(data);f.flush();os.fsync(f.fileno());n=f.name
 try:os.link(n,out)
 finally:os.unlink(n)
 print(out)
if __name__=='__main__':main()
