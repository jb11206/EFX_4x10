#!/usr/bin/env python3
"""Rehearse original exact-three hand sources and complementary finite certificates."""
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import hashlib,subprocess,sys,os,re,json
w=Path(sys.argv[1]).resolve();log=Path(sys.argv[2]).resolve();log.mkdir()
def need(b,e):
 if not b:raise ValueError(e)
def run(d,cmd):
 p=subprocess.run([sys.executable,'-S','-B',cmd],cwd=d,env={'HOME':str(log),'LC_ALL':'C','PATH':os.defpath,'PYTHONNOUSERSITE':'1'},capture_output=True)
 need(p.returncode==0,str(d)+' '+cmd+': '+p.stderr.decode());return p.stdout
for f in w.rglob('SHA256SUMS*'):
 for line in f.read_text().splitlines():
  h,n=line.split(None,1);need(hashlib.sha256((f.parent/n.strip('*')).read_bytes()).hexdigest()==h,'manifest error '+str(f.parent/n))
def save(d,cmd,o):
 (log/('-'.join(d.relative_to(w).parts)+'-'+cmd.replace('/','_')+'.log')).write_bytes(o)
def compare(d,cmd,ref):
 o=run(d,cmd);need(o==(d/ref).read_bytes(),'transcript mismatch: '+str(d/ref));save(d,cmd,o)
aud=sorted(f for f in w.rglob('replay.audit') if len(f.relative_to(w).parts)<=4 and (f.parent/'check.py').exists())
# The individual mode directories below global wrappers require an environment;
# run their parent checker rather than treating them as independent scripts.
need(len(aud)==22,'originating replay/fixture root count changed');print('linked hand/source audits:',len(aud),flush=True)
with ThreadPoolExecutor(3) as ex:
 list(ex.map(lambda f:compare(f.parent,'check.py','replay.audit'),aud))
print('physical/hand fixtures matched',len(aud),flush=True)
for f in sorted((w/'tri').rglob('REPLAY*.txt')):
 d=f.parent
 s={'REPLAY-CYCLE.txt':'triangle-sole-cycle-replay.py','REPLAY-ROSTER.txt':'triangle-sole-cycle-roster.py','REPLAY-RECIPROCAL.txt':'triangle-sole-reciprocal-replay.py'}
 if f.name=='REPLAY-RECEIPT.txt':script=next(d.glob('*replay.py')).name
 else:script=s[f.name]
 compare(d,script,f.name)
print('all five original triangle transcripts passed',flush=True)
def tables(d,script,expect):
 o=run(d,script); rows=[tuple(map(int,r)) for r in re.findall(rb': (\d+) physical clauses, (\d+) exact integer bills, (\d+) positive RUP; contradiction',o)];need(rows==expect,'price table mismatch: '+script+': '+str(rows));save(d,script,o)
d=next((w/'fork').glob('PRO06*'));tables(d,'fork-replay.py',[(36,22,24),(37,22,24),(36,15,17),(39,15,17)])
d=next((w/'0016').glob('PRO06*'));tables(d,'star-hybrid/star-hybrid-replay.py',[(98,289,361),(92,262,317),(102,322,420),(104,380,460),(40,27,28),(38,27,28),(113,269,342),(172,647,779)])
tables(d,'triangle-hybrid/triangle-hybrid-replay.py',[(115,569,735),(128,510,613),(38,27,28),(163,546,649)])
d=w/'0035';tables(d,'star-failed-cut/star-failed-replay.py',[(81,124,143)])
tables(d,'star-hybrid/star-hybrid-replay.py',[(87,214,241),(95,275,342),(105,232,289),(37,25,27),(37,25,27),(39,27,28),(181,748,921),(4,1,1),(144,557,637),(38,25,27)])
for k,script,end in [('p4','check.py','Not fully dispatched by this ledger []'),('star','audit-star-exchange-bank.py','65 canonical; 20 previously open; 13 new exclusions; 7 distinct residuals.')]:
 d=w/k;o=run(d,script);need(o.decode().splitlines()[-1]==end,'wrong domain');save(d,script,o)
print('fork 4; 0016 star 8, triangle 4; 0035 star failed-cut 1, hybrid 10; path and star denominator confirmed',flush=True)
