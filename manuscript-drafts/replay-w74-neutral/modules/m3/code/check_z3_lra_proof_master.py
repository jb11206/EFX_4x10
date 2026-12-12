#!/usr/bin/env python3
"""Master-only extension: Boolean rewriting under explicit input units.

The frozen reviewed kernel remains unchanged. Arithmetic and hypothesis
rules are inherited verbatim. This subclass permits an atomic linear
literal to be replaced by its truth value only when that literal or its
exact Boolean negation is an actual asserted unit of the current SMT input.
Those assertions are independently licensed by the master premise auditor.
"""
from check_z3_lra_proof_extended import *
from check_z3_lra_proof_extended import Checker as FrozenChecker


def atomic_linear_literal(formula):
    return (isinstance(formula, tuple) and
            (formula[0] == 'ge' or
             formula[0] == 'not' and isinstance(formula[1], tuple)
             and formula[1][0] == 'ge'))


class Checker(FrozenChecker):
    def __init__(self, certificate_path, search):
        super().__init__(certificate_path, search)
        self.used_context_units = set()

    def positive_reduce(self, formula):
        # The inherited run() fills self.assertions from the actual current
        # input before enabling any reduction. Normalizers with no input
        # assertions therefore retain their original context-free behavior.
        if self.positive_prices and atomic_linear_literal(formula):
            if formula in self.assertions:
                self.used_context_units.add(formula)
                self.used_assertions.add(formula)
                return True
            opposite = neg(formula)
            if opposite in self.assertions:
                self.used_context_units.add(opposite)
                self.used_assertions.add(opposite)
                return False
        # Inherited recursion calls self.positive_reduce on each subformula,
        # so only these checked atomic substitutions supplement positivity.
        return super().positive_reduce(formula)

    def run(self, smt_path, proof_path):
        result = super().run(smt_path, proof_path)
        assert self.used_context_units.issubset(self.assertions)
        assert all(atomic_linear_literal(x) for x in self.used_context_units)
        result['explicit_asserted_unit_context_count'] = len(self.used_context_units)
        result['explicit_unit_context_checked_against_actual_input'] = True
        return result


if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('smt'); p.add_argument('proof'); p.add_argument('certificates')
    p.add_argument('--search', action='store_true')
    a = p.parse_args(); start = time.time()
    result = Checker(a.certificates, a.search).run(a.smt, a.proof)
    result['seconds'] = round(time.time() - start, 3)
    print(json.dumps(result, indent=2))
