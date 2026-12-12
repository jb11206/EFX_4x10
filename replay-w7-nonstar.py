#!/usr/bin/env python3
"""W7 ten nonstar physical graph types, at the specified common-marker inlet."""
import gzip,hashlib,io,json,os,re,shutil,subprocess,sys,tarfile
from pathlib import Path,PurePosixPath
ROOT=Path(__file__).resolve().parent;DATA=ROOT/'manuscript-drafts/replay-w7-nonstar'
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
def manifest(d,f):
    for line in (d/f).read_text().splitlines():
        h,name=line.split(None,1);p=PurePosixPath(name.lstrip('*'));need(not p.is_absolute() and '..' not in p.parts and sha((d/p).read_bytes())==h,'historical input manifest failed: '+name)
def main():
    need(len(sys.argv)==2 and sys.version_info>=(3,12) and __debug__,'pass a new output directory, Python 3.12+ with assertions')
    out=Path(sys.argv[1]).resolve();need(not out.exists() and not out.is_relative_to(ROOT),'output must be new and outside bundle');out.mkdir(parents=True)
    logs=out/'logs';logs.mkdir()
    def launch(d,args,**extras):
        return subprocess.run([sys.executable,'-S','-B',*args],cwd=d,env={'HOME':str(out),'LC_ALL':'C','PYTHONNOUSERSITE':'1','PATH':os.defpath,**extras},capture_output=True)
    def run(d,args,ref,**extras):
        p=launch(d,args,**extras);need(p.returncode==0,p.stderr.decode());need(p.stdout==(d/ref).read_bytes(),'replay does not match original '+str(d/ref))
        (logs/('-'.join(d.relative_to(out).parts)+'-'+ref)).write_bytes(p.stdout);return p.stdout
    other,paw=out/'nonstar',out/'paw'
    recover('nonstar',other);recover('paw',paw)
    domains='exact-four-frontier-stage1 exact-four-one-sided-complete exact-four-two-sided-complete triangle-edge star-edge cycle4 path5 tree-fork'.split()
    for key in domains:
        children=list((other/key).iterdir());need(len(children)==1,'unexpected source directory');d=children[0];manifest(d,'SHA256SUMS')
        scripts=[('census.py','census.audit'),('two-path3-check.py','two-path3.audit')] if key.endswith('stage1') else [('check.py','replay.audit')]
        for script,ref in scripts:run(d,[script],ref)
        print('PASS',key,flush=True)
    # A semantic control deliberately bypasses the immutable source digest. Modify only a copied proof.
    d=out/'negative';shutil.copytree(other/'exact-four-one-sided-complete/exact-four-one-sided-complete/012',d)
    f=next(p for p in sorted(d.glob('*.bills.json')) if json.loads(p.read_bytes())['bills'])
    c=json.loads(f.read_bytes());c['bills'][0][1][0]+=1;f.write_text(json.dumps(c))
    q=launch(d,['check.py'],TWO_FORK_Y='012');need(q.returncode!=0 and b'AssertionError' in q.stderr and b'assert all(sum(' in q.stderr,'corruption not rejected by integer cancellation')
    two=paw/'twoactive';manifest(two,'SHA256SUMS-WHOLE-SIX');p=run(two,['replay-whole-six.py'],'REPLAY-WHOLE-SIX.txt')
    need(b'84 actual source cards: 8 hand and 76 exact' in p,'two-active paw census mismatch')
    older=paw/'older';groups=sorted(older.iterdir());need(len(groups)==8,'paw archive roster mismatch')
    for d in groups:
        manifest(d,'SHA256SUMS');ran=0
        for mode in ('omni','flex','sole6','sole9'):
            md=d/mode
            if not md.is_dir():continue
            run(d,['geometry-check.py',mode],mode+'.geometry.audit')
            script='check-stage.py' if (md/'check-stage.py').exists() else 'cold-mode.py'
            run(md,[script],'replay.audit',PAW_BRANCH=mode);ran+=1
        if (d/'check-complete-dispatch.py').is_file():run(d,['check-complete-dispatch.py'],'replay.audit');ran+=1
        need(ran>0,'paw original archive produced no replay');print('PASS',d.name,flush=True)
    p=launch(paw/'hand',['check-sole-coverage.py',str(older)])
    need(p.returncode==0 and p.stdout.splitlines()==[b'sole6 81 physical positions: 79 + 1 + 1',b'sole9 94 physical positions: 91 + 1 + 1 + 1'],'paw exact join failed: '+p.stderr.decode())
    print(p.stdout.decode(),end='');print('PASS two-active paw six original books; 8 hand and 76 exact source cards')
    print('PASS count-preserving nonstar price-certificate corruption rejected')
HASHES={'nonstar':'a3d1b0645eed84e13d87a65cee2fbf6736e8ab2fe4c872f214a4bb2d591f2a9f','paw':'2b3dab58e5f7edc7f4a7b7238c929080cc99bdb3485f147f0ba29fea33c9c3ac'}
if __name__=='__main__':main()
