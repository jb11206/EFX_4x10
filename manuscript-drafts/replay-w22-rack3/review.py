"""Offline inspection or fresh replay for the single priced Rack 3 chart."""
import sys
if not (__debug__ and sys.flags.isolated and sys.flags.no_site and sys.dont_write_bytecode):raise SystemExit('Use unoptimised python3 -IBS.')
import ast,hashlib,json,os,re,stat,subprocess
from pathlib import Path
SOURCE='22c11c02c64c732709040b0758e294479fe53f17e9a16726ff58b04608abf824'
RESULT='8cd2f983b05f65c1ccff025e3e3483f24230d45104c170545ed8584da8da79e2'
ORDER=('price','geometry','slots','regenerate')
HERE=Path(__file__).resolve().parent
def ck(x,m):
 if not x:raise ValueError(m)
def enc(z):return (json.dumps(z,sort_keys=True,separators=(',',':'),allow_nan=False)+'\n').encode('ascii')
def H(b):return hashlib.sha256(b).hexdigest()
def read(p):
 s=p.lstat();ck(stat.S_ISREG(s.st_mode)and s.st_nlink==1 and not s.st_mode&0o7111 and s.st_size<=65536,'expected a small, ordinary, non-executable file')
 with os.fdopen(os.open(p,os.O_RDONLY|os.O_NOFOLLOW|os.O_NONBLOCK),'rb')as f:
  t=os.fstat(f.fileno());ck((s.st_ino,s.st_dev,s.st_size,1)==(t.st_ino,t.st_dev,t.st_size,t.st_nlink),'changed file');return f.read(65537)
def inventory(root):
 s=read(root/'SOURCES.json');ck(H(s)==SOURCE,'source manifest differs');s=json.loads(s);names={};ds=set()
 for f in root.rglob('*'):
  n=f.relative_to(root).as_posix();t=f.lstat()
  if stat.S_ISDIR(t.st_mode):ds.add(n)
  else:
   ck(stat.S_ISREG(t.st_mode)and t.st_nlink==1 and not t.st_mode&0o7111,'not an independent ordinary file');names[n]=t.st_size
 ck(ds=={'native','mathematics'}and set(names)==set(s['files'])|{'review.py','SOURCES.json'},'extra or missing material')
 for n,(sz,d)in s['files'].items():
  b=read(root/n);ck(len(b)==sz and H(b)==d,'material differs: '+n)
 b=read(root/'RESULT.json');ck(H(b)==RESULT,'wrong mathematical result');return s,json.loads(b)
def combine(root,s,result,outputs):
 ck(tuple(outputs)==ORDER,'not four distinct completed stages')
 for n,code,raw in ((n,*outputs[n])for n in ORDER):
  ck(type(code)is int and code==0 and type(raw)is bytes and H(raw)==result['native_stdout_sha256'][n],'failed or different '+n+' result')
 price=re.fullmatch(r'PASS original diamond split mark ([0-9]+) physical ([0-9]+) complete ([0-9]+) stock ([0-9]+) variables ([0-9]+) integer bills ([0-9]+) positive-hint RUP ([0-9]+)\n',outputs['price'][1].decode('ascii'))
 ck(price is not None,'unrecognised price result');chart,n,total,stock,variables,bills,rup=map(int,price.groups());ck(chart==3 and n==total and stock==0,'wrong priced chart or word class')
 retained=json.loads(read(root/'native/retained.json'));expected={tuple(sorted((a,b)))for a,b,_,_ in retained if 31 not in (a,b)}
 seen={};fw=tw=sw=0;racks=[0]*7
 for line in outputs['slots'][1].decode('ascii').splitlines():
  z=re.fullmatch(r'PASS (\(\d+, \d+\)) nominee (\d+) width-four (\{.*?\}) width-three (\{.*?\})',line)
  if not z:continue
  book=ast.literal_eval(z[1]);nom=int(z[2])
  if 31 in book:continue
  ck(book not in seen and nom in book,'duplicate book or wrong nominee');av=ast.literal_eval(z[3]);bv=ast.literal_eval(z[4]);fw+=sum(av.values());tw+=sum(bv.values());sw+=bv.get('W swap',0);seen[book]=(nom,bv.get('width-3 rack 3',0))
  for i in range(7):racks[i]+=bv.get('width-3 rack '+str(i+1),0)
 ck(set(seen)==expected and [b for b,(_,i) in seen.items()if i]==[(11,21)]and seen[(11,21)]==(11,1)and tw==sw+sum(racks),'physical source role or census differs')
 geometry={'W22_matched_books':len(seen),'width_four_slots':fw,'width_three_slots':tw,'eligible_swaps':sw,'rack_multiplicities':racks};numeric={'priced_racks':[chart],'additional_complete_owner_maps_tested':total,'additional_stock_words':stock,'price_variables':variables,'verified_integer_bills':bills,'positive_hint_RUP_additions':rup}
 ck(enc(geometry)==enc(result['physical_domain'])and enc(numeric)==enc(result['numerical_conclusion'])and result['all_W22_price_proofs_checked']is False,'scope or totals differ');return {'scope':'single unsplit W22 Rack 3','replayed_all_four_stages':True,'result_sha256':RESULT,'physical_domain':geometry,'numerical_conclusion':numeric,'all_W22_price_proofs_checked':False}
def run(root,s,res):
 # All processes receive the same authenticated, local package; no saved result arguments.
 out={};d=root/'native';bootstrap="import runpy,sys;from pathlib import Path;p=Path(sys.argv[1]);sys.path.insert(0,str(p.parent));sys.argv=sys.argv[1:];runpy.run_path(str(p),run_name='__main__')"
 for n in ORDER:
  st=s['stages'][n];cmd=[sys.executable,'-IBS','-c',bootstrap,str(d/st['script']),*st['arguments']]
  cp=subprocess.run(cmd,cwd=d,stdin=subprocess.DEVNULL,stdout=subprocess.PIPE,stderr=subprocess.PIPE,env={'LC_ALL':'C'},check=False)
  ck(cp.returncode==0 and not cp.stderr,'native stage failed: '+n);out[n]=(cp.returncode,cp.stdout)
 inventory(root);return combine(root,s,res,out)
if __name__=='__main__':
 try:
  ck(sys.argv[1:]in (['inspect'],['replay']),'usage: inspect | replay');s,r=inventory(HERE)
  z=run(HERE,s,r)if sys.argv[1]=='replay'else {'mode':'source inspection only','files':len(s['files'])+2,'source_sha256':SOURCE,'recorded_result_sha256':RESULT,'replayed_all_four_stages':False}
  sys.stdout.buffer.write(enc(z))
 except (ValueError,KeyError,OSError,TypeError)as e:sys.exit('Refused: '+str(e))
