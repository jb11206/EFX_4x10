#!/usr/bin/env python3
"""W6 original hand and finite complement."""
import gzip,hashlib,io,json,os,re,shutil,subprocess,sys,tarfile
from pathlib import Path,PurePosixPath
ROOT=Path(__file__).resolve().parent;DATA=ROOT/'manuscript-drafts/replay-w6-complement'
def need(b,s):
    if not b:raise ValueError(s)
def sha(raw):return hashlib.sha256(raw).hexdigest()
def recover(key,d):
    hashes=HASHES[key];parts=sorted(DATA.glob(key+'.part*'))
    need(parts and [p.name for p in parts]==[key+'.part%03d'%i for i in range(len(parts))],'split sequence error')
    raw=b''.join(p.read_bytes() for p in parts);need(sha(raw)==hashes,'transport checksum mismatch '+key)
    with tarfile.open(fileobj=io.BytesIO(raw),mode='r|xz') as t:
        it=iter(t);idx=next(it);need(idx.isfile() and idx.name=='paths.json','wrong first member')
        paths=json.load(t.extractfile(idx));claims={}
        for name,h in paths.items():
            p=PurePosixPath(name)
            need(str(p)==name and not p.is_absolute() and '..' not in p.parts and '\\' not in name and re.fullmatch('[0-9a-f]{64}',h),'invalid data path')
            claims.setdefault(h,[]).append(d/p)
        for m in it:
            need(m.isfile() and m.name in claims,'unrecognised archive data member')
            data=t.extractfile(m).read();need(sha(data)==m.name,'member digest mismatch')
            dsts=claims.pop(m.name);first=dsts[0];first.parent.mkdir(parents=True,exist_ok=True);first.write_bytes(data)
            for f in dsts[1:]:
                f.parent.mkdir(parents=True,exist_ok=True)
                try:os.link(first,f)
                except OSError:f.write_bytes(data)
        need(not claims,'missing archive content blobs')
HASHES={'w6':'bda66083945db5561948fec3bd7769607054c58b1523cacbb2fb879fb46d6938'}
def domain():
    from itertools import combinations_with_replacement,permutations
    from functools import reduce
    from operator import or_
    def canon(rs,p):
        return tuple(sorted(sum(p[i] for i in range(3) if m&(1<<i)) for m in rs))
    def rows(allowed,aut):
        return { min(canon(rs,p) for p in aut) for rs in combinations_with_replacement(allowed,4) if reduce(or_,rs)==7 }
    def words(rows):return {''.join(str(i) for i in x) for x in rows}
    full=rows(range(8),tuple(permutations((1,2,4))))
    def thin(x):
        mask=sum(b for b in (1,2,4) if sum(bool(m&b) for m in x)<=2)
        return any(m&mask==mask for m in x)
    nonthin=words(x for x in full if not thin(x))
    a=set('0035 0135 0136 0335 0356 1135 1235 1256 1335 1366 3355'.split());b=set('0016 0116 0125 0166 1125 1126 1166 1234 1255'.split());c={'0124','1124'}
    need(len(full)==65 and len(nonthin)==22 and a|b|c==nonthin and all(not x&y for x,y in ((a,b),(b,c),(a,c))),'triangle exact-class identity mismatch')
    fork=words(rows(range(5),((1,2,4),(2,1,4))))
    need(fork==set('0034 0124 0134 0334 0344 1124 1134 1234 1244 1334 1344 3334 3344 3444'.split()),'fork support class mismatch')
    path=words(rows((0,1,2,3,4,6),((1,2,4),(4,2,1))))
    need(len(path)==31 and {w for w in path if w.count('0')==2}=={'0016','0036'},'P4 two-active complement mismatch')
def main():
    need(len(sys.argv)==2 and sys.version_info>=(3,12) and __debug__,'pass a new output directory, Python 3.12+')
    d=Path(sys.argv[1]).resolve();need(not d.exists() and not d.is_relative_to(ROOT),'output must be new and outside bundle');d.mkdir(parents=True)
    domain();recover('w6',d/'source')
    run=DATA/'replay-contents.py';p=subprocess.run([sys.executable,'-I','-S','-B',str(run),str(d/'source'),str(d/'reports')],check=True)
    # Do not alter any original file. Bypass the archive manifest to test the exact kernel itself.
    src=next((d/'source/0035').glob('star-failed-cut'));probe=d/'negative';shutil.copytree(src,probe)
    f=probe/'star-failed-0-certificate.json.gz';c=json.loads(gzip.decompress(f.read_bytes()));c['bills'][0][2][0]+=1;f.write_bytes(gzip.compress(json.dumps(c).encode(),mtime=0))
    p=subprocess.run([sys.executable,'-S','-B','star-failed-replay.py'],cwd=probe,capture_output=True,env={'HOME':str(d),'LC_ALL':'C','PYTHONNOUSERSITE':'1','PATH':os.defpath})
    need(p.returncode!=0 and b'AssertionError' in p.stderr and b'assert all(sum(' in p.stderr,'exact arithmetic negative control did not fail')
    print('PASS independent domain 65 triangle, 14 fork, 31 four-vertex path; 0035 failed-cut arithmetic corruption rejected')
if __name__=='__main__':main()
