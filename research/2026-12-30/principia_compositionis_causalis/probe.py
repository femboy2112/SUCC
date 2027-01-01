"""Fresh full-window exact revelation and primitive-anchor lock controls."""
import argparse,json,runpy,sys
from pathlib import Path
from math import gcd,lcm,prod,floor
from fractions import Fraction as F

from observational_succ.talisman_composition import *
from observational_succ.talisman_transcendence import conductor_tower,selected_energy,selected_shell_path,source_states
from observational_succ.talisman_overlap import Overlap,certified_bank
from observational_succ.talisman_activation import power_age
from observational_succ.talisman_holography import integer_power,native_boundary
from observational_succ.talisman_solenoidal_flux import primary_complement
from observational_succ.talisman_history import history
from observational_succ.talisman_memory import completed_words
from observational_succ.talisman_realization import realize

par=runpy.run_path(str(Path(__file__).resolve().parents[2]/"2026-12-30"/"principia_transcendentiae_observatoris"/"probe.py"))
digest,serial,down,up=(par[x] for x in ("digest","serial","down","up"))

def bounds(a):return (down(a[0]),up(a[1]))
def intersects(a,b):return max(a[0],b[0])<=min(a[1],b[1])

def native(X,full):
    bank=certified_bank(X)
    if len(bank)<2:
        raise ValueError(f"ineligible predeclared bank {X}")
    o=Overlap.replay(bank);B=o.start;N=B;K=4
    t=power_age(B,41,20);L=integer_power(B,9,20)
    T=conductor_tower(o.end)
    assert all(F(z.scaled,z.D)==F(o.scaled[z.n],o.D) for z in T)
    D=T[B].D;E=tuple(lcm(o.Q,z.D) for z in T[:B+1])
    R=revelation_table(D,E,K,L)
    A=late_anchors(T,B,K,L);P=prod(a.p for a in A)
    assert gcd(P,E[B//8])==1
    blocker=max((a.birth for a in A if a.blocks),default=0)
    assert all(r.cut>=blocker for r in R)
    lock=anchored_lock(o,T,B,B//8,N,t,K,A)
    common=dict(tower=T,conductors=E,relations=R,anchors=A,anchor_product=P,
                lock=lock,ports=o.ports)
    branches=[]
    for name,tape,offset in (("literal",source_states(o),0),("anchored_lock",lock.tape,lock.offset_numerator)):
        print(X,B,name,file=sys.stderr,flush=True)
        data=selected_energy(o,B,N,t,K,L,scaled=tape)
        group=selected_shell_path(T,o.Q,data,B,K,L)
        rows=data["rows"]
        direct=signed_lag_path(E,R,tuple(r.completed for r in rows),K,L)
        assert intersects(direct["initial"],group["first"])
        assert intersects(direct["final"],group["final"])
        assert intersects(direct["final"],data["energy"])
        assert intersects(direct["positive"],group["positive"])
        changes={r:ds for r,p,lo,hi,ds in group["events"][1:]}
        for r,shell in enumerate(direct["shells"]):
            if r:
                assert intersects(shell,changes.get(r,(F(0),F(0))))
                assert r>=blocker or shell==(0,0)
        raw=F(tape[0],o.D);a=D*raw;assert a.denominator==1
        anchor_marks=tuple((a0.p,p_unit(a0.p*raw,a0.p),a0.residue) for a0 in A)
        assert all(u==v for p,u,v in anchor_marks)
        orbit=tuple((rel,orbit_residue(D,int(a),rel.k*(16**rel.lag-1)*16**t))
                    for rel in R)
        assert all(rel.q==q for rel,(q,w,rem) in orbit)
        # Each anchored p-component is the same for every late raw lag;
        # it is nontrivial at a common blocker, independent of phase lock.
        pmarks=tuple((anc.p,rel.k,rel.lag,
                      p_unit(anc.p*raw*rel.k*(16**rel.lag-1)*16**t,anc.p))
                     for anc in A for rel in R)
        assert all(v!=0 for p,k,d,v in pmarks if any(anc.p==p and anc.blocks for anc in A))
        # Independently carry completed phase from B using exact BBP tail
        # interval (geometric tail, not the Newton birth evaluator).
        lo,hi=tail_interval(B,N+t+10)
        for j,row in enumerate(rows):
            iv=(16**(t+j)*(raw+lo),16**(t+j)*(raw+hi))
            assert intersects(row.completed,iv)
        real=realize(o,2,scaled=tape);words=completed_words(o,2,scaled=tape)
        assert (real.completed.integer,real.completed.completed,real.completed.carry)==(words.integer,words.completed,words.carry)
        assert bool(real.origin[1][0])==(name!="literal") and not any(real.origin[1][1:])
        for row in rows:
            lo,hi=row.completed;w=words.completed[row.n+t-o.start]
            assert any(v%256==w for v in range(floor(256*lo),floor(256*hi)+1))
        if name=="anchored_lock":
            assert data["energy"][1]>=K*lock.block_energy_lower
        packet=dict(data=data,group=group,direct=direct,orbit=orbit,anchor_marks=anchor_marks,
                    prime_lag_marks=pmarks,offset=offset,residue_marks=tuple((r,e,offset%e) for r,e in enumerate(E)),
                    tape=tape,deck=primary_complement(o,tape),realization=real,words=words,
                    history=history(o,2,scaled=tape),boundary=native_boundary(o,B,11,5,scaled=tape),taps=o.taps)
        item=dict(name=name,energy=bounds(data["energy"]),direct=bounds(direct["final"]),
                  positive=bounds(direct["positive"]),group_positive=bounds(group["positive"]),
                  signed_shells=tuple((r,*bounds(v)) for r,v in enumerate(direct["shells"]) if v!=(0,0)),
                  carry_count=sum(bool(c) for c in words.carry),pair_count=sum(len(x[3]) for x in direct["lags"]),
                  digest=digest(packet))
        if full:item["full"]=packet
        branches.append(item)
    counts={r:sum(x.cut==r for x in R) for r in sorted({x.cut for x in R})}
    out=dict(X=X,B=B,N=N,K=K,L=L,t=t,mu=F(K*((N+L-1)//L),N),
             blocker=blocker,anchors=A,anchor_bits=P.bit_length(),free_grid_bits=lock.S.bit_length(),
             lock_lower=down(lock.block_energy_lower),lock_turn=up(lock.turn_bound),relation_counts=counts,
             cases=branches,common_digest=digest(common))
    if full:out["full_common"]=common
    return out

def scan(B):
    K=integer_power(B,2,5);L=integer_power(B,9,20)
    T=conductor_tower(B)
    A=late_anchors(T,B,K,L)
    E=tuple(z.D for z in T)
    R=revelation_table(T[-1].D,E,K,L)
    b=max((a.birth for a in A if a.blocks),default=0)
    assert all(r.cut>=b for r in R)
    return dict(B=B,K=K,L=L,anchors=len(A),blockers=sum(a.blocks for a in A),latest_blocker=b,
                first_release=min((r.cut for r in R),default=B),release_count=len({r.cut for r in R}),
                marks_digest=digest((A,R)))

def main():
    p=argparse.ArgumentParser();p.add_argument("--full",action="store_true");a=p.parse_args()
    print(json.dumps(serial(dict(native=[native(X,a.full) for X in (1920,2560,3200)],
                                scan=[scan(B) for B in (128,256,512,1024,2048)])),indent=2,sort_keys=True))
if __name__=="__main__":main()
