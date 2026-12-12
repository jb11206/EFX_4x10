#!/usr/bin/env python3
"""Replay the W7 four-star complement of the two nonthin height-three blocks."""
from pathlib import Path,PurePosixPath
from concurrent.futures import ThreadPoolExecutor
import hashlib,io,json,tarfile,sys,subprocess,re,gzip,shutil
ROOT=Path(__file__).resolve().parent; DATA=ROOT/'manuscript-drafts/replay-w7-four-star-complement'
def need(b,msg):
    if not b: raise ValueError(msg)
def unpack(raw,d):
    d.mkdir()
    with tarfile.open(fileobj=io.BytesIO(raw)) as t:
        seen=set()
        for m in t:
            p=PurePosixPath(m.name);need((m.isfile() or m.isdir()) and not p.is_absolute() and '..' not in p.parts and '\\' not in m.name and p not in seen,'unsafe archive entry')
            seen.add(p);t.extract(m,d,filter='data')
def main():
    need(len(sys.argv)==2 and sys.version_info>=(3,12) and __debug__,'usage: Python 3.12+ with assertions, pass a new output directory')
    out=Path(sys.argv[1]).resolve();need(not out.exists() and not out.is_relative_to(ROOT),'output must be new and outside the bundle')
    files=sorted(DATA.glob('inputs.part*'));need(len(files)==8 and [f.name for f in files]==['inputs.part%02d'%i for i in range(8)],'archive part list mismatch')
    raw=b''.join(f.read_bytes() for f in files);need(hashlib.sha256(raw).hexdigest()=='b8743664cb8a759c9de65a40a241ac41763a338c742a3c8a7f70fafb6a4b2e1e','source archive digest mismatch')
    out.mkdir(parents=True);src=out/'source';unpack(raw,src)
    def launch(d,args):
        shim="import pathlib,runpy,sys;p=pathlib.Path(sys.argv[1]).resolve();sys.path.insert(0,str(p.parent));sys.argv=sys.argv[1:];runpy.run_path(str(p),run_name='__main__')"
        return subprocess.run([sys.executable,'-I','-S','-B','-c',shim,*args],cwd=d,env={'HOME':str(out),'LC_ALL':'C'},capture_output=True)
    def run(d,args,expect):
        p=launch(d,args);need(p.returncode==0,p.stderr.decode());need(p.stdout==(d/expect).read_bytes(),'transcript mismatch: '+d.name+'/'+expect);return p.stdout.decode().splitlines()
    ledger=run(src,['fourstar-book-ledger.py'],'FOUR-STAR-BOOKS.txt')
    groups={(int(s[0]),int(s[1])):set(s[3:]) for line in ledger[4:] if (s:=line.split())}
    need(groups[4,1]=={'1248'} and groups[2,2]|groups[2,3]=={'001E','003C','003D','007B'} and groups[3,2]=={'012C','013C','033C','016A','0359','035A'},'two or three active domains differ from scope')
    def work(f):
        n=f.stem;d=out/n;unpack(f.read_bytes(),d)
        manifests=list(d.glob('SHA256SUMS-*'));need(len(manifests)==1,'wrong manifests')
        for line in manifests[0].read_text().splitlines():
            h,name=line.split(None,1);p=PurePosixPath(name.lstrip('*'));need(not p.is_absolute() and '..' not in p.parts and hashlib.sha256((d/p).read_bytes()).hexdigest()==h,'original member mismatch: '+name)
        cmds=[];fresh=[]
        if n=='h2':
            run(d,['independent-column-ledger.py'],'INDEPENDENT-COLUMN-LEDGER.txt')
            r=run(d,['low-tail-roster.py'],'FULL-CANDIDATE-ROSTER.txt')
            hand=set('123C 133C 136C 13CC 16AC 335C 33CC 3569 35AC'.split());exact={s.split()[2] for s in r}
            need(len(r)==33 and len(exact)==14 and not hand&exact and hand|exact==groups[4,2],'23-key bridge incorrect')
            cmds=[(['low-tail-replay.py']+[','.join(s.split()[:2]) for s in r],'REPLAY-FOUR-ACTIVE-HEIGHT-TWO-WHOLE.txt')]
        elif n=='016A-0359-035A':
            for pr,tag in [('low-tail','LOW-TAIL'),('middle035a','035A-MIDDLE')]:
                run(d,[pr+'-roster.py'],'ROSTER-'+tag+'.txt');cmds.append(([pr+'-replay.py'],'REPLAY-'+tag+'.txt'))
        elif n=='003D': cmds=[(['star-003d-replay.py','30','31'],'REPLAY-003D.txt')]
        elif n=='033C': need((d/'PRO07-033C-ORIGINAL-FOURSTAR-HAND.md').exists(),'missing hand proof')
        else:
            tag='1248' if n=='h1' else n
            stem='star-'+tag.lower()
            run(d,[stem+'-roster.py'],'REPLAY-ROSTER-'+tag+'.txt');cmds=[([stem+'-replay.py'],'REPLAY-'+tag+'.txt')]
        for cmd,ref in cmds:fresh.extend(run(d,cmd,ref))
        tuples=[tuple(map(int,m.groups())) for l in fresh if (m:=re.search(r': (\d+) physical clauses, (\d+) exact integer bills, (\d+) positive RUP; contradiction$',l))]
        expected={'h1':3,'h2':33,'012C':2,'013C':4,'033C':0,'001E':7,'003C':8,'003D':2,'007B':3,'016A-0359-035A':29}
        need(len(tuples)==expected[n],'wrong number of numeric receipts: '+n)
        return n,[len(tuples)]+[sum(row[i] for row in tuples) for i in range(3)]
    with ThreadPoolExecutor(3) as ex: reports=dict(ex.map(work,sorted(src.glob('*.tgz'))))
    need(len(reports)==10,'wrong number of packs')
    probe=out/'negative';shutil.copytree(out/'h2',probe)
    f=probe/'low-tail-0-0-certificate.json.gz';c=json.loads(gzip.decompress(f.read_bytes()));c['bills'][0][2][0]+=1;f.write_bytes(gzip.compress(json.dumps(c).encode(),mtime=0))
    bad=launch(probe,['low-tail-replay.py','0,0']);need(bad.returncode!=0 and b'AssertionError' in bad.stderr and b'assert all(sum(' in bad.stderr,'negative control did not hit exact price cancellation')
    print(json.dumps({'exact_charts_and_used_physical_integer_rup_by_pack':reports,'remaining_without_height_three':{'full_hand':87,'thin_hand':29,'nonthin_two_active':4,'nonthin_three_active_height_two':6,'nonthin_four_active_height_one':1,'nonthin_four_active_height_two':23},'separate_height_three':[19,61],'negative_cancellation':'rejected'},sort_keys=True,indent=2))
if __name__=='__main__':main()
