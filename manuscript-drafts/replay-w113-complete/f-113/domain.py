"""One real W, no unproved auxiliary sources. Print all physical source addresses and properly marked offer orbits."""
from pathlib import Path
import sys,json
D=Path(__file__).absolute().parent;sys.path.insert(0,str(D));from geometry import sources,offers,gm,E
S,raw=sources();rows=[]
for j,s in enumerate(S):
 _,p,t,u,z=s;w=tuple(v.bit_count()for v in(u,p,t));G=[m for m in gm()if all(m[r]==r for r in(p,t,u,z))]
 o=sorted(offers(s));rep=sorted({(c,min(m[v]for m in G))for c,v in o})
 rows.append(dict(j=j,original=[u,p,t,512,z],labelled=raw[s],width=w,offers=o,marked_orbits=rep))
assert len(S)==3 and sum(raw.values())==360 and sum(len(r['offers'])for r in rows)==90 and sum(len(r['marked_orbits'])for r in rows)==30
print(json.dumps(dict(worksheet=113,shape='six common 2 to 7, private 8 at p0, centre 01; width-four W',sector='some actual row funds an exterior triple',paid_at_selected_W=3,actual_edges=sorted(E),complete_original_domain=len(S),labelled_placements=sum(raw.values()),total_possible_offers=sum(len(r['offers'])for r in rows),total_marked_orbits=sum(len(r['marked_orbits'])for r in rows),rows=rows),sort_keys=True,separators=(',',':')))
