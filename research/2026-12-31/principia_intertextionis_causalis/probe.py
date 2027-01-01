"""Exact marked root/clock receipts, including nulls and source mutants."""
from fractions import Fraction as F
import json
from observational_succ.talisman_causal_intertextion import (
    native_tape,tower_word,precision_alias,native_mirror,grid_rank,
    sampled_limit,singular_pair,
)
from observational_succ.talisman_causal_machine import cylinder,gamma_word

def receipt():
    w=(1,1,2);x=cylinder(gamma_word(w))["residue"]
    return dict(scope="exact finite arithmetic and rational turns, no selected-limit or Collatz claim",
        histories=[native_tape(s,k,m) for s,k,m in ((1,3,3),(3,4,5),(9,5,7),(13,3,3),(69,5,15),(27,12,25))],
        exact_tower=tower_word(x,w,15,3),
        root_debt=precision_alias(w,15,3),
        mirrors=[native_mirror(v,m) for v,m in (((1,),5),((1,2),5),((1,1,2),7),((2,1,1),7))],
        ranks=[grid_rank(v,m) for v,m in (((1,),5),((1,2),5),((1,2),25),((1,1,2),35))],
        continuum_grids=[sampled_limit((1,2),F(2,7),m) for m in (5,25)],
        singular=[singular_pair(k) for k in (2,8,24)]+[singular_pair(12,5)],
        fixed_phase_alias=[native_tape(s,1,5) for s in (11,41)],
    )

if __name__=="__main__":
    print(json.dumps(receipt(),default=str,sort_keys=True,indent=2))
