"""Run all 15 original W106 commands one at a time, with their original receipt checks."""
from pathlib import Path
import argparse,hashlib,json,os,runpy,sys,tempfile
P=Path(__file__).resolve().parent
h=lambda b:hashlib.sha256(b).hexdigest()
def must(value,msg):
 if not value:raise ValueError(msg)
def main(scratch,plan):
 must(not sys.flags.optimize,'assertions required')
 outer=P/'check.py'
 must(h(outer.read_bytes())=='5079dd419bb8ccff9e620a47133f3a0cedc15eced18a553a1fc5dcc6c6814b9c','wrong restore driver')
 with tempfile.TemporaryDirectory(prefix='w106-serial-',dir=scratch)as d:
  d=Path(d);r=d/'reader';os.environ['TMPDIR']=str(d);tempfile.tempdir=str(d)
  runpy.run_path(str(outer))['work'](r,False) # authenticate the exact same archive
  driver=r/'check.py';must(h(driver.read_bytes())=='c23d70e516a9f0790e2e9edf3983853a3fcc5e7579c1b82adcc313574183d696','wrong native driver')
  native=runpy.run_path(str(driver))
  for f,digest in json.loads((r/'SHA256.json').read_bytes()).items():must(h((r/f).read_bytes())==digest,'changed file '+f)
  jobs=native['JOBS'];must(len(jobs)==15 and h(json.dumps(jobs,separators=(',',':')).encode())=='aae64f0fb05debcd659ab742111dd54a1bdd7d945b24d68dcbbc351193e71ac5','changed ordered set of commands')
  for message,directory,command,receipt in jobs:
   if plan:print(h((r/directory/receipt).read_bytes()),directory,command,flush=True)
   else:native['run']((message,directory,command,receipt))
  if not plan:print('W106 PASS: all 15 original native comparisons ran sequentially and their exact receipt bytes matched.')
if __name__=='__main__':
 a=argparse.ArgumentParser(description=__doc__);a.add_argument('--scratch',type=Path,default=None,help='existing writable directory on a disk with adequate scratch space');a.add_argument('--print-plan',action='store_true',help='only validate inputs and list the pinned receipt fingerprints and commands; does not verify prices');v=a.parse_args();main(v.scratch.resolve() if v.scratch is not None else None,v.print_plan)
