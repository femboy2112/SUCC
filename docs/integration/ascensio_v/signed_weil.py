#!/usr/bin/env python3
"""A finite signed-form control over the existing exact observer Schur API."""

from fractions import Fraction
import json

from observational_succ.observer_schur import (
    BlockModel,
    QuadraticModel,
    RationalSourceSpace,
    energy_factorization,
    schur_envelope,
    sign_factorization,
)
from observational_succ.source_field_inverse_limits import FieldSourcePassport


def split_model(gram, source):
    basis = ("reported",) + tuple(f"hidden-{i}" for i in range(1, len(gram)))
    passport = FieldSourcePassport(source, "first-coordinate", 0)
    return BlockModel(QuadraticModel(RationalSourceSpace(passport, basis), gram), 1)


def report():
    # API orders the reported block first. The campaign's (hidden,visible)
    # vectors (-1,1) and (0,1) become (1,-1) and (1,0).
    hidden_mixed = split_model(((1, 1), (1, 0)), "ascensio-v-hidden-mixed")
    collision = energy_factorization(hidden_mixed.model, hidden_mixed.observation)
    sign = sign_factorization(hidden_mixed)
    range_gate = schur_envelope(hidden_mixed)
    fixed_pair = ((1, -1), (1, 0))
    fixed_energies = tuple(hidden_mixed.model.energy(vector) for vector in fixed_pair)
    fixed_reports = tuple(hidden_mixed.observation.observe(vector) for vector in fixed_pair)
    if (
        collision["factors"] or sign["factors"] or range_gate["all_fibers_finite"]
        or fixed_energies != (-1, 1) or fixed_reports[0] != fixed_reports[1]
    ):
        raise ArithmeticError("Zero hidden energy concealed a signed cross term")

    dropped_mixed = split_model(((1, 0), (0, 0)), "ascensio-v-erased-mixed")
    erased = energy_factorization(dropped_mixed.model, dropped_mixed.observation)
    erased_envelope = schur_envelope(dropped_mixed)
    if not (erased["factors"] and erased_envelope["full_model_psd"]):
        raise ArithmeticError("Erasing the mixed term did not change the verdict")

    finite_good = split_model(
        ((3, 2, 0), (2, 2, 0), (0, 0, 0)), "ascensio-v-singular-good"
    )
    finite_bad = split_model(
        ((1, 2, 0), (2, 2, 0), (0, 0, 0)), "ascensio-v-singular-negative-schur"
    )
    good_envelope = schur_envelope(finite_good)
    bad_envelope = schur_envelope(finite_bad)
    if not (
        good_envelope["all_fibers_finite"] and good_envelope["schur"] == ((1,),)
        and good_envelope["full_model_psd"] and bad_envelope["all_fibers_finite"]
        and bad_envelope["schur"] == ((-1,),) and not bad_envelope["full_model_psd"]
    ):
        raise ArithmeticError("Singular range gate and Schur sign were conflated")
    return {
        "scope": "declared finite rational signed forms",
        "hidden_mixed_energy_collision": collision,
        "hidden_mixed_opposite_signs": sign,
        "hidden_mixed_range_gate": range_gate,
        "fixed_pair": fixed_pair,
        "fixed_reports": fixed_reports,
        "fixed_energies": fixed_energies,
        "erased_mixed_energy": erased,
        "erased_mixed_envelope": erased_envelope,
        "singular_psd_extension": good_envelope,
        "singular_indefinite_extension": bad_envelope,
    }


def encode(value):
    if isinstance(value, Fraction):
        return str(value)
    raise TypeError(f"Unsupported output type {type(value)}")


if __name__ == "__main__":
    print(json.dumps(report(), default=encode, indent=2, sort_keys=True))
