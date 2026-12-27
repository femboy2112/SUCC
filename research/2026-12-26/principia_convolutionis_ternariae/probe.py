"""Deterministic exact receipt, no numerical phases or random orbit assumptions."""
from collections import Counter
from fractions import Fraction as F
from hashlib import sha256
from itertools import product
from pathlib import Path
import importlib.util
import json
import random
import sys
import spline as s

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0,str(ROOT))
from observational_succ.duck_bbp import forcing
spec=importlib.util.spec_from_file_location("native_gc",s.HERE.parent.parent /
    "2026-12-25/principia_gammae_computationalis/computational.py")
GC=importlib.util.module_from_spec(spec);spec.loader.exec_module(GC)


def encode(obj):
    return json.dumps(obj,sort_keys=True,separators=(",",":"),default=str)


def digest(rows):
    h=sha256()
    for row in rows:
        h.update((encode(row)+"\n").encode())
    return h.hexdigest()


def run():
    rng=random.Random(20261226)
    transfer_checks=0
    for Q,P,m in product((3,9),(3,9),range(1,6)):
        for r,i,o in product(range(Q*P),range(m),range(m)):
            assert s.refine_transfer(Q,P,m,r,i,o)==s.transfer(Q*P,m,r,i,o)
            transfer_checks+=1

    moment_checks=0
    for Q,m in product((3,9,27),range(1,7)):
        for r,c,ell in product(range(Q),range(m),range(m)):
            assert s.normalized_moment(Q,m,r,c,ell)==s.moment_formula(Q,m,r,c,ell)
            moment_checks+=1
    # Degree m independence fails, as predicted.
    q,m,r,c=3,2,0,0
    assert F(sum(d*d*q*q*s.transfer(q,m,r,c,d) for d in range(m)),q**(m-1))==6
    assert s.aperture_moment(q,m,2)==F(16,3)
    gamma=[]
    for width,a,b in product((3,9,27),(F(1,2),F(3,2),F(-2,3),F(2),F(4)),
                              (F(3),F(1,3),F(16),F(1,16))):
        native=GC.strobe(a,b,width,40)
        for k in range(40):
            assert native["fold"][k]==s.gamma_rail(a,width,k)*b**k
            assert native["fine"][k]==s.gamma_sew(a,width,k)*b**k
        gamma.append((width,str(a),str(b),list(map(str,native["fold"]))))
    full=[]
    counts=Counter()
    absent=[]
    # Holdout bank outside focused test seed interval; deterministic sampling.
    for x in [2*rng.randrange(10000,1000000)+1 for _ in range(600)]:
        w,xs=s.CC.itinerary(x,250)
        n=s.first_crossing(w)
        if n is None:
            absent.append(x)
            continue
        u=w[:n]
        record=s.first_crossing_receipt(u,x)
        assert record["word"]==u and record["margin"]==2**sum(u)*(x-xs[n])
        for terms,target in ((s.native_terms(u),s.CC.explicit(u)),(s.native_terms(u,x),record["margin"])):
            j=s.signed_journal(terms,record["k"]+3)
            assert j["value"]==target
            assert (j["quotient"],j["residue"])==divmod(target,3**(record["k"]+3))
        full.append((x,record))
        counts[record["k"]]+=1
    # Construct hostile long legal words with an arbitrarily long all-1 prefix,
    # then an exit just above the first coefficient crossing.
    long=[]
    long_records=[]
    for n in (16,64,256,1024,2048):
        A=n
        while 2**A<=3**n:A+=1
        w=(1,)*(n-1)+(A-n+1,)
        x,_=s.CC.cylinder(w)
        r=s.first_crossing_receipt(w,x)
        assert r["word"]==w
        assert r["carry"]==s.CC.explicit(w)
        long_records.append((x,r))
        long.append(dict(n=n,A=A,k=r["k"],birth=s.birth_bound(r["k"]),
                         margin_positive=r["margin"]>0, full_sha256=digest([(x,r)])))
    # Authentic source checkpoints and paired same-source readouts on all nonzero depths.
    maxk=max([r["k"] for _,r in full]+[r["k"] for r in long])
    rows={N:(R,D,L) for N,R,D,K,L in s.CC.talisman_rows(s.birth_bound(maxk))}
    for N,(R,D,L) in rows.items():
        assert sum(L)==15*forcing(N)
    phases=[]
    for x,r in full+long_records:
        k=r["k"]
        if not k:continue
        N=s.birth_bound(k); R,D,L=rows[N]; q=3**k
        assert D%q==0
        # only suffix terms, no full C, in the actual readout
        residue=s.suffix_residue(r["n"],r["A"],r["suffix"],k)
        z=s.masked_ternary(R,residue,q)
        assert z==r["residue"]
        assert s.reconstruct_carry(r["n"],r["A"],x,k,z)==r["carry"]
        phases.append((x,N,k,residue,str(s.CC.turn(R,F(1,q))),
                       str(s.CC.turn(R+residue,F(1,q)))))
    w,xs=s.CC.itinerary(27,100)
    n=s.first_crossing(w);record=s.first_crossing_receipt(w[:n],27)
    try:s.reconstruct_carry(n,record["A"],27,0,0)
    except ValueError as e:assert str(e)=="ambiguous carry interval"
    else:raise AssertionError("deleted ternary constraint unexpectedly certified")
    assert record["carry"]==1100931843921811423 and xs[n]==23
    assert s.gamma_rail(F(1,2),3,3)==F(-3,16)
    assert s.signed_journal((-1,),5)["residue"]==242
    assert s.signed_journal((-1,),5)["quotient"]==-1
    return dict(transfer_comparisons=transfer_checks,moment_comparisons=moment_checks,
                gamma_signed_moment_rates=[str(s.gamma_moment_rate(F(1,3),ell,1)) for ell in range(3)],
                strict_margin_sign_counts=dict(Counter("positive" if r["margin"]>0 else "negative" if r["margin"]<0 else "zero" for _,r in full)),
                gamma_donor_coefficients=len(gamma)*80,gamma_sha256=digest(gamma),
                holdout_seed_count=600,first_crossing_count=len(full),
                no_crossing_within_250=absent,suffix_depth_histogram=dict(counts),
                first_crossing_sha256=digest(full),
                long_word_certificates=long,
                authentic_rows=len(rows),same_source_phase_checks=len(phases),
                paired_phase_sha256=digest(phases),
                seed_27=record,seed_27_terminal=xs[n],
                negative_half_order="-3/16",deleted_ternary="ambiguous",
                signed_negative_control=dict(residue=242,quotient=-1))


if __name__=="__main__":
    print(json.dumps(run(),indent=2,sort_keys=True,default=str))
