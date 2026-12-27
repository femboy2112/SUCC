"""Authentic lag-fold sewing and protected odd-prime Gamma packet.
Exact rational receipts; no selected near-collision limit assumed.
"""
from fractions import Fraction as Q
from functools import lru_cache
from math import floor, comb, prod, gcd, isqrt
from pathlib import Path
import importlib.util

HERE=Path(__file__).resolve().parent
sp=importlib.util.spec_from_file_location("decorrelation_collision",HERE.parent/"principia_collisionis_arithmeticae/collision.py")
C=importlib.util.module_from_spec(sp);sp.loader.exec_module(C)
I=C.I;V=C.V;S=C.S;B=C.B

def v2(x):return C.v2(x)

def lag_coordinate(J,r,n):
    """L_r(J)=(U(J+r)-U(J)-4r²)/(8r), exact modulo 2^n."""
    V.S.nat(r,1);V.S.nat(n,1)
    v=v2(r);shift=3+v;p=2**(n+shift)
    diff=(C.U(J+r,n+shift)-C.U(J,n+shift)-4*r*r)%p
    assert diff%2**shift==0
    return diff//2**shift*pow(r//2**v,-1,2**n)%2**n

@lru_cache(None)
def lag_root(r,n):
    """Root of D_r, when r even; independent of previous alpha."""
    if r%2:raise ValueError("odd lag has fixed valuation 2")
    x=0;target=-r//2
    for t in range(1,n+1):
        if (lag_coordinate(x,r,t)-target)%2**t:x+=2**(t-1)
        assert (lag_coordinate(x,r,t)-target)%2**t==0
    return x

def lag_chart(r,n):
    V.S.nat(r,1);V.S.nat(n,1)
    return dict(r=r,n=n,base=4*r*r,scale=8*r,
                critical_root=lag_root(r,n) if r%2==0 else None)

def lag_complete(n,r,h=1):
    """Exact complete lag Weil sum via affine coset count (small receipt)."""
    V.S.nat(n,1);V.S.nat(r,1)
    if h==0:raise ValueError("nonzero harmonic")
    q=2**n;shift=3+v2(r);g=gcd(8*r,q)
    if n>15:raise ValueError("finite exhaustive receipt cap")
    counts=[0]*q
    for J in range(q):counts[(C.U(J+r,n)-C.U(J,n))%q]+=1
    assert counts==[g if (a-4*r*r)%g==0 else 0 for a in range(q)]
    exponents=[(h*a)%q for a in range(q) for _ in range(counts[a])]
    reduced=C.cyclo_counts(exponents,q)
    vanishes=(n>shift+v2(h))
    assert (not any(reduced))==vanishes
    return dict(n=n,r=r,h=h,gcd=g,nonzero_count=sum(c>0 for c in counts),
                vanished=vanishes,cyclotomic_nonzero=[(i,x) for i,x in enumerate(reduced) if x])

def antipode(J,r,n,h):
    """Exact half-turn shift at effective lag conductor. No source ensemble presumed."""
    if h==0:raise ValueError("nonzero harmonic")
    eff=n-3-v2(r)-v2(h)
    if eff<=0:raise ValueError("trivial lag conductor")
    step=2**(eff-1);q=2**n
    a=(h*(C.U(J+r,n)-C.U(J,n)))%q
    b=(h*(C.U(J+step+r,n)-C.U(J+step,n)))%q
    assert (b-a)%q==q//2
    return dict(J=J,r=r,n=n,h=h,effective_bits=eff,partner=J+step,phase_a=a,phase_b=b)

