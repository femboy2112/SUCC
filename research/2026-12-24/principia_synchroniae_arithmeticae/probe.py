"""Deterministic exact receipt. All large fractions retained, not float estimates."""
from fractions import Fraction as Q
import json
from pathlib import Path
import synchrony as S

def run():
    blocks=[S.phase_block(n,k,g,h,J) for n,k,g,h,J in
            ((0,1,1,Q(1),6),(4,3,2,Q(-5,16),15),
             (15,2,3,Q(3),25),(31,7,4,Q(1,16),49))]
    # Composition, common ultimate boundary, and sign reversal.
    a=S.phase_block(11,5,2,Q(5,16),28)
    b=S.phase_block(13,5,3,a["q"],28)
    c=S.phase_block(11,5,5,a["h"],28)
    assert a["accrued_phase_increment"]+b["accrued_phase_increment"]==c["accrued_phase_increment"]
    assert a["future_phase_increment"]+b["future_phase_increment"]==c["future_phase_increment"]
    assert a["completed_phase"]==b["completed_phase"]==c["completed_phase"]
    # Losing the deck at the finer fractional label gives a real phase error.
    x=blocks[-1]; delta=x["q"]*(x["raw_lags"][1] % 1-x["raw_lags"][1])
    assert delta%1 !=0
    # Genuine Gamma law from source; collision of asymptotic profile is NOT
    # equality of the full normalized law at finite scale.
    gamma_rows=[S.gamma_calibration(n,k,g) for n,k,g in
                ((0,1,1),(7,1,1),(31,1,1),(127,1,1),(1023,1,1),
                 (17,7,3),(91,13,5),(100,101,3))]
    for ga,gb in zip(gamma_rows[:4],gamma_rows[1:5]):
        assert ga["universal_TV_cap"]>gb["universal_TV_cap"]
        assert ga["signature"]!=gb["signature"]
    bank={(1,0):(Q(1,3),Q(-1,7)),(-5,2):(Q(2,5),Q(1,11)),
          (3,-1):(Q(-2,9),Q(4,7)),(7,4):(Q(4,13),Q(-7,17))}
    bank_report=S.bank_receipt(bank,3,2,3,19)
    assert bank_report["memory_energy"]>0 and bank_report["readout_energy"]>0
    # Uncompensated Gamma/chronological weights produce different energies;
    # replacing the clock mark or dropping negative depths is detectable.
    bare={(u,d-3):v for (u,d),v in bank.items()}
    assert S.energy(bare,6,2)!=bank_report["invariant_energy_div_2pi2"]
    # A cancelled endpoint can coexist with a nonzero signed interior error.
    # Locked rational complete path with same forcing uses an inadmissible
    # homogeneous remainder, not the native analytic FUCC boundary.
    bad=[]
    for n in range(7):
        u=S.D.lifted_orbit(n); v=-u
        bad.append(dict(n=n,U=u,guessed_FUCC=v,completed=u+v))
        if n:assert v<0 and v==16*bad[-2]["guessed_FUCC"]-S.D.forcing(n)
    locked=S.aphex([Q()]*16)
    uniform=S.aphex([Q(i,16) for i in range(16)])
    assert locked==S.N.cap(16) and uniform==0
    # Uniform 16-grid is not Haar. It passes the transverse test once,
    # but shifts to a point. The boundary/chronological hypothesis is essential.
    collapsed=S.aphex([Q(i) for i in range(16)])
    assert collapsed==locked
    charts=[S.lag_chart(start,N,k,J) for start,N,k,J in
            ((0,9,1,15),(2,17,3,27),(21,24,5,58),(5,37,2,51))]
    max_J=max([x["J"] for x in blocks]+[x["J"] for x in charts]+[28])
    return S.serial(dict(scope="exact phase, Gamma source, arithmetic metric and selected lag Green; not normality",
                         phase_blocks=blocks,composition=[a,b,c],deck_mutation=delta,
                         gamma=gamma_rows,bank=bank_report,uncompensated_energy=S.energy(bare,6,2),
                         atom_pairs=[S.atom_pair(h,D,L) for h,D,L in ((1,7,16),(-3,13,16),(7,29,3),(2,4,5))],
                         lag_charts=charts,source_lane_journal=[S.C.lanes(n) for n in range(max_J)],
                         full_homogeneous_boundary_rival=bad,
                         controls=dict(locked=locked,uniform_grid=uniform,collapsed_grid=collapsed)))

if __name__=="__main__":
    print(json.dumps(run(),sort_keys=True,indent=2))
