from pathlib import Path
import runpy,hashlib
inlet=Path(__file__).resolve().parents[2]/"first-clique"
c=inlet/"check-clique.py"
if not c.is_file() or c.is_symlink() or hashlib.sha256(c.read_bytes()).hexdigest()!="a611b7ddd1a8f12efd5e4c23afb7f7d9827a62a92bfa9ec5e024d629a6626643":raise ValueError("unapproved conditional licence reader")
licence=runpy.run_path(str(c));licence['material'](inlet)
def approved(meta):return licence['selected'](meta,'G137')
