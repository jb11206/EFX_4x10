"""Replay frozen published key generators and emit the exact prompt-36 boundary.
No source price theorem is inferred from a support key or from these counts.
"""
from pathlib import Path
import runpy, contextlib, io, json, itertools, hashlib
root = Path(__file__).resolve().parent
inputs = root / 'sources/star-diamond/key-inputs'
manifest = json.loads((inputs / 'INPUTS.json').read_text())
for entry in manifest:
    raw = (inputs / entry['path']).read_bytes()
    actual = hashlib.sha1(b'blob ' + str(len(raw)).encode() + b'\0' + raw).hexdigest()
    assert actual == entry['blob_sha'], (entry['path'], actual, entry['blob_sha'])
    assert entry['ref'] == '7b1fbeac36f64213a939133eb025a614fc9facd1'
capture = io.StringIO()
with contextlib.redirect_stdout(capture):
    ready = runpy.run_path(str(inputs / 'all-ready-designated-exchange/check.py'))
    sole = runpy.run_path(str(inputs / 'two-pure-fours/check.py'))
source = ready['a']['s']
all_keys = {tuple(m) for m in itertools.combinations_with_replacement(source['ms'], 4)
            if m == source['canonical'](m) and m.count(0) <= 1
            and (m[0] | m[1] | m[2] | m[3]) == 31}
all_zero = {m for m in all_keys if 31 not in m and source['status'](m) == 0}
all_one = {m for m in all_keys if 31 not in m and source['status'](m) == 1}
frozen_zero = set(ready['keys'])
frozen_one = set(sole['b']['Erow'])
old_zero, old_one = all_zero-frozen_zero, all_one-frozen_one
new_zero, new_one = set(ready['out']), set(sole['ok'])
leaf_zero, leaf_one = frozen_zero-new_zero, frozen_one-new_one
assert (len(all_zero),len(all_one)) == (1331,405)
assert [len(s) for s in (old_zero,old_one,new_zero,new_one,leaf_zero,leaf_one)] == [577,7,631,330,123,68]
assert old_zero.isdisjoint(new_zero) and old_one.isdisjoint(new_one)
assert all_zero == old_zero | new_zero | leaf_zero
assert all_one == old_one | new_one | leaf_one
assert len([m for m in leaf_zero if 0 in m]) == 14
assert len([m for m in leaf_one if 0 in m]) == 34
groups = {'old_all_ready_577':old_zero, 'old_one_indispensable_7':old_one,
          'marked_exchange_all_ready_631':new_zero,'pure_four_one_indispensable_330':new_one,
          'prompt_032_033_frozen_123':leaf_zero,'prompt_034_035_frozen_68':leaf_one,
          'other_matched':{m for m in all_keys if source['status'](m)>=0} - all_zero-all_one,
          'unmatched':{m for m in all_keys if source['status'](m)<0}}
result={'task':'Pro prompt 36', 'assignment_baseline':'7b1fbeac36f64213a939133eb025a614fc9facd1',
        'bit_order':['ab','ac','ad','bc','bd'],
        'canonicalisation':'row permutations and diamond physical automorphisms only',
        'warning':'The historical 577 membership is a frozen cited dependency, not a newly replayed price proof.',
        'groups':{k:sorted(v) for k,v in groups.items()}}
path=root/'DIAMOND-KEYS-BASELINE.json'
path.write_text(json.dumps(result,indent=2)+'\n')
(root/'diamond-key-replay.txt').write_text(capture.getvalue())
print('Pinned source generators PASS.')
for name,group in groups.items():
    print(name,len(group),'three-active',sum(0 in m for m in group),'four-active',sum(0 not in m for m in group))
print('Exact keys:',path.name,'SHA256',hashlib.sha256(path.read_bytes()).hexdigest())
