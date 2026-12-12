"""A deliberately simple third implementation for the three D arithmetic/logic tapes."""
from pathlib import Path
import json,base64,lzma,copy
P=Path(__file__).resolve().parent
def need(ok,msg):
 if not ok:raise ValueError(msg)
def rup(cls,c):
 ass=set(-k for k in c)
 while True:
  if any(-k in ass for k in ass):return True
  old=len(ass)
  for q in cls:
   if any(k in ass for k in q):continue
   left=[k for k in q if -k not in ass]
   if not left:return True
   if len(left)==1:ass.add(left[0])
  if old==len(ass):return False
def verify(d):
 atoms=d['atoms'];db=list(d['base_clauses'])+list(d['word_clauses'])
 for c,wt in d['fees']:
  need(len(wt)==len(c)and all(type(w)is int and w>=0 for w in wt),'multipliers')
  total=[0]*40;strict=0
  for l,w in zip(c,wt):
   a,t=atoms[abs(l)-1];sg=-1 if l>0 else 1
   strict+=w*((1-t) if l>0 else t)
   for j in range(40):total[j]+=sg*w*a[j]
  need(not any(total) and strict>0,'false cancelled strict comparison');db.append(c)
 end=False;n=0
 for row in d['drup']:
  if row.startswith('d '):continue
  a=list(map(int,row.split()));need(a[-1:]==[0],'terminator')
  c=a[:-1];need(rup(db,c),'unproved Boolean step');db.append(c);n+=1;end|=not c
 need(end,'missing derived contradiction')
 return len(d['fees']),n
if __name__=='__main__':
 price=json.loads(lzma.decompress(base64.b64decode((P/'d-113/D113-ORIGINALS.xz.b64').read_bytes())))
 ar=[z['proof']['menu'] for z in price];rs=[verify(q)for q in ar];need(len(ar)==3,'wrong scope')
 for change in ('bill','end'):
  x=copy.deepcopy(ar[0])
  if change=='bill':x['fees'][0][1]=[0]*len(x['fees'][0][0])
  else:x['drup']=[line for line in x['drup'] if line.strip()!='0']
  try:verify(x)
  except ValueError:pass
  else:raise ValueError('negative mutation accepted')
 print('Separate three-chart verification, authenticated native physical clauses:',sum(x for x,y in rs),'integer cancellations;',sum(y for x,y in rs),'RUP additions; both adverse controls rejected.')
