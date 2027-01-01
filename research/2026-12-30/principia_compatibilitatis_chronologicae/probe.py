"""Fixed-origin global atlas and raw-vs-dual chronology receipts."""
import argparse,json,hashlib,sys
from dataclasses import asdict,is_dataclass
from fractions import Fraction as F
from math import floor,lcm,prod

from observational_succ.talisman_chronological import *
from observational_succ.talisman_composition import late_anchors,anchored_lock,p_unit
from observational_succ.talisman_overlap import Overlap,certified_bank
from observational_succ.talisman_activation import power_age
from observational_succ.talisman_holography import integer_power
from observational_succ.talisman_history import history
from observational_succ.talisman_memory import completed_words
from observational_succ.talisman_realization import realize
from observational_succ.talisman_solenoidal_flux import primary_complement
from observational_succ.talisman_tensor import source_states

if hasattr(sys,"set_int_max_str_digits"):sys.set_int_max_str_digits(0)

def serial(x):
    if isinstance(x,F):return {"fraction":[str(x.numerator),str(x.denominator)]}
    if is_dataclass(x):return {"type":type(x).__name__,"fields":serial(asdict(x))}
    if isinstance(x,dict):return {str(k):serial(v) for k,v in x.items()}
    if isinstance(x,(tuple,list)):return [serial(v) for v in x]
    if type(x) in (int,bool,str) or x is None:return x
    raise TypeError(type(x))

def digest(x):
    return hashlib.sha256(json.dumps(serial(x),sort_keys=True,separators=(",",":")).encode()).hexdigest()

def bracket(iv):
    U=2**48
    return [F(floor(iv[0]*U),U),F(-floor(-iv[1]*U),U)]

def epoch_report(m,full):
    B,L,K=epoch(m)
    print("epoch",B,L,K,file=sys.stderr,flush=True)
    T=conductor_tower(2*B)
    data=atlas_energy(T,m)
    for j,iv in enumerate(data["intervals"]):
        t=T[B+j];u=F(t.scaled,t.D);lo,hi=tail_interval(t.n,8)
        assert max(iv[0],u+lo)<=min(iv[1],u+hi)
    path=data["signed"]
    assert sum(len(x[3]) for x in path["lags"])==K*B*(L-1)//2
    A=late_anchors(T,B,K,L)
    blocker=max((a.birth for a in A if a.blocks),default=0)
    assert all(r.cut>=blocker for r in data["relations"])
    # Validate overlap of atlas cropped energy and direct whole-window E.
    # Nonaligned crop within same epoch, two partial cells.
    a,b=B+1,2*B-1
    c=crop_bound(a,b,K,{m:data["energy"][1]})
    lo,hi,marks=energy_intervals(data["intervals"][1:-1],K)
    assert hi<=c["upper"]
    packet=dict(tower=T,data=data,anchors=A,crop=c,crop_energy=(lo,hi,marks))
    out=dict(B=B,L=L,K=K,energy=bracket(data["energy"]),signed=bracket(path["final"]),
             initial=bracket(path["initial"]),positive=bracket(path["positive"]),
             releases=[(i,*bracket(s)) for i,s in enumerate(path["shells"]) if s!=(0,0)],
             blocker=blocker,pairs=sum(len(x[3]) for x in path["lags"]),
             crop_direct=bracket((lo,hi)),crop_upper=bracket((c["upper"],c["upper"])),
             crop_boundary=c["error"],digest=digest(packet))
    if full:out["full"]=packet
    return out

