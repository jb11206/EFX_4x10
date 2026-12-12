from pathlib import Path
from collections import Counter
import json,lzma,base64,hashlib,runpy,tempfile,subprocess,sys
D=Path(__file__).resolve().parent;sys.path.insert(0,str(D));from physical import census,kernel
Q=D/'q';ss,counts=census();b=base64.b64decode((D/'D113-ORIGINALS.xz.b64').read_bytes().strip(),validate=True);raw=lzma.decompress(b);d=json.loads(raw);assert len(d)==len(ss)==3
menu=runpy.run_path(str(Q/'cold-author-menu-fast.py'))['verify'];sum1=Counter()
with tempfile.TemporaryDirectory()as tm:
 T=Path(tm)
 for src,n in [('cold-menu-rows.cpp','menu'),('cold-rup.cpp','rup')]:subprocess.run(['c++','-std=c++17','-O2',Q/src,'-o',T/n],check=True)
 for j,(s,bd)in enumerate(zip(ss,d)):
  assert (bd['j'],bd['c'],bd['y'])==(j,0,0)and tuple(bd['s'])==s and set(bd['proof'])=={'menu'}
  r,cs=kernel(s);assert all(a!=b for i,a,b in r)and all(a!=b for c in cs for i,a,b in c);pf=bd['proof']['menu']
  nw,nh,nf=menu([j,0,0],s[3],[{(a,b)for i,a,b in r if i==h}for h in range(4)],cs,pf,T/'menu')
  sum1.update(physical_words=nw,literal_deletions=nh,integer_cancellations=nf,RUP=sum(not l.startswith('d ')for l in pf['drup']))
print(json.dumps(dict(worksheet=113,scope='global cold exterior triples; W actually pays disjoint opposite spokes; its own deficient width four',complete_scope=True,whole_worksheet=False,sources=len(ss),physical_labelled_sources=sum(counts.values()),original_labelled_by_missing_leaf_position=counts,original_sources=ss,all_three_unsplit=True,stock=sum1,raw_archive_sha256=hashlib.sha256(raw).hexdigest()),sort_keys=True,separators=(',',':')))
