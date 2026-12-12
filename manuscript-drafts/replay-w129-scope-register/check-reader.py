"""Check scope, table and local reading paths. This program does not check numerical proofs."""
import copy
import hashlib
import json
from pathlib import Path, PurePosixPath
import runpy

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
REG = 'manuscript-drafts/replay-w129-scope-register/'
CASES = 'manuscript-drafts/reader-case-register/'
ENTRIES = CASES + 'READER-ENTRANCES.md'
SHA = {
    REG + 'check-original-joins.py': '8aa70b01eacfa751fbec61db7468539c4de26c032621bea62ff34b35a055030a',
    REG + 'fixed-original-scopes.json': 'd49aedd6a6985dcba1ee84035d2affd0dc286d6f021ceb16d0da969263d17b62',
    REG + 'scope-map-128.json': '550782cd2137ac6176169b85a525907e3ae370d06b48a533928fe2e81dcadf4d',
    REG + 'scope-map-reader.json': 'e4bf4c73f6a8c817b8d8f11174da7745c2dcaa8c861843faf5fdb8dac7598648',
    REG + 'reader-changes.json': '13ebf497d887276a220b49c41e9cc4fbf3ff1321889f02e70991631ca7747439',
    ENTRIES: '28e2d7f5a861e25c372f54b4e2993edd9b87aba8969822ffa78c2c503a0f5247',
}
OLD_TABLE = '6a5f07b81216e5155aaeeedda1b46504bfd9936e160b37f7531fd53d67ddd5e3'


def need(ok, label):
    if not ok:
        raise ValueError(label)


def physical(name):
    key = PurePosixPath(name)
    need(bool(key.parts) and key.as_posix() == name and not key.is_absolute()
         and '..' not in key.parts and '\\' not in name, 'unsafe path ' + name)
    p = ROOT
    for segment in key.parts:
        p = p / segment
        need(not p.is_symlink(), 'symlink at ' + name)
    need(p.is_file() and p.resolve() == p, 'missing or aliased ' + name)
    return p


def digest(data):
    return hashlib.sha256(data).hexdigest()


def control(name):
    raw = physical(name).read_bytes()
    need(digest(raw) == SHA[name], 'changed control ' + name)
    return raw


def read_json(name):
    return json.loads(control(REG + name))


def invert(old, reader, changes, table, lib):
    # Work backwards from this edition. Restore the earlier evidence lists
    # and identities, not just the set of worksheet numbers.
    rev = copy.deepcopy(reader)
    need(rev['format'] == 'worksheet-reader-entrances-v1', 'wrong map version')
    rev['format'] = old['format']
    rev['revision'] = rev.pop('historical_revision')
    seen = {}
    entries = rev['entrance_blobs']
    for old_name, diff in changes['entrances'].items():
        new_name = diff['reader_path']
        need(new_name not in seen, 'two old names share a new destination')
        need(entries.get(new_name) == diff['reader_git'], 'new page mismatch ' + new_name)
        need(old['entrance_blobs'].get(old_name) == diff['source_git'], 'old page mismatch ' + old_name)
        ids = [row['id'] for row in reader['scopes'] if new_name in row['evidence']]
        need(ids and ids == diff['ids'], 'wrong worksheet labels for ' + new_name)
        need(diff['source_git'] != diff['reader_git'], 'no change ' + old_name)
        seen[new_name] = old_name
    for new_name, old_name in seen.items():
        del entries[new_name]
    for old_name in seen.values():
        need(old_name not in entries, 'overwriting a different page')
        entries[old_name] = changes['entrances'][old_name]['source_git']
    for row in rev['scopes']:
        row['evidence'] = [seen.get(n, n) for n in row['evidence']]
    earlier = table.decode('utf-8')
    for past, current in reversed(changes['edits']):
        need(earlier.count(current) == 1 and past not in earlier, 'non-unique table edit')
        earlier = earlier.replace(current, past)
    prev = earlier.encode('utf-8')
    need(digest(prev) == OLD_TABLE, 'unrecovered original table')
    rev['ledger'] = lib['blob'](prev)
    need(rev == old, 'inverse does not recover the original map')
    for idx, view in ((old, earlier), (reader, table.decode('utf-8'))):
        need(lib['ledger_map'](view, ENTRIES) == {r['id']: r['evidence'] for r in idx['scopes']},
             'row-to-document mapping differs from table')
    return len(seen)


