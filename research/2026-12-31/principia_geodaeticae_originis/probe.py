"""Finite deterministic source, budget, and exact integral support receipts."""
import json
from observational_succ.talisman_origin_geodesic import (
    budget_tape,budget_chord,budget_zappa,borwein_selector,aperture,radical,
    cdf_uniform_sum,split_intertwiner,split_carry,
)
from observational_succ.talisman_intertextile_pressure import sparse_language

def receipt():
    T=budget_tape(27,8);w=T["pressure"]["native"]["gamma"]["word"]
    S=budget_tape(7,5);A=aperture(S["pressure"]["native"]["gamma"]["word"])
    V=budget_tape(27,41)
    # Full 41-arrow raw receipt is separately emitted with --history-27.
    return dict(scope="finite exact rational controls; no infinite discharge claim",
        history=T,stop_history=S,chord=budget_chord(T,0,8),
        exhaustion_to_stop=dict(first_exhaustion=V["first_exhaustion"],first_stop=V["first_stop"],
            buys=V["buys"],recharge=V["recharge"],discharge=V["discharge"]),
        rz=budget_zappa(27,3,12),
        split=[split_intertwiner(x,(1,),(1,)) for x in (7,15,3,5)],
        split_cocycle=[split_carry((1,1),(1,)),split_carry((1,),(1,)),split_carry((1,),(1,1))],
        phase=[borwein_selector(x,(1,),True) for x in (3,5)],
        aliases=[borwein_selector(x,A["gamma"]["word"],True)
                 for x in (A["r"],A["r"]+2*A["gamma"]["P"])],
        post_exhaustion=[borwein_selector(27,w[:k],True) for k in (2,3,4,8)],
        negative_boundary=[dict(aperture=aperture((3,)+(1,)*k),
                                radical=radical(aperture((3,)+(1,)*k)["rho"]))
                           for k in (0,1,2,5,10)],
        sparse=sparse_language(16),
        cdf=[cdf_uniform_sum(t,(1,1)) for t in range(-1,4)])

if __name__=="__main__":
    import sys
    out=budget_tape(27,41) if sys.argv[1:]==["--history-27"] else receipt()
    print(json.dumps(out,default=str,sort_keys=True,separators=(",",":")))
