"""Rebind only the 44-book physical-panel source, without extracting or repricing any panel."""
import ast,argparse,hashlib,json,os,stat
from pathlib import Path as P
H=lambda b:hashlib.sha256(b).hexdigest()
K=lambda j:(json.dumps(j,sort_keys=True,separators=(',',':'))+'\n').encode()
J=lambda p:json.loads(p.read_bytes())
def need(ok,s):
 if not ok:raise ValueError(s)
def object_id(t,b):return hashlib.sha1(t+b' '+str(len(b)).encode()+b'\0'+b).digest()
def tree(d):
 need(d.is_dir()and d.resolve()==d,'not an ordinary directory')
 terms=[]
 for p in d.iterdir():
  n=os.fsencode(p.name);need(n not in (b'.git',b'.',b'..')and p.resolve()==p and not p.is_symlink(),'unlisted link');mode=p.stat().st_mode
  if stat.S_ISDIR(mode):terms.append((n+b'/',b'40000 '+n+b'\0'+tree(p)))
  else:
   need(stat.S_ISREG(mode)and p.stat().st_size<1200000,'not a bounded ordinary member')
   terms.append((n,(b'100755 'if mode&0o111 else b'100644 ')+n+b'\0'+object_id(b'blob',p.read_bytes())))
 return object_id(b'tree',b''.join(v for _,v in sorted(terms)))
MASTER='456933e74ffcefc7dae663ff67392fb07a32d0fe';TAG='h5-d0817-44';BASE='99fd88c285907b12a6277c0239961b6146e76278';TREE='57c9e3cf349cabd4eea92f5530ddbe713fcc1c4d'
P0='5a4e76177207c61a09de2c8f2a931f0ec1356710f74c0c0eb0b8d7df53561752';P1='e4c556689d786788f2531889667555763f80aa49a171c817bb04afe083b87df6'
W0='a6ccca3502ed1bd6c2808d44606d8f05cba1019bcab551faac78033391f02269';W1='d47a323ad0cd875b2220af7177e70d949348fac944d80b2cb6ef0d4ecdc9a357';XZ='5beeb923d0cc10015e5578082cd109fcf8d51f80e0b14de87b56f9d7df2c16a2'
FR='acc3a0e5e49d35fe606a70584cb07e7a61f2dee7b5be4a35a38bb0c100cbc751';AUD='9a217052214e2bd20272fede483eb507a97efc7036dd383252a4c941809173d4';DUMP='56138a57b203f570cf57c0bb68c83d146fc9bae2874a8215bed3d71a855798d8'
def spec(b):
 v,=[n for n in ast.parse(b).body if isinstance(n,ast.Assign)and isinstance(n.targets[0],ast.Name)and n.targets[0].id=='spec'];return ast.literal_eval(v.value)
def trade(b,a,c):
 a=a.encode();need(b.count(a)==1,'ambiguous or stale identity');return b.replace(a,c.encode())
def sources(p):
 pk=(p/'data/pack.json').read_bytes();wr=(p/'replay.py').read_bytes();requirement={f'source-{i:03d}.b64' for i in range(7)};j=json.loads(pk);au=(p/'independent-audit.json').read_bytes()
 need(H(pk)==P1 and H(wr)==W1 and wr.count(P1.encode())==1 and set(j['files'])==requirement and j['sha256']==XZ and len(j['inventory'])==318 and H(au)==AUD,'source, wrapper, carrier or comparison differs');audit=json.loads(au);need(len(audit['original_native_replay_receipts'])==24 and H(K(sorted(audit['distinct_original_books'])))==FR,'incorrect comparison scope');return j
def edition(m,c):
 need(tree(m).hex()==MASTER and tree(c).hex()==TREE,'wrong preceding catalogue or component');sources(c);bs={p.name:p.read_bytes()for p in m.iterdir()};lk=json.loads(bs['INPUT-SHA256.json']);need(set(bs)-{'INPUT-SHA256.json'}==set(lk)and all(H(bs[n])==h for n,h in lk.items()),'base lock')
 orig=bs['emit-a.py'];mod=trade(trade(orig,P0,P1),W0,W1);oldast=ast.parse(orig);newast=ast.parse(mod)
 for n in ast.walk(oldast):
  if isinstance(n,ast.Constant)and isinstance(n.value,str):n.value={P0:P1,W0:W1}.get(n.value,n.value)
 need(ast.dump(oldast)==ast.dump(newast),'non-pin consumer change')
 tests=[n for n in ast.walk(newast)if isinstance(n,ast.If)and ast.dump(n.test)==ast.dump(ast.parse("c=='D0817'",mode='eval').body)]
 need(len(tests)==1 and H(K([ast.dump(n)for n in tests[0].body]))==DUMP and spec(mod)['D0817']==dict(pack_manifest=P1,wrapper=W1,field='distinct_original_books',n=24),'changed numerical observation path')
 cf=json.loads(bs['component-index.json']);need(len(cf['mounts'])==44 and cf['mounts']['h4-a-guarded-505']['tree']=='ffc97be9208d79244369ca897a7f023e2ae217f7'and cf['mounts']['h5-c-rotated']['tree']=='73074b614ef25395925059335dc570f8f60df414'and cf['mounts'][TAG]['tree']==BASE and cf['checksums']['emit-a.py']==H(orig),'stale source catalogue')
 rr,=[s for s in cf['components']if s['id']==TAG];need(rr=={'id':TAG,'sources':[TAG],'commands':[{'args':['$DISTRIBUTION/emit-a.py','D0817','$h5-d0817-44','$WORK/out.json'],'cwd':'$WORK'}],'fresh_outputs':[{'file':'$WORK/out.json','count':44,'keys_sha256':FR,'selector':{'path':['positive_originals']}}]},'changed arithmetic contract')
 cf['mounts'][TAG]['tree']=TREE;cf['checksums']['emit-a.py']=H(mod);bs['component-index.json']=K(cf);bs['emit-a.py']=mod;read=bs['README.md'].decode()
 a=read.index('This candidate changes');z=read.index('The historical proof record',a)
 bs['README.md']=(read[:a]+'This candidate replaces three source bindings: 505 guarded height-four originals, 420 rotated height-five originals and 44 height-five physical-panel originals. All numerical output selectors are unchanged; no new pricing or complete replay of this edition is claimed. '+read[z:]).encode()
 bs['INPUT-SHA256.json']=K({n:H(bs[n])for n in lk});return bs
def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('preceding_reader',type=P);p.add_argument('component',type=P);p.add_argument('new_reader',type=P);a=p.parse_args();m=a.preceding_reader.absolute();c=a.component.absolute();out=a.new_reader.absolute();need(not out.exists()and out.resolve()==out and out.parent.is_dir()and not out.is_relative_to(m)and not out.is_relative_to(c),'new output directory is required');bs=edition(m,c);out.mkdir()
 for n,b in bs.items():t=out/n;t.write_bytes(b);t.chmod(stat.S_IMODE((m/n).stat().st_mode))
 print(tree(out).hex())
if __name__=='__main__':main()
