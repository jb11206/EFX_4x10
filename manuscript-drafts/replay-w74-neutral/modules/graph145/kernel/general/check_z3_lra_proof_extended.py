#!/usr/bin/env python3
"""Independent exact checker for the small QF_LRA proof vocabulary here.

No Z3 API is called. Linear expressions and every accepted arithmetic
certificate are checked using Fraction. SciPy, when requested, only searches
for Farkas multiplier candidates; it never certifies a proof step. Saved
integer multipliers allow a final replay without SciPy.
"""
from collections import Counter
from dataclasses import dataclass
from fractions import Fraction as F
from functools import reduce
from math import gcd,lcm
from pathlib import Path
import argparse,hashlib,json,re,sys,time

DIM=41 # forty original prices, then the constant coordinate
COUNTS=Counter()


def parse(source):
    stack=[];roots=[]
    for token in re.findall(r'\(|\)|[^\s()]+',source):
        if token=='(':
            value=[]
            if stack:stack[-1].append(value)
            else:roots.append(value)
            stack.append(value)
        elif token==')':
            if not stack:raise ValueError('unmatched close parenthesis')
            stack.pop()
        elif stack:stack[-1].append(token)
        else:roots.append(token)
    if stack:raise ValueError('unclosed parenthesis')
    return roots


@dataclass(frozen=True)
class Linear:
    v:tuple
    def __add__(self,other):return Linear(tuple(a+b for a,b in zip(self.v,other.v)))
    def __neg__(self):return self.scale(-1)
    def scale(self,k):return Linear(tuple(a*k for a in self.v))
    def constant(self):
        if any(self.v[:-1]):raise ValueError('nonlinear arithmetic')
        return self.v[-1]


def const(q):return Linear((F(0),)*(DIM-1)+(F(q),))
ZERO=const(0)
def variable(name):
    m=re.fullmatch(r'v([0-3])_([0-9])',name)
    if not m:raise ValueError('unknown symbol '+name)
    value=[F(0)]*DIM;value[10*int(m[1])+int(m[2])]=F(1)
    return Linear(tuple(value))


