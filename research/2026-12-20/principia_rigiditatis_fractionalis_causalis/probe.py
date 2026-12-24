"""Finite exact source/fold/relative-fractional certificates.
No external digits or fitted phases. Formal cyclotomic field, rational
intervals and the pinned TZ four-lane carry extraction.
"""
from fractions import Fraction as Q
from pathlib import Path
from collections import defaultdict
from importlib.util import spec_from_file_location, module_from_spec
import json
import sys

ROOT=Path(__file__).resolve().parents[2]
PARENT=ROOT/"2026-12-19/principia_elliptica_spectralis"
sys.path.insert(0,str(PARENT))
from zero_mode_probe import record, put, add, norm2, scaled, enclose, value
from shear_probe import source, control, moment

# Reuse the exact, independently formulated CT polynomial/fractional integrals.
CT=ROOT/"2026-12-20/principia_continuitatis_triternionis/probe.py"
spec=spec_from_file_location("ct_source_intervals",CT)
ct=module_from_spec(spec)
spec.loader.exec_module(ct)


def mono(r,P):
    a={}
    put(a,r,Q(1),P)
    return a


def plus(a,b,P,f=Q(1)):
    out=a.copy()
    add(out,b,P,f)
    return out


def scale(a,f):
    return {r:x*f for r,x in a.items() if x*f}


def conjugate(a,P):
    b={}
    for r,x in a.items():
        put(b,-r,x,P)
    return b


def times(a,b,P):
    c={}
    for r,x in a.items():
        for s,y in b.items():
            put(c,r+s,x*y,P)
    return c


