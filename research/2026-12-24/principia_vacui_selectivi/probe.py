"""Deterministic rational receipts. No random or floating-point theorem inputs."""
from fractions import Fraction as Q
import json
import selective as S

def run():
    windows=[S.selective_window(s,N,k,R) for s,N,k,R in
             ((0,12,1,2),(7,10,3,3),(31,8,2,1),(83,7,1,5))]
    digits=[S.native_digit(J,d,k) for J,d,k in
            ((1,1,1),(6,4,1),(7,5,2),(32,9,3),(73,11,1))]
    steps=[S.ladder_step(s,k,j) for s,k,j in
           ((0,1,2),(0,1,3),(0,1,8),(0,1,9),(17,3,11),(61,2,12))]
    periods=[S.gamma_period(j,d,h) for j,d,h in ((0,1,1),(7,5,1),(33,4,3),(79,8,2))]
    mutations=[S.odd_mutation_control(s,k,j) for s,k,j in ((0,1,13),(31,2,11))]
    assert any(m["signed_change"] for m in mutations)
    z=Q(1,37)
    uniform=S.occupancy_divergence([(a+z)/S.B for a in range(S.B)])
    locked=S.occupancy_divergence([Q(0)]*S.B)
    assert uniform["variance"]==uniform["mixed"]==0
    assert locked["variance"]+locked["mixed"]>0
    return S.V.S.serial(dict(scope="exact native selective signed branch expansion; selected limit OPEN",
                  modular_chart=S.shadow_chart(),windows=windows,native_digits=digits,
                  diagonal_steps=steps,gamma_periods=periods,odd_mutations=mutations,
                  virtual_uniform=uniform,locked=locked))

if __name__=="__main__":
    print(json.dumps(run(),sort_keys=True,separators=(",",":")))