def primitive(v):
    den=lcm(*(x.denominator for x in v))
    ints=tuple(int(x*den) for x in v)
    d=reduce(gcd,(abs(x) for x in ints if x),0)
    return ints if not d else tuple(x//d for x in ints)


def ge(expr):
    v=primitive(expr.v)
    if not any(v[:-1]):return v[-1]>=0
    return ('ge',v)


def neg(f):
    if isinstance(f,bool):return not f
    if f[0]=='not':return f[1]
    if f[0]=='and':return junction('or',(neg(g) for g in f[1]))
    if f[0]=='or':return junction('and',(neg(g) for g in f[1]))
    return ('not',f)


def junction(op,args):
    flat=set()
    for f in args:
        if isinstance(f,bool):
            if f==(op=='or'):return f
            continue
        if f[0]==op:flat.update(f[1])
        else:flat.add(f)
    if any(neg(f) in flat for f in flat):return op=='or'
    if not flat:return op=='and'
    if len(flat)==1:return next(iter(flat))
    return (op,frozenset(flat))


def clause(f):
    if f is False:return frozenset()
    if f is True:return None
    if f[0]=='or':return f[1]
    # A conjunction can be a single propositional term in an outer clause.
    # It is kept intact here; arithmetic steps still independently require
    # every antecedent to be one normalized linear literal.
    return frozenset([f])


def atom_constraint(f):
    if isinstance(f,bool):
        if f:return None
        return ((0,)*DIM,True)
    if f[0]=='ge':return (f[1],False)
    if f[0]=='not' and f[1][0]=='ge':return (tuple(-x for x in f[1][1]),True)
    raise ValueError('nonlinear/nonliteral arithmetic premise '+repr(f)[:250])


@dataclass(frozen=True)
class Proof:
    conclusion:object
    open:frozenset=frozenset()


def propositional_implication(premises,conclusion):
    """Exhaustive reduced decision-diagram check; arithmetic atoms are free.

    Treating normalized arithmetic atoms as independent Booleans enlarges
    the assignments to be checked. A Boolean tautology is therefore sound
    for every actual real valuation. No numerical or external SAT oracle
    is called.
    """
    atoms={};nodes=[None,None];unique={};cache={};negcache={0:1,1:0};built={}
    def mk(var,lo,hi):
        if lo==hi:return lo
        key=(var,lo,hi)
        if key not in unique:unique[key]=len(nodes);nodes.append(key)
        return unique[key]
    def flip(x):
        if x not in negcache:
            v,l,h=nodes[x];negcache[x]=mk(v,flip(l),flip(h))
        return negcache[x]
    def apply(op,x,y):
        if x>y:x,y=y,x
        key=op,x,y
        if key in cache:return cache[key]
        if op=='and':
            if x==0:return 0
            if x==1:return y
            if x==y:return x
        if op=='xor':
            if x==0:return y
            if x==1:return flip(y)
            if x==y:return 0
        vx=nodes[x][0] if x>1 else 10**9;vy=nodes[y][0] if y>1 else 10**9;v=min(vx,vy)
        xl,xh=nodes[x][1:] if vx==v else (x,x)
        yl,yh=nodes[y][1:] if vy==v else (y,y)
        result=mk(v,apply(op,xl,yl),apply(op,xh,yh));cache[key]=result;return result
    def build(x):
        if isinstance(x,bool):return int(x)
        if x in built:return built[x]
        if x[0]=='not':result=flip(build(x[1]))
        elif x[0] in ('and','or'):
            result=1 if x[0]=='and' else 0
            for y in x[1]:
                z=build(y)
                result=apply('and',result,z) if x[0]=='and' else flip(apply('and',flip(result),flip(z)))
        elif x[0]=='eq' and not isinstance(x[1],Linear) and not isinstance(x[2],Linear):
            result=flip(apply('xor',build(x[1]),build(x[2])))
        elif x[0]=='eq' and x[1]==x[2]:result=1
        else:
            if x not in atoms:atoms[x]=len(atoms)
            result=mk(atoms[x],0,1)
        built[x]=result;return result
    antecedent=1
    for p in premises:antecedent=apply('and',antecedent,build(p))
    return apply('and',antecedent,flip(build(conclusion)))==0


class Checker:
    def __init__(self,certificate_path,search):
        self.assertions=set();self.used_assertions=set();self.env={};self.search=search
        self.positive_prices=False
        self.certificate_path=Path(certificate_path)
        self.certs=json.loads(self.certificate_path.read_text()) if self.certificate_path.exists() else {}
        self.used=set();self.max_arith=0

    def arithmetic(self,premises,conclusion):
        c=clause(conclusion)
        if c is None:return
        formulas=list(premises)+[neg(x) for x in c]
        constraints=[]
        for formula in formulas:
            # The only conjunctions emitted here are elementary premise
            # simplifications, and each conjunct is separately necessary.
            fs=formula[1] if not isinstance(formula,bool) and formula[0]=='and' else [formula]
            for f in fs:
                z=atom_constraint(f)
                if z is not None:constraints.append(z)
        constraints=sorted(set(constraints))
        self.max_arith=max(self.max_arith,len(constraints))
        encoding=json.dumps(constraints,separators=(',',':'))
        key=hashlib.sha256(encoding.encode()).hexdigest()
        self.used.add(key)
        weights=self.certs.get(key)
        if weights is None:
            if not self.search:raise ValueError('missing exact arithmetic certificate '+key)
            weights=self.find_weights(constraints)
            self.certs[key]=weights
        if len(weights)!=len(constraints) or any(type(w) is not int or w<0 for w in weights):
            raise ValueError('bad multiplier vector')
        combined=[sum(w*z[0][j] for w,z in zip(weights,constraints)) for j in range(DIM)]
        strict=any(w and z[1] for w,z in zip(weights,constraints))
        if any(combined[:-1]) or not (combined[-1]<0 or (combined[-1]==0 and strict)):
            raise ValueError('arithmetic combination does not contradict its own inequalities')
        COUNTS['exact arithmetic certificates']+=1

    @staticmethod
    def find_weights(constraints):
        # Search is untrusted. Only the exact integer check above is a gate.
        import numpy as np
        from scipy.optimize import linprog
        from sympy import Matrix
        m=len(constraints)
        if not m:raise ValueError('empty arithmetic contradiction')
        A=np.array([z[0][:-1] for z in constraints],dtype=float).T
        b=np.array([z[0][-1] for z in constraints],dtype=float)
        strict=np.array([z[1] for z in constraints],dtype=float)
        active=np.any(A!=0,axis=1);A=A[active]
        # Homogeneous price proofs need only a positive strict multiplier.
        # A nonzero negative constant is handled by the alternative LP.
        eq=np.vstack([A,strict]);rhs=np.r_[np.zeros(len(A)),1.0]
        extra=None
        if np.any(b):extra=(b[None,:],np.array([0.0]))
        result=linprog(np.zeros(m),A_eq=eq,b_eq=rhs,
                       A_ub=None if extra is None else extra[0],
                       b_ub=None if extra is None else extra[1],bounds=(0,None),method='highs')
        if not result.success:
            eq=np.vstack([A,b]);rhs=np.r_[np.zeros(len(A)),-1.0]
            result=linprog(np.zeros(m),A_eq=eq,b_eq=rhs,bounds=(0,None),method='highs')
        if not result.success:raise ValueError('no Farkas candidate found; arithmetic step is unverified')
        candidates=[[F(float(x)).limit_denominator(1000000) for x in result.x]]
        support=[i for i,x in enumerate(result.x) if x>1e-8]
        rows=[[F(int(x)) for x in row[support]] for row in eq]
        target=[F(int(x)) for x in rhs]
        try:
            solution,parameters=Matrix(rows).gauss_jordan_solve(Matrix(target))
            if not parameters:
                full=[F(0)]*m
                for j,i in enumerate(support):full[i]=F(int(solution[j].p),int(solution[j].q))
                candidates.append(full)
        except ValueError:pass
        for q in candidates:
            den=lcm(*(x.denominator for x in q));ws=[int(x*den) for x in q]
            d=reduce(gcd,(abs(x) for x in ws if x),0)
            if d:ws=[x//d for x in ws]
            if any(w<0 for w in ws):continue
            combined=[sum(w*z[0][j] for w,z in zip(ws,constraints)) for j in range(DIM)]
            strict_sum=any(w and z[1] for w,z in zip(ws,constraints))
            if not any(combined[:-1]) and (combined[-1]<0 or combined[-1]==0 and strict_sum):return ws
        raise ValueError('floating candidate failed exact rational reconstruction')

    def positive_reduce(self,f):
        """Use only the forty explicitly verified positive-price premises.

        Conclusions and Farkas inputs remain in their original normalized
        form. This helper is used solely to justify Boolean rewrite steps
        relative to those actual global assumptions.
        """
        if not self.positive_prices or isinstance(f,(bool,Linear)):return f
        if f[0]=='ge':
            v=f[1]
            if all(x>=0 for x in v):return True
            if all(x<=0 for x in v) and any(x<0 for x in v):return False
            return f
        if f[0]=='not':return neg(self.positive_reduce(f[1]))
        if f[0] in ('and','or'):return junction(f[0],(self.positive_reduce(x) for x in f[1]))
        if f[0]=='eq' and not isinstance(f[1],Linear) and not isinstance(f[2],Linear):
            a,b=self.positive_reduce(f[1]),self.positive_reduce(f[2])
            if a==b:return True
            return ('eq',a,b)
        return f

    def equivalent(self,a,b):
        a,b=self.positive_reduce(a),self.positive_reduce(b)
        if a==b:return
        # Most rewrite identities have already become syntactically equal
        # after linear normalization, De Morgan, and associative flattening.
        # Check the few remaining purely Boolean identities by truth table.
        atoms=set()
        def collect(x):
            if isinstance(x,bool):return
            if isinstance(x,Linear):raise ValueError('unequal arithmetic expressions in rewrite')
            if x[0] in ('and','or'):
                for y in x[1]:collect(y)
            elif x[0]=='not':collect(x[1])
            else:atoms.add(x)
        collect(a);collect(b)
        if len(atoms)>14:
            if not propositional_implication([],('eq',a,b)):
                raise ValueError('invalid rewrite identity in exact Boolean decision diagram')
            return
        atoms=list(atoms);indices={x:i for i,x in enumerate(atoms)}
        def truth(x,mask):
            if isinstance(x,bool):return x
            if x[0]=='and':return all(truth(y,mask) for y in x[1])
            if x[0]=='or':return any(truth(y,mask) for y in x[1])
            if x[0]=='not':return not truth(x[1],mask)
            return bool(mask>>indices[x]&1)
        if any(truth(a,m)!=truth(b,m) for m in range(1<<len(atoms))):
            raise ValueError('invalid rewrite identity')

    def evaluate(self,e):
        if isinstance(e,str):
            if e in self.env:return self.env[e]
            if e=='true':return True
            if e=='false':return False
            if re.fullmatch(r'-?[0-9]+(?:\.[0-9]+)?',e):return const(F(e))
            return variable(e)
        op=e[0]
        if op=='let':
            old={};absent=[];recorded=set()
            while isinstance(e,list) and e and e[0]=='let':
                bindings={name:self.evaluate(value) for name,value in e[1]}
                for name,value in bindings.items():
                    if name not in recorded:
                        if name in self.env:old[name]=self.env[name]
                        else:absent.append(name)
                        recorded.add(name)
                    self.env[name]=value
                e=e[2]
            result=self.evaluate(e)
            for name in absent:self.env.pop(name,None)
            self.env.update(old)
            return result
        if op in ('+','-','*','/'):
            xs=[self.evaluate(x) for x in e[1:]]
            if op=='+':return sum(xs,ZERO)
            if op=='-':
                if not xs:raise ValueError('subtraction needs an operand')
                return -xs[0] if len(xs)==1 else xs[0]+(-sum(xs[1:],ZERO))
            if op=='/':
                if len(xs)!=2:raise ValueError('division must be binary')
                return xs[0].scale(1/xs[1].constant())
            result=const(1)
            for x in xs:
                if any(x.v[:-1]):result=x.scale(result.constant())
                else:result=result.scale(x.constant())
            return result
        if op in ('>=','>','<=','<'):
            if len(e)!=3:raise ValueError('comparison must be binary')
            a,b=(self.evaluate(x) for x in e[1:]);d=a+(-b)
            if op=='>=':return ge(d)
            if op=='<=':return ge(-d)
            if op=='>':return neg(ge(-d))
            return neg(ge(d))
        if op in ('and','or'):return junction(op,(self.evaluate(x) for x in e[1:]))
        if op=='not':
            if len(e)!=2:raise ValueError('negation must be unary')
            return neg(self.evaluate(e[1]))
        if op=='=>':
            if len(e)!=3:raise ValueError('implication must be binary')
            return junction('or',[neg(self.evaluate(e[1])),self.evaluate(e[2])])
        if op=='=':
            if len(e)!=3:raise ValueError('equality must be binary')
            return ('eq',self.evaluate(e[1]),self.evaluate(e[2]))
        if op=='proof':return self.evaluate(e[1])
        if op=='asserted':
            f=self.evaluate(e[1]);COUNTS['asserted']+=1
            if f not in self.assertions:raise ValueError('unlisted asserted premise')
            self.used_assertions.add(f)
            return Proof(f)
        if op=='hypothesis':
            f=self.evaluate(e[1]);COUNTS['hypothesis']+=1
            return Proof(f,frozenset([f]))
        if op=='def-axiom':
            if len(e)!=2:raise ValueError('bad definitional axiom arity')
            f=self.evaluate(e[1])
            if not propositional_implication([],self.positive_reduce(f)):
                raise ValueError('definitional axiom is not a checked Boolean tautology')
            COUNTS[op]+=1;return Proof(f)
        if op in ('iff-true','iff-false'):
            if len(e)!=3:raise ValueError('bad iff-constant arity')
            p=self.evaluate(e[1]);f=self.evaluate(e[2])
            if not isinstance(p,Proof) or not isinstance(f,tuple) or f[0]!='eq':raise ValueError('bad iff-constant premise')
            goal=op=='iff-true'
            if f[2] is not goal:raise ValueError('wrong iff constant')
            if p.conclusion!=(f[1] if goal else neg(f[1])):raise ValueError('iff constant does not follow from premise')
            COUNTS[op]+=1;return Proof(f,p.open)
        if op in ('rewrite','monotonicity'):
            ps=[self.evaluate(x) for x in e[1:-1]];f=self.evaluate(e[-1])
            if not isinstance(f,tuple) or f[0]!='eq':raise ValueError('rewrite lacks equality conclusion')
            if op=='rewrite':
                if ps:raise ValueError('unexpected rewrite premises')
                self.equivalent(f[1],f[2])
            else:
                for p in ps:
                    q=p.conclusion
                    if not isinstance(q,tuple) or q[0]!='eq':raise ValueError('non-equality congruence premise')
                if not propositional_implication([self.positive_reduce(p.conclusion) for p in ps],self.positive_reduce(f)):
                    raise ValueError('congruence conclusion is not implied by its checked premises')
            COUNTS[op]+=1
            return Proof(f,frozenset().union(*(p.open for p in ps)))
        if op=='mp':
            p,q=self.evaluate(e[1]),self.evaluate(e[2]);f=self.evaluate(e[3])
            if q.conclusion!=('eq',p.conclusion,f):raise ValueError('bad modus ponens')
            COUNTS[op]+=1;return Proof(f,p.open|q.open)
        if op=='trans':
            ps=[self.evaluate(x) for x in e[1:-1]];f=self.evaluate(e[-1])
            if not ps or any(not isinstance(p.conclusion,tuple) or p.conclusion[0]!='eq' for p in ps):
                raise ValueError('bad transitivity premises')
            start=ps[0].conclusion[1];end=ps[0].conclusion[2]
            for p in ps[1:]:
                if p.conclusion[1]!=end:raise ValueError('broken transitivity chain')
                end=p.conclusion[2]
            if f!=('eq',start,end):raise ValueError('bad transitivity conclusion')
            COUNTS[op]+=1;return Proof(f,frozenset().union(*(p.open for p in ps)))
        if op=='unit-resolution':
            ps=[self.evaluate(x) for x in e[1:-1]];f=self.evaluate(e[-1])
            if not ps or any(not isinstance(p,Proof) for p in ps):raise ValueError('bad resolution premises')
            current=clause(ps[0].conclusion);valid=current is not None
            if valid:
                current=set(current)
                for p in ps[1:]:
                    if p.conclusion is False:current=set();break
                    inverse=neg(p.conclusion)
                    if inverse in current:
                        current.remove(inverse)
                    else:
                        # NNF may have flattened not(P) into several outer
                        # disjuncts when P itself is a conjunction.  Under
                        # the checked premise P every one of those disjuncts
                        # is false, so all may be removed together.  Require
                        # the ENTIRE normalized negation, not a subset of it.
                        parts=clause(inverse)
                        if parts is None or not parts.issubset(current):
                            valid=False;break
                        current.difference_update(parts)
                        COUNTS['unit-resolution-compound']+=1
                valid=valid and clause(f)==frozenset(current)
            if not valid:
                # NNF/associative normalization can flatten a compound term
                # used as one syntactic unit by the solver. Check the actual
                # propositional inference instead of trusting that syntax.
                if not propositional_implication([self.positive_reduce(p.conclusion) for p in ps],self.positive_reduce(f)):
                    raise ValueError('resolution conclusion does not follow from checked premises')
                COUNTS['unit-resolution-bdd']+=1
            COUNTS[op]+=1;return Proof(f,frozenset().union(*(p.open for p in ps)))
        if op=='lemma':
            p=self.evaluate(e[1]);f=self.evaluate(e[2]);out=clause(f)
            if p.conclusion is not False or out is None:raise ValueError('bad conditional lemma')
            remaining=p.open.difference(neg(x) for x in out)
            remaining=frozenset(h for h in remaining
                                if clause(neg(h)) is None or not clause(neg(h)).issubset(out))
            # A hypothesis may itself be a conjunction.  Its negation is
            # flattened into several outer disjuncts by our NNF normalizer.
            # Discharge it only after checking not(conclusion) entails that
            # whole hypothesis. Under the undischargeable hypotheses and
            # not(conclusion), all premises of the checked contradiction
            # then hold, which proves the claimed conclusion.
            remaining=frozenset(h for h in remaining
                                if not propositional_implication([self.positive_reduce(neg(f))],self.positive_reduce(h)))
            COUNTS[op]+=1;return Proof(f,remaining)
        if isinstance(op,list) and op[:3]==['_','th-lemma','arith']:
            ps=[self.evaluate(x) for x in e[1:-1]];f=self.evaluate(e[-1])
            self.arithmetic([p.conclusion for p in ps],f)
            return Proof(f,frozenset().union(*(p.open for p in ps)))
        raise ValueError('unsupported proof/expression node '+repr(op))

    def run(self,smt_path,proof_path):
        for cmd in parse(Path(smt_path).read_text()):
            if isinstance(cmd,list) and cmd and cmd[0]=='assert':
                self.assertions.add(self.evaluate(cmd[1]))
        # This is an explicit premise gate, not a tacit price convention.
        # If any price lacks its strict-positive assertion, no positive-
        # orthant simplification is enabled.
        self.positive_prices=all(neg(ge(-variable(f'v{i}_{g}'))) in self.assertions
                                 for i in range(4) for g in range(10))
        roots=parse(Path(proof_path).read_text())
        while len(roots)==1 and isinstance(roots[0],list) and roots[0] and isinstance(roots[0][0],list):roots=roots[0]
        bodies=[x for x in roots if isinstance(x,list) and x and x[0]=='proof']
        if len(bodies)!=1:raise ValueError('expected one proof body')
        p=self.evaluate(bodies[0])
        if p.conclusion is not False or p.open:raise ValueError('root does not prove unconditional false')
        used={k:self.certs[k] for k in sorted(self.used)}
        if self.search:self.certificate_path.write_text(json.dumps(used,separators=(',',':'))+'\n')
        return {'result':'exact proof checked','assertions':len(self.assertions),'asserted_premises_used':len(self.used_assertions),'all_forty_positive_price_premises_verified':self.positive_prices,'unique_arithmetic_certificates':len(used),'max_arithmetic_premises':self.max_arith,'steps':dict(COUNTS)}


def main():
    p=argparse.ArgumentParser();p.add_argument('smt');p.add_argument('proof');p.add_argument('certificates')
    p.add_argument('--search',action='store_true');args=p.parse_args()
    start=time.time();result=Checker(args.certificates,args.search).run(args.smt,args.proof)
    result['seconds']=round(time.time()-start,3);print(json.dumps(result,indent=2))


if __name__=='__main__':main()
