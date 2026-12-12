#!/usr/bin/env python3
"""Collect dead local decision-diagram caches without changing any inference.

The frozen Boolean checker creates mutually recursive local closures.  Their
now-unreachable caches can survive until cyclic garbage collection.  This
wrapper returns exactly the frozen function's result (or propagates its
exception), and collects its new unreachable Python objects.  It adds
no logical simplification, premise or arithmetic rule.
"""
import gc
import check_z3_lra_proof_extended as frozen


def install():
    original=frozen.propositional_implication
    if getattr(original,'collects_dead_local_bdd_caches',False):return
    def checked_then_collect(premises,conclusion):
        # The local recursive closures begin in generation0. Prevent an
        # automatic collection from promoting those temporary caches while
        # they are live; after the call a young-only collection releases
        # them without scanning the older, still-live proof syntax tree.
        was_enabled=gc.isenabled()
        if was_enabled:gc.disable()
        try:return original(premises,conclusion)
        finally:
            try:gc.collect(0)
            finally:
                if was_enabled:gc.enable()

    checked_then_collect.collects_dead_local_bdd_caches=True
    frozen.propositional_implication=checked_then_collect
