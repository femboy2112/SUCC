"""Exact compact replay; --full exposes original tapes and algebraic marks."""
import argparse,json,hashlib,sys
from dataclasses import asdict
from fractions import Fraction as F
from math import comb
from random import Random
from observational_succ.talisman_pascal_growth import (
    integer_zero_cut,root_trace,seed_for_bits,parity_replay,integer_parity_cohort,
    growth,pair_lags,native_ladder,native_pair,completed_bands,return_profile,
)
from observational_succ.talisman_overlap import Overlap,certified_bank,aperture
from observational_succ.talisman_tensor import source_states
from observational_succ.talisman_extension import literal_force_lock
from observational_succ.talisman_history import seam_control
from observational_succ.talisman_existential import origin_ledger
from observational_succ.talisman_logarithm import log_transport
from observational_succ.talisman_coherence import exact_origin

if hasattr(sys,"set_int_max_str_digits"):sys.set_int_max_str_digits(0)

def unpack(x):
    if hasattr(x,"__dataclass_fields__"):return unpack(asdict(x))
    if isinstance(x,dict):return {k:unpack(v) for k,v in x.items()}
    if isinstance(x,(list,tuple)):return [unpack(v) for v in x]
    return x

def digest(x):
    return hashlib.sha256(json.dumps(unpack(x),sort_keys=True,separators=(",",":"),default=str).encode()).hexdigest()

def summary(g):
    return (g.depth,g.parent_collision,g.child_collision,g.collision_factor,
            g.mass_excess,g.square_excess,g.diagonal)

