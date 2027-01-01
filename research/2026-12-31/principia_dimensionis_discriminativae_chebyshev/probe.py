"""Deterministic exact rational-turn receipt for DD-C."""
import json
from fractions import Fraction as F
from observational_succ.talisman_chebyshev_discrimination import (
    sheet_step,lag_sheets,native_fold,harmonic_rank,two_step_seam,wrong_seed_prefix,inverse_fibre,
)

def receipt():
    return dict(
        scope="exact finite rational turns, no numerical sine values or infinite convergence inferred",
        inverse=inverse_fibre(F(1,7),F(2,9),16),
        inverse_boundary=inverse_fibre(F(1,2),F(2,9),16),
        generic=sheet_step(F(1,7),F(1,9)),
        real_twist=sheet_step(F(1,7),F(1,2)),
        fold_alias=sheet_step(F(1,32),F(1,9)),
        late_split=lag_sheets(F(1,7),(0,0,F(1,9))),
        cumulative_cancel=lag_sheets(F(1,7),(F(1,5),F(-16,5))),
        seams=[two_step_seam(F(1,7),F(1,9)),two_step_seam(F(1,4),F(1,9))],
        ranks=[harmonic_rank(t,24) for t in (F(0),F(1,2),F(1,4),F(1,7))],
        native=native_fold(16,16),
        wrong_seed=wrong_seed_prefix(16),
    )
if __name__=="__main__":
    print(json.dumps(receipt(),default=str,sort_keys=True,indent=2))
