"""Physical three-edge shapes and a single nonoverlapping W6 licence for every structural signed key."""
import itertools as I,functools,operator,sys
from collections import Counter
E={'matching':[(0,1),(2,3),(4,5)],'fork':[(0,1),(1,2),(3,4)],'p4':[(0,1),(1,2),(2,3)],'triangle':[(0,1),(0,2),(1,2)],'star':[(0,1),(0,2),(0,3)]}
def fingerprint(edges):
    vs=sorted(set(I.chain.from_iterable(edges)))
    def perm(order):
        p=dict(zip(vs,order));return tuple(sorted(tuple(sorted((p[i],p[j]))) for i,j in edges))
    return min(perm(pp) for pp in I.permutations(range(len(vs))))
def graph_audit():
    # S3 on the three *edge positions* and incident-label signatures independently
    # classify unordered physical triples from all nine ordinary labels.
    def incsig(es):
        return min(tuple(sorted(sum(1<<j for j,e in enumerate(perm) if v in e) for v in vs)) for perm in I.permutations(es) if (vs:=set(I.chain.from_iterable(perm))))
    shapes={incsig(es):k for k,es in E.items()}
    actual=Counter(shapes[incsig(t)] for t in I.combinations(I.combinations(range(9),2),3))
    assert sum(actual.values())==7140 and len(actual)==5;return actual
def books(edges):
    vs=sorted(set(I.chain.from_iterable(edges)));es={tuple(sorted(e)) for e in edges}
    autos=set()
    for p in I.permutations(vs):
        transformed=[tuple(sorted((p[i],p[j]))) for i,j in edges]
        if set(transformed)==es:autos.add(tuple(1<<edges.index(t) for t in transformed))
    allowed=[]
    for m in range(8):
        good=True
        for i,j in I.combinations([j for j in range(3) if m&(1<<j)],2):
            (a,b),(c,d)=edges[i],edges[j]
            if len({a,b,c,d})<4:continue
            for ac,bd in [((a,c),(b,d)),((a,d),(b,c))]:
                if tuple(sorted(ac)) not in es and tuple(sorted(bd)) not in es:good=False
        if good:allowed.append(m)
    ans=set()
    for rows in I.combinations_with_replacement(allowed,4):
        if functools.reduce(operator.or_,rows)!=7:continue
        ans.add(min(''.join(str(m) for m in sorted(sum(x for i,x in enumerate(p) if r&(1<<i))for r in rows)) for p in autos))
    return ans
FORK=dict((k,label) for label,ws in [('0034-four-card','0034'),('unshared-path-shared-edge','1244'),('two-shared-keys','1344 3344'),('two-sole-pair-sponsors','0344'),('two-covered-path-keys','0334 1234 1334 3334'),('shared-sole-pair','3444'),('exclusive-adjacent-key','1124 1134'),('two-singleton-spokes','0124'),('fork-last-0134','0134')]for k in ws.split())
PATH=dict((k,label) for label,ws in [('p4-one-covered-anchor','0116 0134 0136 0166 0336 1116 1124 1126 1134 1136 1234 1236 1266 1334 1336 1666 2336 3336'),('asymmetric-divider','1146'),('shared-ends','1346 1366 3366'),('1166-two-floor-alternatives','1166'),('singly-sponsored','1224 1226 2236'),('p4-0236','0236'),('final-p4-pair','0124 0126'),('two-active-supplement','0016 0036')]for k in ws.split())
TRI={'triangle-distinct-double':'0035 0135 0136 0335 0356 1135 1235 1256 1335 1366 3355','triangle-one-double':'0016 0116 0125 0166 1125 1126 1166 1234 1255','triangle-sole-payers':'0124 1124'}
STAR={'0016-star':'0016','0035-hybrid-and-failed':'0035','direct-exchange':'0116 0136 0166 0335 1126 1166 1234 1235 1255 1256 1335 1366 3355','0356-rank':'0356','six-numerical':'0124 0125 0135 1124 1125 1135'}
def main():
    geom=graph_audit();print('physical graph triples out of 7140:',dict(sorted(geom.items())))
    total=0
    for shape,edges in E.items():
        keys=books(edges); lic={}
        def bind(k,s):
            assert k in keys and k not in lic;lic[k]=s
        if shape=='matching':
            for k in keys:bind(k,'three-distinct-real-sponsors')
        elif shape in ('p4','fork'):
            for k,s in (PATH if shape=='p4' else FORK).items():bind(k,s)
        else:
            for k in sorted(keys):
                rs=tuple(map(int,k));thin=sum(b for b in (1,2,4) if sum(bool(m&b) for m in rs)<=2)
                if 7 in rs:bind(k,'full-author')
                elif any(m&thin==thin for m in rs):bind(k,'thin-author')
            assert Counter(lic.values())=={'full-author':36,'thin-author':7}
            for s,ws in (TRI if shape=='triangle' else STAR).items():
                for k in ws.split():bind(k,s)
        assert set(lic)==keys
        for k in sorted(keys):print(shape,k,lic[k])
        print('PASS',shape,len(keys));total+=len(keys)
    assert total==177;print('PASS 5 physical topologies; 177 topology-tagged canonical structural signed keys; no missing or repeated key')
if __name__=='__main__':main()
