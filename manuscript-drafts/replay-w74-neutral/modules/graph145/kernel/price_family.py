#!/usr/bin/env python3
"""Portable exact replay of a complete saved graph145 row family.

Run from the root of the extracted archive.  All arithmetic witnesses are
saved integer vectors; this entry point permits no numerical search or SMT
solver.  The source inventory, each physical allocation, every literal head,
and the original-price premise set are independently reconstructed.
"""
import argparse
from collections import Counter
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import time

ROOT = Path(__file__).resolve().parents[1]
if not __debug__ or len(sys.argv) < 2: raise RuntimeError('unoptimised Python and family required')
PROFILE = ROOT / 'kernel' / ('r499' if sys.argv[1]=='499' else 'general')
sys.path.insert(0, str(PROFILE))
from check_z3_lra_proof_extended import Checker, COUNTS
from audit_source_atlases import audit, physical


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('row', type=int)
    parser.add_argument('--output')
    args = parser.parse_args()
    assert args.output and args.row in (499,498,474,496,467,466,346,464)
    start = time.time()
    folder = ROOT / 'inputs'
    inventory = folder / f'{args.row}-inventory.json'
    audit_inventory = folder / f'{args.row}-audit.json'
    charts = Path('charts')
    original = json.loads(inventory.read_text())
    audit_view = json.loads(audit_inventory.read_text())
    assert original['graph'] == audit_view['graph'] == 145
    assert original['row0_book'] == audit_view['row0_book'] == args.row
    assert original['books'] is None and audit_view['books'] is None
    projected = [{'board': s['board'], 'spare': s['spare']}
                 for s in original['source_orbits']]
    assert audit_view['source_orbits'] == projected
    assert len({(tuple(s['board']), s['spare']) for s in projected}) == len(projected)
    if args.row == 499:
        assert len(projected) == 40
    graph = json.loads(Path('graph.json').read_text())
    assert graph['id'] == 145
    assert graph['edges'] == [[0, 1], [0, 2], [0, 7], [0, 8], [1, 2],
                                       [1, 7], [1, 8], [2, 7], [2, 8]]

    coverage_report = charts / 'SOURCE-COVERAGE-REPLAY.json'
    subprocess.run([sys.executable, '-IBS', str(ROOT / 'kernel/source_coverage.py'),
                    str(inventory), '--report', str(coverage_report)], check=True)
    coverage = json.loads(coverage_report.read_text())
    records = []
    kinds = Counter()
    allowed = {'complete', 'funded', 'improvement', 'ordinary_improvement', 'ordinary_stock'}
    for index, source in enumerate(projected):
        assert len(source['board']) == 4 and source['board'][3] == 512
        used = physical(source['board'])
        assert 1023 ^ used == 1 << source['spare']
        prefix = charts / f'atlas-{index:03d}'
        meta = json.loads(prefix.with_suffix('.status.json').read_text())
        assert meta['status'] == 'unsat'
        assert meta['graph'] == 145 and meta['row0_book'] == args.row and meta['books'] is None
        assert {'board': meta['source'], 'spare': meta['spare']} == source
        assert meta.get('allow_other_pair_ties') is True
        assert not any(meta.get(key) for key in ('pair_floor', 'pure_pairs', 'lex_peer',
                                                'terminal_source', 'pareto_exits', 'max_row_size'))
        cuts = json.loads(prefix.with_suffix('.cuts.json').read_text())
        assert all(record['kind'] in allowed for record in cuts)
        kinds.update(record['kind'] for record in cuts)
        COUNTS.clear()
        checker = Checker(prefix.with_suffix('.farkas.json'), False)
        exact = checker.run(prefix.with_suffix('.smt2'), prefix.with_suffix('.proof.smt2'))
        assert exact['all_forty_positive_price_premises_verified']
        gate = audit(prefix, audit_inventory)
        record = {'index': index, 'exact': exact, 'gate': gate}
        records.append(record)
        print(index, 'replayed', gate['cut_count'], 'physical maps',
              exact['unique_arithmetic_certificates'], 'exact certificates', flush=True)

    result = {
        'result': 'stated graph145 row family exactly replayed',
        'graph': 145, 'row_book': args.row, 'coverage': coverage,
        'scope': 'this universal individual-row family; not all graph145 or all W74',
        'totals': {
            'source_charts': len(records),
            'physical_maps': sum(record['gate']['cut_count'] for record in records),
            'literal_head_guards': sum(record['gate']['literal_cut_guards'] for record in records),
            'arithmetic_certificates_with_chart_multiplicity': sum(
                record['exact']['unique_arithmetic_certificates'] for record in records),
            'exit_kinds': dict(kinds),
        },
        'checker_sha256': sha(PROFILE / 'check_z3_lra_proof_extended.py'),
        'physical_auditor_sha256': sha(PROFILE / 'audit_source_atlases.py'),
        'replay_script_sha256': sha(__file__),
        'seconds': round(time.time() - start, 3), 'checked': records,
    }
    output = Path(args.output) if args.output else charts / 'FINAL-EXACT-REPLAY.json'
    output.write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps({key: value for key, value in result.items() if key != 'checked'}, indent=2))


if __name__ == '__main__':
    main()
