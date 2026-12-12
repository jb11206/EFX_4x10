"""Recompute W66 over the same restored graph evidence, using bounded readers for 139/140."""
import argparse,hashlib,json,os,pathlib,subprocess,sys,tarfile,tempfile
P=pathlib.Path(__file__).resolve().parent
def require(test,label):
    if not test:raise ValueError(label)
def digest(path):
    with path.open('rb')as r:return hashlib.file_digest(r,'sha256').hexdigest()
def py(root,script,*args):
    subprocess.run([sys.executable,'-ISB',str(script),*map(str,args)],cwd=root,check=True)
def safe_extract(src,out):
    with tarfile.open(src,'r:*') as t:
        seen=set()
        for a in t.getmembers():
            p=pathlib.PurePosixPath(a.name)
            require(not p.is_absolute()and '..'not in p.parts and str(p)==a.name and a.name not in seen and (a.isfile()or a.isdir()),a.name)
            seen.add(a.name)
        t.extractall(out,filter='data')
def supplement(id,base,where):
    src=P/f'graph-{id}'
    arch=where/f'G{id}-reader.tar.xz'
    py(src,'restore.py',arch)
    gw=where/'reader';gw.mkdir()
    safe_extract(arch,gw)
    subprocess.run(['sha256sum','-c','SHA256SUMS'],cwd=gw,check=True,stdout=subprocess.DEVNULL)
    g=gw/f'g{id}'
    material=json.loads((base/'MATERIALS.json').read_text())['alternate'][str(id)]
    original=base/'alternates'/str(id)
    require((original/'MANIFEST.json').read_bytes()==(g/'MANIFEST.json').read_bytes(),'same original chart manifest')
    published=original/material['archive']
    require(digest(published)==material['files'][material['archive']],'same original packet')
    expected=json.loads((g/'MANIFEST.json').read_text())
    want={row['file']:row['sha256']for row in expected}
    require(len(want)==len(expected),'ambiguous original chart manifest')
    with tarfile.open(published,'r:*')as tar:
        native={pathlib.PurePosixPath(x.name).name:x for x in tar.getmembers()if x.isfile()}
        require(set(native)==set(want),'wrong original member archive set')
        for n,h in want.items():
            data=tar.extractfile(native[n])
            require(data is not None and hashlib.file_digest(data,'sha256').hexdigest()==h and digest(g/'inputs'/n)==h,'changed actual graph original '+n)
    py(gw,'portable-reader/negative.py',g)
    py(gw,'portable-reader/reader.py',g,'--logs',where/'fresh-graph-logs')
def main():
    a=argparse.ArgumentParser(description=__doc__)
    a.add_argument('--graph',type=int,action='append',help='Restrict the replay to any number of actual graph IDs')
    o=a.parse_args()
    for k in ('PYTHONPATH','PYTHONHOME','PYTHONSTARTUP','EFX_EXACT8_DISCOVERY_CACHE','EFX_RANK_DIGEST','EFX_PHASE_LOG'):
        os.environ.pop(k,None)
    with tempfile.TemporaryDirectory(prefix='w66-reader-verification-') as tmp:
        top=pathlib.Path(tmp)
        base=top/'base'
        py(P,'restore.py','--directory',base)
        row=json.loads((base/'catalogue.json').read_text())
        ids={int(x['id'])for x in row}
        require(len(row)==len(ids)==54,'wrong graph census')
        received=set(o.graph)if o.graph is not None else ids
        require(received<=ids,'unknown graph ID')
        plain=sorted(received-{139,140})
        expected=received&{139,140}
        if plain:
            subprocess.run(['node','verify_geometry.js'],cwd=base,check=True)
            py(base,'replay.py',*[str(w)for j in plain for w in ('--graph',j)])
        for id in sorted(expected):
            d=top/str(id);d.mkdir()
            supplement(id,base,d)
        print(f'Accepted original W66 graph scopes: {len(received)}/54; all requested native physical and price checks completed.',flush=True)
if __name__=='__main__':main()
