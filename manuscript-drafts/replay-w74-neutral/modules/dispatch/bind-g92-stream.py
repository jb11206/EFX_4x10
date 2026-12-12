"""Bind one authenticated G92 archive in a forward stream. No numerical work, extraction or writes."""
import sys
if not __debug__ or sys.flags.optimize or not (sys.flags.isolated and sys.flags.no_site and sys.dont_write_bytecode):
 raise SystemExit('Use unoptimised python3 -IBS.')
import ast,hashlib,json,lzma,os,re,stat,tarfile
from pathlib import Path,PurePosixPath
from types import SimpleNamespace
ARCHIVE=(19222532,'58c14f27bb82c25feae0e7472e082989e64188187785d4fd273543bba07a0e87')
ALLOW=(695545,'380ed6a0486f028685f9c6c0348e1490b2ed7acfb2332769e4f79a7c9dc1aaca')
ENTRY=(5061,'4ef95e080bb0de68714c969d51881c42c22344bfffa4898c4585b9d8c76a7b71')
HEADBLOCK=512; MAXFILE=2714681; FILES=6440; BYTES=257861604
RESERVED={'ALLOWLIST.json','check-g92.py','families.json'}
def ck(v,s):
 if not v:raise ValueError(s)
def enc(x):return (json.dumps(x,sort_keys=True,separators=(',',':'))+'\n').encode()
def H(b):return hashlib.sha256(b).hexdigest()
def J(b):
 def unique(z):v=dict(z);ck(len(z)==len(v),'duplicate JSON key');return v
 return json.loads(b,object_pairs_hook=unique)
def clean(n):
 p=PurePosixPath(n)
 return isinstance(n,str) and n!='.' and not p.is_absolute() and str(p)==n and not {'.','..'}&set(p.parts)and bool(re.fullmatch(r'[A-Za-z0-9_./-]+',n))
def header(b):
 ck(len(b)==512,'short tar header');m=tarfile.TarInfo.frombuf(b,'ascii','strict')
 ck(clean(m.name)and m.type==tarfile.REGTYPE and 0<=m.size<=MAXFILE,'unsafe or nonregular input')
 # Binding to the canonical complete header excludes PAX, links, alternate name/owner encodings and nonzero header slack.
 t=tarfile.TarInfo(m.name);t.mode=0o644;t.size=m.size
 ck(t.tobuf(format=tarfile.USTAR_FORMAT,encoding='ascii',errors='strict')==b,'noncanonical tar header')
 return m.name,m.size
def wanted(n):return n in RESERVED or n.endswith(('/sources.json','.status.json'))
class Counted:
 def __init__(self,src):self.src=src;self.bytes=0;self.h=hashlib.sha256()
 def read(self,n=-1):
  ck(0<=n<=1024*1024,'unbounded compressed read');b=self.src.read(n);self.bytes+=len(b)
  ck(self.bytes<=ARCHIVE[0],'overlong XZ');self.h.update(b);return b
def validate_record(n,sz,manifest,seen):
 ck(n not in seen,'duplicate input');ck(n in manifest and sz==manifest[n][0],'unexpected or wrong-size member: '+n)
