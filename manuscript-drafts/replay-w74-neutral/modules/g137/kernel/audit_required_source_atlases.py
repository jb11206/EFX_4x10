#!/usr/bin/env python3
"""Independent audit for required-book physical original-source atlases.

Uses no solver, numeric search, or generation module.  Reconstructs every
admitted mathematical premise and every physical allocation clause, then
compares the exact normalized assertion set with the stored SMT input.
"""
from itertools import combinations,permutations
from pathlib import Path
from collections import Counter
from functools import lru_cache
import argparse,hashlib,json,sys
ROOT=Path(__file__).resolve().parents[1]
from check_z3_lra_proof_extended import Checker,parse

ALL=511

def bits(s):return [g for g in range(10) if s>>g&1]
def sym(i,g):return f'v{i}_{g}'
def val(i,s):
    xs=[sym(i,g) for g in bits(s)]
    return '0' if not xs else xs[0] if len(xs)==1 else '(+ '+' '.join(xs)+')'
def both(xs):
    xs=list(xs);return 'true' if not xs else xs[0] if len(xs)==1 else '(and '+' '.join(xs)+')'
def either(xs):
    xs=list(xs);return 'false' if not xs else xs[0] if len(xs)==1 else '(or '+' '.join(xs)+')'
def rel(op,i,a,j,b):return f'({op} {val(i,a)} {val(j,b)})'
def pair_funds(i,p):return rel('>=',i,p,i,512)
def physical(board,complete=False,ordinary=False):
    assert len(board)==4 and all(type(m) is int and 0<=m<1024 for m in board)
    used=0
    for m in board:assert not used&m;used|=m
    if complete:assert used==1023
    if ordinary:assert not used&512 and sum(bool(m) for m in board)==3
    return used

def guards(board,ordinary=False):
    owners=[i for i in range(4) if board[i]] if ordinary else list(range(4))
    out=[]
    for i in owners:
        for j in owners:
            if i==j:continue
            for g in bits(board[j]):out.append(rel('>=',i,board[i],i,board[j]^(1<<g)))
    return out

def pair_data(graph):
    es=[sum(1<<g for g in e) for e in graph['edges']]
    return es,{p:k for k,p in enumerate(es)}

def banks(es,w,omitted):
    for p,q in combinations(es,2):
        if p&q or (p|q)&w:continue
        for b in range(4):
            for c in range(4):
                if b!=c and b!=omitted and c!=omitted:yield b,p,c,q

