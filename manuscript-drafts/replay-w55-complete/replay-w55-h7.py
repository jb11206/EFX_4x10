#!/usr/bin/env python3
"""Replay the W55 full-author closure at its stated original-price inlet. Standard library only."""
import base64,collections,gzip,hashlib,json,os,re,shutil,subprocess,sys,tarfile
from pathlib import Path
if not __debug__ or sys.version_info<(3,11) or len(sys.argv)!=2:
    raise SystemExit("Use python3 -ISB replay-w55-h7.py NEW_OUTPUT_DIRECTORY (Python 3.11+)")
root=Path(__file__).resolve().parent;out=Path(sys.argv[1]).resolve()
if out.exists() or out.is_relative_to(root):raise ValueError("Output must be new and outside the reader")
out.mkdir(mode=0o700,parents=True);work=out/'source';work.mkdir();tmp=out/'scratch';tmp.mkdir()
def sha(b):return hashlib.sha256(b).hexdigest()
def frozen(path,expected):
    data=path.read_bytes()
    if sha(data)!=expected:raise ValueError("Incorrect frozen input: "+path.name)
    return data
pack=root/'manuscript-drafts/replay-w55-h7/w55-h7-inputs.tar.xz'
members=root/'manuscript-drafts/replay-w55-membership/w55-membership.tar.xz'
frozen(pack,'a94e3dbed67e78016064085d7674e76a84a777caf9552366540481f3f02541b4');frozen(members,'dfc44b691762f113ea9aca3fb5428a4c32db8db2ca1ded6d54c9d56119f63484')
seen=set();nproof=nsource=0
with tarfile.open(pack,'r:xz') as t:
    for m in t:
        n=m.name
        if n in seen or not m.isreg():raise ValueError("Repeated or non-regular input")
        seen.add(n);b=t.extractfile(m).read()
        if re.fullmatch(r'proofs/(?:0|[1-9][0-9]?)(?:-[0-8])?\.json',n):
            nproof+=1
            # The original checker consumes gzip/base64 wrappers. The signed object is these exact JSON bytes.
            target=work/(n.split('/')[1]+'.gz.b64');target.write_bytes(base64.b64encode(gzip.compress(b,mtime=0))+b'\n')
        elif re.fullmatch(r'source/[A-Za-z0-9-]+\.(?:py|md|json)',n):
            nsource+=1;(work/n.split('/')[1]).write_bytes(b)
        elif n=='expected-domain-result.json':expected=b
        else:raise ValueError("Unrecognised input: "+n)
if (nproof,nsource,len(seen))!=(92,16,109):raise ValueError("Wrong source or proof census")
env={'PATH':os.defpath,'LC_ALL':'C','TMPDIR':str(tmp),'HOME':str(tmp)}
def run(script,args,ok=True,cwd=None):
    p=subprocess.run([sys.executable,'-ISB',str(work/script),*map(str,args)],cwd=cwd or out,env=env,stdout=subprocess.PIPE,stderr=subprocess.PIPE)
    if (p.returncode==0)!=ok:raise ValueError(script+" unexpected result: "+p.stderr.decode()[-1700:])
    return p.stdout if ok else p.stderr
r=run('verify-role-window.py',[work]);p=out/'price-and-originals.json';p.write_bytes(r)
if sha(r)!='fe51da8dd3b850eb40222218a1d3057658ef763d9739c9e387d3b10b5e90a3e8':raise ValueError("Original role and price result differs")
ind=run('independent-final-domains.py',[p]);(out/'independent-domains.json').write_bytes(ind)
if ind!=expected:raise ValueError("Independent sources and book domains differ")
s=json.loads(r);books=s['whole_original_books'];assert len(books)==len(set(map(tuple,books)))==13391
with tarfile.open(members,'r:xz') as t:
    m=json.loads(gzip.decompress(base64.b64decode(t.extractfile('registry-v17/ALL-ORIGINALS.json.gz.b64').read())))
    assert t.extractfile('inputs-native/F55full.json').read()==r
idx=m['native_receipts'];pairs=[(tuple(b),idx[i]['id']) for b,i in m['map'] if 127 in b]
assert len(pairs)==len(dict(pairs))==13391 and set(map(tuple,books))==set(dict(pairs))
auth=collections.Counter(a for b,a in pairs)
assert auth=={'F55left':10,'F55right':30,'F55noncent':591,'F55cent':12211,'F55full':549}
assert s['full_source_orbits']==list(range(50)) and s['complete_source_signed_bodies']==92 and s['total_signed_literal_heads']==49662
# Negative tests must reach and fail the semantic assertion itself, not a blob hash.
mut=out/'controls';mut.mkdir();control=[]
def mutation(name,src,script,fn,line):
    b=json.loads(gzip.decompress(base64.b64decode((work/(src+'.json.gz.b64')).read_bytes())))
    fn(b)
    q=mut/(name+'.json.gz.b64');q.write_bytes(base64.b64encode(gzip.compress(json.dumps(b).encode(),mtime=0)))
    e=run(script,[q],False,mut)
    if b'AssertionError' not in e or line.encode() not in e:raise ValueError(name+': failed for the wrong reason: '+e.decode()[-600:])
    control.append(name)
def badword(d):
    w=d['words'][0][1];w[1]=w[0] if w[0] else 1;w[0]=w[1]
def badfee(d):
    c,ws=d['fees'][0];d['fees'][0][1]=[0]*len(ws)
def badrup(d):d['rup_hints'][-1][1]=[]
def badomit(d):d['K_omitted_from_dearest_X_triple']=9
mutation('overlapping-physical-rooms','1','cold-price.py',badword,'not word[i] & word[j]')
mutation('zero-arithmetic-cancellation','0','cold-price.py',badfee,'any(w > 0')
mutation('empty-final-Boolean-justification','0','cold-price.py',badrup,'assert hints')
mutation('impossible-omitted-physical-good','16-4','cold-bill.py',badomit,'assert omit in phy.goods(X)')
poison=json.loads(r);poison['whole_original_books'][-1]=poison['whole_original_books'][0];q=mut/'duplicate-original.json';q.write_text(json.dumps(poison))
e=run('independent-final-domains.py',[q],False);assert b'AssertionError' in e and b"scope['whole_original_books']==books" in e
control.append('substituted-original-key-with-count-preserved')
summary={'scope':'Conditional W55 H7 full-author case on original prices; requires the genuine W2/W3 inlet',
 'whole_originals':13391,'row_masks':62,'labelled_placements':412,'source_orbits':50,
 'first_use_partitions':dict(auth),'hand_source_orbits':3,'signed_bodies':92,'signed_literal_heads':49662,
 'original_key_sha256':s['domain_sha256'],'role_and_price_sha256':sha(r),'semantic_mutations_rejected':control,
 'whole_W55':False,'unrestricted_EFX':False}
(out/'summary.json').write_text(json.dumps(summary,indent=2,sort_keys=True)+'\n')
print(json.dumps(summary,sort_keys=True))