def identity(record, path, got):
    need(path in record and record[path] == got, 'changed evidence ' + path)


def rejection_tests(old, current, changes, table, lib):
    denied = 0
    for diff in changes['entrances'].values():
        altered = copy.deepcopy(current)
        altered['entrance_blobs'][diff['reader_path']] = diff['source_git']
        try:
            invert(old, altered, changes, table, lib)
        except ValueError:
            denied += 1
        else:
            raise ValueError('historical substitution accepted')
    for name in changes['additional_pages']:
        try:
            identity(changes['additional_pages'], name, '0' * 40)
        except ValueError:
            denied += 1
        else:
            raise ValueError('bad supplementary evidence accepted')
    for change in (
            lambda x: x['scopes'][37]['evidence'].pop(),
            lambda x: x.update(historical_revision='0' * 40),
            lambda x: x['assembly_scope'].update(kind='terminal')):
        altered = copy.deepcopy(current)
        change(altered)
        try:
            invert(old, altered, changes, table, lib)
        except ValueError:
            denied += 1
        else:
            raise ValueError('changed map accepted')
    return denied


def check():
    need(HERE == ROOT / REG, 'unexpected directory')
    control(REG + 'check-original-joins.py')
    lib = runpy.run_path(str(physical(REG + 'check-original-joins.py')))
    fixed = read_json('fixed-original-scopes.json')
    old = read_json('scope-map-128.json')
    current = read_json('scope-map-reader.json')
    changes = read_json('reader-changes.json')
    table = control(ENTRIES)
    n = invert(old, current, changes, table, lib)
    expected = list(range(1, 129)), []
    for idx in old, current:
        need(lib['verify'](idx, fixed) == expected, 'scope mismatch')
        need([row['kind'] for row in idx['scopes']] == ['foundation'] * 4 + ['terminal'] * 124,
             'wrong foundation or terminal split')
        need([row['id'] for row in idx['scopes'] if len(row['evidence']) != 1] == [38]
             and len(idx['scopes'][37]['evidence']) == 2, 'W38 needs both documents')
        need(len(idx['entrance_blobs']) == 87 and idx['assembly_scope']['kind'] == 'assembly',
             'wrong counts or assembly')
    need(n == 14 and len(changes['additional_pages']) == 5, 'edition count')
    need(lib['mutated'](current, fixed) == 5 and
         rejection_tests(old, current, changes, table, lib) == 22, 'failed controls')
    print('Original scope and inverse: 4 foundations, 124 terminals, separate assembly. 27 alterations rejected.')
    pages = set(changes['case_register']) | set(changes['additional_pages']) | set(current['entrance_blobs'])
    need(len(pages) == 95 and pages == set(changes['document_sha256']), 'incorrect file inventory')
    for name in pages:
        need(digest(physical(name).read_bytes()) == changes['document_sha256'][name],
             'wrong digest ' + name)
    need(json.loads(physical(CASES + 'case-scopes.json').read_bytes()) == fixed + [current['assembly_scope']],
         'register and dispatch differ from the prescribed assembly')
    for record in (changes['case_register'], changes['additional_pages'], current['entrance_blobs']):
        for name in record:
            identity(record, name, lib['blob'](physical(name).read_bytes()))
    need(current['scope_index'] == changes['case_register'][CASES + 'case-scopes.json']
         == changes['additional_pages']['manuscript-drafts/replay-w4-neutral-reading/case-scopes.json'],
         'different W4 and register cases')
    need(lib['verify'](current, fixed, ROOT, physical(ENTRIES), True) == expected,
         'missing route or changed physical page')
    print('Local evidence: 128/128 entries, 87 distinct first documents. No numerical proof was run.')


if __name__ == '__main__':
    check()