def native(X,full):
    o=Overlap.replay(certified_bank(X)); d=2; M=16**d
    actual=source_states(o);assert exact_origin(o)==actual[0]
    lock=literal_force_lock(o,M,X//8); seam,target=seam_control(o)
    profiles=tuple(return_profile(o,h) for h in range(1,o.N))
    # Finite threshold is exact 1/3, not the asymptotic eta schedule.
    heavy=tuple(h for h,p in enumerate(profiles,1) if 3*sum(r for _,_,r in p)>=len(p))
    any_return=tuple(h for h,p in enumerate(profiles,1) if any(r for _,_,r in p))
    assert any_return  # positive calibration, unlike the 1/3 threshold
    incidence=sum(sum(r for _,_,r in p) for p in profiles)
    assert incidence==sum((o.N-1)//p.order for p in o.ports)
    assert len(heavy)*len(o.ports)<=3*incidence
    short=tuple(range(1,min(o.N,1+o.N//M)))
    exc=tuple(sorted(set(heavy)|set(short)))
    cases={}
    for name,vals in (("literal",actual),("wrong_entry",lock.scaled),("seam",seam)):
        H,done,threshold,raw,complete=native_ladder(o,d,vals)
        bands=completed_bands(done.completed,d)
        assert bands[-1].fine_energy==M*complete[-1].child_collision
        receipts=[];transport=[];positive_return=[]
        for j in range(d):
            W=H.words[j];Y=tuple(b-16*a for a,b in zip(W,H.words[j+1]))
            L=pair_lags(W,Y,exc)
            wc=tuple(w//16**(d-j) for w in done.completed)
            ec=tuple(w//16**(d-j-1)%16 for w in done.completed)
            K=pair_lags(wc,ec,exc)
            assert L.mass_excess==raw[j].mass_excess and K.mass_excess==complete[j].mass_excess
            receipts.append((L,K));transport.append(log_transport(o,H,j,scaled=vals))
            # Reuse exact raw and completed signed-lag arrays for a second,
            # nonempty, at-least-one-return calibration.
            record=[]
            for R,G in ((L,raw[j]),(K,complete[j])):
                bound=30*min(F(1,2),F(len(any_return)*len(G.counts),o.N))
                signed=sum(R.signed_lags[h] for h in any_return)
                absolute=sum(abs(R.signed_lags[h]) for h in any_return)
                assert abs(signed)<=absolute<=bound
                record.append((signed,absolute,bound))
            positive_return.append(record)
        impulse=origin_ledger(o,vals)
        assert bool(impulse[1][0])==(name!="literal") and not any(impulse[1][1:])
        edges=[native_pair(o,n,h,vals) for h in (1,3,min(o.N-1,19))
               for n in (o.start,o.end-h)]
        marks={"states":vals,"D":o.D,"L":o.L,"Q":o.Q,"ports":o.ports,
            "signed_taps":o.taps,"original_scaled":o.scaled,"history":H,"completed":done,
            "thresholds":threshold,"origin":impulse,"root_growth_raw":raw,
            "root_growth_completed":complete,"bands":bands,"pair_lags":receipts,
            "transport":transport,"gamma_talisman_edges":edges}
        cases[name]={"origin_nonzero":bool(impulse[1][0]),"seams":H.seam_starts,
            "completion_changes":sum(bool(t) for t in threshold),"raw":list(map(summary,raw)),
            "completed":list(map(summary,complete)),
            "bands":[(b.depth,b.prefix_energy,b.suffix_energy,b.fine_energy,b.new_band,b.boundary) for b in bands],
            "lag_splits":[[(r.diagonal,r.exception_value,r.exception_bound,r.remaining) for r in pair] for pair in receipts],
            "any_return_calibration":positive_return,
            "raw_sha256":digest(marks)}
        if full:cases[name]["marks"]=unpack(marks)
    assert target in cases["seam"]["seams"]
    out={"X":X,"N":o.N,"bank":[p.p for p in o.ports],"depth":d,"prescribed":aperture(X),
         "incidence":incidence,"heavy":heavy,"any_return":any_return,"short":short,"exception":exc,
         "profiles_sha256":digest(profiles),"cases":cases}
    if full:out["profiles"]=profiles
    return out

def main():
    a=argparse.ArgumentParser();a.add_argument("--full",action="store_true");args=a.parse_args()
    rng=Random(988127)
    roots=[integer_zero_cut(m) for m in (8,16,32,64)]
    traces=[]
    for _ in range(80):
        m=rng.choice((4,8,16,32));c=tuple(rng.randrange(-50,75) for _ in range(m))
        tr,rows=root_trace(c,m)
        assert tr==sum((x-y)**2 for i,x in enumerate(c) for y in c[i+1:])
        traces.append((c,tr,rows))
    cohorts=[]
    for A,start,extra in ((7,-117,0),(8,353,13),(9,836,0),(10,-821,29)):
        r,marks,q=integer_parity_cohort(start,2**A+extra,A)
        for n,bits,k,trajectory in marks:
            assert seed_for_bits(bits)[0]==n%2**A
        if not extra:assert sum(c*c for c in r)==comb(2*A,A)
        cohorts.append({"A":A,"start":start,"extra":extra,"rank":r,"q_r":q,"digest":digest(marks),
                        **({"marks":unpack(marks)} if args.full else {})})
    synthetic=[]
    for _ in range(55):
        N=rng.randrange(10,84);m=rng.choice((2,4,16));W=tuple(rng.randrange(6) for _ in range(N))
        Y=tuple(rng.randrange(m) for _ in W);E=tuple(h for h in range(1,N) if h%5==0)
        g=growth(W,Y,m=m);l=pair_lags(W,Y,E,m)
        assert g.mass_excess==l.mass_excess
        synthetic.append((W,Y,g,l))
    spikes=[]
    for d in (4,8,16,32):
        M=16**d;e=F(1,d);C=(1-e*e)/M+e*e
        spikes.append((d,e,C,M*C))
    x={"roots_holdouts":len(roots),"root_digest":digest(roots),"trace_holdouts":len(traces),
       "trace_digest":digest(traces),"cohorts":cohorts,"pair_holdouts":len(synthetic),
       "pair_digest":digest(synthetic),"spike_controls":spikes,
       "native":[native(X,args.full) for X in (1808,2688,3456)]}
    if args.full:x.update(roots=roots,traces=traces,synthetic=unpack(synthetic))
    print(json.dumps(x,sort_keys=True,indent=2,default=str))

if __name__=="__main__":main()