def scan(src):
 zipped=Counted(src);seen={};cache={};total=0;names=None;manifest=None
 with lzma.LZMAFile(zipped) as plain:
  for i in range(FILES):
   n,sz=header(plain.read(HEADBLOCK));ck(i or (n,sz)==('ALLOWLIST.json',ALLOW[0]),'missing first authenticated allowlist')
   if i:
    ck(n==names[i-1],'member order or identity differs');validate_record(n,sz,manifest,seen)
   sh=hashlib.sha256();buf=bytearray()if wanted(n)else None;left=sz
   while left:
    b=plain.read(min(65536,left));ck(bool(b),'truncated member');sh.update(b);left-=len(b)
    if buf is not None:buf.extend(b)
   pad=(-sz)%512;ck(plain.read(pad)==bytes(pad),'bad member padding');res=(sz,sh.hexdigest())
   if not i:
    ck(res==ALLOW,'allowlist authentication failed');manifest=J(bytes(buf))
    ck(isinstance(manifest,dict)and len(manifest)==FILES-1 and 'ALLOWLIST.json'not in manifest,'wrong manifest domain')
    ck(all(clean(k)and isinstance(v,list)and len(v)==2 and type(v[0])is int and 0<=v[0]<=MAXFILE and isinstance(v[1],str)and re.fullmatch(r'[0-9a-f]{64}',v[1])for k,v in manifest.items()),'bad manifest entry')
    names=sorted(manifest);ck(tuple(manifest['check-g92.py'])==ENTRY,'original bind code changed')
   else:ck(res==tuple(manifest[n]),'file hash mismatch: '+n)
   seen[n]=res
   if buf is not None:cache[n]=bytes(buf)
   total+=sz
  ck(set(seen)==set(manifest)|{'ALLOWLIST.json'}and total==BYTES,'incomplete source set')
  # Ordinary USTAR ends with two empty blocks, then zero-pads to its 10 KiB record.
  pre=sum(512+((sz+511)//512)*512 for sz,_ in seen.values());end=((-pre-1024)%10240)+1024
  ck(plain.read(end)==bytes(end)and plain.read(1)==b'','unexpected TAR remainder')
 ck(zipped.bytes==ARCHIVE[0]and zipped.h.hexdigest()==ARCHIVE[1]and src.read(1)==b'','archive authentication failed')
 return seen,cache
class Entry:
 """Read-only virtual regular files. Each node exists only after its actual canonical TAR header and bytes passed."""
 def __init__(self,table,p=PurePosixPath('.')):self.table=table;self.p=p
 def __truediv__(self,part):return Entry(self.table,self.p/part)
 def with_suffix(self,x):return Entry(self.table,self.p.with_suffix(x))
 @property
 def name(self):return self.p.name
 def relative_to(self,x):return self.p.relative_to(x.p)
 def as_posix(self):return self.p.as_posix()
 def __str__(self):return str(self.p)
 def is_symlink(self):return False # proved by the per-member canonical regular header, not guessed
 def is_file(self):return str(self.p)in self.table
 def resolve(self):ck(self.is_file()and clean(str(self.p)),'not canonical regular member');return self
 def stat(self):return SimpleNamespace(st_size=self.table[str(self.p)][0])
 def rglob(self,p):
  ck(self.p==PurePosixPath('.')and p=='*','outside virtual domain');return [self/n for n in self.table]
def semantics(seen,cache):
 # Execute just the original, independently pinned bind() and its literal family order.
 # Preserve every actual original predicate, with the hash and size from streamed data
 # in place of rereading extracted files. No module top-level or archived launcher executes.
 code=cache['check-g92.py'];ck((len(code),H(code))==ENTRY,'unexpected bind function source')
 tree=ast.parse(code);func,=[n for n in tree.body if isinstance(n,ast.FunctionDef)and n.name=='bind']
 order,=[ast.literal_eval(n.value)for n in tree.body if isinstance(n,ast.Assign)and any(isinstance(t,ast.Name)and t.id=='F'for t in n.targets)]
 def native_sha(p):return seen[str(p)][1]
 def native_J(p):return J(cache[str(p)])
 space={'__builtins__':{'len':len,'any':any,'set':set,'tuple':tuple,'dict':dict,'sum':sum,'enumerate':enumerate,'str':str},'F':order,'R':Entry(seen),'ck':ck,'J':native_J,'sha':native_sha}
 exec(compile(ast.Module(body=[func],type_ignores=[]),'<authenticated-bind>', 'exec'),space)
 return space['bind']()
def result(seen,cache):
 families=semantics(seen,cache);qs={f:v['totals']['source_charts'] for f,v in families.items()}
 return dict(type='g92-input-bind-v1',graph=92,mode='bind',source_files_verified=len(seen),source_file_bytes=sum(k[0]for k in seen.values()),archive_sha256=ARCHIVE[1],allowlist_sha256=ALLOW[1],original_reader_sha256=ENTRY[1],families=qs,checker_role_roster_sha256=H(enc(families)),source_charts=sum(qs.values()),bound_chart_inputs=5*sum(qs.values()),physical_admission_inputs_bound=2,physical_admissions_ran=0,price_checks_ran=False)
def main():
 ck(len(sys.argv)==2,'usage: bind-g92-stream.py /absolute/graph92.tar.xz');p=Path(sys.argv[1]);ck(p.is_absolute()and p.resolve()==p,'require a canonical archive path')
 with os.fdopen(os.open(p,os.O_RDONLY|os.O_NOFOLLOW|os.O_NONBLOCK),'rb') as f:
  st=os.fstat(f.fileno());ck(stat.S_ISREG(st.st_mode)and st.st_size==ARCHIVE[0],'not exact regular archive');seen,cache=scan(f)
 sys.stdout.buffer.write(enc(result(seen,cache)))
if __name__=='__main__':main()
