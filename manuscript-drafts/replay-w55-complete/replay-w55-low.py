#!/usr/bin/env python3
"""Rebuild the 42 H2 and 1,603 H3 original physical exclusions, from actual prices."""
import base64,collections,gzip,hashlib,json,os,re,shutil,subprocess,sys,tarfile
from pathlib import Path,PurePosixPath
if not __debug__ or sys.version_info<(3,11) or len(sys.argv)!=2:raise SystemExit('Use python3 -ISB replay-w55-low.py NEW-OUTPUT; requires C++17.')
root=Path(__file__).resolve().parent;out=Path(sys.argv[1]).resolve()
if out.exists() or out.is_relative_to(root):raise ValueError('New output outside the reader required')
out.mkdir(parents=True,mode=0o700);wk=out/'scratch';wk.mkdir()
env={'PATH':os.environ.get('PATH',os.defpath),'LC_ALL':'C','HOME':str(wk),'TMPDIR':str(wk)}
if not shutil.which('c++',path=env['PATH']):raise ValueError('A local C++17 compiler must be on the path')
H=lambda b:hashlib.sha256(b).hexdigest();J=lambda f:json.loads(f.read_bytes())
arc=root/'manuscript-drafts/replay-w55-low/w55-low-inputs.tar.xz';mem=root/'manuscript-drafts/replay-w55-membership/w55-membership.tar.xz'
assert H(arc.read_bytes())=='4a8a90e72b1ed8bf98a2fbd031ddcf6b6d7dcc7105c32a673644f9fe92b05e84' and H(mem.read_bytes())=='dfc44b691762f113ea9aca3fb5428a4c32db8db2ca1ded6d54c9d56119f63484'
def safe(n):
 p=PurePosixPath(n);assert p.as_posix()==n and all(re.fullmatch(r'[A-Za-z0-9][A-Za-z0-9_.-]*',s)for s in p.parts) and (p.parts[0]in('h2','h3')or n=='encoding-plan.json');return out.joinpath(*p.parts)
seen=set()
with tarfile.open(arc,'r:xz')as t:
 for m in t:
  assert m.isreg() and m.name not in seen;seen.add(m.name);p=safe(m.name);p=p.with_suffix('')if p.name.endswith('.cpp.txt')else p;p.parent.mkdir(parents=True,exist_ok=True)
  with p.open('xb')as f:f.write(t.extractfile(m).read())
assert len(seen)==85
for src,mode,parts in J(out/'encoding-plan.json'):
 z=safe(src).read_bytes();assert type(json.loads(gzip.decompress(z)))in (dict,list);assert mode in ('whole','split-base64','split-gzip')
 b=base64.b64encode(z)+b'\n' if mode=='split-base64' else z;start=0
 for n,l,h in parts:
  assert type(l)is int and l>0;sub=b[start:start+l];start+=l;pay=sub if mode=='split-base64' else base64.b64encode(sub)+b'\n';assert H(pay)==h
  with safe(n).open('xb')as f:f.write(pay)
 assert start==len(b)
def native(cwd,script,args):
 p=subprocess.run([sys.executable,'-ISB',script,*args],cwd=cwd,env=env,stdout=subprocess.PIPE,stderr=subprocess.PIPE);(out/(cwd.name+'-original.txt')).write_bytes(p.stdout+p.stderr)
 if p.returncode: raise ValueError(cwd.name+' original failed; inspect native output')
 return p.stdout
l=out/'h2';high=out/'h3';lowraw=native(l,'cold-sources.py',['last25/manifest.json']);assert lowraw==(l/'last25/HEIGHT-TWO-PASS.json').read_bytes()
lo=json.loads(lowraw);lo17=J(l/'first17/native-17-PASS.json')
def lowbooks(x):
 pre={tuple(k):'A55first' for k in lo17['deduplicated_whole_books']};nxt={tuple(k):'A55full'for k in x['deduplicated_whole_books']};assert not(set(pre)&set(nxt))and(len(pre),len(nxt))==(17,25)and set(pre)|set(nxt)==set(map(tuple,x['all_original_books']));return pre|nxt
left=lowbooks(lo)
raw=native(high,'B55-H3-ORIGINAL-END-TO-END.py',['B55-H3-ORIGINAL-FULL-INDEX.json','--full']);hi=json.loads(raw);assert hi['fresh_full_cold_replay']is True and hi['whole_height']is True and not hi['whole_worksheet'] and hi['canonical_originals']==1603
q=json.loads(gzip.decompress((high/'B55-H3-ALL-1603-ORIGINALS.json.gz').read_bytes()))
with tarfile.open(mem,'r:xz')as t:
 v=json.loads(gzip.decompress(base64.b64decode(t.extractfile('registry-v17/ALL-ORIGINALS.json.gz.b64').read())));reg=json.loads(t.extractfile('registry-v17/INPUTS.json').read());ids={a['id']:a for a in reg}
 h3names={PurePosixPath(a['remote']).name:a['id'] for a in reg if a['height']==3}
 for name in ('A55first','A55full',*h3names.values()):
  a=ids[name];loc={'A55first':l/'first17/native-17-PASS.json','A55full':l/'last25/HEIGHT-TWO-PASS.json'}.get(name,high/PurePosixPath(a['remote']).name)
  assert loc.read_bytes()==t.extractfile('inputs-native/'+name+'.json').read() and H(loc.read_bytes())==a['sha256']
 market={tuple(k):v['native_receipts'][n]['id'] for k,n in v['map']if max(i.bit_count()for i in k)in(2,3)}
hirows={r:{tuple(k):n for k,n in J(high/r)['actual_admitted_books']}for r in h3names}
def join(x):
 b=dict(left);nom=[]
 for k,r,n in x:
  u=tuple(k);assert u not in b and hirows[r][u]==n;b[u]=h3names[r];nom.append([k,b[u],n])
 assert b==market and len(b)==1645;return nom
lic=join(q);controls=[]
def neg(label,func):
 try:func()
 except (KeyError,AssertionError):controls.append(label)
 else:raise ValueError('Mutation unexpectedly accepted: '+label)
neg('H2 removed original',lambda:lowbooks(dict(lo,deduplicated_whole_books=lo['deduplicated_whole_books'][:-1])))
neg('H3 missing physical key',lambda:join(q[:-1]));neg('H3 incorrect nomination',lambda:join([[q[0][0],q[0][1],-1],*q[1:]]));neg('H3 duplicate key',lambda:join(q+[q[0]]))
ans={'scope':'W55 H2 and H3, downstream of the genuine W2 and W3 selected obstruction','whole_W55':False,'unrestricted_EFX':False,'H2_whole':True,'H3_whole':True,'H2':42,'H3':1603,'H2_actual_source_charts':lo['actual_source_charts'],'H3_tranches':len(hirows),'H3_three_active':hi['three_active_originals'],'H3_four_active':hi['four_active_originals'],'H2_result_sha256':H(lowraw),'H3_full_result_sha256':H(raw),'v17_exact_key_set':len(market),'negative_controls':controls}
(out/'checked-h2-originals.json').write_text(json.dumps([[list(k),a]for k,a in sorted(left.items())],separators=(',',':'))+'\n');(out/'checked-h3-originals.json').write_text(json.dumps(lic,separators=(',',':'))+'\n');(out/'summary.json').write_text(json.dumps(ans,indent=2)+'\n');print(json.dumps(ans,sort_keys=True))
