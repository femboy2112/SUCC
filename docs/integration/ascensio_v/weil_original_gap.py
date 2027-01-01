#!/usr/bin/env python3
"""Recompute the exact Rayleigh enclosure of the RM-05 even-bank witness."""

import argparse
from fractions import Fraction
from importlib.util import module_from_spec, spec_from_file_location
import json
from pathlib import Path


def check(root, evidence):
    packet = root / "research/2026-12-16/principia_renormalisationis_multiclock"
    spec = spec_from_file_location("ascensio_v_pinned_rm05", packet / "certificate.py")
    donor = module_from_spec(spec)
    spec.loader.exec_module(donor)

    source_length = Fraction(evidence["full_length"])
    vector = tuple(Fraction(x) for x in evidence["normalized_vector_rational"])
    norm_square = sum(x*x for x in vector)
    if (
        source_length != Fraction(3, 2)
        or evidence["parity"] != "even"
        or len(vector) != evidence["leading_dimension"]
        or len(vector) != 39
        or not norm_square
    ):
        raise ValueError("Invalid source length, parity, or leading-bank vector")

    bank, _, marks = donor.deficits(source_length)
    if [(p,k) for p,k,_,_ in marks] != [(2,1), (2,2), (3,1)]:
        raise ArithmeticError("The active prime-power bank changed")

    comparisons = (
        ("original", Fraction(1,10**14), 4),
        ("smaller_gap_same_witness", Fraction(1,10**15), 4),
        ("fifth_image_same_witness", Fraction(1,10**14), 5),
    )
    results = {}
    for name,gap,images in comparisons:
        donor.GAP = gap
        entries = donor.mat_entries(bank[:len(vector)], True, source_length, images)
        value = donor.I.of(0)
        for i,row in enumerate(entries):
            for j in range(i+1):
                multiplicity = 1 if i == j else 2
                value += multiplicity * vector[i] * vector[j] * row[j]
        enclosure = value / norm_square
        results[name] = {
            "gap": str(gap),
            "images": images,
            "rayleigh": enclosure.interval(),
            "negative": enclosure.hi < 0,
            "positive": enclosure.lo > 0,
        }

    original = results["original"]
    recorded = [Fraction(value) for value in evidence["normed_rayleigh_of_unshifted_bank"]]
    actual = [Fraction(value) for value in original["rayleigh"]]
    if not original["negative"] or actual != recorded:
        raise ArithmeticError("The original four-image negative Rayleigh enclosure did not reproduce")
    return results


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("evidence", type=Path)
    parser.add_argument("--root", type=Path, default=Path.cwd())
    args = parser.parse_args()
    if not __debug__:
        parser.error("the pinned interval generator requires assertions enabled")
    witness = json.loads(args.evidence.read_text(encoding="utf-8"))
    print(json.dumps(check(args.root.resolve(), witness), indent=2, sort_keys=True))
