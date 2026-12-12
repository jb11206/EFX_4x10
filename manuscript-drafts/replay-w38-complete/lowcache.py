"""Run the original checker as written, bounding retention of pure price-independent lookups."""
from pathlib import Path
import functools, sys, runpy
p=Path(sys.argv[1]).resolve()
actual=functools.lru_cache
def finite(maxsize=128,typed=False):
 if maxsize is not None:return actual(maxsize,typed)
 def wrap(f):
  if Path(f.__code__.co_filename).resolve()==p and f.__name__ in ('omitted','can_donate','weak_cover','maxmark'):
   return actual(8192,typed)(f)
  return actual(None,typed)(f)
 return wrap
functools.lru_cache=finite
sys.argv=sys.argv[1:];sys.path.insert(0,str(p.parent))
runpy.run_path(str(p),run_name='__main__')
