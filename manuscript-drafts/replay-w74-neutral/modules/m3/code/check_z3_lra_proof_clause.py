#!/usr/bin/env python3
"""Optional, separately pinned outer-clause Boolean sufficient rule.

All original proof evaluation, arithmetic, input, and open-hypothesis rules
are inherited from the frozen checker.  The extra Boolean rule is scoped
to one run and restored even if the run fails.  An inconclusive fast check
calls the exact previously installed Boolean checker.
"""
from collections import Counter
import hashlib
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]

import check_z3_lra_proof_extended as frozen
from check_z3_lra_proof_master import Checker as ContextChecker
from propositional_clause_elimination import prove

EXTENSION = 'outer-clause-elimination-v1'
PINS = {
    'code/check_z3_lra_proof_extended.py':
        'bf272835543b84aa82517318824fc7fbbe33b5ad23e30f87d9741c67a247ba13',
    'code/check_z3_lra_proof_master.py':
        '762298bbd70a7ccb57fef66dc66fb7002b111289d79f2b92c2aa0f886df71426',
    'code/propositional_clause_elimination.py':
        'a94407a3f6f666ba37b648df7d176fdb531545a0d8f45b4c05171db7ebea255b',
}


def verify_pins():
    for path, digest in PINS.items():
        assert hashlib.sha256((ROOT / path).read_bytes()).hexdigest() == digest


class ClauseRuleMixin:
    def run(self, smt_path, proof_path):
        verify_pins()
        previous = frozen.propositional_implication
        assert not getattr(previous, '_outer_clause_extension', False), 'nested optional Boolean installation'
        counts = Counter()

        def checked_implication(premises, conclusion):
            premises = tuple(premises)
            accepted, detail = prove(premises, conclusion)
            if accepted is True:
                counts['accepted'] += 1
                counts[detail['rule']] += 1
                return True
            assert accepted is None, 'unexpected optional Boolean result'
            counts['original_boolean_fallback'] += 1
            return previous(premises, conclusion)

        checked_implication._outer_clause_extension = True
        frozen.propositional_implication = checked_implication
        try:
            result = super().run(smt_path, proof_path)
        finally:
            frozen.propositional_implication = previous
        assert frozen.propositional_implication is previous
        verify_pins()
        result['propositional_extension'] = EXTENSION
        result['propositional_extension_pins'] = dict(PINS)
        result['propositional_extension_counts'] = dict(counts)
        result['propositional_extension_restored_after_run'] = True
        return result


class FrozenClauseChecker(ClauseRuleMixin, frozen.Checker):
    pass


class ContextClauseChecker(ClauseRuleMixin, ContextChecker):
    pass