@lru_cache(None)
def primes_to(N):
    if N<2:return ()
    sieve=bytearray(b"\x01")*(N+1);sieve[0:2]=b"\x00\x00"
    for p in range(2,isqrt(N)+1):
        if sieve[p]:sieve[p*p:N+1:p]=b"\x00"*((N-p*p)//p+1)
    return tuple(p for p in range(2,N+1) if sieve[p])

@lru_cache(None)
def prime_packet(J,r=0):
    """Odd primes with precisely one pole in all source lanes through J+r+1,
    and with that pole already included in A_J (not only upper tail)."""
    V.S.nat(J,1);V.S.nat(r)
    high=8*(J+r)+6
    out=[]
    for p in primes_to(8*J):
        if p<=5:continue
        if p%4==1 and p>2*(J+r+1):
            mult=1;band=1
        elif p%4==3 and 3*p>high and p<=4*J:
            mult=2;band=2
        else:continue
        den=mult*p;off=den%8
        assert off in (1,5,6)
        w={1:4,5:-1,6:-1}[off]
        tick=(den-off)//8+1
        assert 1<=tick<=J
        rho=w*pow(mult,-1,p)*pow(B,-tick,p)%p
        assert rho
        out.append(dict(p=p,band=band,multiplier=mult,denominator=den,
                        pole_offset=off,weight=w,tick=tick,residue=rho))
    return tuple(out)

def packet_check(J,r=0):
    B0=V.upper(J);B1=V.upper(J+r);out=[]
    for z in prime_packet(J,r):
        p=z["p"]
        # Verify all actual pole denominators, including the upper correction at J+r+1.
        hits=[(tick,off,w,8*(tick-1)+off)
              for tick in range(1,J+r+2) for off,w in ((1,4),(4,-2),(5,-1),(6,-1))
              if (8*(tick-1)+off)%p==0]
        assert hits==[(z["tick"],z["pole_offset"],z["weight"],z["denominator"])]
        assert V.resid(p*B0,p)==z["residue"]==V.resid(p*B1,p)
        assert (B1-B0).denominator%p!=0
        out.append(dict(**z,actual_hits=hits))
    return dict(J=J,r=r,rows=out,protected_product=prod(z["p"] for z in out))

def project_primary(x,p):
    x=Q(x);D=x.denominator
    if D%p:return Q()
    q=p
    while D%(p*q)==0:q*=p
    return Q(x.numerator*pow(D//q,-1,q)%q,q)

def phase_packet(J,r,phase,multiplier,unit_power=0):
    """Prime packet of a raw phase whose p-part is multiplier*b^unit_power B_J.
    multiplier integer, unit_power may be negative; in native use nonnegative."""
    phase=Q(phase);V.S.nat(J,1);V.S.nat(r)
    if not multiplier:raise ValueError("nonzero signed multiplier")
    packet=prime_packet(J,r);rows=[];protected=survive=lost=1
    for z in packet:
        p=z["p"];protected*=p
        expected=z["residue"]*(multiplier%p)*pow(B,unit_power,p)%p
        a=project_primary(phase,p)
        assert a==Q(expected,p)
        if expected:survive*=p
        else:lost*=p
        rows.append(dict(**z,phase_residue=expected,component=a,survives=bool(expected)))
    assert phase.denominator%survive==0 and abs(multiplier)%lost==0
    assert survive*lost==protected
    complement=(phase-sum((z["component"] for z in rows),Q()))%1
    assert gcd(complement.denominator,survive)==1
    trace_factor=prod((Q(-1,z["p"]-1) for z in rows if z["survives"]),start=Q(1))
    return dict(J=J,r=r,raw_phase=phase,crt=C.crt(phase),multiplier=multiplier,
                trace_complement=complement,normalized_algebraic_trace_factor=trace_factor,
                unit_power=unit_power,protected_product=protected,lost_product=lost,
                surviving_product=survive,rows=rows,
                odd_conductor=C.crt(phase)["odd"])

def native_lag(s,N,k,r,h=1):
    """All actual first-representative r-lag phases in CA runs; no replacements."""
    V.S.nat(r,1)
    if h==0:raise ValueError("nonzero harmonic")
    a=C.native_cohorts(s,N,k);m=B**k-1;records=[];tallies={};exceptions=[]
    for cohort in a["cohorts"]:
        d=cohort["d"];n=4*d
        for run in cohort["runs"]:
            for pos in range(len(run)-r):
                x,y=run[pos],run[pos+r];J=x["J"];t=y["j"]-x["j"]
                assert y["J"]==J+r and y["i"]==x["i"]+r
                base=B**(x["j"]-x["i"])
                mult=h*m*(base*(B**t-1)-(B**r-1))
                phase=h*(y["raw"]-x["raw"])
                q=2**n;lag_res=( -h*m*(C.U(J+r,n)-C.U(J,n)))%q
                u=Q(lag_res,q);mark=C.crt(phase)
                assert u==Q(mark["phase2"])
                packet=phase_packet(J,r,phase,mult,s+x["i"])
                raw_steps=[C.odd_fixed_depth_step(run[pos+l],run[pos+l+1],m,s) for l in range(r)]
                delta=sum((B**(r-1-l)*z["delta"] for l,z in enumerate(raw_steps)),Q())
                assert phase==h*((B**r-1)*x["raw"]+delta)
                # At sufficiently deep fixed depth, lag residues distinguish all cut indices.
                deep=n>3+v2(r)+v2(h)+(max(1,cohort["span"])-1).bit_length()
                if deep:
                    key=(d,u)
                    assert key not in tallies
                    tallies[key]=J
                if r%2 and n>2+v2(h):
                    assert u.denominator==2**(n-2-v2(h))
                row=dict(d=d,i=x["i"],j=x["j"],next_i=y["i"],next_j=y["j"],J=J,next_J=J+r,t=t,
                         raw=phase,base_phase=x["raw"],next_phase=y["raw"],crt=mark,
                         depth_injective=deep,dyadic=u,odd=Q(mark["phaseodd"]),lag_residue=lag_res,
                         packet=packet,raw_gamma_block=delta,steps=raw_steps,
                         old_source_error=x["source_error"],new_source_error=y["source_error"])
                if not deep:exceptions.append((d,J))
                records.append(row)
    if r%2:
        seen=set()
        for x in records:
            if x["depth_injective"]:
                assert x["dyadic"] not in seen;seen.add(x["dyadic"])
    return dict(s=s,N=N,k=k,r=r,h=h,rows=records,pairs=len(records),
                deep_count=len(tallies),shallow_or_short_exceptions=exceptions,
                common_source=a["native"]["shared_unknown"],
                common_source_partial=a["native"]["source_partial"],
                common_signed_lanes=a["common_signed_lane_refinement"],
                native_binary_history=a["native_binary_history"],
                native_complement=a["other"],
                duplicated=[p for c in a["cohorts"] for p in c["duplicates"]],
                end_boundaries=[dict(d=c["d"],left=run[:r],right=run[-r:]) for c in a["cohorts"] for run in c["runs"]])

def pair_protection(s,k,i,j,h=1):
    J=V.C.critical((B**k-1)*B**(s+j))
    p=V.row_pair(s,k,j,i,J)
    return phase_packet(J,0,h*p["phase"],h*(B**k-1)*(B**(j-i)-1),s+i)

@lru_cache(None)
def bernoulli(n):
    if n==0:return Q(1)
    return -sum((comb(n+1,k)*bernoulli(k) for k in range(n)),Q())/(n+1)

def bernpoly(n,x):
    return sum((comb(n,k)*bernoulli(k)*Q(x)**(n-k) for k in range(n+1)),Q())

def hurwitz_negative(n,x):
    """Polynomial continuation at nonpositive integer -n, endpoint allowed."""
    V.S.nat(n)
    return -bernpoly(n+1,x)/(n+1)

def parity(x,n):
    V.S.nat(n,1);x=Q(x)%1;y=(-x)%1
    a=hurwitz_negative(2*n,x);b=hurwitz_negative(2*n,y)
    assert a+b==0 and hurwitz_negative(2*n,1)==0
    z=Q(-2)*(hurwitz_negative(1,x)-hurwitz_negative(1,(B*x)%1)/B**2)
    assert z==V.C.kernel(x)
    return dict(x=x,opposite=y,n=n,hurwitz_negative_even=a,opposite_value=b,
                even_green=z,hurwitz_minus_one=hurwitz_negative(1,x))

def parity_control():
    """Signed odd Bernoulli statistics vanish on both uniform and locked clouds."""
    rows=[]
    for cloud in ([Q(0)]*B,[Q(j,B) for j in range(B)]):
        z=[(x-y)%1 for x in cloud for y in cloud];E=sum((V.C.kernel(t) for t in z),Q())/len(z)
        moments=[sum((hurwitz_negative(2*n,t) for t in z),Q())/len(z) for n in (1,2,3,4)]
        assert moments==[Q()]*4
        rows.append(dict(cloud=cloud,negative_even_moments=moments,green_energy=E))
    assert rows[0]["green_energy"]>0 and rows[1]["green_energy"]==0
    return rows

def weighted_antipode(n,r,h,mark):
    """Exact complete dyadic lag contrast identity with declared odd weights.
    mark(j) returns an odd phase rational; NOT a native source ensemble."""
    eff=n-3-v2(r)-v2(h)
    if eff<=0 or eff>12:raise ValueError("nontrivial small finite fixture")
    period=2**eff;rows=[];variation=Q()
    for j in range(period//2):
        z=antipode(j,r,n,h);k=z["partner"]
        old=Q(mark(j));new=Q(mark(k))
        assert old.denominator%2 and new.denominator%2
        variation+=min(Q(2),8*abs(h)*C.circ(new-old))
        rows.append(dict(**z,old_odd=old,new_odd=new,odd_change=(new-old)%1))
    return dict(n=n,r=r,h=h,period=period,rows=rows,
                normalized_absolute_bound=variation/period)

def conductor_receipt(J,r):
    """A rigorous exact lower product receipt, not fitted asymptotic proof."""
    p=packet_check(J,r)
    return dict(**p,packet_bits=p["protected_product"].bit_length(),
                band1=prod(z["p"] for z in p["rows"] if z["band"]==1),
                band2=prod(z["p"] for z in p["rows"] if z["band"]==2))

def column_gram(s,N,k,r,h=1):
    """Same-cut cross-depth lag Gram under the COMMON protected-prime trace.
    The source embedding itself is not averaged or changed."""
    a=native_lag(s,N,k,r,h);groups={};m=B**k-1
    for row in a["rows"]:groups.setdefault((row["J"],row["j"],row["next_j"]),[]).append(row)
    out=[]
    for (J,j,jp),rows in sorted(groups.items()):
        rows=sorted(rows,key=lambda z:z["i"]);L=len(rows);off=[];norm=Q()
        for i,x in enumerate(rows):
            for y in rows[i+1:]:
                c=h*m*(B**r-1)*(B**(y["i"]-x["i"])-1)
                z=phase_packet(J,r,x["raw"]-y["raw"],c,s+x["i"])
                abs_trace=abs(z["normalized_algebraic_trace_factor"])
                norm=max(norm,abs_trace)
                off.append(dict(i=x["i"],ip=y["i"],lag_phase_difference=x["raw"]-y["raw"],
                                packet=z,abs_trace=abs_trace))
        # Conditional trace of squared normalized column sum (triangle bound).
        cap=min(Q(1),Q(1,L)+Q(2,L*L)*sum((x["abs_trace"] for x in off),Q()))
        assert cap<=Q(1,L)+norm
        out.append(dict(J=J,j=j,next_j=jp,r=r,L=L,phases=[x["raw"] for x in rows],
                        common_packet=prod(z["p"] for z in prime_packet(J,r)),
                        off_diagonal=off,max_off_diagonal=norm,
                        operator_error_cap=(L-1)*norm,mean_square_trace_cap=cap))
    return dict(s=s,N=N,k=k,r=r,h=h,groups=out)
