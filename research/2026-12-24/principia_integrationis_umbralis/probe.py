"""Deterministic exact Euler/Newton receipts."""
from fractions import Fraction as Q
import json
import umbra as U

def run():
    euler=[U.euler_chart(M) for M in (2,7,16,32)]
    clouds=[U.shifted_histogram(z,16) for z in
            ([Q(0),Q(1,16),Q(19,37),Q(-3,7)], [Q(0)]*8,
             [Q(i,16) for i in range(16)], [Q(1,17),Q(16,17)]*3)]
    assert clouds[1]["energy"]==U.green(16)[0] and clouds[2]["energy"]==0
    channels=[U.alias_channels(a) for a in clouds]
    windows=[U.collision_bounds(s,N,k) for s,N,k in ((0,8,1),(9,7,2),(49,6,3))]
    for a in windows:
        a["alias_channels"]=U.alias_channels(a["certified_cloud"])
    transport=[U.compare_cut_transport(s,N,k,M) for s,N,k,M in
               ((0,8,1,16),(11,6,2,16),(31,5,1,32))]
    currents=[U.current(x,y,M) for x,y,M in
              ((Q(-7,3),Q(8,3),16),(Q(31,32),Q(33,32),16),
               (Q(1,13),Q(-1,7),16),(Q(1,16),Q(1,16),16))]
    stationary=U.periodic_control()
    a,d=U.V.C.aperture(27)
    refinement=[U.chronological_refinement(a,0,8,1,r) for r in (1,2,5)]
    return U.V.S.serial(dict(scope="exact kinetic Green identity, true shift-average Gram, native Newton flux; selected cancellation OPEN",
                euler=euler,modular_charge=U.modular_charge_chart(),clouds=clouds,channels=channels,
                collision_windows=windows,transport=transport,nonlocked_stationary=stationary,
                raw_current_controls=currents,refinement=refinement,refinement_common_unknown=[Q(),d]))

if __name__=="__main__":print(json.dumps(run(),sort_keys=True,separators=(",",":")))
