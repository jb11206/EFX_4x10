#!/usr/bin/env python3
"""Independent original-price and physical-word gate for the cover3 master.

Imports no discovery module, numerical library or solver. Uses the frozen
independent physical clause reconstruction and exact normalization only.
"""
from collections import Counter
from itertools import combinations
from pathlib import Path
import argparse
import hashlib
import json
import sys


from native_five_clause import native_five_cut_string
from source_minimal_gift_clause import issuer_room_clause,minimal_gift_clause

from audit_source_atlases import (premise_strings, rel, either, both, cut_string,
                                 normalized, normalize_expression, frozen, parse,
                                 physical)

REQUIRED = {3, 9, 10, 17}
CANDIDATES = tuple((1 << a) | (1 << b) for a, b in combinations(range(9), 2)
                   if a in (0, 1, 2) or b in (0, 1, 2))


def master_cut_string(record,source):
    return (native_five_cut_string(record,source) if record['kind']=='subset_native_five'
            else cut_string(record,source))


def budget_clause(extra):
    assert len(extra) == 6 and all(type(pair) is int for pair in extra)
    assert len(set(extra)) == 6 and not set(extra) & REQUIRED
    assert all(pair in CANDIDATES for pair in extra)
    return either(both(rel('<', i, pair, i, 512) for i in range(4)) for pair in extra)


def lower_nine_clause(eight):
    assert len(eight)==8 and all(type(pair) is int for pair in eight)
    assert len(set(eight))==8 and all(pair in CANDIDATES for pair in eight)
    return either(rel('>=',i,pair,i,512) for pair in CANDIDATES if pair not in eight for i in range(4))


def licensed_premises(source, terminal, first_clique=False):
    # Reuse the independently written general reserve, source and physical
    # stock statements, then remove the exact-union/exact-book restrictions.
    graph = {'id': 'cover3-master',
             'edges': [[g for g in range(9) if pair >> g & 1] for pair in CANDIDATES]}
    row_mask = sum(1 << j for j, pair in enumerate(CANDIDATES) if pair in REQUIRED)
    premises = premise_strings(graph, None, row_mask, source, ties=True,
                               strict_source=True, terminal_source=terminal)
    forbidden_exact_claims = {
        either(rel('>', i, pair, i, 512) for i in range(4))
        for pair in CANDIDATES
    }
    forbidden_exact_claims.update(rel('<', 0, pair, 0, 512)
                                  for pair in CANDIDATES if pair not in REQUIRED)
    premises = [claim for claim in premises if claim not in forbidden_exact_claims]
    # If R is an optional candidate pair, its genuine deficient-source
    # inequality has the same spelling as the removed exact-book claim.
    # Its independent source licence remains valid and must be retained.
    premises.append(rel('<', 0, source[0], 0, 512))
    premises.extend(rel('>', 0, 1, 0, 1 << g) for g in range(1, 9))
    # Required13 and a disjoint paid pair outside true native0 would
    # produce an outside paid triangle and then a paid K4 with0.
    premises.extend(rel('<', 0, (1 << 2) | (1 << z), 0, 512) for z in range(4, 9))
    premises.append(either(rel('>=', i, (1 << 2) | (1 << z), i, 512)
                           for z in range(5, 9) for i in range(4)))
    if first_clique:
        branches=[]
        for second in (1,3):
            outside=[g for g in range(9) if g not in (0,second)]
            statements=[rel('>',0,1<<second,0,1<<g) for g in outside]
            statements.extend(rel('>=',0,source[0],0,(1<<u)|(1<<v)) for u,v in combinations(outside,2))
            branches.append(both(statements))
        premises.append(either(branches))
    return premises


