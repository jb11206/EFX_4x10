#!/usr/bin/env python3
"""Separate conservative Boolean fast path; no frozen file is changed.

A true premise P makes every outer disjunct of normalized not(P) false.
Deleting any of those terms from an already true clause preserves truth.
A remaining subclause implies every clause containing it (weakening).
Conjunctions are kept as single terms; their children are never deleted
separately. A return value of None is only failure to prove by this rule.
"""
from check_z3_lra_proof_extended import clause, neg


def prove(premises, conclusion):
    premises = tuple(premises)
    goal = clause(conclusion)
    if goal is None:
        return True, {'rule': 'true conclusion'}
    if any(premise is False for premise in premises):
        return True, {'rule': 'false premise'}
    if not premises:
        return None, {'rule': 'no initial clause'}
    initial = clause(premises[0])
    if initial is None:
        return None, {'rule': 'initial premise is true'}
    remaining = set(initial)
    removed = []
    for index, premise in enumerate(premises[1:], 1):
        forbidden = clause(neg(premise))
        if forbidden is None:
            # neg(premise) is identically true, hence premise is false.
            return True, {'rule': 'identically false premise', 'premise_index': index}
        actual = remaining.intersection(forbidden)
        if actual:
            remaining.difference_update(actual)
            removed.append({'premise_index': index, 'removed_terms': len(actual)})
    if remaining <= goal:
        return True, {'rule': 'outer-clause elimination and weakening',
                      'initial_terms': len(initial), 'remaining_terms': len(remaining),
                      'goal_terms': len(goal), 'removals': removed}
    return None, {'rule': 'remaining clause does not imply goal by inclusion',
                  'initial_terms': len(initial), 'remaining_terms': len(remaining),
                  'goal_terms': len(goal)}
