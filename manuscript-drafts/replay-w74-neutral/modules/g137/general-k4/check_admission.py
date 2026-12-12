"""Check physical shape admission against the case constructors of the exact shared numerical archive.
This does not rerun a price certificate. The source is inert apart from its four pinned layout prefixes.
"""
import argparse,hashlib,io,itertools,tarfile
from itertools import combinations
from pathlib import Path
SOURCE='3c1f3c29497150c2e746fd6ece7e2039be51440fef36cd8eb9ef3f892bed3fc2'
def sub(m,n): return (sum(1<<j for j in t) for t in combinations([i for i in range(9) if m>>i&1],n))
def fetch(archive,mode):
    data=archive.read_bytes();assert len(data)==1904024 and hashlib.sha256(data).hexdigest()==SOURCE
    with tarfile.open(fileobj=io.BytesIO(data),mode='r:xz') as tf:
        text=tf.extractfile('./'+mode+'/source.py').read().decode()
    # Only evaluate static layout definitions above 'build' in the frozen archive; no numerical source or imports.
    prefix=text.split('def build(',1)[0]
    prefix='\n'.join(l for l in prefix.splitlines() if not l.startswith(('from ','import ')))
    n={'__builtins__':{'range':range,'set':set,'tuple':tuple,'len':len,'sum':sum},'combinations':combinations}
    exec(compile(prefix,'<frozen layout definitions>','exec'),n)
    cases=n['cases']
    if mode=='single':return [(w,p,g,12,0) for w,p,g in cases]
    if mode=='common':return [(w,p,g,12,y) for w,p,g,y in cases]
    if mode=='repeated':return [(w,p,g,6,0) for w,p,g in cases]
    return list(cases)
def valid(mode,w,p,g,e,y):
    u=p|1<<g
    if mode=='repeated':
        if not ((w&25)==1 and (u&25)==24 or (w&25)==24 and (u&25)==1):return False
        # The freely available hot atom replacing a cold in a deficient pair improves its old cash.
        if w.bit_count()==4 and (1<<g)&25:return False
        return True
    if mode in ('single','common'):
        return w&3==2 and u&3==1 and (w.bit_count()!=4 or g!=0)
    # K_A={p,q,t,a}, K_Y={p,q,t,b}. Common p,q,t are distinguishable only by their source roles.
    if e==3:
        if (w&12).bit_count()!=1 or (u&12).bit_count()!=1:return False
        if y in (1,3) and bool(w&16)!=bool(w&8):return False
    else: # E={p,a} at B. When Y=C, one of symmetric q,t is put in W; call it q.
        if y!=2 or w&6!=2 or u&6!=4:return False
    return True
def shape(mode,w,p,g,e,y):
    if mode in ('single','common'): marked=3
    elif mode=='repeated':marked=25
    else:marked=31
    role=lambda x: (0 if not (x&marked) else (24 if mode=='repeated' and (x&24) else x&marked))
    return y,e,w.bit_count(),w&marked,role(1<<g)
def check(archive,mut):
    total=0
    for group,nn in [('repeated',10),('single',5),('common',15),('distinct',75)]:
        src=fetch(archive,group)
        if mut=='swap-role' and group=='common':
            w,p,g,e,y=src[0];src[0]=(w,p,g,e,2)
        assert len(src)==nn
        if any((w&p or (w|p)&e or (w|p|e)&(1<<g) or (w|p|e|(1<<g))!=511 or not valid(group,w,p,g,e,y)) for w,p,g,e,y in src):
            raise ValueError('inadmissible source role')
        actual={shape(group,*s) for s in src}; raw=0; expect=set()
        for y in ((1,2,3) if group in ('common','distinct') else (0,)):
            E=(6,) if group=='repeated' else ((3,9) if group=='distinct' and y==2 else (3,)) if group=='distinct' else (12,)
            for e in E:
                for width in (2,3,4):
                    for w in sub(511^e,width):
                        for f in sub(511^(w|e),1):
                            p=511^(w|e|f);g=f.bit_length()-1
                            if p.bit_count()<2 or not valid(group,w,p,g,e,y):continue
                            raw+=1; expect.add(shape(group,w,p,g,e,y))
        if actual!=expect or len(actual)!=nn:raise ValueError('physical scope mismatch: '+group)
        print(f'{group}: {raw} marked-source diagrams before cold-label/free-leaf identifications, all {nn} constructor roles matched')
        total+=nn
    assert total==105
    # Whole remote case, including pair-blocker lemma; fixed first clique and one second per overlap suffices by relabelling.
    a=15; n=0; wirings=0
    for overlap in (0,1,2):
        b=((1<<overlap)-1) | sum(1<<v for v in range(4,8-overlap))
        assert b.bit_count()==4 and (a&b).bit_count()==overlap
        for pair in sub(511,2):
            assert any(not x&y for x in sub(a&~pair,2) for y in sub(b&~pair,2));n+=1
        for e in sub(a&b,2):
            for w in sub(511^e,3):
                s=511^(w|e)
                if any((z&k).bit_count()!=1 for z in (w,s) for k in (a,b)):continue
                for g in sub(s,1):
                    # Two distinct common labels on different physical pairs.
                    for x in sub(e,1):
                        y=(x if mut=='reuse-common' else e^x); pa=(a&s)|x;pb=(b&s)|y
                        if pa.bit_count()!=2 or pb.bit_count()!=2 or pa&pb or (pa|pb)&w:
                            raise ValueError('remote terminal is not a disjoint funded physical stock')
                        wirings+=1
    assert n==108 and wirings==96
    print('remote: 108 third-pair tests; 48 feasible marked W/free choices, both assignments of the two common labels give disjoint pairs.')
if __name__=='__main__':
    q=argparse.ArgumentParser();q.add_argument('archive',type=Path);q.add_argument('--mutation',choices=['swap-role','reuse-common'])
    args=q.parse_args();check(args.archive,args.mutation)
