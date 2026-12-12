#!/usr/bin/env python3
"""Replay W6 six signed residual star books; this is not W6 whole-obligation verification."""
import hashlib, json, os, re, subprocess, sys, tarfile
from pathlib import Path, PurePosixPath
ROOT = Path(__file__).resolve().parent
DATA = ROOT / 'manuscript-drafts/replay-w6-star-residual'
ARC_HASH = '02bb29ba4b236b392e92ed5c2331246a231e60cbaf11bdc27e623d011115e6a0'
BLOBS_HASH = '449a203bc8b756e2160e53de9e8292fca2ff55c01dc4f761a58e05b3d3f2ef02'
def need(b,reason):
    if not b: raise ValueError(reason)
def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()
def unpack(tar,d):
    d.mkdir()
    with tarfile.open(tar) as t:
        seen=set()
        for m in t:
            p=PurePosixPath(m.name)
            need(not p.is_absolute() and '..' not in p.parts and '\\' not in m.name and m.name not in seen and (m.isfile() or m.isdir()),'unsafe or duplicate real archive member: '+m.name)
            seen.add(m.name)
            t.extract(m,d,filter='data')
def manifests(d,fn):
    for line in (d/fn).read_text().splitlines():
        h, name=line.split(None,1)
        p=PurePosixPath(name.lstrip('*'))
        need(not p.is_absolute() and '..' not in p.parts and re.fullmatch('[0-9a-f]{64}',h) and sha(d/p)==h,'incorrect original member: '+name)
def main():
    need(len(sys.argv)==2 and sys.version_info>=(3,12) and __debug__,'usage: python3 -I -S -B replay-w6-star-residual.py NEW_OUTPUT_DIRECTORY (Python 3.12+)')
    out=Path(sys.argv[1]).resolve()
    need(not out.exists() and not out.is_relative_to(ROOT),'output must be new and outside bundle')
    arc=DATA/'source-and-terminals.tar.xz'
    src=DATA/'source-blobs.json'
    need(sha(arc)==ARC_HASH and sha(src)==BLOBS_HASH,'bundle or provenance SHA-256 mismatch')
    out.mkdir(parents=True)
    blobs=json.loads(src.read_text())['files']
    files=out/'source'
    unpack(arc,files)
    need({p.name for p in files.iterdir()}==set(blobs),'original file inventory mismatch')
    for name,value in blobs.items():
        raw=(files/name).read_bytes()
        need(hashlib.sha1(b'blob '+str(len(raw)).encode()+b'\0'+raw).hexdigest()==value,'incorrect original Git blob: '+name)
    base='pro006-exact-three-star-exchange-bank-analytical-dec06'
    report={}
    for book,ncharts in [('0124',1),('0125',12),('0135-1135',30),('1124',3),('1125',3)]:
        d=out/('book-'+book)
        unpack(files/('PRO06-'+book+'-ORIGINAL-WHOLE-20261206.tgz'),d)
        def run(script,args,**env):
            return subprocess.run([sys.executable,'-I','-S','-B',script,*args],cwd=d,env={'LC_ALL':'C','PATH':'/usr/bin:/bin','HOME':str(out),**env},stdout=subprocess.PIPE,check=True).stdout
        if book in ('0124','0135-1135'):
            manifests(d,'MANIFEST.sha256')
            if book=='0124':
                got=run(base+'/pro06-0124-single-physical.py',['check',base])
            else:
                got=b''.join(run(base+'/exclusive-founders-hybrid-extra-authors.py',['check',base,p]) for p in ('2','3','23'))
            expect=d/'ROOT-EXACT-REPLAY.txt'
        else:
            manifests(d,'SHA256SUMS-'+book)
            if book=='0125':
                got=run('pro6-exclusive-replay.py',['30','31','32'],PRO6_BOOK='1125',PRO6_COLD_HOLDER='0')+run('cold/pro6-exclusive-replay.py',['30','32','2','3','4','5','6','7','8'],PRO6_BOOK='1125',PRO6_COLD_HOLDER='1')
            else:
                got=run('pro6-exclusive-replay.py',['30','31','32'],PRO6_BOOK=book)
            expect=d/('REPLAY-'+book+'.txt')
        (out/(book+'.log')).write_bytes(got)
        need(got==expect.read_bytes(),'exact transcript mismatch: '+book)
        records=re.findall(rb': (\d+) physical clauses, (\d+) exact integer bills, (\d+) positive RUP; contradiction',got)
        need(len(records)==ncharts,'wrong chart count: '+book)
        sums=[sum(map(int,x)) for x in zip(*records)]
        report[book]=dict(charts=ncharts,physical_clauses=sums[0],exact_integer_bills=sums[1],positive_rup=sums[2])
        print('PASS',book,report[book],flush=True)
    (out/'summary.json').write_text(json.dumps({'scope':'W6 six residual signed star books exact replays only; 0356 requires its hand proof; not the entire worksheet','books':report},indent=2,sort_keys=True)+'\n')
if __name__=='__main__': main()

