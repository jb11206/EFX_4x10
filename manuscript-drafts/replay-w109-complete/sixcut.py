from collections import Counter
from fractions import Fraction as F
from pathlib import Path
import json
N='vpqdijkh'
def v(pos,neg=''):
    return tuple(pos.count(x)-neg.count(x) for x in N)
def nonneg(y,msg):
    if not y:raise ValueError(msg)
K='ijk';T='ijq';R='vpqdijk'
common=[v(x) for x in N]+[v('h','v')]+[v('v',x) for x in 'pqdijk']+[v('p','q'),v('q','d'),v('i','j'),v('j','k'),v('k','d'),v(K,'h')]+[v('v'+x,'h') for x in 'pqdijk']
import itertools
common += [v('h',x+y) for x,y in itertools.combinations('pqdijk',2)]
a=v(K,'vpq');b=v(K+'d','vp');c=v('vp',K+'q');e=v('vpd',T);f=v(T,'vpk')
def neg(s):return tuple(-i for i in s)
# Previous failed cuts supply the opposite weak inequality at the tested guard.
# Step 4's K head is already below v+p+d by the earlier failed step 2.
cells=[(K,'vpqd',[a]),(K+'d','vpq',[neg(a),b]),(K+'dq','vp',[neg(a),neg(b),c]),(K+'q','vpd',[neg(a),neg(b),neg(c),e]),(T,'vpdk',[neg(a),neg(b),neg(c),neg(e),f]),(T+'d','vpk',[neg(a),neg(b),neg(c),neg(e),neg(f)])]
def goals(X,Y):
    assert len(set(X+Y))==7 and set(X+Y)==set(R)
    return [v(X,'h'),v(Y,'h')]+[v(X,Y[:i]+Y[i+1:]) for i in range(len(Y))]+[v(Y,X[:i]+X[i+1:]) for i in range(len(X))]
def verify(bills):
    nonneg(len(bills)==6,'wrong number of cuts')
    n=0
    for i,(X,Y,signs) in enumerate(cells):
        A=common+signs; gs=goals(X,Y)
        nonneg(len(bills[i])==len(gs),'not every actual head')
        for g,terms in zip(gs,bills[i]):
            acc=[F(0)]*8
            for j,p,q in terms:
                nonneg(isinstance(j,int) and 0<=j<len(A) and isinstance(p,int) and isinstance(q,int) and p>0 and q>0,'bad combination')
                for z in range(8):acc[z]+=F(p,q)*A[j][z]
            nonneg(tuple(acc)==g,'invalid exact original-price combination');n+=1
    return n
if __name__=='__main__':
    from copy import deepcopy
    d=Path(__file__).resolve().parent
    C=json.loads((d/'SIX-CUT.json').read_text());n=verify(C)
    C=deepcopy(C);C[3][2]=[]
    try:verify(C)
    except ValueError:pass
    else:raise ValueError('unlicensed head accepted')
    print('Six actual allocations at the last signed width-three branch:',n,'exact price guards, one damaged head rejected.')
