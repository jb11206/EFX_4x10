"""Standard-library exact integer verification, 2060 canonical charts."""
from pathlib import Path
import json, sys
root=Path(__file__).resolve().parent
sys.path.insert(0,str(root))
from signs import build,charts
N=40
CHARTS=charts()

def inspect(chart, menu, data):
    f,stock=build(chart,menu)
    f.extend(tuple(v) for v in data['forms'])
    assert len(set(f))==len(f)
    assert all(len(v)==N and any(v) and all(type(c) is int for c in v) for v in f)
    for ls, weights in data['farkas']:
        assert len(set(ls))==len(ls) and len(ls)==len(weights)
        assert all(type(i) is int and 0<abs(i)<=len(f) for i in ls)
        assert all(type(w) is int and w>0 for w in weights)
        assert any(i<0 for i in ls)
        assert all(sum((w if i>0 else -w)*f[abs(i)-1][j]
                       for i,w in zip(ls,weights))==0 for j in range(N))
        stock.append([-i for i in ls])
    clauses={j+1:c for j,c in enumerate(stock)}
    seen=len(stock)
    for line in data['rup']:
        j,clause,hints=line
        assert j>seen and all(0<abs(i)<=len(f) for i in clause)
        seen=j
        values={-v for v in clause}
        assert len(values)==len(clause)
        conflict=any(-v in values for v in values)
        for h in hints:
            assert not conflict and 0<h<j and h in clauses
            q=clauses[h]
            if any(v in values for v in q):
                continue
            usable=set(v for v in q if -v not in values)
            assert len(usable)<=1
            if not usable:
                conflict=True
            else:
                values |= usable
        assert conflict
        clauses[j]=clause
    assert data['rup'] and not data['rup'][-1][1]
    print(chart,len(menu),len(data['farkas']),len(data['rup']))



if __name__=='__main__':
    menus=json.loads((root/'menu.json').read_text())
    assert len(menus)==len(CHARTS)
    all_data=json.loads((root/'proofs.json').read_text())
    assert len(all_data)==len(CHARTS)
    n=[0,0,0]
    for j,(chart,menu) in enumerate(zip(CHARTS,menus)):
        data=all_data[j]
        inspect(chart,menu,data)
        counts=(len(menu),len(data['farkas']),len(data['rup']))
        n=[a+b for a,b in zip(n,counts)]
    print("charts, words, integer comparisons, RUP:",len(CHARTS),*n)
