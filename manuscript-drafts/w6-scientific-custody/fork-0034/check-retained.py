"""Compare the exact four-shape hand entrance, written completions and corroborating evidence."""
import hashlib, json, sys
from pathlib import Path
def need(x, msg):
    if not x: raise ValueError(msg)
def sha(b):return hashlib.sha256(b).hexdigest()
def read(p,h):
    need(not p.is_symlink() and p.is_file(),'missing or nonregular '+p.name)
    b=p.read_bytes();need(sha(b)==h,'different '+p.name);return b
def check(d):
    c=json.loads(read(d/'evidence/CUSTODY.json','f2b9ae2988ba91485c0c7905f2c73bc7dd3d8763a0dfa30ff27615af5edb6b24'))
    inlet=read(d/'hand/FOUR-SHAPES.md',c['inlet_staged_sha256']);out=read(d/'hand/FOUR-COMPLETE-MAPS.md',c['four_maps_staged_sha256'])
    want=c['native_input_sha256'];source=d/'source';need(not source.is_symlink() and {f.name for f in source.iterdir()}==set(want),'different native input roster')
    for n,h in want.items():read(source/n,h)
    raw=read(d/'evidence/original-four.stdout',c['four_historical_raw_sha256']).splitlines(keepends=True)
    need(len(raw)==len(c['original_source_to_complete_boards'])==4,'incomplete family')
    for k,(src,row,h) in enumerate(zip(c['original_source_to_complete_boards'],raw,c['observed_native_lines']),1):
        w,a,x,z,nw,na,nc=src
        need(f'| F{k} | {w} | {a} | {x} | {z} |'.encode() in out and f'F{k}    W:{nw}    A:{na}    C:{nc}    D:h'.encode() in out and f'| F{k} |'.encode() in inlet,'wrong physical hand connector')
        need(sha(row)==h and row.startswith(f'actual fork 0034 card {k-1}: '.encode()) and row.endswith(b'; contradiction\n'),'different earned record')
    return 'Four original hand shapes joined to their four complete maps; four optional earlier price rows retained. No arithmetic ran.'
if __name__=='__main__':
    try:
        need(len(sys.argv)==1 and sys.flags.isolated and sys.flags.dont_write_bytecode and sys.flags.no_site and __debug__,'Use python3 -IBS check-retained.py')
        print(check(Path(__file__).resolve().parent))
    except (ValueError,OSError) as e:sys.exit('REFUSED: '+str(e))