def audit(prefix, inventory):
    prefix = Path(prefix)
    meta = json.loads(prefix.with_suffix('.status.json').read_text())
    inv = json.loads(Path(inventory).read_text())
    assert meta['master'] == inv['master'] == 'three-cover-matching-paw'
    assert inv['physical_cover'] == [0, 1, 2] and inv['nominee_true_native'] == 0
    assert inv['required_nominee_pairs'] == [[0, 1], [0, 3], [1, 3], [0, 4]]
    assert inv['candidate_pairs'] == [[g for g in range(9) if pair >> g & 1] for pair in CANDIDATES]
    assert inv['third_matching_candidates'] == [[2, z] for z in range(5, 9)]
    assert len(inv['source_orbits']) == 305
    assert type(meta['index']) is int and 0 <= meta['index'] < 305
    chart = {'board': meta['source'], 'spare': meta['spare']}
    assert chart == inv['source_orbits'][meta['index']]
    source = meta['source']
    used = physical(source)
    assert source[3] == 512 and (1023 ^ used) == 1 << meta['spare']
    assert meta['strict_source'] is True
    assert not any(meta.get(k) for k in ('pair_floor', 'pure_pairs', 'lex_peer', 'max_row_size', 'pareto_exits'))
    if meta.get('first_clique_cash'):
        assert meta.get('first_clique_original_blob')=='11784ccfad8f0f1427652af727e79ba9126f2b41'
    expected = licensed_premises(source, meta['terminal_source'],meta.get('first_clique_cash',False))
    if meta.get('minimal_gift_source'):
        assert meta['minimal_gift_source'] is True
        expected.extend([issuer_room_clause(source,meta['spare']),minimal_gift_clause(source,meta['spare'])])
    witnesses = meta.get('union_budget_witnesses', [])
    assert not witnesses or meta['union_budget'] is True
    budget_strings = [budget_clause(extra) for extra in witnesses]
    expected.extend(budget_strings)
    lower=meta.get('lower_nine_witnesses',[])
    assert not lower or meta.get('exact_nine_lower_bound') is True
    lower_strings=[lower_nine_clause(eight) for eight in lower]
    expected.extend(lower_strings)
    base_count = len(expected)
    records = json.loads(prefix.with_suffix('.cuts.json').read_text())
    literal_count = 0
    cut_strings = []
    for record in records:
        assert record['kind'] in ('complete', 'funded', 'improvement',
                                   'ordinary_stock', 'ordinary_improvement','subset_native_five')
        if record['kind']=='subset_native_five':assert meta.get('native_five_witnesses') is True
        clause, count = master_cut_string(record, source)
        cut_strings.append(clause)
        expected.append(clause)
        literal_count += count
    actual = {normalize_expression(frozen(command[1]))
              for command in parse(prefix.with_suffix('.smt2').read_text())
              if isinstance(command, list) and command and command[0] == 'assert'}
    wanted = normalized(expected)
    assert actual.issubset(wanted), f'Unlicensed retained master assertions: {len(actual-wanted)}'
    assert normalized(cut_strings).issubset(actual), 'A retained physical word is missing its full clause'
    retained_budgets = len(normalized(budget_strings) & actual)
    return {
        'result': 'every retained master premise licensed; every physical word exactly reconstructed',
        'index': meta['index'], 'prefix': str(prefix),
        'base_formula_count': base_count,
        'cut_count':sum(record['kind']!='subset_native_five' for record in records),
        'native_five_certificates':sum(record['kind']=='subset_native_five' for record in records),
        'retained_exclusions':len(records),
        'exit_kinds': dict(Counter(record['kind'] for record in records)),
        'literal_cut_guards': literal_count,
        'retained_union_budget_clauses': retained_budgets,
        'retained_lower_nine_clauses':len(normalized(lower_strings)&actual),
        'unique_normalized_assertions': len(actual),
        'smt_sha256': hashlib.sha256(prefix.with_suffix('.smt2').read_bytes()).hexdigest(),
    }


if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('prefix'); p.add_argument('--inventory', required=True)
    p.add_argument('--output')
    a = p.parse_args(); result = audit(a.prefix, a.inventory)
    text = json.dumps(result, indent=2) + '\n'
    if a.output: Path(a.output).write_text(text)
    print(text, end='')
