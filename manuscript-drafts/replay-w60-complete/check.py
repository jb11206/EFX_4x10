from itertools import combinations,permutations
from pathlib import Path
from collections import Counter
from hashlib import sha256
from json import loads
E=frozenset(range(7));a=7;b=8
def sub(s,k):
    return (frozenset(x) for x in combinations(sorted(s),k))
S=[x for k in range(1,8) for x in sub(E,k)]
def need(q,text):
    if not q:raise ValueError(text)
def geometry():
    cases=Counter();sizes=Counter()
    for M in S:
      for N in S:
       for ac,bc in ((0,0),(0,1),(1,0),(1,1)):
        adj=bool(ac or bc)
        if len(M)+len(N)+adj!=8:continue
        if adj and M&N:continue
        if len(M)<len(N):continue # choose larger exterior author
        EA={frozenset((a,m)) for m in M};EB={frozenset((b,n)) for n in N}
        if ac:EA.add(frozenset((a,b)))
        if bc:EB.add(frozenset((a,b)))
        # Equal four/four nonadjacent choose larger exterior book; if ab exists
        # with only one author, the balanced proof chooses the non-ab author.
        need(len(EA|EB)==8,'wrong physical count')
        for T in sub(E|{a},3):
            if any(e<=T for e in EA):continue
            banks=[e for e in EB if e.isdisjoint(T)]
            for e in banks:
                # Every actual opposite bank has b and avoids T. We do not
                # assume all trial banks pay a non-exterior continuing T.
                if a not in T:
                    if any(m!=n for m in M-T for n in N-T):key='external matching'
                    elif adj:
                        need(N<=T and not (N-T) and e=={a,b},'adjacent bank not forced')
                        key='adjacent externals used'
                    else:
                        need(M==N and len(M)==4 and M-T==N-T and len(M-T)==1,'unpaid hub mates not forced')
                        key='equal four banks'
                elif adj:
                    need(len(M)==4 and len(N)==3 and len(N-T)==1 and len(M-T)==4,'asymmetric surviving adjacent')
                    key='adjacent internal '+str(ac)+str(bc)
                else:
                    need(len(M) in (4,5) and M.isdisjoint(T),'wrong surviving large star')
                    key='nonadjacent internal '+str(len(M))
                cases[key]+=1
        sizes[(len(EA),len(EB),ac,bc,len(M&N))]+=1
    need(all(cases[k] for k in ('nonadjacent internal 4','nonadjacent internal 5','equal four banks','adjacent externals used','external matching')),'missing terminal')
    return sum(sizes.values()),cases
def balanced_order():
    # In the only rank-based balanced choice, five exterior goods 0..4
    # remain off T, four of them (1..4) are A mates; b=5 also is a nonmate.
    G=frozenset(range(5));hub=5;M=G-{0}; tested=0;witness=0
    for order in permutations(range(6)):
        val={z:order.index(z) for z in range(6)}
        if min(val[z] for z in M)<=max(val[0],val[hub]):continue
        def buys(X,Y):
            return len(X)>=len(Y) and all(i>=j for i,j in zip(sorted((val[z] for z in X),reverse=True),sorted((val[z] for z in Y),reverse=True)))
        for d in range(2,6):
          for B in sub(G,d):
           t=min(B,key=val.get);s=min(G-{t},key=val.get);R=G-{t,s}
           for y in B:
            for omit in G-{y}:
             U=G-{y,omit}
             need(buys(R,U),'W receipt not preserved')
             for hd in sub({hub,t,s},2):need(buys(R,hd),'unpaid physical head at W')
             tested+=1
             if len(B)>1:
                wrong=max(B,key=val.get);s0=min(G-{wrong},key=val.get)
                if not buys(G-{wrong,s0},U):witness+=1
    need(witness,'missing cheapest-mate countercontrol')
    return tested,witness
def main():
    d=Path(__file__).resolve().parent
    for p,h in loads((d/'FILES.json').read_text()).items():need(sha256((d/p).read_bytes()).hexdigest()==h,'changed '+p)
    n,c=geometry();p,m=balanced_order()
    print('Exact jointly-labelled payer books at fixed hub labels and larger exterior author:',n)
    print('Old tripod / opposite-bank candidates:',dict(sorted(c.items())))
    print('Original-rank balanced recuts:',p,'; unsupported dearest-mate variants rejected:',m)
    print('PASS: structural/rank controls only. Full original W60 follows from PROOF.md, PRO60-BALANCED.md and BANK.md together.')
if __name__=='__main__':main()
