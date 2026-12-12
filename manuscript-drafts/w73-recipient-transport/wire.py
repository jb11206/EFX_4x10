"""Stream-only source verifier. Does not extract or execute, use a proof result, or open a network connection."""
import base64,hashlib,json,os,resource,sys,zlib
from pathlib import Path
H=lambda b:hashlib.sha256(b).hexdigest()
def pin(v,msg):
 if not v:raise ValueError(msg)
def co(v):return(json.dumps(v,sort_keys=True,separators=(',',':'))+'\n').encode()
def strict(pairs):
 z={}
 for k,v in pairs:pin(k not in z,'duplicate JSON field');z[k]=v
 return z
def readjson(b):return json.loads(b,object_pairs_hook=strict)
def git(n):return hashlib.sha1(('blob %d\0'%n).encode())
def safe(n):
 return isinstance(n,str) and bool(n) and n.isascii() and not set(n)&set('\\:\n\r\x00') and all(c not in('','.','..')and not c.startswith('-') for c in n.split('/'))
def limits():
 resource.setrlimit(resource.RLIMIT_AS,(44*1024**2,44*1024**2))
 if os.getpriority(os.PRIO_PROCESS,0)<19:os.nice(19-os.getpriority(os.PRIO_PROCESS,0))
class TarCheck:
 def __init__(s):
  s.buf=bytearray();s.remaining=s.pad=0;s.name=None;s.rows={};s.numzero=0;s.ledger=None;s.special=[];s.h=hashlib.sha256();s.n=0
 def write(s,data):
  s.h.update(data);s.n+=len(data);s.buf.extend(data)
  while True:
   if s.remaining:
    if not s.buf:break
    n=min(s.remaining,len(s.buf));v=bytes(s.buf[:n]);del s.buf[:n];s.g.update(v);s.b.update(v)
    if s.name=='ORIGINAL-FILES.json':s.lb.extend(v)
    s.remaining-=n
    if s.remaining:continue
    s.rows[s.name]=[s.size,s.g.hexdigest(),s.b.hexdigest()]
    if s.name=='ORIGINAL-FILES.json':s.ledger=bytes(s.lb)
   if s.pad:
    if len(s.buf)<s.pad:break
    pin(not any(s.buf[:s.pad]),'non-zero file padding');del s.buf[:s.pad];s.pad=0
   if len(s.buf)<512:break
   hd=bytes(s.buf[:512]);del s.buf[:512]
   if hd==b'\0'*512:
    s.numzero+=1;pin(s.numzero<=2,'too many terminal records');continue
   pin(not s.numzero,'file after tar terminator')
   octal=lambda a:int(a.rstrip(b'\0 ')or b'0',8)
   pin(sum(hd[:148])+8*32+sum(hd[156:])==octal(hd[148:156]),'invalid tar checksum')
   nm=hd[:100].split(b'\0')[0].decode('ascii');size=octal(hd[124:136]);pin(safe(nm)and nm not in s.rows and 0<size<=12*1024*1024,'invalid, empty or duplicate source member')
   pin(hd[156:157]==b'0'and hd[257:265]==b'ustar\x0000'and not any(hd[157:257]+hd[265:329]+hd[345:500])and octal(hd[100:108])==420 and octal(hd[108:116])==octal(hd[116:124])==octal(hd[136:148])==0,'noncanonical source header')
   s.name=nm;s.size=s.remaining=size;s.pad=(-size)%512;s.g=git(size);s.b=hashlib.sha256()
   if nm=='ORIGINAL-FILES.json':pin(size<=350000,'ledger limit');s.lb=bytearray()
 def finish(s):
  pin(not s.buf and not s.remaining and not s.pad and s.numzero==2 and s.ledger is not None,'truncated member or terminator')
  ledger=readjson(s.ledger);pin(co(ledger)==s.ledger and len(ledger)==1758,'wrong canonical ledger')
  names={n for n,g,h in ledger};pin(len(names)==1758 and set(s.rows)==names|{'ORIGINAL-FILES.json'},'unlisted or missing source member')
  actual_legacy=[]
  for n,g,h in ledger:
   siz,actual,sha=s.rows[n];pin(sha==h,'actual vs ledger: '+n)
   if g!=actual:actual_legacy.append([n,g,actual,h])
  return {'archive_members':len(s.rows),'source_members':len(ledger),'source_member_bytes':sum(x[0]for x in s.rows.values()),'source_ledger_sha256':H(s.ledger),'stored_tar_bytes':s.n,'stored_tar_sha256':s.h.hexdigest(),'effective_roster_sha256':H(co([[n,*s.rows[n]]for n in sorted(s.rows)])),'surviving_historical_markdown_differences':actual_legacy}
class Wire:
 def __init__(s,tee=None):
  s.tar=TarCheck();s.z=zlib.decompressobj(31);s.h=hashlib.sha256();s.size=0;s.b=bytearray();s.parts=[];s.tee=tee
 def one(s,b):
  x=base64.b64encode(b)+b'\n';g=git(len(x));g.update(x);s.parts.append({'path':f'part-{len(s.parts):03}.b64','bytes':len(x),'git_blob':g.hexdigest(),'sha256':H(x)})
 def write(s,b):
  s.size+=len(b);s.h.update(b)
  if s.tee is not None:s.tee.write(b)
  s.b.extend(b)
  while len(s.b)>=390000:t=bytes(s.b[:390000]);del s.b[:390000];s.one(t)
  while b:
   out=s.z.decompress(b,49152);s.tar.write(out);pin(not s.z.unused_data,'trailing or second transport');b=s.z.unconsumed_tail
  return None
 def flush(s):pass
 def finish(s):
  pin(s.z.eof and not s.z.unused_data,'incomplete gzip stream')
  if s.b:s.one(bytes(s.b));s.b.clear()
  return {**s.tar.finish(),'transport_bytes':s.size,'transport_sha256':s.h.hexdigest(),'parts':s.parts}
def equal(d,expected):
 pin(d==expected and H(co(d))==H(co(expected)),'wrong actual wire/ledger/roles')
def main():
 args=sys.argv[1:];pin(len(args)==3,'usage: inspect-bank.py EXPECTED_DESCRIPTOR_SHA256 DESCRIPTOR.json RAW_GZIP_FILE_OR_-')
 expected,path,infile=args;b=Path(path).read_bytes();pin(H(b)==expected,'descriptor identity');obj=readjson(b);pin(obj['scope']=='source-only transport; no fresh worksheet result' and obj['fresh_native_result'] is None,'unscoped input descriptor')
 w=Wire();f=sys.stdin.buffer if infile=='-'else open(infile,'rb')
 while v:=f.read(49152):w.write(v)
 d=w.finish();equal(d,obj['wire']);print(co({'format':'w73-stream-source-acceptance/v1','source_members':d['source_members'],'transport_sha256':d['transport_sha256'],'source_ledger_sha256':d['source_ledger_sha256'],'native_ran':False,'fresh_native_result':None}).decode(),end='')
if __name__=='__main__':limits();main()
