"""Physical six-edge census on up to nine ordinary labels, stdlib only."""
from itertools import combinations,product,permutations,combinations_with_replacement
from collections import Counter,defaultdict
from functools import lru_cache
import json
from pathlib import Path

def degree_blocks(n,E):
    d=[0]*n
    for u,v in E:
        d[u]+=1;d[v]+=1
    return tuple(tuple(i for i in range(n)if d[i]==k)for k in sorted(set(d)))
def images(n,E):
    blocks=degree_blocks(n,E)
    for b in product(*(permutations(g)for g in blocks)):
        p=[0]*n
        for i,x in enumerate(sum(b,())):
            p[x]=i
        yield tuple(p)
def automorphisms(n,E):
    blocks=degree_blocks(n,E)
    for b in product(*(permutations(g)for g in blocks)):
        P=[0]*n
        for u,v in zip(sum(blocks,()),sum(b,())):P[u]=v
        if sorted_edges(E,P)==tuple(sorted(E)):yield tuple(P)
def sorted_edges(E,p):
    return tuple(sorted((min(p[u],p[v]),max(p[u],p[v]))for u,v in E))
def canon(n,E):
    return min(sorted_edges(E,p)for p in images(n,E))
def connected(max_m=6):
    out={1:{(2,((0,1),))}}
    for m in range(2,max_m+1):
        now=set()
        for n,e in out[m-1]:
            for f in combinations(range(n),2):
                if f not in e:now.add((n,canon(n,e+(f,))))
            for u in range(n):now.add((n+1,canon(n+1,e+((u,n),))))
        out[m]=now
    return out
def unions(C,k=6,nmax=9):
    pool=sorted((k,n,e)for k,s in sorted(C.items())for n,e in s)
    def walk(start,left,n,es,parts):
        if not left:
            yield (n,es,parts)
            return
        for i in range(start,len(pool)):
            m,r,e=pool[i]
            if m>left:break
            if n+r>nmax:continue
            yield from walk(i,left-m,n+r,es+tuple((n+u,n+v)for u,v in e),parts+(m,))
    yield from walk(0,k,0,(),())
def matchings(E,k):
    masks=[(1<<a)|(1<<b)for a,b in E]
    for Q in combinations(range(len(E)),k):
        U=0
        for j in Q:
            if U&masks[j]:break
            U|=masks[j]
        else:yield Q
def vertex_cover(n,E):
    for k in range(n+1):
        c=[s for s in combinations(range(n),k)if all(u in s or v in s for u,v in E)]
        if c:return c
def conflicts(E,j,k):
    a,b=E[j];c,d=E[k]
    assert len({a,b,c,d})==4
    edge=lambda a,b:(min(a,b),max(a,b))in E
    return not(edge(a,c)or edge(b,d)) or not(edge(a,d)or edge(b,c))
def permute_mask(n,E,P):
    k={x:i for i,x in enumerate(E)}
    q=[k[(min(P[u],P[v]),max(P[u],P[v]))]for u,v in E]
    return tuple(sum(1<<q[j]for j in range(len(E))if w>>j&1)for w in range(1<<len(E)))
def threshold(n,E,S):
    adj=[0]*n
    for j,(u,v) in enumerate(E):
        if S>>j&1:adj[u]|=1<<v;adj[v]|=1<<u
    U=(1<<n)-1
    while U:
        R=None
        for i in range(n):
            if not U>>i&1:continue
            if (adj[i]&U) in (0,U^(1<<i)):
                R=i;break
        if R is None:return False
        U^=1<<R
    return True
def can_assign(Q,rows):
    opts=[[i for i,r in enumerate(rows)if r>>k&1]for k in Q]
    return any(len(set(a))==len(Q)for a in product(*opts))
def supports(n,E,ms):
    L=[S for S in range(1<<len(E))if threshold(n,E,S)]
    autos=[permute_mask(n,E,p)for p in automorphisms(n,E)]
    assert autos
    s2=ms[2];s3=ms[3]
    raw=0;true=0;out=set()
    for rows in combinations_with_replacement(L,4):
        if rows[1]==0:continue
        if rows[0]|rows[1]|rows[2]|rows[3]!=(1<<len(E))-1:continue
        raw+=1
        if not any(can_assign(q,rows)for q in s2):continue
        if any(can_assign(q,rows)for q in s3):continue
        true+=1
        out.add(min(tuple(sorted(P[r]for r in rows))for P in autos))
    return len(L),len(autos),raw,true,tuple(sorted(out))
def digest_text(D):
    import hashlib
    return hashlib.sha256(D).hexdigest()
def main():
    C=connected()
    print('connected',*( (m,len(g))for m,g in C.items()))
    A=sorted(unions(C),key=lambda r:(r[0],r[2],r[1]))
    by=Counter()
    out=[]
    for j,(n,E,P)in enumerate(A,1):
        c=vertex_cover(n,E);tau=len(c[0]);ms={k:tuple(matchings(E,k))for k in range(1,5)}
        nu=max(k for k,v in ms.items()if v)
        why='open'
        if not ms[2]:why='no-disjoint'
        elif any(all(conflicts(E,u,v)for u,v in combinations(q,2))for q in ms[3]):why='universal-rainbow'
        who=(0,0,0,0,())
        if why=='open':
            who=supports(n,E,ms)
            if not who[-1]:why='support-rainbow'
        assert nu<4 or why!='open'
        by[tau,nu,why]+=1
        nrow,aut,raw,truth,reps=who
        tag=f'G{j:02d}'
        out.append(dict(tag=tag,n=n,edges=E,components=P,cover=tau,minimum_covers=c,
          matching=nu,width3=ms[3],reason=why,row_masks=nrow,autos=aut,support_before=raw,support_after=truth,orbits=reps))
        ed=' '.join(str(u)+str(v)for u,v in E)
        ct=''.join(map(str,P))
        print(tag,n,ct,tau,nu,why,len(reps),ed)
    B=json.dumps(out,separators=(',',':'),sort_keys=True).encode()+b'\n'
    Path('ledger.json').write_bytes(B)
    print('totals',len(A),'open',sum(z['reason']=='open'for z in out),'checked-ledger-sha',digest_text(B))
    for k,v in sorted(by.items()):print(k,v)
if __name__=='__main__':main()
