"""Native RO collision atlas, fixed zero-origin flat-force deformation."""
import argparse,sys,json,hashlib
from dataclasses import fields,is_dataclass
from fractions import Fraction as F
from math import floor,lcm,gcd
from collections import Counter

from observational_succ.talisman_origin_rigidity import *
from observational_succ.talisman_overlap import certified_bank,Overlap
from observational_succ.talisman_composition import late_anchors,p_unit,revelation_table
from observational_succ.talisman_activation import energy_intervals
from observational_succ.talisman_chronological import epoch
from observational_succ.talisman_existential import origin_ledger
from observational_succ.talisman_solenoidal_flux import primary_complement

if hasattr(sys,"set_int_max_str_digits"):sys.set_int_max_str_digits(0)

def serial(x):
    if isinstance(x,F):return {"fraction":[str(x.numerator),str(x.denominator)]}
    if is_dataclass(x):return {"type":type(x).__name__,"fields":{f.name:serial(getattr(x,f.name)) for f in fields(x)}}
    if isinstance(x,dict):return {str(k):serial(v) for k,v in x.items()}
    if isinstance(x,(list,tuple)):return [serial(v) for v in x]
    if type(x) in (int,str,bool) or x is None:return x
    raise TypeError(type(x))

def digest(x):
    # Chunk top-level records to avoid materializing huge JSON documents.
    h=hashlib.sha256()
    for v in x:
        b=json.dumps(serial(v),sort_keys=True,separators=(",",":")).encode()
        h.update(len(b).to_bytes(8,"big"));h.update(b)
    return h.hexdigest()

def enclosure(iv):
    Q=2**48
    return F(floor(iv[0]*Q),Q),F(-floor(-iv[1]*Q),Q)

def primes_of(n):
    p=2;out=[]
    while p*p<=n:
        if n%p==0:
            out.append(p)
            while n%p==0:n//=p
        p+=1 if p==2 else 2
    if n>1:out.append(n)
    return tuple(out)

def birth_audit(T,V):
    marks=[]
    for r in V:
        n=r.n;t=T[n]
        assert r.D==t.D and r.modified_force>0
        assert r.D%r.correction_grid==0
        for p in primes_of(t.ratio):
            e=1;d=t.D
            while d%p==0:d//=p;e*=p
            x=p_unit(e*F(t.scaled,t.D),p);y=p_unit(e*F(r.scaled,r.D),p)
            assert x==y and x
            f=p_unit(e*t.force,p);g=p_unit(e*r.modified_force,p)
            assert f==g
            marks.append((n,p,e,x,y,f,g))
    return tuple(marks)

def intervals(T,target,B,N,raw,M,branch):
    out=[];words=[];done=[];depths=[]
    for n,r in zip(range(B,B+N),raw):
        w=raw_word(n,r.D,r.scaled,M);depth=B+N+12
        while depth<len(T):
            iv=completed_native(T,n,depth) if branch=="literal" else completed_sparse(target,n,depth)
            c=floor_bracket(iv,M)
            if c is not None:break
            depth+=8
        else:raise ValueError(f"ambiguous word {branch} {n}")
        u=F(w.scaled,w.D)
        cap=source_tail_budget(n)*(1 if branch=="literal" else F(3,2))
        assert 0<=iv[0]-u<=iv[1]-u<=cap and M*cap<1
        words.append(w);out.append(iv);done.append(c);depths.append(depth)
    return tuple(words),tuple(out),tuple(done),tuple(depths)