def premise_strings(graph,books,rowbook,source,ties=True,pair_floor=False,strict_source=False,terminal_source=False,pure_pairs=False,max_row_size=None,row_required=False):
    es,idx=pair_data(graph);out=[]
    for i in range(4):
        out.extend(f'(> {sym(i,g)} 0)' for g in range(10))
        out.extend(f'(> {sym(i,9)} {sym(i,g)})' for g in range(9))
    for vs in combinations(range(9),2):
        p=sum(1<<g for g in vs)
        if books is not None:
            for i in range(4):out.append(rel('>' if p in idx and books[i]>>idx[p]&1 else '<',i,p,i,512))
        elif p not in idx:
            out.extend(rel('<',i,p,i,512) for i in range(4))
        else:
            out.append(either(rel('>',i,p,i,512) for i in range(4)))
            if not ties:out.extend('(not '+rel('=',i,p,i,512)+')' for i in range(4))
    if books is None:
        for vs in combinations(range(9),4):
            ps=[(1<<a)|(1<<b) for a,b in combinations(vs,2)]
            if all(p in idx for p in ps):
                out.extend(either(rel('<',i,p,i,512) for p in ps) for i in range(4))
        active=[either(rel('>',i,p,i,512) for p in es) for i in range(4)]
        out.append(either(both(active[i] for i in tri) for tri in combinations(range(4),3)))
        for w in range(512):
            if not 3<=w.bit_count()<=5 or any(p&w==p for p in es):continue
            headguards='true' if w.bit_count()==3 else both(rel('<',j,w^(1<<g),j,512) for j in range(4) for g in bits(w))
            for i in range(4):
                reserve=either(both([pair_funds(b,p),pair_funds(c,q)]) for b,p,c,q in banks(es,w,i))
                if reserve!='false':out.append(f'(=> (and {headguards} {reserve}) {rel("<",i,w,i,512)})')
        hs=sorted({p|q for p,q in combinations(es,2) if not p&q})
        for h in hs:
            w=ALL^h
            robust=both(either(both([pair_funds(b,p),pair_funds(c,q)]) for b,p,c,q in banks(es,w,i)) for i in range(4))
            for i in range(4):out.append(f'(=> {robust} {either(rel("<",i,w,i,1<<g) for g in bits(h))})')
        for vs in combinations(range(9),2):
            p=sum(1<<g for g in vs)
            if not row_required or p not in idx or rowbook>>idx[p]&1:
                out.append(rel('>' if p in idx and rowbook>>idx[p]&1 else '<',0,p,0,512))
    else:
        # Independent direct cold closure, including all actual coauthors.
        cold=[[False]*4 for _ in range(512)]
        for w in range(512):
            if w.bit_count()<=1:cold[w]=[True]*4
            elif w.bit_count()==2:
                cold[w]=[w not in idx or not (books[i]>>idx[w]&1) for i in range(4)]
        for width in (3,4,5):
            for w in range(512):
                if w.bit_count()!=width or not all(all(cold[w^(1<<g)]) for g in bits(w)):continue
                for i in range(4):
                    cold[w][i]=any(books[b]>>idx[p]&1 and books[c]>>idx[q]&1 for b,p,c,q in banks(es,w,i))
        for w in range(512):
            if 3<=w.bit_count()<=5:
                out.extend(rel('<',i,w,i,512) for i in range(4) if cold[w][i])
        for vs in combinations(range(9),4):
            h=sum(1<<g for g in vs);w=ALL^h
            if all(any(books[b]>>idx[p]&1 and books[c]>>idx[q]&1 for b,p,c,q in banks(es,w,i)) for i in range(4)):
                out.extend(either(rel('<',i,w,i,1<<g) for g in bits(h)) for i in range(4))
    # Independently enumerate all three-pair ordinary stocks, retaining
    # distinct actual owners and all six physical labels.  Bare h at the
    # fourth row buys their singleton heads automatically.
    for stock in combinations(es,3):
        if (stock[0]|stock[1]|stock[2]).bit_count()!=6:continue
        for owners in permutations(range(4),3):
            out.append(either(rel('<',i,w,i,512) for i,w in zip(owners,stock)))
    if max_row_size is not None:
        assert 1<=max_row_size<=9
        for i in range(4):
            out.extend(either(rel('<',i,p,i,512) for p in block) for block in combinations(es,max_row_size+1))
    used=physical(source)
    assert (1023^used).bit_count()==1 and not (source[0]&512)
    assert sum(m==512 for m in source)==1 and all(m.bit_count()>=2 for m in source if m!=512)
    out.append(rel('<',0,source[0],0,512))
    out.extend(rel('>',0,source[0],0,1<<g) for g in range(9))
    out.extend(rel('>' if strict_source and source[i]!=512 else '>=',i,source[i],i,512) for i in (1,2,3))
    out.extend(x.replace('(>= ','(> ',1) if strict_source else x for x in guards(source))
    if terminal_source:
        spare=bits(1023^used)[0]
        for i,room in enumerate(source):
            if room!=512:out.extend(rel('>',i,room^(1<<g),i,1<<spare) for g in bits(room))
        for width in (2,3,4):
            for subset in combinations(range(4),width):
                for rest in permutations(subset[1:]):
                    cycle=(subset[0],)+rest
                    out.append(either(rel('<',i,source[cycle[(k+1)%width]],i,source[i]) for k,i in enumerate(cycle)))
    if pair_floor:
        assert graph['id']==137 and (books[0] if books is not None else rowbook)==510
        out.append(rel('>=',0,source[0],0,3))
    if pure_pairs:
        mask=books[0] if books is not None else rowbook
        neighbours=[set() for _ in range(9)]
        for k,(u,v) in enumerate(graph['edges']):
            if mask>>k&1:neighbours[u].add(v);neighbours[v].add(u)
        possibilities=[]
        for native in combinations(range(9),2):
            others=set(range(9))-set(native)
            if any(len(neighbours[h])>len(neighbours[g]) for h in others for g in native):continue
            cs=[rel('>',0,1<<g,0,1<<h) for g in native for h in sorted(others)]
            cs.extend(rel('>=',0,source[0],0,(1<<u)|(1<<v)) for u,v in combinations(sorted(others),2))
            possibilities.append(both(cs))
        assert possibilities;out.append(either(possibilities))
    return out

