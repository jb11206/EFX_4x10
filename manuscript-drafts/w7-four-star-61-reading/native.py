#!/usr/bin/env python3
"""Exact standalone check of one W7 four-star branch and its shared predecessor."""
from pathlib import Path, PurePosixPath
import ast, collections, gzip, hashlib, io, json, re, shutil, subprocess, sys, tarfile
ROOT=Path(__file__).resolve().parent
DATA=ROOT
def need(b,msg):
    if not b: raise ValueError(msg)
def unpack(raw,d):
    d.mkdir()
    with tarfile.open(fileobj=io.BytesIO(raw)) as t:
        seen=set()
        for m in t:
            p=PurePosixPath(m.name)
            need((m.isfile() or m.isdir()) and not p.is_absolute() and '..' not in p.parts and '\\' not in m.name and p not in seen, 'unsafe or duplicate tar path: '+m.name)
            seen.add(p)
            t.extract(m,d,filter='data')
def digest(f):return hashlib.sha256(f.read_bytes()).hexdigest()
def verify(d,manifest):
    for line in (d/manifest).read_text().splitlines():
        h,name=line.split(None,1);p=PurePosixPath(name.lstrip('*'))
        need(not p.is_absolute() and '..' not in p.parts and digest(d/p)==h,'manifest mismatch: '+str(p))
def main():
    need(len(sys.argv)==2 and sys.version_info>=(3,12) and __debug__,'pass a new output directory (Python 3.12+, assertions on)')
    out=Path(sys.argv[1]).resolve()
    need(not out.exists() and not out.is_relative_to(ROOT),'output must be new and outside the bundle')
    raw=(DATA/'source.tar.xz').read_bytes()
    need(hashlib.sha256(raw).hexdigest()=='b33ffe24d6a4aad8486d211d7f62af08f907ef245931206de31955e5e6d7c42a','W7 source pack changed')
    out.mkdir(parents=True); src=out/'source';unpack(raw,src)
    deps,first,tail=[out/k for k in ('deps','first','tail')]
    for d,name,h in [(deps,'MANIFEST.sha256','e69da54cc8e9c0a8e4355fe9cc4cb0cec1e145ea46453f7c086d597e27901a59'),(first,'SHA256SUMS','3928cd702e187c8ac6aac12dd57ec441b1f4ecd5bdbbf918a2f5aa44e13b041c'),(tail,'SHA256SUMS','8b899aaa515b77ca2979b2200777544267532dc92c3893b74b88631cc7595af4')]:
        f=src/(d.name+'.tgz');need(digest(f)==h,'original archive digest');unpack(f.read_bytes(),d);verify(d,name)
    env={'LC_ALL':'C','HOME':str(out),'EFX_WORKSPACE':str(deps),'EFX_PRO07_3ACTIVE':str(deps/'pro07-height-three-exact')}
    def launch(d,cmd):
        return subprocess.run([sys.executable,'-I','-S','-B',*cmd.split()],cwd=d,env=env,capture_output=True)
    def run(d,cmd,expect):
        p=launch(d,cmd);need(p.returncode==0,p.stderr.decode());need(p.stdout==(d/expect).read_bytes(),'transcript mismatch: '+expect)
        return p.stdout.decode().splitlines()
    census=run(src,'fourstar-book-ledger.py','FOUR-STAR-BOOKS.txt')
    keys=next(s.split()[3:] for s in census if s.startswith('4 3 61 '))
    classified=run(src,'audit-four-active-max3.py','FOUR-ACTIVE-HEIGHT-THREE-CENSUS.txt')
    keys2=[s.split()[0] for s in classified[1:]]
    need(len(set(keys))==len(keys)==len(keys2)==61 and set(keys)==set(keys2),'four-star domain mismatch')
    residual={s.split()[0] for s in classified[1:] if 'not covered' in s}
    run(deps,'pro07-height-three-exact/audit-pro07-maxH3-exchange-bank.py','HAND-CENSUS.txt')
    dep=run(deps,'pro07-height-three-exact/pro07-height-three-half-physical.py check','ROOT-EXACT-REPLAY.txt')
    a=run(first,'pro07-four-active-height-three-first-seven.py roster','ROOT-ROSTER.txt')
    b=run(tail,'pro07-height-three-half-roster.py','FOUR-ACTIVE-TAIL-ROSTER.txt')
    def roster(lines):
        rows={int(s.split()[0]):ast.literal_eval(s.split(' ',1)[1])[0] for s in lines}
        need(sorted(rows)==list(range(len(lines))),'chart IDs not consecutive and unique')
        return rows
    a,b=roster(a),roster(b)
    need(len(a)==17 and len(b)==30 and len(set(a.values()))==len(set(b.values()))==7 and not set(a.values())&set(b.values()) and set(a.values())|set(b.values())==residual,'rosters fail to partition residual books')
    tr=run(first,'pro07-four-active-transport.py','ROOT-TRANSPORT.txt')
    fresh=run(first,'pro07-four-active-height-three-first-seven.py check 1 11','ROOT-EXACT.txt')
    final=run(tail,'pro07-height-three-half-physical.py check','ROOT-EXACT-REPLAY.txt')
    def numbers(lines):
        return [tuple(map(int,m.groups())) for s in lines if (m:=re.fullmatch(r'original Pro6 star 0035 hybrid card (\d+): (\d+) physical clauses, (\d+) exact integer bills, (\d+) positive RUP; contradiction',s))]
    results=[(int(m[1]),m[2],ast.literal_eval(m[3])) for s in tr if (m:=re.fullmatch(r"(\d+) \('([0-9A-F]+)', \d+\) (None|\(.*\))",s))]
    need([(i,k) for i,k,_ in results]==list(a.items()) and {i for i,_,v in results if v is None}=={1,11},'changed-payer coverage mismatch')
    need([z[0] for z in numbers(tr)]==[v[0] for _,_,v in results if v is not None] and [z[0] for z in numbers(fresh)]==[1,11] and [z[0] for z in numbers(final)]==list(b) and [z[0] for z in numbers(dep)]==list(range(30)),'source and terminal card IDs differ')
    # Negative control: preserve counts, strictness signs, and all formula indices.
    # Change one positive integer multiplier. Invoke the unmodified arithmetic
    # checker on fresh data, deliberately bypassing archive digest checks.
    probe=out/'negative';shutil.copytree(first,probe)
    f=probe/'new-exact/physical-1-exact.json.gz';c=json.loads(gzip.decompress(f.read_bytes()))
    c['bills'][0][2][0]+=1;f.write_bytes(gzip.compress(json.dumps(c).encode(),mtime=0))
    bad=launch(probe,'pro07-four-active-height-three-first-seven.py check 1')
    need(bad.returncode!=0 and b'AssertionError' in bad.stderr and b'assert all(sum(' in bad.stderr,'negative control did not fail at exact cancellation')
    report={'raw_four_star_books':230,'four_active_non_thin_height_three':len(keys),'direct':45,'adaptive':2,'exceptional':14,'first_transports':15,'first_fresh':2,'tail_exact':30,'predecessor_exact_nonadditive':30,'physical_integer_rup':{k:[sum(row[j] for row in numbers(v)) for j in (1,2,3)] for k,v in [('transported',tr),('fresh',fresh),('tail',final),('predecessor',dep)]},'negative_exact_cancellation':'rejected'}
    print(json.dumps(report,sort_keys=True,indent=2))
if __name__=='__main__':main()