def atlas_case(T,V,target,m,full):
    B,L,K=epoch(m);M=word_aperture(K)
    D=T[B].D;E=tuple(t.D for t in T[:B+1]);R=revelation_table(D,E,K,L)
    A=late_anchors(T,B,K,L);blocker=max((a.birth for a in A if a.blocks),default=0)
    assert all(r.cut>=blocker for r in R)
    # If no initial diagonal cert, keep that result rather than invent one.
    initial_diagonal=all(r.cut>0 for r in R)
    print("atlas",B,L,K,"blocker",blocker,file=sys.stderr,flush=True)
    rows=[]
    for name,raw in (("literal",T[B:2*B]),("flat_sparse",V[B-1:2*B-1])):
        W,iv,C,depths=intervals(T,target,B,B,raw,M,name)
        steps=tuple(quotient_step(a,b,T[b.clock].force if name=="literal" else V[b.clock-1].modified_force)
                    for a,b in zip(W,W[1:]))
        report=count_atlas(W,C,L,K,H=max(1,(M.bit_length()-1)//4),pair_marks=True)
        # Independent all-pair integer test, including order and diagonal.
        brute=sum(a.residue==b.residue for j in range(0,B,L)
                  for a in W[j:j+L] for b in W[j:j+L])
        assert brute==report["raw_sq"]
        stages=[]
        for grid in (4096,16384):
            marks=[];lo=hi=F(0)
            for j in range(0,B,L):
                x,y,receipt=energy_intervals(iv[j:j+L],K,grid)
                lo+=F(L,B)*x;hi+=F(L,B)*y
                marks.append((j,j+L,x,y,receipt))
            stages.append((grid,lo,hi,tuple(marks)))
            if not initial_diagonal or lo>F(K,L) or hi<F(K,L):
                break
        bound=spectral_collision_bounds(report["completed_charge"])
        assert 1+lo>=bound[0]
        assert 1+hi<=bound[1]
        shell=(lo-F(K,L),hi-F(K,L)) if initial_diagonal else None
        pmarks=tuple((a.p,p_unit(a.p*F(raw[0].scaled,raw[0].D),a.p),a.residue) for a in A)
        assert all(x==y for _,x,y in pmarks)
        # Paid lag law checked on first/last and medium pairs of every cell.
        lag_marks=[]
        for i in range(0,B,L):
            for d in sorted({1,max(1,L//2),L-1}):
                if d>=L:continue
                n=W[i].clock
                fs=tuple(T[j].force if name=="literal" else V[j-1].modified_force
                         for j in range(n+1,n+d+1))
                receipt=lag_collision(W[i],W[i+d],fs)
                assert receipt[-1]==(W[i].residue==W[i+d].residue)
                lag_marks.append((n,d,fs,receipt))
        pkt=[report,iv,depths,steps,tuple(stages),pmarks,tuple(lag_marks)]
        result=dict(name=name,N=B,M=M,raw_charge=report["raw_charge"],
                    completed_charge=report["completed_charge"],short_charge=report["short_charge"],
                    long_charge=report["long_charge"],diag_charge=report["diag_charge"],
                    carry_count=report["carry_count"],raw_pairs=report["raw_sq"],lag_checks=len(lag_marks),
                    grids=tuple((g,enclosure((lo0,hi0))) for g,lo0,hi0,_ in stages),
                    energy=enclosure((lo,hi)),signed=enclosure(shell) if shell else None,
                    digest=digest(pkt))
        if full:result["full"]=pkt
        rows.append(result)
    out=dict(B=B,L=L,K=K,blocker=blocker,anchor_count=len(A),initial_diagonal=initial_diagonal,
             release_cuts=tuple(sorted({r.cut for r in R})),cases=rows,
             common_digest=digest((E,R,A)))
    if full:out["full_common"]=(E,R,A)
    return out

def bank_case(T,V,X,full):
    bank=certified_bank(X)
    if len(bank)<2:return dict(X=X,ineligible=True)
    o=Overlap.replay(bank);B=o.start
    print("bank",X,B,o.end,file=sys.stderr,flush=True)
    assert o.end<=len(V)
    marks=[];pairs=[];tape=[]
    for n in range(B,o.end+1):
        t=T[n];f=V[n-1]
        assert F(t.scaled,t.D)==F(o.scaled[n],o.D)
        v=o.D*F(f.scaled,f.D)
        assert v.denominator==1 and (int(v)-o.scaled[n])%o.Q==0
        delta=F(f.scaled,f.D)-F(t.scaled,t.D)
        assert delta==16**n*f.accumulated
        z=int(v);tape.append(z)
        prim=tuple(o.D*p.primary(n) for p in o.ports)
        assert all(a.denominator==1 for a in prim)
        a=sum(map(int,prim));b=z-a
        wind,rem=divmod(z,o.D);comp,port=divmod(rem,o.Q)
        assert z==(wind*o.L+comp)*o.Q+port
        if pairs:
            x,y=pairs[-1]
            assert a==16*x and b==16*y+o.D*f.modified_force
        pairs.append((a,b))
        marks.append((n,t.scaled,t.D,f.scaled,f.correction,f.modified_force,
                      z,o.scaled[n],delta,o.Q,port,wind,comp,prim,
                      tuple((p.p,p.order,p.label(n),z%p.p) for p in o.ports)))
    ledger=origin_ledger(o,tape)
    assert ledger[1][1:]==tuple(V[n-1].correction for n in range(B+1,o.end+1))
    assert ledger[2]==tuple(V[n-1].accumulated for n in range(B,o.end+1))
    native_deck=primary_complement(o)
    try:primary_complement(o,tape)
    except ValueError as e:
        assert str(e)=="changed Gamma"
    else:raise AssertionError("native same-force validator accepted correction")
    A=late_anchors(T,B,4,epoch(B.bit_length()-1)[1])
    pm=tuple((a.p,p_unit(a.p*F(V[B-1].scaled,V[B-1].D),a.p),a.residue) for a in A)
    assert all(x==y for _,x,y in pm)
    pkt=(o.ports,o.taps,tuple(marks),tuple(pairs),ledger,native_deck,A,pm)
    out=dict(X=X,B=B,end=o.end,bank_size=len(bank),anchor_count=len(A),
             corrections=sum(bool(V[n-1].correction) for n in range(B,o.end+1)),same_force_rejected=True,
             digest=digest(pkt))
    if full:out["full"]=pkt
    return out

def main():
    p=argparse.ArgumentParser();p.add_argument("--full",action="store_true");a=p.parse_args()
    Bmax=2048;end=2*Bmax;s=128
    print("tower",file=sys.stderr,flush=True)
    T=conductor_tower(6144)
    print("flat source",file=sys.stderr,flush=True)
    target,V=flat_source(T,s,end)
    print("flat prefix check",file=sys.stderr,flush=True)
    t,v=flat_source(T,s,512,check=False)
    assert t==target and v==V[:512]
    assert all(not r.correction for r in V[:s-1])
    assert any(r.correction for r in V[s-1:])
    print("birth audit",file=sys.stderr,flush=True)
    birth=birth_audit(T,V)
    native=tuple(T)
    first=next(r for r in V if r.correction)
    p,q=native_rational()
    jets=[]
    for r in V:
        n=r.n;P=sum(c*n**i for i,c in enumerate(p));Q=sum(c*n**i for i,c in enumerate(q))
        residual=Q*r.modified_force-P
        assert residual==Q*r.correction
        jets.append((n,P,Q,residual))

    summary=dict(splice=s,prefix_depth=target.prefix_depth,end=end,precision_tower=T[-1].n,corrections=sum(bool(r.correction) for r in V),
                 birth_marks=len(birth),D_equal=True,global_tape=True,first_mutation=first.n,
                 source_residual_digest=digest(jets),
                 max_stage_precision=max(r.precision for r in V),source_digest=digest(native),
                 flat_digest=digest(V),birth_digest=digest(birth),target_digest=digest((target,)),
                 jet=jet(*native_rational(),8),sharp_jet_alias=sharp_jet_alias())
    atl=[atlas_case(T,V,target,m,a.full) for m in (10,11)]
    banks=[bank_case(T,V,X,a.full) for X in (4160,5120)]
    if a.full:summary["full"]=(target,native,V,birth,tuple(jets))
    print(json.dumps(serial(dict(summary=summary,atlas=atl,banks=banks)),sort_keys=True,indent=2))

if __name__=="__main__":main()
