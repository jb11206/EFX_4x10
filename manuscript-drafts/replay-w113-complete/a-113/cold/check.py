"""Fresh cold-half binder. Rebuild BOTH unsplit price portfolios; authenticate the separate handwritten hand exit, do not claim a mechanical proof of it."""
from pathlib import Path
import runpy,subprocess,sys,json,hashlib
D=Path(__file__).resolve().parent;A=D.parent;W=A.parent;D4=W/'d-113';h=lambda b:hashlib.sha256(b).hexdigest()
hand=Path(sys.argv[1])if len(sys.argv)==2 else W/'PRO113-COLD-TRIPODS-NO-DISJOINT-OPPOSITE-COMPLETE.md';assert len(sys.argv)<=2
auth=h(hand.read_bytes());assert auth=='0650da6195b1d4440e2de793cfd36388934602b22522a5ec26386a5f90728463'
def reread(f,expected,sha):
 b=subprocess.check_output([sys.executable,'-ISB',f]);assert b==expected.read_bytes()and h(b)==sha
 return json.loads(b)
ax='0bd3fbcce76f52b0b64ee697dc47c62ef99113344095922b422467567eda3530';dx='23c5f542de7d3c6da9bf615110c75fa9bb7dd2b4a64e4cd28a44ce410bc2cdea'
a=reread(A/'price/check.py',A/'price/COLD.json',ax);d=reread(D4/'replay.py',D4/'COLD.json',dx)
q=runpy.run_path(str(D/'geometry.py'))['audit']()
assert a['worksheet']==d['worksheet']==113 and a['whole_cold_disjoint_width_two'] and d['all_three_unsplit'] and d['sources']==3
assert [[v['old'][1],v['old'][2],v['old'][0],v['spare'],v['multiplicity']]for v in a['source_table']]==q['A']
assert sorted([p,t,u,z,d['original_labelled_by_missing_leaf_position'][str(k)]]for k,p,t,u,z in d['original_sources'])==q['D']
print(json.dumps(dict(worksheet=113,whole_exterior_triples_cold=True,whole_worksheet=False,no_disjoint_existing_hand_theorem_sha256=auth,disjoint_witness='same true payer of two opposite disjoint spokes before width dispatch',a_price_sha256=ax,d_price_sha256=dx,recomputed_source_graph=q,roots_recomputed=[7,0,3],rebuilt_price_words=a['proof']['menu_words']+d['stock']['physical_words'],rebuilt_price_deletions=a['proof']['menu_deletions']+d['stock']['literal_deletions'],rebuilt_integer_cancellations=a['proof']['integer_cancellations']+d['stock']['integer_cancellations']),sort_keys=True,indent=2))
