"""Inspect the recorded two-grade Worksheet 74 result, without running a price check."""
import sys
if not(__debug__ and sys.flags.isolated and sys.flags.no_site and sys.dont_write_bytecode):raise SystemExit("use unoptimised python3 -IBS")
from pathlib import Path as P
import hashlib,json,runpy,stat
def ck(v,m):
 if not v:raise ValueError(m)
r=P(__file__).resolve().parent
ck(not sys.argv[1:] and r==P(__file__).absolute().parent,"no alternate source or result is accepted")
def trusted(p,h):
 s=p.lstat();ck(p.resolve()==p and stat.S_ISREG(s.st_mode) and s.st_nlink==1 and not s.st_mode&0o7111,"need plain file")
 b=p.read_bytes();ck(hashlib.sha256(b).hexdigest()==h,"wrong evidence bytes");return b
z=json.loads(trusted(r/"RESULT.json","b868bd6a550e49139269a4e2829bb8d52863cee7577d557f8743b9ef3577b88c"))
q=r/"matching-three/check-register.py";trusted(q,"256b0b59cb316bd3ce97edebd7350684461a4e4bdfe27b7f2e0d814e8c162571")
s=runpy.run_path(str(q))["check"](q.parent)
ck(s["earlier_original_price_checks"]==s["source_equivalent_prepared_cases"]==z["original_matching_three_transported"]==305,"original scope differs")
ck(z["all_2616_selected_price_checks_executed"] is False and z["uninterrupted_whole_worksheet_run"] is False and z["new_M3_price_executions"]==0,"incorrect evidence grade")
ck(z["prepared_matching_two_executed"]==2311 and sum(z["source_counts"].values())==2616,"incorrect joined count")
print("Worksheet 74: 2,311 selected matching-two cases executed; 305 earlier exact matching-three checks transferred. This inspection ran no price proof.")
