#!/usr/bin/env python3
"""Standalone six-height native W55 price audit. No historical 107 hand inlets."""
import base64,collections,concurrent.futures,gzip,hashlib,json,os,subprocess,sys
from pathlib import Path
if not __debug__ or sys.version_info<(3,12)or len(sys.argv)!=2:raise SystemExit('Use python3 -ISB replay-w55-whole.py NEW-OUTPUT (Python 3.12+ and C++17)')
root=Path(__file__).resolve().parent;out=Path(sys.argv[1]).resolve()
if out.exists()or out.is_relative_to(root):raise ValueError('New output outside the reader required')
out.mkdir(mode=0o700,parents=True);H=lambda b:hashlib.sha256(b).hexdigest();J=lambda f:json.loads(f.read_bytes());enc=lambda a:(json.dumps(a,separators=(',',':'))+'\n').encode()
p=root/'manuscript-drafts/replay-w55-whole/frozen-components.json';frozen=J(p);assert H(p.read_bytes())=='6bd536a0d786ac6f503471db2e610fb450a933689b8e9e3ef63307adbbedd8c5'
for name,digest in frozen.items():
 q=root/name;assert q.resolve().is_relative_to(root) and H(q.read_bytes())==digest,(name,'input drift')
# Limited concurrency; each distinct cold run gets a separate fresh output.
def runner(pair):
 name,cmd=pair;dest=out/name;tmp=out/(name+'-scratch');tmp.mkdir();env={'PATH':os.environ.get('PATH',os.defpath),'LC_ALL':'C','HOME':str(tmp),'TMPDIR':str(tmp)}
 p=subprocess.run([sys.executable,'-ISB',str(root/cmd),str(dest)],cwd=tmp,env=env,capture_output=True);(out/(name+'.log')).write_bytes(p.stdout+p.stderr);assert p.returncode==0,(name,'failed',p.stderr.decode(errors='replace')[-250:]);print(name+' local replay passed',flush=True)
jobs=[('low','replay-w55-low.py'),('membership','replay-w55-membership.py'),('h5','replay-w55-h5-full.py'),('h6','replay-w55-h6.py'),('h7','replay-w55-h7.py'),('h4','replay-w55-h4.py')]
with concurrent.futures.ThreadPoolExecutor(max_workers=2)as e:
 for _ in e.map(runner,jobs):pass
v=json.loads(gzip.decompress(base64.b64decode((out/'membership/registry-v17/ALL-ORIGINALS.json.gz.b64').read_bytes())));native={tuple(b):v['native_receipts'][i]['id']for b,i in v['map']};assert len(native)==len(v['map'])==84920
N={2:42,3:1603,4:13369,5:27217,6:29298,7:13391};R={}
low=J(out/'low/summary.json');assert low['H2_whole'] and low['H3_whole']and low['v17_exact_key_set']==1645
R[2]=[(b,['original',orig])for b,orig in J(out/'low/checked-h2-originals.json')];R[3]=[(b,['original',a,nom])for b,a,nom in J(out/'low/checked-h3-originals.json')]
for h in (4,5):
 sm=J(out/f'h{h}/summary.json');assert sm['height4_whole'if h==4 else 'H5_whole'] and sm['all_six_without_rank'if h==4 else 'canonical_originals']==N[h];pay=(out/f'h{h}/checked-h{h}-originals.json').read_bytes();assert H(pay)==sm['labelled_witness_sha256'];R[h]=[(b,['uniform physical author',a,nom,perm,im])for b,a,nom,perm,im in json.loads(pay)]
s6=J(out/'h6/summary.json');assert s6['whole_height_six_originals']==N[6];R[6]=[]
for i in range(15):
 v=J(out/f'h6/height/native-originals/H6-{i:02}.json');R[6].extend([(b,['combined original H6 kernel','E55h6paid'+str(i)])for b in v['whole_original_books']])
s7=J(out/'h7/summary.json');q=J(out/'h7/price-and-originals.json');assert s7['whole_originals']==N[7] and q['whole_height_seven'];R[7]=[(b,['original height-seven kernel',b.index(127)])for b in q['whole_original_books']]
def bind(records):
 seen=set();roll=[]
 for h in range(2,8):
  n=N[h];rows=records[h];keys=[tuple(b)for b,_ in rows];assert len(keys)==len(set(keys))==n and all(max(x.bit_count()for x in b)==h for b in keys) and not set(keys)&seen
  members={b for b in native if max(x.bit_count()for x in b)==h};assert set(keys)==members;seen.update(keys)
  for book,lic in rows:
   b=tuple(book);a=native[b]
   if h in (2,3,6):assert lic[1]==a
   if h in(4,5):assert lic[3]==list(range(6))or sorted(lic[3])==list(range(6));assert b[lic[2]].bit_count()==h and lic[4][lic[2]]==lic[1]
   roll.append([book,h,a,lic])
 assert seen==set(native)and len(roll)==84920
 return sorted(roll)
roll=bind(R)
for action in ('omit','same-count-duplicate','move-across-heights'):
 bad={h:list(v)for h,v in R.items()}
 if action=='omit':bad[4].pop()
 elif action=='same-count-duplicate':bad[5][1]=bad[5][0]
 else:bad[6][0],bad[7][0]=bad[7][0],bad[6][0]
 try:bind(bad)
 except AssertionError:pass
 else:raise ValueError('Invalid original family join accepted: '+action)
pay=enc(roll);(out/'all-84920-original-keys-and-licences.json').write_bytes(pay);ans={'worksheet':55,'whole_original_domain_cold_replayed':True,'scope':'Conditional W55 worksheet at genuine W2/W3 original-price selected obstruction; not an unrestricted theorem','by_height':N,'disjoint_original_keys':len(roll),'unmatched_originals':0,'cross_height_duplicates':0,'original_key_and_licence_ledger_sha256':H(pay),'join_negative_controls':['missing key','same-count duplication','cross-height swap'],'no_historical_H5_107_hand_dependency':True,'end_to_end_Lean':False,'unrestricted_EFX':False};(out/'summary.json').write_text(json.dumps(ans,indent=2)+'\n');print(json.dumps(ans,sort_keys=True))