def bank_report(X,full):
    bank=certified_bank(X)
    if len(bank)<2:raise ValueError(f"predeclared ineligible bank {X}")
    o=Overlap.replay(bank);B=o.start;N=B;K=4;t=power_age(B,41,20);L=integer_power(B,9,20)
    print("bank",X,B,file=sys.stderr,flush=True)
    T=conductor_tower(o.end)
    assert all(F(z.scaled,z.D)==F(o.scaled[z.n],o.D) for z in T)
    A=late_anchors(T,B,K,L)
    lock=anchored_lock(o,T,B,B//8,N,t,K,A)
    D=T[B].D
    orig=Origin(B,D,lock.delta)
    assert orig.numerator==lock.offset_numerator
    literal=Origin(B,D,F(0))
    branches=[]
    for name,tape,source in (("literal",source_states(o),literal),("lock",lock.tape,orig)):
        for n,v in enumerate(tape,B):
            dif=F(v-o.scaled[n],o.D)
            assert dif==source.advance(n,T[n].D).offset
        real=realize(o,2,scaled=tape);words=completed_words(o,2,scaled=tape)
        assert (real.completed.integer,real.completed.completed,real.completed.carry)==(words.integer,words.completed,words.carry)
        assert bool(real.origin[1][0])==(name=="lock") and not any(real.origin[1][1:])
        deck=primary_complement(o,tape);hist=history(o,2,scaled=tape)
        branches.append(dict(name=name,origin=source,tape=tape,real=real,words=words,
                             deck=deck,history=hist))
    # Rigid continuation cap from a fixed paid initial phase.
    U=F(T[B].scaled,D)
    lo,hi=tail_interval(B,N+t+10)
    iv=(U+lo,U+hi)
    cap=lock_run_cap(iv)
    lock_iv=(iv[0]+orig.offset,iv[1]+orig.offset)
    lock_cap=lock_run_cap(lock_iv)
    assert lock_cap is None or lock_cap>=N+t
    packet=dict(tower=T,bank=bank,ports=o.ports,taps=o.taps,anchors=A,lock=lock,
                literal_phase=iv,lock_phase=lock_iv,branches=tuple(branches))
    out=dict(X=X,B=B,Q=o.Q,anchor_count=len(A),D_bits=D.bit_length(),origin_den_bits=orig.odd_origin.denominator.bit_length(),
             lock_lower=bracket((lock.block_energy_lower,lock.block_energy_lower)),
             literal_cap=cap,lock_cap=lock_cap,
             fixed_grid_cap=fixed_grid_cap(iv,T[B//8].D),
             literal_carry=sum(bool(x) for x in branches[0]["words"].carry),
             lock_carry=sum(bool(x) for x in branches[1]["words"].carry),digest=digest(packet))
    if full:out["full"]=packet
    return out,orig

def cross_report(atl,full):
    # Unequal epoch apertures, both endpoint fragments, same native source.
    a,b,K=101,467,8
    T=conductor_tower(b)
    iv,tail=completed_intervals(T,a,b-a)
    E={x["B"].bit_length()-1:x["energy"][1] for x in atl}
    c=crop_bound(a,b,K,E)
    lo,hi,marks=energy_intervals(iv,K)
    assert hi<=c["upper"]
    packet=dict(tower=T,intervals=iv,tail=tail,crop=c,direct=(lo,hi,marks))
    out=dict(start=a,end=b,K=K,energy=bracket((lo,hi)),
             upper=c["upper"],boundary=c["error"],cells=len(c["cells"]),
             digest=digest(packet))
    if full:out["full"]=packet
    return out

def sparse_report():
    # Exact finite truncated nonnative sparse digits and certified tail.
    # No statistical inference from this calibration; analytic proof in CC-05.
    reports=[]
    for B in (64,256,1024,4096):
        K=epoch(B.bit_length()-1)[2];h=1
        while 16**h<B**2:h+=1
        bad=[];good=[]
        from math import isqrt
        for n in range(B,2*B):
            j=isqrt(n)+1;d=j*j-n
            if d<h:bad.append((n,d))
            else:good.append((n,d))
        err=F(16,15*16**h)
        chord=min(F(2),8*K*err)
        lower=max(F(0),1-2*(F(2*len(bad),B)+F(len(good),B)*chord))
        reports.append(dict(B=B,K=K,h=h,bad=len(bad),good=len(good),
                            ratio_lower=lower,marks_digest=digest((bad,good))))
    return reports

def main():
    p=argparse.ArgumentParser();p.add_argument("--full",action="store_true");a=p.parse_args()
    atl=[epoch_report(m,a.full) for m in (6,7,8,9)]
    banks=[bank_report(X,a.full) for X in (2240,2880,3520)]
    glue=[]
    for i,(r,o) in enumerate(banks):
        for s,p in banks[i+1:]:
            defect=o.defect(p)
            glue.append(dict(B=o.clock,C=p.clock,unwrapped_equal=defect==0,
                             circle_equal=defect.denominator==1,canonical_odd_equal=o.odd_origin==p.odd_origin,
                             defect_digest=digest(defect),**({"defect":defect} if a.full else {})))
            assert (defect.denominator==1)==(o.odd_origin==p.odd_origin)
    u,v,w=[o for _,o in banks]
    assert u.defect(w)==v.defect(w)+16**(w.clock-v.clock)*u.defect(v)
    print(json.dumps(serial(dict(atlas=atl,cross=cross_report(atl,a.full),
                                banks=[r for r,o in banks],glue=glue,
                                sparse=sparse_report())),sort_keys=True,indent=2))

if __name__=="__main__":main()
