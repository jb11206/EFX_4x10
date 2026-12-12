"""Independently authenticate and run the entire original W38 coordinator, with bounded cache retention in its worker processes."""
from pathlib import Path
import hashlib,sys
D=Path(__file__).resolve().parent;p=Path(sys.argv[1]).resolve();b=p.read_bytes()
assert hashlib.sha256(b).hexdigest()=='01d65eb01b22c4fa444014b0775ade858ffd3b1a13c7a463310db4157a04b292'
shim=D/'lowcache.py';assert hashlib.sha256(shim.read_bytes()).hexdigest()=='861aaac9e944155a8459264e054acdcfa2f400405b8e1395014f8debf8b9ef22'
old="""'-c','import sys,runpy;from pathlib import Path;p=Path(sys.argv[1]).resolve();sys.argv=sys.argv[1:];sys.path.insert(0,str(p.parent));runpy.run_path(str(p),run_name="__main__")'"""
s=b.decode();assert s.count(old)==1;s=s.replace(old,repr(str(shim)))
# The immutable mathematics and all original per-stage assertion checks are untouched.
# Pin the difficult H7 stage's FULL stdout against the independent, unmodified native source replay.
key=' return v.stdout.decode().strip().splitlines()';assert s.count(key)==1
s=s.replace(key," if script.name=='replay_h7.py' and script.parent.name=='h7':assert hashlib.sha256(v.stdout).hexdigest()=='f93f7378882eb38b35ca6ed6ca5ad8cf1b50057f9364e40c769b57da23eafe74'\n"+key)
exec(compile(s,str(p),'exec'),{'__name__':'__main__','__file__':str(p)})
