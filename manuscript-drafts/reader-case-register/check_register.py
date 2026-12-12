"""Check the public scope index. This does not check any price certificate."""
import hashlib,json,re
from copy import deepcopy
from pathlib import Path
ROOT=Path(__file__).resolve().parent
def req(q,msg):
    if not q: raise ValueError(msg)
def check(rows,text):
    ids=[r['id'] for r in rows]
    req(ids==list(range(1,130)),'Missing, duplicate or displaced row')
    req([(r['kind'],len(r['edge_counts'])) for r in rows[:4]]==[('foundation',0)]*4,'foundation')
    req(all(r['kind']=='terminal' for r in rows[4:128]),'terminal')
    req(rows[128]['kind']=='assembly' and rows[128]['edge_counts']==[],'assembly is not a numbered terminal')
    intervals=[(5,5,[0,1,2]),(6,6,[3]),(7,7,[4]),(8,8,[17]),(9,9,[18]),(10,10,[19]),(11,11,[20]),(12,12,list(range(21,37))),(13,36,[5]),(37,46,[6]),(47,57,[7]),(58,67,[8]),(68,75,[9]),(76,83,[10]),(84,91,[11]),(92,99,[12]),(100,107,[13]),(108,115,[14]),(116,121,[15]),(122,128,[16])]
    for lo,hi,ns in intervals:
        for i in range(lo,hi+1): req(rows[i-1]['edge_counts']==ns,f'Wrong edge count at {i}')
    req(set.union(*(set(r['edge_counts']) for r in rows[4:128]))==set(range(37)),'counts')
    numbered=re.findall(r'^\*\*(\d{3})\.\*\* (.*?)$',text,re.M)
    req([(int(i),s) for i,s in numbered]==[(r['id'],r['description']) for r in rows],'Markdown and JSON disagreements')
    # Spot check especially consequential differences between rows with the same cardinality.
    def must(i,*terms):
        for term in terms:req(term.lower() in rows[i-1]['description'].lower(),f'{term}: {i}')
    for i,active,ind in [(32,3,'no indispensable'),(33,4,'no indispensable'),(34,3,'exactly one indispensable'),(35,4,'exactly one indispensable')]:
        must(i,f'exactly {active} active',ind,'complement of the previously certified exact keys','no actual full payer')
    must(54,'04 12 13 14 23 24 34')
    must(55,'05 15 24 25 34 35 45')
    must(56,'exclude both named graphs','at most three')
    must(124,'some physical three-cover contains')
    must(125,'no all-core witness','both remaining')
    must(126,'neither preceding class','one empty')
    must(127,'no all-core, positive mixed, or zero mixed witness')
    for i in (68,76,84,92,100,108):must(i,'exactly two active','no physical triangle','not a star')
def main():
    rows=json.loads((ROOT/'case-scopes.json').read_text());text=(ROOT/'CASE-REGISTER.md').read_text()
    check(rows,text)
    def bad(rows,text):
        try: check(rows,text)
        except ValueError:return
        raise ValueError('Mutated scope was accepted')
    # Change both representations, so equal-cardinality subcase swaps are tested beyond file agreement.
    a=deepcopy(rows);i,j=33,34
    first,second=a[i]['description'],a[j]['description'];a[i]['description'],a[j]['description']=second,first
    t=text.replace('**034.** '+first,'**034.** '+second).replace('**035.** '+second,'**035.** '+first)
    bad(a,t)
    b=deepcopy(rows); b[128]['kind']='terminal';bad(b,text)
    c=deepcopy(rows);c[6]['edge_counts']=[5];bad(c,text)
    print('PASS: 4 foundations, 124 terminal scopes, physical edge counts 0–36, and a separate uncounted final assembly; exact public MD/JSON alignment and three scope mutations.')
if __name__=='__main__': main()
