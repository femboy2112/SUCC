"""Exact selected-source Chebyshev, sparse forecasts and origin controls.

The actual phase displays use the pinned rational trig enclosure.
The asymptotic open fixed-h endpoint estimate is not tested as a theorem.
"""
import json
import sys
from fractions import Fraction as Q
from pathlib import Path
from functools import lru_cache
from hashlib import sha256
from math import comb, prod, isqrt

ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/"2026-12-19/principia_elliptica_spectralis"))
from radial_probe import forcing
from shear_probe import source
from zero_mode_probe import record
from lag_probe import phasor, DISPLAY

S=10**8
TOL=Q(1,10**5)


def ceil(x):
    return -((-x.numerator)//x.denominator)


def floor(x):
    return x.numerator//x.denominator


def box(x,y=None):
    return [floor(x*S),ceil((x if y is None else y)*S)]


def channel(p):
    return 0 if p==2 else 1


def histories(M):
    U,V=[Q(0)],[Q(0)]
    for j in range(1,M+1):
        r,d=forcing(j)
        assert (r,d)==source(j)
        assert r==Q(4,8*j-7)-Q(2,8*j-4)-Q(1,8*j-3)-Q(1,8*j-2)
        assert r==Q(4,8*j-7)-Q(1,8*j-3)-Q(3*j-1,(2*j-1)*(4*j-1))
        U.append(16*U[-1]+r); V.append(16*V[-1]+d)
        assert r.denominator%2 and U[-1].denominator%2
    return {2:U,1:V}


@lru_cache(None)
def slip(p,n,d):
    # Independent finite source polynomial, never subtract two
    # large approximate complex phases.
    a=Q(0)
    for j in range(1,d+1):
        a=16*a+forcing(n+j)[channel(p)]
    return a


@lru_cache(None)
def phase(t):
    c,s=phasor(t)
    return tuple((Q(a,DISPLAY),Q(b,DISPLAY)) for a,b in (c,s))


def sqint(lo,hi):
    return (Q(0) if lo<=0<=hi else min(lo*lo,hi*hi),max(lo*lo,hi*hi))


def norm2(rect):
    a,b=map(lambda x:sqint(*x),rect)
    return a[0]+b[0],a[1]+b[1]


def rectsum(z):
    return tuple((sum(x[j][0] for x in z),sum(x[j][1] for x in z)) for j in range(2))


def mean2(z):
    lo,hi=norm2(rectsum(z))
    return lo/len(z)**2,hi/len(z)**2


def increments(values):
    ds=[values[i]-values[i+1] for i in range(len(values)-1)]
    assert ds and all(x>0 for x in ds)
    assert all(a>b for a,b in zip(ds,ds[1:]))
    return ds[-1],ds[0]


def phase_bound(values,h):
    b,B=increments(values)
    # Check finite applicability separately, not asymptotic extrapolation.
    b*=abs(h); B*=abs(h)
    cap=Q(len(values)-1) if B>Q(1,2) else min(Q(len(values)-1),1/b)
    return b,B,cap


def certify_phase(values,h,m=None):
    if m is None: m=len(values)-1
    b,B,cap=phase_bound(values,h)
    z=[phase(h*x) for x in values[:m]]
    norm=mean2(z)
    assert norm[1]<=(min(Q(1),cap/m)+TOL)**2
    return dict(min_step_1e8=box(b),max_step_1e8=box(B),
                nonstationary_aperture=B<=Q(1,2),normalized_bound_1e8=box(min(Q(1),cap/m)),
                observed_mean_square_1e8=box(*norm))


def sparse_words(H):
    out=[]
    for N in (48,193):
        for p in (1,2):
            for k in (0,1,2):
                v=p+k
                d=1
                while 16**d<N**v:
                    d+=1
                for a in (max(1,d-1),d,d+1):
                    vals=[sum((-1)**j*comb(k,j)*slip(p,n+j,a)
                              for j in range(k+1)) for n in range(N,2*N+1)]
                    for i in (0,N//2,N):
                        n=N+i
                        x=sum((-1)**j*comb(k,j)*(H[p][n+j+a]-16**a*H[p][n+j])
                              for j in range(k+1))
                        assert x==vals[i]
                    assert all(x>0 for x in vals)
                    b=Q(1,2) if p==1 else Q(1)
                    b*=Q(8**k,8**(p+k))
                    b*=prod(range(1,p+k))
                    # Direct finite diagnostic for the asymptotic radial
                    # profile; no fitted scale or extrapolated rate.
                    lam=Q(16**a,N**v)
                    profile=max(abs(x-b*lam*Q(N,N+i)**v)
                                for i,x in enumerate(vals))
                    row=certify_phase(vals,1)
                    row.update(N=N,p=p,k=k,d=a,lambda_exact=str(lam),
                               radial_profile_abs_error_1e8=box(profile))
                    out.append(row)
    return out


def forecast_aperture(N,p):
    a=1; out=[]
    while Q(16**a,N**p)**8<=N**7:
        if Q(16**a,N**p)**8>=N: out.append(a)
        a+=1
    return out


def padded_D(z,L):
    N=len(z)
    pref=[[[Q(0)],[Q(0)]] for _ in range(2)]
    for x in z:
        for j in range(2):
            for k in range(2):
                pref[j][k].append(pref[j][k][-1]+x[j][k])
    lo=hi=Q(0); occupancy=0
    for s in range(1-L,N):
        l=max(0,s); u=min(N,s+L)
        m=u-l
        assert m>0
        occupancy+=m
        rect=tuple(tuple(pref[j][k][u]-pref[j][k][l] for k in range(2)) for j in range(2))
        a,b=norm2(rect)
        lo+=a; hi+=b
    assert occupancy==N*L
    return lo/(N*L**2),hi/(N*L**2)


def maxdiff(a,b):
    return max(abs(a[0]-b[1]),abs(a[1]-b[0]))


def forecasts(H,N,p,h,finite_bank=None):
    A=forecast_aperture(N,p) if finite_bank is None else finite_bank
    assert A
    B=max(A); bank=[0]+A
    paths={a:[slip(p,n+B-a,a) for n in range(N,2*N+1)] for a in bank}
    gr=[]; Cmax=Q(0); bound_rows={a:Q(0) for a in bank}
    for i,a in enumerate(bank):
        for b in bank[:i]:
            v=[x-y for x,y in zip(paths[a],paths[b])]
            assert all(x>0 for x in v)
            for j in (0,N//2,N):
                n=N+j
                assert H[p][n+B]-16**a*H[p][n+B-a]==paths[a][j]
                assert H[p][n+B]-16**b*H[p][n+B-b]==paths[b][j]
            mstep,Mstep,cap=phase_bound(v,h)
            # cap is also a bound on each subinterval by monotonicity
            Cmax=max(Cmax,cap)
            bound_rows[a]+=cap/N; bound_rows[b]+=cap/N
            row=certify_phase(v,h)
            mid=N//3
            row["heldout_subwindow"]=certify_phase(v[mid:2*mid+1],h)
            row.update(a=a,b=b)
            gr.append(row)
    # Actual raw and aligned phase vectors, no phase estimate from the
    # Gram itself. The two arrays include actual shell shift explicitly.
    z={a:[phase(h*16**a*H[p][n]) for n in range(N,2*N)] for a in bank}
    vz={a:[phase(h*16**a*H[p][n+B-a]) for n in range(N,2*N)] for a in bank}
    mean_raw=[mean2(z[a]) for a in bank]
    mean_v=[mean2(vz[a]) for a in bank]
    gram=1+max(bound_rows.values())
    assert sum(x[1] for x in mean_v)<=gram+TOL
    assert sum(x[1] for x in mean_raw)<=gram+Q(4*len(bank)*B,N)+TOL
    rows=[]
    # True finite interval correction using maximal adjacent slip change,
    # an exact version of the source E1 bound on the shifted pair.
    max_step=max((increments(paths[a])[1] for a in A))
    for L in sorted({1,5,17,N//2,N,2*N}):
        dv=[padded_D(vz[a],L) for a in A]
        dr=[padded_D(z[a],L) for a in A]
        d0=padded_D(z[0],L); v0=padded_D(vz[0],L)
        m=len(A)
        av=(sum(x[0] for x in dv)/m,sum(x[1] for x in dv)/m)
        raw=(sum(x[0] for x in dr)/m,sum(x[1] for x in dr)/m)
        bd=min(Q(1),Q(1,m)+Cmax/L)
        assert av[1]<=bd+TOL
        assert raw[1]<=bd+Q(2*B,N)+TOL
        for a,rawa,vala in zip(A,dr,dv):
            # Sum absolute pair weights and exact Lipschitz on each lag.
            coeff=sum(Q(2*(N-d),N)*Q(max(0,L-d),L**2)
                      *min(Q(2),8*abs(h)*d*max_step) for d in range(1,N))
            assert maxdiff(vala,v0)<=coeff+TOL
            assert maxdiff(rawa,d0)<=coeff+Q(4*B,N)+TOL
        rows.append(dict(L=L,aligned_average_1e8=box(*av),raw_average_1e8=box(*raw),
                         literal_D_1e8=box(*d0),finite_gram_bound_1e8=box(bd),
                         spectral_transport_cost_1e8=box(coeff+Q(4*B,N))))
    return dict(N=N,p=p,h=h,aperture=A,finite_derivative_holdout=finite_bank is not None,gram=gr,full_mean_square_raw_1e8=[box(*x) for x in mean_raw],
                finite_gram_operator_upper_1e8=box(gram),padded_windows=rows)


q=Q(3,2)
def kernel(d):
    j=1
    while 2**j<=d:j+=1
    return int(d==0)+(1-1/q)*((q/2)**j/(1-q/2)-d*(q/4)**j/(1-q/4))


def moment(H,N,p,h):
    lo=hi=kernel(0)
    for d in range(1,N):
        coeff=2*kernel(d)/N
        for n in range(N,2*N-d):
            a,b=phase(h*(H[p][n+d]-H[p][n]))[0]
            lo+=coeff*a;hi+=coeff*b
    return lo,hi


def coboundaries(H):
    out=[]
    for N,p,h,a in ((13,2,1,1),(29,1,1,2),(61,2,8,2)):
        s=[slip(p,n,a) for n in range(N,2*N+1)]
        for n in (N,N+N//2,2*N):
            assert s[n-N]==H[p][n+a]-16**a*H[p][n]
        delta=increments(s)[1]
        low=moment(H,N,p,h); high=moment(H,N,p,h*16**a)
        bd=Q(4*a,N)*sum(kernel(d) for d in range(1,N))+16*abs(h)*delta*sum(d*kernel(d) for d in range(1,N))
        assert maxdiff(low,high)<=bd+TOL
        out.append(dict(N=N,p=p,h=h,a=a,q=str(q),first_1e8=box(*low),
                        second_1e8=box(*high),finite_transport_bound_1e8=box(bd)))
    return out


def odd_component(x,p):
    a=x.denominator; power=1
    while a%p==0:
        a//=p;power*=p
    if power==1:return Q(0)
    return Q(x.numerator*pow(a,-1,power)%power,power)


def isprime(n):
    return n>=2 and all(n%i for i in range(2,isqrt(n)+1))


def dyadic(x):
    d=x.denominator
    return not (d&(d-1))


def rounded(x,bits):
    return Q(floor(x*2**bits+Q(1,2)),2**bits)


def surgery(H):
    ns=[5,9,17,33,65]  # last is the next unread address
    nmax=64; K=1200
    base=H[2][K]/16**K
    alpha=(base,base+Q(1,16**K*(8*K+1)*(8*K+2)))
    mid=sum(alpha)/2
    beta=rounded(mid,ns[0]**2+4*ns[0]+12)
    prefix=Q(0); edits={}; cert=[]
    assert max(abs(beta-a) for a in alpha)<Q(1,2**(ns[0]**2+4*ns[0]+1))
    for n,nextn in zip(ns,ns[1:]):
        est=16**n*(beta-mid-prefix)
        e=rounded(est,nextn**2+4*(nextn-n)+12)
        assert e and dyadic(e) and abs(e)<=Q(1,2**(n*n))
        prefix+=e/16**n; edits[n]=e
        err=max(abs(beta-a-prefix) for a in alpha)
        assert err<Q(1,2**(nextn**2+4*nextn+1))
        assert e.denominator.bit_length()-1>=n*n
        assert forcing(n)[0]+e>0
        cert.append(dict(n=n,nextn=nextn,delta_numerator=str(e.numerator),
                         delta_denominator_power=e.denominator.bit_length()-1,
                         next_residual_bits=nextn**2+4*nextn+1))
    primes=[p for p in range(3,8*nmax+1,2) if isprime(p)]
    xp=Q(0); dd=Q(0); checks=0; shadows=[]; even=0; shadow_states=[]
    for n in range(nmax+1):
        if n:
            e=edits.get(n,Q(0));xp=16*xp+forcing(n)[0]+e
            dd=16*dd+e
            if n%2==0:
                assert not e;even+=1
        assert xp-H[2][n]==dd and dyadic(dd)
        shadow_states.append(xp)
        orig=(H[2][n],H[1][n],(H[2][n]-H[1][n])/2,(H[2][n]+H[1][n])/2)
        new=(xp,H[1][n],(xp-H[1][n])/2,(xp+H[1][n])/2)
        for a,b in zip(orig,new):
            assert dyadic(b-a)
            for p in primes:
                assert odd_component(a,p)==odd_component(b,p)
                checks+=1
        grid=16**n*beta
        if grid.denominator==1:
            # Exact near-integer comparison with the target anchor.
            residue=abs(xp-grid)
            assert residue<Q(2,(8*n+1)*(8*n+2))
            shadows.append((n,residue))
    assert shadows and shadows[-1][0]==64
    # Mutation of one dyadic edit by a 1/3 term must be detected.
    n=ns[0]; orig=H[2][n]; mutated=orig+edits[n]+Q(1,3)
    assert odd_component(orig,3)!=odd_component(mutated,3)
    # Resolution control on the actual altered rational prefix:
    # fixed and high harmonic means vs short padded temporal folds.
    selected_shadow=[]
    for a in (0,3,4,5):
        z=[phase(16**a*shadow_states[n]) for n in range(32,64)]
        selected_shadow.append(dict(radix_power=a,mean_square_1e8=box(*mean2(z)),
                                    short_D2_1e8=box(*padded_D(z,2)),
                                    coarse_D32_1e8=box(*padded_D(z,32))))
    assert selected_shadow[0]["mean_square_1e8"][0]>99*S//100
    return dict(target_seed=str(beta),protected_prefix=ns[0]-1,
                next_unread_address=ns[-1],alpha_bracket_precision=4*K,
                edits=cert,even_force_equalities=even,odd_primary_checks=checks,
                terminal_near_integer=box(shadows[-1][1]),
                all_terminating_anchor_distances_1e8=[[n,*box(x)] for n,x in shadows],
                odd_mutation_rejected=True,shadow_folds=selected_shadow)


def rational_selectors():
    out=[]
    for T in (2,5,9):
        def F(n):
            return Q(prod(n-j for j in range(1,T+1)),(2*n+1)**(T+1))
        C=2*prod(2*j+1 for j in range(1,T+1))
        p=3
        while not isprime(p) or C%p==0:p+=2
        n0=(p-1)//2
        assert n0>T and all(F(n)==0 for n in range(1,T+1))
        bad=[n0+p*j for j in range(8)]
        D=Q(0); marks=[D]
        for n in range(1,bad[-1]+1):
            D=16*D+F(n);marks.append(D)
        for n in bad:
            assert F(n).denominator%p==0
            assert odd_component(marks[n-1],p) or odd_component(marks[n],p)
        out.append(dict(protected_prefix=T,witness_prime=p,progression_first=n0,
                        force_failures=len(bad),state_failures=sum(bool(odd_component(x,p)) for x in marks),
                        density_lower_bound=str(Q(1,2*p))))
    # Decaying hypothesis matters: constant dyadic nonzero force difference
    # gives dyadic state differences forever.
    D=Q(0)
    for _ in range(20):D=16*D+Q(1,2);assert dyadic(D)
    return out


def even_selector_control():
    # Finite even moments do not imply the infinite selector:
    # build a degree-1 perturbation with first even force zero.
    def m(n,j):
        return Q(16,8*(n-1)+j+1)-Q(1,8*n+j+1)
    a,b=m(2,1),-m(2,0)
    assert a*m(2,0)+b*m(2,1)==0
    nn=a*m(4,0)+b*m(4,1)
    assert nn!=0
    # Zero atom invisible to even force but seen by n=1.
    return dict(matched_even=2,next_even=4,next_defect=str(nn),
                density_coefficients=[str(a),str(b)],zero_atom_n1_force=16)


def main():
    H=histories(1200)
    R,meta=record(140)
    h=sha256()
    for n in range(141):h.update(f"{n}:{H[2][n]}:{H[1][n]}\n".encode())
    assert h.hexdigest()==meta["source_history_sha256"]
    # Keep the complete source history reproducible to all addressed
    # clocks, and the exact carry/mark data for a finite prefix.
    whole=sha256()
    for n in range(1201):whole.update(f"{n}:{H[2][n].numerator:x}/{H[2][n].denominator:x}:{H[1][n].numerator:x}/{H[1][n].denominator:x}\n".encode())
    out=dict(status="PASS",source=dict(full_source_times=1200,selected_binary_integrality_checks=2400,
            full_source_sha256=whole.hexdigest(),carry_times=140,lanes=R,**meta),
             signed_words=sparse_words(H),
             forecasts=[forecasts(H,N,p,h) for N,p,h in ((32,2,1),(127,1,1),(521,2,1),(521,1,1))]+[forecasts(H,521,1,1,[4,5]),forecasts(H,521,2,4,[6,7])],
             coboundaries=coboundaries(H),surgery=surgery(H),
             rational_selectors=rational_selectors(),even_selector_control=even_selector_control(),
             scope="Exact finite source, signed phase bounds and hostile selector controls; actual fixed-h temporal atom OPEN.")
    print(json.dumps(out,indent=2,sort_keys=True))


if __name__=="__main__":
    main()