def cut_string(record,source):
    kind=record['kind'];board=record['allocation'];ordinary=kind.startswith('ordinary_')
    physical(board,kind=='complete',ordinary)
    cs=guards(board,ordinary)
    if kind=='complete':pass
    elif kind=='funded':cs.extend(rel('>=',i,board[i],i,512) for i in range(4))
    elif kind in ('improvement','ordinary_improvement'):
        assert board[0] and not board[0]&512
        cs.append(rel('>',0,board[0],0,source[0]))
        cs.extend(rel('>=',i,board[i],i,512) for i in range(1,4) if not ordinary or board[i])
    elif kind=='ordinary_stock':cs.extend(rel('>=',i,board[i],i,512) for i in range(4) if board[i])
    elif kind in ('ordinary_lex1','ordinary_lex2','ordinary_lex_outer1','ordinary_lex_outer2'):
        peer=int(kind[-1]);assert board[0] and board[peer] and source[peer]!=512
        cs.append(rel('>=',0,board[0],0,source[0]))
        cs.append(rel('>',peer,board[peer],peer,source[peer]))
        cs.extend(rel('>=',i,board[i],i,512) for i in range(4) if board[i] and i not in (0,peer))
        cs.extend(rel('<=',i,board[peer]^(1<<g),i,512) for i in range(4) if '_outer' not in kind or i not in (0,peer) for g in bits(board[peer]))
    elif kind=='terminal_pareto':
        assert board[0]==source[0] and not board[0]&512
        bare=[i for i in range(1,4) if source[i]==512];assert len(bare)==1 and board[bare[0]]==512
        continuing=[i for i in range(1,4) if i!=bare[0]]
        assert all(board[i] and not board[i]&512 for i in continuing)
        cs.extend(rel('>=',i,board[i],i,source[i]) for i in continuing)
        cs.append(either(rel('>',i,board[i],i,source[i]) for i in continuing))
    else:raise ValueError('Unlicensed exit type '+kind)
    return '(not '+both(cs)+')',len(guards(board,ordinary))

def frozen(x):return tuple(frozen(y) for y in x) if isinstance(x,list) else x
def thaw(x):return [thaw(y) for y in x] if isinstance(x,tuple) else x
@lru_cache(maxsize=32768)
def normalize_expression(expr):return Checker(ROOT/'graph-catalogue.json'/'no-normalization-certificates',False).evaluate(thaw(expr))
def normalized(strings):return {normalize_expression(frozen(parse(x)[0])) for x in strings}

def audit(prefix,inventory):
    prefix=Path(prefix);meta=json.loads(prefix.with_suffix('.status.json').read_text())
    inv=json.loads(Path(inventory).read_text());source=meta['source']
    assert inv.get('row0_required') is True and meta.get('row0_required') is True
    assert meta['books'] is None and meta['row0_book']==inv['row0_book']
    assert not any(meta.get(k) for k in ('pair_floor','pure_pairs','lex_peer','max_row_size','pareto_exits'))
    assert meta['graph']==inv['graph'] and meta['books']==inv['books']
    assert {'board':source,'spare':meta['spare']} in inv['source_orbits']
    graphs=json.loads((ROOT/'graph-catalogue.json').read_text())
    expected=premise_strings(graphs[meta['graph']],meta['books'],inv.get('row0_book'),source,meta.get('allow_other_pair_ties',False),meta['pair_floor'],meta.get('strict_source',False),meta.get('terminal_source',False),meta.get('pure_pairs',False),meta.get('max_row_size'),row_required=True)
    base_count=len(expected);records=json.loads(prefix.with_suffix('.cuts.json').read_text());literal_count=0
    for record in records:
        if record['kind'].startswith('ordinary_lex'):assert meta.get('lex_peer')==int(record['kind'][-1])
        if record['kind']=='terminal_pareto':assert meta.get('terminal_source')
        clause,n=cut_string(record,source);expected.append(clause);literal_count+=n
    actual={normalize_expression(frozen(cmd[1])) for cmd in parse(prefix.with_suffix('.smt2').read_text()) if isinstance(cmd,list) and cmd and cmd[0]=='assert'}
    wanted=normalized(expected)
    if meta.get('premise_subset'):
        # Omitting a whole licensed premise weakens the admitted formula.
        # Every retained whole physical-map clause still contains all its
        # literal guards, reconstructed above without any deletion.
        assert actual.issubset(wanted), f'Unlicensed retained premises: {len(actual-wanted)}'
        assert all(normalize_expression(frozen(parse(cut_string(r,source)[0])[0])) in actual for r in records)
    else:
        assert actual==wanted, f'Unexpected SMT premises: extra={len(actual-wanted)}, missing={len(wanted-actual)}'
    message='every retained premise licensed; all retained physical cuts exactly matched' if meta.get('premise_subset') else 'all original premises and physical cuts exactly matched'
    return {'prefix':str(prefix),'result':message,'base_formula_count':base_count,'cut_count':len(records),'exit_kinds':dict(Counter(r['kind'] for r in records)),'literal_cut_guards':literal_count,'unique_normalized_assertions':len(actual),'smt_sha256':hashlib.sha256(prefix.with_suffix('.smt2').read_bytes()).hexdigest()}

def main():
    p=argparse.ArgumentParser();p.add_argument('prefix');p.add_argument('--inventory',required=True);p.add_argument('--output')
    args=p.parse_args();result=audit(args.prefix,args.inventory);s=json.dumps(result,indent=2)+'\n'
    if args.output:Path(args.output).write_text(s)
    print(s,end='')

if __name__=='__main__':main()
