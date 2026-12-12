"""Independent physical controls on the hand proof, no numerical assumptions."""
from itertools import combinations,permutations
from pathlib import Path
from collections import Counter
from hashlib import sha256
from json import loads
N=frozenset(range(8));c=8;h=9
def subs(s,k):return [frozenset(p) for p in combinations(sorted(s),k)]
def need(q,msg):
    if not q:raise ValueError(msg)
def pair(x):return frozenset((x,c))
def checkrooms(bs,unassigned=None):
    need(len(bs)==4,'wrong agent count')
    allgoods=frozenset.union(*bs)
    need(len(allgoods)==sum(map(len,bs)),'overlap')
    if unassigned is not None:need(frozenset(range(10))-allgoods==unassigned,'wrong spare')
    for b in bs:
        for g in b:
            hd=b-{g}
            need(not hd or len(hd)<=1 or (hd<=N and len(hd)==2),'unlicensed rival head')
def stock(u,v,pay):
    need(len(u)==len(v)==3 and u<=N and v<=N and pay in N,'not funded-leaf stock shape')
    checkrooms([u,v,pair(pay),frozenset([h])])
def run():
    cnt=Counter()
    for p in N:
        L=N-{p}
        for f in L:
            for U in subs(L-{f},3):
                T=L-U-{f};cnt['named pure racks']+=1
                for M in subs(U,2):
                    K=M|{f}
                    for O in subs(T,2):
                        u,=U-M;y,=T-O
                        checkrooms([O|{u},K,pair(p),frozenset([h])],{y})
                        need(K in [x|{f} for x in subs(U,2)] and O|{u}<=N,'changed source budget')
                        need((O|{f}).isdisjoint(M|{y}),'overlapping terminal funded trios')
                        cnt['two-leg source exchanges']+=1
    for V in subs(N,3):
        for T in subs(N-V,3):
            F=N-V-T
            for y in V:
                for x in F:
                    stock(V-{y}|{x},T,y)
                    for t in T:
                        new=T-{t}|{x};left=N-V-new
                        need(t in left and y in V and new.isdisjoint(V),'transfer changed premise')
                        stock(V-{y}|{t},new,y)
                        cnt['two successive physical transfer positions']+=1
    for FA in subs(N,2):
        for FB in subs(N-FA,2):
            X=N-FA-FB
            for u in X:
                for v in X:
                    VA=FA|{u};VB=FB|{v};TA=X-{v};TB=X-{u}
                    if u==v:
                        for t in FB:stock(VA,TA,t);cnt['equal common mate']+=1
                    else:
                        for z in X-{u,v}:stock(VA,VB,z);cnt['different low holders']+=1
                        for x in FA:
                            for t in FB:
                                stock(VB-{t}|{x},TA,t);stock(VA-{x}|{t},TB,x);cnt['same low, both orders']+=2
    return cnt
def spoiled():
    v=frozenset([0,1,2]);t=frozenset([3,4,5])
    for fn in [lambda:stock(v,t,2),lambda:stock(v,t-{3}|{1},7),lambda:checkrooms([v,t,pair(6),frozenset([h])],{6})]:
        try:fn()
        except ValueError:continue
        raise ValueError('spoiled physical word accepted')
def main():
    d=Path(__file__).resolve().parent;man=loads((d/'FILES.json').read_text())
    for name,sha in man.items():need(sha256((d/name).read_bytes()).hexdigest()==sha,'changed '+name)
    print('Physical recuts at fixed role names (arbitrary common relabellings permitted):',dict(sorted(run().items())))
    spoiled();print('PASS: original same-marker clash and transfer are supplied by the hand argument; three corrupted physical exits rejected.')
if __name__=='__main__':main()
