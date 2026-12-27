"""Deterministic exact receipt, independent arithmetic seed holdouts."""
from fractions import Fraction as Q
from pathlib import Path
from hashlib import sha256
from random import Random
import json
import orientation as O

def run():
    fields=0
    for p in (11,13):
        for r in (1,2,3):
            for d in (-p**r,-p**(r-1),-60,-5,0,1,2,p**(r-1),p**r):
                O.prime_direct(p,r,d);fields+=1
    energies=0
    for d in range(143):
        for s in (-1,1):
            assert O.direct_energy(d,s)==O.tensor_reduce({(0,0):O.mixed_report(d)["energy_plus"]})
            energies+=1
    rng=Random(0x11281311);raw=sha256();checks=0;certs=0;corecerts=0;ports=0;osc=0
    row=O.RT.source()
    for j in range(384):
        x=2*rng.randrange(1,2**30)+1;n=rng.randrange(1,26)
        h=O.prefix_history(x,n)
        # Independent literal accelerated replay (not DT.signed_trace).
        cur=x;C=0;P=1;V=0;U=0;ws=[]
        for a,y in zip(h["word"],h["states"][1:]):
            z=3*cur+1;b=0
            while z%2==0:z//=2;b+=1
            assert (a,y)==(b,z)
            C=3*C+P;P*=2**b;V+=b;U+=55-34*min(b,3);cur=z;ws.append(b);checks+=1
        assert C==h["event"].C and V==h["event"].V and U==h["U2"]
        if j<64:
            O.gamma(h,Q(j%5+1,2),Q(2,7))
            O.RT.ports(h["word"],h["event"].q,row)
            O.kick_port(h["word"][0],row);ports+=1
        if j<48:
            a=h["word"][0];state=tuple(sorted((rng.randrange(26),rng.randrange(1,4)) for _ in range(3)))
            O.perm_commutator(a);O.RT.oscillator_intertwiner(O.GT.Mark.step(a),state,j%5-2)
            osc+=1
        certs+=h["certificate"];corecerts+=h["core_certificate"]
        raw.update(json.dumps([x,n,ws,cur,C,V,U,h["certificate"],h["core_certificate"]],separators=(",",":")).encode()+b"\n")
    # Independent exact finite-window enumeration.
    windows=[]
    for n,D in ((3,9),(6,12),(8,14)):
        counts={};bad=0
        for x in range(1,2**(D+1),2):
            cur=x;V=0;U=0;hit=x==1
            for _ in range(n):
                z=3*cur+1;a=(z&-z).bit_length()-1;cur=z//2**a
                V+=a;U+=55-34*min(a,3);hit|=cur<x or cur==1
            if V<=D:counts[U]=counts.get(U,0)+1
            bad+=not hit
        assert counts==O.bounded_cylinder_counts(n,D)
        if n>=6:assert Q(bad,2**D)<=O.finite_window_bound(n,D)
        windows.append(dict(n=n,D=D,seeds=2**D,no_descent_or_root=bad,within_aperture=sum(counts.values()),tail=2**D-sum(counts.values())))
    probs={}
    for n in (8,16,32,64,128):
        hist=O.geometric_class_distribution(n)
        obs=Q(sum(w for u,w in hist.items() if u>=0),4**n)
        assert obs<=O.concentration()["strong"]**n
        probs[str(n)]=str(obs)
    adversary=[]
    for n in (3,8,16,32):
        h=O.all_ones(n);adversary.append(dict(n=n,x=h["states"][0],end=h["states"][-1],debt=h["E"]))
    a=O.kick(1);b=O.kick(6)
    assert all(O.mixed_report(a["K"],r,s)==O.mixed_report(b["K"],r,s) for r in range(1,5) for s in range(1,5))
    assert O.mixed_index(a["K"],60,1,1,O.RT.odd_source(1,1))["index"]!=O.mixed_index(b["K"],60,1,1,O.RT.odd_source(1,1))["index"]
    return dict(prime_power_exact_checks=fields,mixed_energy_checks=energies,signed_positive_seed_holdouts=384,
      literal_turn_checks=checks,first_descent_certificates=certs,core_entry_certificates=corecerts,
      gamma_talisman_checks=ports,oscillator_checks=osc,history_digest=raw.hexdigest(),
      windows=windows,haar_bad_upper_events=probs,concentration={k:str(v) for k,v in O.concentration().items()},
      core_budget=O.core_budget(),adversary=adversary,
      gate_positive_control={k:O.prefix_history(13,3)[k] for k in ("states","certificate","core_certificate")},
      all_depth_aggregate_alias=dict(a=[1,6],kick=[a["K"],b["K"]],debt=[a["debt"],b["debt"]]),
      scope="exact signed finite gate and counting theorem; no seed-wise infinite coercivity proved")
if __name__=="__main__":
    result=run()
    Path(__file__).with_name("receipt.json").write_text(json.dumps(result,indent=2)+"\n")
    print(json.dumps({k:v for k,v in result.items() if k not in ("concentration","haar_bad_upper_events")},indent=2))
