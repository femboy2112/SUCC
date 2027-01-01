"""Exact marked receipts for the discriminative-dimension packet."""
import json
from fractions import Fraction
from observational_succ.talisman_discriminative_dimension import (
    fibre_audit, late_split, sector_transition_census, ordered_coupling,
    fourth_pole, rational_null_witness, live_observation, native_section_seam,
)

def encode(obj):
    if isinstance(obj, Fraction):
        return str(obj)
    raise TypeError(type(obj).__name__)

def receipt():
    return {
        "scope": "exact finite model, not a fixed-source limit",
        "native_four_form": fibre_audit((3,9,13,69)),
        "rank_zero_control": fibre_audit((3,9,13)),
        "complete_next_sector_classes": sector_transition_census(
            (3,5,7,9,11,13,17,29,33,45)),
        "section_seams": [native_section_seam(),native_section_seam((3,9,5,1))],
        "still_aliased": [live_observation(69),live_observation(101)],
        "late_splits": [late_split(k) for k in (1,4,16)],
        "order_mutations": [ordered_coupling(w) for w in
                            ((1,1,2),(2,1,1),(3,),(5,))],
        "bbp": [fourth_pole((1,2,3,4), j) for j in range(4)],
        "bbp_holdout": fourth_pole((2,5,9,13)),
        "three_clock_mutation": rational_null_witness((1,2,3)),
        "claims_global_collatz_or_normality": False,
    }

if __name__=="__main__":
    print(json.dumps(receipt(),default=encode,sort_keys=True,indent=2))