def omega(a,b,P):
    w=times(conjugate(a,P),b,P)
    w=plus(w,conjugate(w,P),P,-1)
    w=scale(times(w,mono(-P//4,P),P),Q(1,2))
    assert conjugate(w,P)==w
    return w


def fold_pair(g,h,P):
    b,a=g
    c,d=h
    p=scale(plus(b,c,P),Q(1,2))
    detail=scale(plus(b,c,P,-1),Q(1,2))
    center=scale(plus(plus(a,d,P),omega(b,c,P),P,Q(1,2)),Q(1,4))
    ec=scale(plus(a,d,P,-1),Q(1,2))
    # Invert the exact graded lifting, not merely the horizontal endpoint.
    b2=plus(p,detail,P)
    c2=plus(p,detail,P,-1)
    total=plus(scale(center,4),omega(b2,c2,P),P,Q(-1,2))
    a2=plus(scale(total,Q(1,2)),ec,P)
    d2=plus(scale(total,Q(1,2)),ec,P,-1)
    assert (b2,a2)==g and (c2,d2)==h
    cross=times(b,conjugate(c,P),P)
    assert scale(plus(cross,conjugate(cross,P),P),Q(1,2))==plus(norm2(p,P),norm2(detail,P),P,-1)
    return (p,center),(detail,ec)


def retain_tree(phases,P):
    layer=[(mono(r,P),{}) for r in phases]
    all_details=[]
    while len(layer)>1:
        assert len(layer)%2==0
        nxt=[]; details=[]
        for a,b in zip(layer[::2],layer[1::2]):
            p,d=fold_pair(a,b,P)
            nxt.append(p); details.append(d)
        all_details.append(details)
        layer=nxt
    out=layer
    for ds in reversed(all_details):
        nxt=[]
        for (p,a),(d,e) in zip(out,ds):
            b=plus(p,d,P)
            c=plus(p,d,P,-1)
            total=plus(scale(a,4),omega(b,c,P),P,Q(-1,2))
            nxt.extend([(b,plus(scale(total,Q(1,2)),e,P)),
                        (c,plus(scale(total,Q(1,2)),e,P,-1))])
        out=nxt
    assert out==[(mono(r,P),{}) for r in phases]
    direct={}
    N=len(phases)
    for i,r in enumerate(phases):
        for s in phases[i+1:]:
            add(direct,omega(mono(r,P),mono(s,P),P),P,Q(1,2*N*N))
    assert direct==layer[0][1]
    return len(phases)-1,scaled(layer[0][1],P)


def correlations(phases,P):
    N=len(phases); out=[]
    for j in range(N):
        c={}
        for i in range(N-j):
            put(c,phases[i+j]-phases[i],Q(1,N),P)
        out.append(c)
    return out


def D(C,L,P):
    out=scale(C[0],Q(1,L))
    for j in range(1,min(L,len(C))):
        w=Q(L-j,L*L)
        add(out,C[j],P,w)
        add(out,conjugate(C[j],P),P,w)
    return out


def direct_fold(phases,L,P):
    N=len(phases); out={}
    for start in range(1-2*L,N):
        d={}
        for j in range(max(0,-start),min(2*L,N-start)):
            put(d,phases[start+j],Q(1 if j<L else -1,2*L),P)
        add(out,norm2(d,P),P,Q(1,N))
    return out


def potential(phases,P,independent=False):
    N=len(phases); C=correlations(phases,P)
    L=1; weight=Q(1); q=Q(3,2)
    total={}; rows=[]
    while L<2*N:
        d=D(C,L,P); d2=D(C,2*L,P)
        e=plus(d,d2,P,-1)
        if independent and L<=8:
            assert e==direct_fold(phases,L,P)
        add(total,e,P,weight)
        rows.append(dict(L=L,E_1e8=scaled(e,P),remaining_energy_1e8=scaled(d,P)))
        L*=2; weight*=q
    d=D(C,L,P); d2=D(C,2*L,P)
    # A/L and B/L² in the exact terminal expression.
    al=plus(scale(d2,4),d,P,-1)
    bl=plus(scale(d,2),scale(d2,4),P,-1)
    assert D(C,4*L,P)==plus(scale(al,Q(1,4)),scale(bl,Q(1,16)),P)
    tail=plus(scale(al,Q(1,2)/(1-q/2)),scale(bl,Q(3,4)/(1-q/4)),P)
    add(total,tail,P,weight)
    # Exact unweighted conservation including the terminal overflow.
    telescope=D(C,1,P)
    for row in rows:
        j=row["L"]
        add(telescope,plus(D(C,j,P),D(C,2*j,P),P,-1),P,-1)
    assert telescope==d
    return dict(N=N,q=str(q),scales=rows,terminal_L=L,
                terminal_mass_1e8=scaled(d,P),
                weighted_moment_1e8=scaled(total,P))


def projected_fold(digits,base,N,L,k,h):
    P=16**k; length=2*L
    samples=[]
    for start in range(1-length,N):
        mask=tuple(int(0<=start+j<N) for j in range(length))
        word=tuple(digits[base+start+j] if 0<=base+start+j<len(digits) else 0
                   for j in range(length+k-1))
        samples.append((mask,word))
    M=len(samples)
    assert M==N+length-1
    cond=[]
    for j in range(length):
        groups=defaultdict(list)
        for mask,w in samples:
            groups[(mask,w[j+1:])].append(h*value(w[j:j+k]) if mask[j] else None)
        cats={}
        for key,rs in groups.items():
            a={}
            for r in rs:
                if r is not None:
                    put(a,r,Q(1,len(rs)),P)
            cats[key]=a
        cond.append(cats)
    E={}; pred={}; residual={}; expected={0:Q(1,length)}
    for mask,w in samples:
        z={}; p={}
        for j in range(length):
            a=Q(1 if j<L else -1,length)
            if mask[j]:
                put(z,h*value(w[j:j+k]),a,P)
            mu=cond[j][(mask,w[j+1:])]
            add(p,mu,P,a)
            add(expected,norm2(mu,P),P,-a*a/N)
        delta=plus(z,p,P,-1)
        add(E,norm2(z,P),P,Q(1,N))
        add(pred,norm2(p,P),P,Q(1,N))
        add(residual,norm2(delta,P),P,Q(1,N))
    assert expected==residual
    phases=[h*value(digits[base+n:base+n+k]) for n in range(N)]
    C=correlations(phases,P)
    assert E==plus(D(C,L,P),D(C,2*L,P),P,-1)
    if L>=N:
        assert E==pred and not residual
    return dict(N=N,L=L,k=k,h=h,starts=M,exact_innovation_identity=True,
                fold_energy_1e8=scaled(E,P),signed_predictable_energy_1e8=scaled(pred,P),
                innovation_1e8=scaled(residual,P),terminal_mask=L>=N)


def source_fold():
    R,meta=record(272)
    old=json.loads((PARENT/"ZERO_MODE_RECEIPT.json").read_text())
    for name,r in R.items():
        assert ''.join(format(x,'x') for x in r["digits"])==old["records"][name]["digits"][:272]
        assert r["carry"]==old["records"][name]["carry"][:272]
        assert r["boundary"]==old["records"][name]["boundary"][:273]
    for key in ("lane_sum_seams","lane_difference_seams"):
        assert meta[key]==old["metadata"][key][:273]
    digits=R["sum"]["digits"]
    rows=[]; restores=0
    for N,k,h in ((32,1,1),(64,2,1),(128,2,1),(128,2,8)):
        P=16**k
        phases=[h*value(digits[N+n:N+n+k]) for n in range(N)]
        count,center=retain_tree(phases,P)
        restores+=count
        row=potential(phases,P,independent=N<=64)
        row.update(k=k,h=h,center_1e8=center)
        rows.append(row)
    projected=[projected_fold(digits,N,N,L,k,h) for N,L,k,h in
               ((32,1,1,1),(32,2,1,1),(32,4,1,1),(32,8,1,1),
                (64,4,2,1),(64,8,2,8),(32,32,1,1),(32,64,1,1))]
    return dict(source_times=272,four_lane_digit_carry_boundary_replays=272*4,
                cross_lane_checks=2*273,lossless_tree_pair_restores=restores,
                source_history_sha256=meta["source_history_sha256"],
                max_tail_depth=meta["max_tail_depth"],actual=rows,
                signed_projected_folds=projected)


def controls():
    rows=[]
    for N in (16,32,64,128,256):
        constant=potential([0]*N,16)
        alt=potential([0,8]*(N//2),16)
        balanced=potential([0]*(N//2)+[8]*(N//2),16)
        b=2**((N.bit_length()-1)//2)
        blocked=potential(([0]*b+[8]*b)*(N//(2*b)),16)
        assert constant["weighted_moment_1e8"][0]>=alt["weighted_moment_1e8"][1]
        assert alt["weighted_moment_1e8"][1]<2*10**8
        if N>=32:
            assert balanced["weighted_moment_1e8"][0]>alt["weighted_moment_1e8"][1]
        # Balanced shell mean zero despite coherent runs.
        assert correlations([0]*(N//2)+[8]*(N//2),16)[0]=={0:Q(1)}
        p={}
        for r in [0]*(N//2)+[8]*(N//2):
            put(p,r,Q(1,N),16)
        assert not p
        rows.append(dict(N=N,constant_moment_1e8=constant["weighted_moment_1e8"],
                         alternating_moment_1e8=alt["weighted_moment_1e8"],
                         balanced_run_moment_1e8=balanced["weighted_moment_1e8"],
                         balanced_mean_exact_zero=True,coherent_block_length=b,
                         coherent_block_moment_1e8=blocked["weighted_moment_1e8"]))
    return rows


def relative_source():
    K=24; S,D,rho,_=control(K)
    lam=Q(K*(K+1),2**(K+1))/(1-rho)
    result=[]
    for M in (1,4,16):
        p,q,_,_=control(M)
        a=ct.polydiff(p,S); b=ct.polydiff(q,D)
        # Relative costs beyond both raw integration domains at s=0.
        ac=ct.normalized(a,0,Q(-5,2))
        bc=ct.normalized(b,0,Q(-3,2))
        ea=ct.normalized([Q(1),Q(-2),Q(1)],0,Q(-5,2))*(2*lam)
        eb=ct.normalized([Q(1),Q(-1)],0,Q(-3,2))*(2*lam)
        A=ct.Box(ac.lo,ac.hi+ea.hi)
        B=ct.Box(bc.lo,bc.hi+eb.hi)
        assert A.lo>0 and B.lo>0
        # Gamma(1/2)=sqrt(pi)<2; use (a/n)^a instead of the
        # sharper but transcendental (a/(en))^a.
        vals=[]
        for n in (16,37,128):
            ss,dd=ct.tail_oracle(n)
            actual_s=moment(p,n); actual_d=moment(q,n)
            delta_s=ct.Box(actual_s-ss.hi,actual_s-ss.lo)
            delta_d=ct.Box(actual_d-dd.hi,actual_d-dd.lo)
            assert delta_s.lo>0 and delta_d.lo>0
            # Compare without square roots by squaring positive bounds.
            a5=Q(5,2*n); a3=Q(3,2*n)
            assert delta_s.hi**2 <= (2*A.hi)**2*a5**5
            assert delta_d.hi**2 <= (2*B.hi)**2*a3**3
            vals.append(dict(n=n,positive_tail_defect_squared_bound=True,
                             sum_tail_1e8=delta_s.scaled(),contrast_tail_1e8=delta_d.scaled()))
        result.append(dict(M=M,sum_relative_cost_over_gamma_half_1e8=A.scaled(),
                           contrast_relative_cost_over_gamma_half_1e8=B.scaled(),
                           relative_transport_checks=vals))
    return result


def log_average_bound():
    """Exact pairwise upper certificate for FCR-08, no giant h scan."""
    U=[Q(0)]; V=[Q(0)]
    for n in range(1,257):
        x,y=source(n)
        U.append(16*U[-1]+x)
        V.append(16*V[-1]+y)
    out=[]
    for N in (16,32,64,128):
        P=16*N+10
        for p,seq,Hf in ((2,U,P**3),(1,V,4*P**2)):
            J=0
            while 16**(J+1)<=N**p:
                J+=1
            upper=Q(2)
            near_count=0
            for d in range(1,N):
                L0=1
                while L0<=d:
                    L0*=2
                gd=Q(2,L0)-Q(4*d,3*L0*L0)
                assert 0<gd<=Q(2,d)
                eps=Q(d,P**3) if p==2 else Q(d,4*P**2)
                near=0; subtotal=0; envelope_scale=10**12
                for n in range(N,2*N-d):
                    w=(seq[n+d]-seq[n])%1
                    dist=min(w,1-w)
                    near+=int(dist<=eps)
                    bound=min(Q(1),Q(1,2*Hf)/dist) if dist else Q(1)
                    subtotal+=-((-bound.numerator*envelope_scale)//bound.denominator)
                assert near<=1+(N-d-1)//(J+1)
                near_count+=near
                upper+=Q(2,N)*gd*Q(subtotal,envelope_scale)
            a=Q(P**3,2*Hf) if p==2 else Q(2*P**2,Hf)
            harmonic=sum(Q(1,d) for d in range(1,N))
            analytic=2+4*(Q(1,N)+Q(1,J+1))*harmonic+8*a
            assert upper<=analytic
            out.append(dict(N=N,channel="sum" if p==2 else "contrast",
                            Hf=Hf,near_pairs=near_count,refractory_displacements=N-1,
                            pairwise_upper_1e8=ct.bucket(upper),
                            analytic_upper_1e8=ct.bucket(analytic)))
    return out


def main():
    print(json.dumps(dict(status="PASS",source=source_fold(),controls=controls(),
                          relative_source=relative_source(),log_average_bounds=log_average_bound(),
                          note="Exact finite folds, rational interval phase displays and relative moments; no asymptotic source cancellation inferred."),indent=2,sort_keys=True))


if __name__=="__main__":
    main()
