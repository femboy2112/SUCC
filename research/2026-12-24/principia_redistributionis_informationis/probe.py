"""Pinned parent cross-checks and exact positive/negative controls."""
from pathlib import Path
import json
import importlib.util
from fractions import Fraction as Q
from redistribution import *
from poles import pole_probe

def module(name,p):
    s=importlib.util.spec_from_file_location(name,p);m=importlib.util.module_from_spec(s)
    s.loader.exec_module(m);return m

def run():
    root=Path(__file__).resolve().parents[3]
    D=module("ir_duck",root/"observational_succ/duck_bbp.py")
    C=module("ir_ct",root/"research/2026-12-24/principia_consensus_tomographiae/agreement.py")
    G=module("ir_rg",root/"research/2026-12-23/principia_reciprocitatis_geometricae/probe.py")
    pole_data=pole_probe(G)
    for j in range(1,151):assert force(j)==D.forcing(j)==C.pole(j)
    checks=[]
    for n,J in ((0,12),(1,14),(5,19),(15,32),(37,52),(59,76),(101,119)):
        lo,hi=completion_box(n,J)
        assert (lo,hi)==tuple(B**n*accrued(n)+x for x in D.tail_interval(n,J-n))
        assert B**n*accrued(n)==D.lifted_orbit(n)
        nlo,nhi=completion_box(n,J+1)
        assert lo<nlo<nhi<hi
        for z in (Q(0),terminal_bound(J)/3,terminal_bound(J)):
            u,t=branch(n,J,z)
            assert t==back(n,J,z)
            assert u+t==B**n*(accrued(J)+z/B**J)
            if n<J:
                u2,t2=branch(n+1,J,z)
                assert (u2,t2)==(B*u+force(n+1),B*t-force(n+1))
        past,future,unknown=allocation(n,J)
        assert past+future==accrued(J)
        digits=digit_certificate(n,J)
        assert digits is not None
        assert digits["digit"]==C.record(n,1,J-n)["word"]
        checks.append(dict(n=n,J=J,completion=[str(lo),str(hi)],
                           past=str(past),future=str(future),unknown_upper=str(unknown),
                           digit=digits))
    residual=[]
    for n,J in ((0,5),(17,24),(53,61)):
        z=terminal_bound(J)/3
        good=[back(i,J,z) for i in range(n,J+1)]
        e,h=residual_check(n,J,good);assert not any(e)
        bad=good[:];bad[1]+=Q(1,103)
        em,hm=residual_check(n,J,bad)
        assert any(em) and hm==h  # cancellation may hide mutation from endpoint, signed ledger does not
        residual.append(dict(n=n,J=J,good=list(map(str,good)),mutated=list(map(str,bad)),
                             signed_defects=list(map(str,em)),endpoint=str(hm)))
    rivals=[rival_receipt(n,last) for n,last in ((2,8),(7,11),(13,17),(23,27))]
    for q in rivals:
        n=q["N"];alpha=Q(q["rational_total"])
        a,b=completion_box(0,n)
        assert a<alpha<b
        assert alpha==rival_total(n)
    xor=predictive_debt([0,1,1,0],[0,0,1,1],[0,1,0,1],2)
    redundant=predictive_debt([0,1,0,1],[0,1,0,1],[0,1,0,1],2)
    independent=predictive_debt([0,1,0,1],[0]*4,[0]*4,2)
    assert xor==(0,0,Q(1,2),Q(1,2),Q(1,2))
    assert redundant==(Q(1,2),Q(1,2),0,0,Q(1,2))
    assert independent==(0,0,0,0,0)
    carry_controls=[exact_deck_control(u,Q(1,64),Q(1,8)) for u in (0,Q(13,256),Q(127,128),Q(63,64))]
    assert [(c,d) for c,d,_,_ in carry_controls]==[(0,0),(0,1),(1,0),(1,1)]
    return dict(pole_resolvent=pole_data,carry_controls=carry_controls,report_controls={k:list(map(str,v)) for k,v in (("xor",xor),("redundant",redundant),("independent",independent))},source_poles=150,native_rows=checks,residual_mutations=residual,rival_controls=rivals,
                scope="exact rational controls, rival differs from authentic source; no normality conclusion")

if __name__=="__main__":
    print(json.dumps(run(),sort_keys=True,separators=(",",":")))
