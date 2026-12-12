"""Restore the exact original source bytes; does not replay the proofs."""
import argparse,base64,hashlib,json,os,pathlib,tarfile,tempfile
P=pathlib.Path(__file__).resolve().parent
SEAL='a4c0839737613b8123627eb86a6d555373803b391053016f861b36a2cf8d1cf8'
def require(ok,msg):
    if not ok:raise ValueError(msg)
def SHA(b):return hashlib.sha256(b).hexdigest()
def digest(p):
    with p.open('rb')as f:return hashlib.file_digest(f,'sha256').hexdigest()
def ordered():
    data=(P/'PARTS.json').read_bytes()
    require(SHA(data)==SEAL,'changed part list')
    m=json.loads(data)
    man=(P/'FILES.json').read_bytes()
    require(SHA(man)==m['files_sha256'],'changed authentic file map')
    want=json.loads(man);require(len(want)==m['files'],'changed file count')
    require(set(p.name for p in (P/'parts').iterdir())=={p['ordinal_name']for p in m['parts']},'part directory mismatch')
    return m,want
def restore(destination):
    require(not os.path.lexists(destination) and destination.parent.is_dir(),'restore destination must be new')
    m,want=ordered()
    with tempfile.TemporaryDirectory(prefix='.w66-restore-',dir=destination.parent)as tmp:
        root=pathlib.Path(tmp);archive=root/'payload.tar';content=root/'files';content.mkdir()
        with archive.open('xb')as f:
            for i,r in enumerate(m['parts']):
                n=f'{i:03}.b64';require(r['i']==i and n==r['ordinal_name'],'changed part order')
                p=P/'parts'/n;require(p.is_file()and not p.is_symlink(),'part not regular')
                b=p.read_bytes();raw=base64.b64decode(b,validate=True)
                require(base64.b64encode(raw)==b and len(raw)==r['size'] and SHA(raw)==r['sha256'],'changed part '+n)
                f.write(raw)
        require(archive.stat().st_size==m['archive_bytes'] and digest(archive)==m['archive_sha256'],'changed archive bytes')
        with tarfile.open(archive,'r:')as t:
            names=set()
            for a in t.getmembers():
                p=pathlib.PurePosixPath(a.name)
                require(not p.is_absolute() and '..' not in p.parts and str(p)==a.name and a.isfile(),'unsafe archive member')
                require(a.name in want and a.name not in names and a.size==want[a.name]['size'],'wrong or repeated archive member')
                names.add(a.name)
            require(names==set(want),'missing archived source')
            t.extractall(content,filter='data')
        for n,r in want.items():
            p=content/n
            require(p.is_file() and p.stat().st_size==r['size'] and digest(p)==r['sha256'],'changed restored source '+n)
        require(not os.path.lexists(destination),'restore destination appeared')
        content.rename(destination)
    print(f'Restored {len(want)} exact original reader files to {destination}; no mathematics executed.')
if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--directory',required=True,type=pathlib.Path)
    args=ap.parse_args()
    restore(args.directory.absolute())
