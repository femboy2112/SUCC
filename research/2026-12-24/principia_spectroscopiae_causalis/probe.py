"""Deterministic exact receipt; no external digit stream or fitted spectrum."""
from fractions import Fraction as Q
import json
import spectroscopy as C

def run():
    reconstruct=[C.reconstruct(J) for J in (1,6,17,31)]
    raw=[C.raw_transfer(s,N,k,J,d) for s,N,k,J,d in
         ((0,7,1,12,5),(9,12,3,29,6),(31,9,7,51,8))]
    # Certified pre-horizon exact sweeps and post-horizon no-enumeration route.
    wind=[C.native_winding(J,s,N,k,near=2,limit=500) for J,s,N,k in
          ((12,1,7,2),(17,8,7,1),(5,8,7,2),(9,15,9,3))]
    assert wind[0]["chart"]["exact_range"] and not wind[-1]["chart"]["exact_range"]
    diagonals=[C.diagonal_band(s,N,k,W) for s,N,k,W in
               ((0,10,1,2),(0,12,2,3),(7,11,3,3),(29,10,1,4))]
    control=C.locked_diagonal(0,12,2,3)
    assert control["diagonal_flux"]>diagonals[1]["diagonal_flux"]
    # Same widths/degrees/staircase; different centers (not authentic source).
    assert control["locked_energy"]==C.K0
    tops=[C.topology(k) for k in (1,2,3,5)]
    torsion=[C.torsion_energy(z,k) for z,k in
             (([Q(0),Q(1,7),Q(3,11)],1),
              ([Q(0),Q(1,13),Q(5,17)],2),
              ([Q(0),Q(1,3)],3))]
    lifts=[]
    for s,N,k,h,R,J in ((0,20,1,1,2,25),(4,27,1,-1,2,35),(2,19,2,16,2,29),
                       (0,25,1,3,2,33)):
        a,eps=C.aperture(J);z=[16**(s+i)*a for i in range(N)]
        T=C.S.aphex([(16**k-1)*x for x in z])
        r=C.lift_bound(T,N,k,h,R);box=C.fourier_abs_square_box(z,h)
        assert box[1]<=r["character_bound"]**2
        lifts.append(dict(start=s,J=J,source_center=a,source_unknown=[Q(),eps],
                          bound=r,certified_center_fourier_squared=box))
    controls=[C.polynomial_control(J) for J in (1,2,4,6)]
    # All full integer windings give exactly zero averaged transverse off-diagonal.
    pair=C.pair_average(16,Q(1,71),Q(1,4));assert pair["average"]==0
    synthetic=C.winding_chart(Q(),Q(1,16),0,7,1,near=1,limit=500)
    assert synthetic["selected_range"][1]==C.K0
    return C.S.serial(dict(scope="native source/Gamma cut reconstruction, selected diagonal band with explicit unpaid flux",
                           reconstructed=reconstruct,raw_transfer=raw,winding=wind,
                           diagonal=diagonals,locked_diagonal=control,topology=tops,
                           torsion_energy=torsion,lift_bounds=lifts,polynomial_controls=controls,
                           full_winding=pair,locked_hypothesis=synthetic))
if __name__=="__main__":
    print(json.dumps(run(),sort_keys=True,separators=(",",":")))
