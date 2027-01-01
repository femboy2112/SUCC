"""Fixed-origin harmonic/Abel recharge on the complete native PP carrier.

The zero normalized residue criterion is equivalent to hitting 1; the
missing uniform-in-time fixed-origin cancellation is NOT assumed.
All numerical logarithm receipts are outward exact rational intervals.
"""
from fractions import Fraction as F
from math import prod
from collections import defaultdict
from observational_succ.talisman_entanglement import nat_address
from observational_succ.talisman_spectral_relaxation import (
    native_relaxation, vacuum_rz, v2, vp3, Q,
)

ZERO=(F(0),F(0))

def add(*a):
    return tuple(sum((x[j] for x in a),F(0)) for j in (0,1))

def scale(c,a):
    c=F(c);return (c*a[0],c*a[1]) if c>=0 else (c*a[1],c*a[0])

def outward(a,bits=48):
    B=2**bits
    return F((a[0]*B).__floor__(),B),F((a[1]*B).__ceil__(),B)

def _atanh_log(y,terms):
    assert 0<=y<=F(1,3)
    l=2*sum((y**(2*j+1)/ (2*j+1) for j in range(terms)),F(0))
    return l,l+2*y**(2*terms+1)/((2*terms+1)*(1-y*y))

def log_interval(r,terms=18,bits=48):
    """ln positive rational, range reduced to [1,2], exact tail bound."""
    r=F(r)
    if r<=0 or type(terms) is not int or terms<1 or type(bits) is not int or bits<1:
        raise ValueError("positive rational and precision")
    k=r.numerator.bit_length()-r.denominator.bit_length()
    u=r/F(2)**k
    if u<1:k-=1;u*=2
    assert 1<=u<2
    a=_atanh_log((u-1)/(u+1),terms)
    b=_atanh_log(F(1,3),terms)
    return outward(add(a,scale(k,b)),bits)

def log2_interval(r):
    a=log_interval(r);b=log_interval(2)
    assert b[0]>0
    z=[x/y for x in a for y in b]
    return outward((min(z),max(z)))

def intersect(a,b):
    z=max(a[0],b[0]),min(a[1],b[1])
    assert z[0]<=z[1]
    return z

def harmonic(n,p=1):
    if type(n) is not int or n<0 or type(p) is not int or p<1:
        raise ValueError("finite harmonic")
    return sum((F(1,k**p) for k in range(1,n+1)),F(0))

def gamma_bracket(n):
    if n<1:raise ValueError("positive cutoff")
    H=harmonic(n)
    return H-log_interval(n+1)[1],H-log_interval(n)[0]

def prefix_envelope(x):
    """For every live prefix R_N <= 2N+B, including after zero extension."""
    if x==1:return 0,0
    b=v2(x-1)
    return b,x.bit_length()-1-b

def harmonic_lanes(r):
    r=tuple(r)
    if any(type(a) is not int or a<0 for a in r):raise ValueError("nonnegative charge")
    W=F(0);C=ZERO;L=ZERO;P=F(1);R=0;rows=[]
    for n,a in enumerate(r,1):
        w=F(a,n);z=F(n+1,n);j=scale(a,log_interval(z))
        D=add((w,w),scale(-1,j))
        lo=F(a,2*n*(n+1));hi=F(a,2*n*n)
        D=intersect(D,(lo,hi))
        L=add(L,j);C=add(C,D);W+=w;P*=z**a;R+=a
        rows.append(dict(mark=nat_address((35,n-1)),clock=n-1,charge=a,prefix=R,
                         harmonic=w,log_ratio=z,log_lane=j,finite_part=D,
                         harmonic_total=W,log_total=L,finite_part_total=C))
    L=intersect(L,log_interval(P))
    C=intersect(C,add((W,W),scale(-1,L)))
    return dict(rows=tuple(rows),charge_total=R,harmonic_total=W,
                log_product=P,log_total=L,finite_part=C)

def oil_tail_bound(B,M,R):
    """Universal fixed-origin tail of sum r*(1/n-ln(1+1/n)).
    Uses envelope 2n+B, exact integral against positive cumulative charge.
    Does not bound the (possibly divergent) harmonic recharge itself.
    """
    if not (type(M) is int and M>=1 and 0<=R<=2*M+B and B>=0):
        raise ValueError("envelope")
    return F(2,M)+F(B-R,2*M*M)

def primitive_telescope(edges):
    """Log of x/2^b, with all ternary and unit data inherited.
    Only consecutive live prefix; zero valuations never assigned.
    """
    E=tuple(edges);N=len(E)
    if not N:return dict(length=0,rows=(),weighted_eta=ZERO,weighted_w=ZERO)
    if any(z["status"]!="live" for z in E) or any(z["y"]!=w["x"] for z,w in zip(E,E[1:])):
        raise ValueError("consecutive live arrows")
    x0=E[0]["x"];b0=E[0]["before_depth"][0];w0=F(x0,2**b0)
    p=w0;eta=ZERO;interior=ZERO;A=F(0);rows=[];raw=F(1)
    xs=[]
    for n,z in enumerate(E,1):
        x=z["x"];y=z["y"];b,d=z["before_depth"];B,D=z["after_depth"];u,U=z["primitive"]
        w=F(x,2**b);W=F(y,2**B);c=z["recharge"];h=F(3*x+1,3*x)
        assert w==p==3**d*u+F(1,2**b) and W==3**D*U+F(1,2**B)
        assert F(2)**c*W/w==3*h
        j=log2_interval(h);l=log2_interval(w);L=log2_interval(W)
        target=add(log2_interval(3),j,l,scale(-1,L))
        assert target[0]<=c<=target[1]
        eta=add(eta,scale(F(1,n),j));A+=F(c,n)
        if n<N:interior=add(interior,scale(F(1,n*(n+1)),L))
        raw*=h;p=W;xs.append(x)
        rows.append(dict(mark=nat_address((36,n-1)),clock=n-1,raw=z,stripped=(w,W),eta_ratio=h,
                         eta_interval=j,log_stripped=(l,L),harmonic_charge=F(c,n)))
    assert F(2)**sum(z["recharge"] for z in E)*p/w0==3**N*raw
    end=scale(F(1,N),log2_interval(p));wt=add(end,interior)
    rhs=add(scale(harmonic(N),log2_interval(3)),eta,log2_interval(w0),scale(-1,wt))
    assert rhs[0]<=A<=rhs[1]
    distinct=len(set(xs+[E[-1]["y"]]))==N+1
    # Finite rearrangement bound for pairwise distinct live odd x>=3.
    eta_upper=None
    if distinct:
        eta_upper=F(2,3)*sum((F(1,n*(2*n+1)) for n in range(1,N+1)),F(0))
        assert eta[0]<=eta_upper
    return dict(length=N,rows=tuple(rows),initial=w0,terminal=p,
                exact_product=raw,weighted_eta=eta,weighted_w=wt,
                boundary=end,interior=interior,harmonic_charge=A,
                harmonic_interval=rhs,distinct=distinct,eta_upper=eta_upper)

def native_coercivity(x,n):
    """Retain all source events, including terminal and postterminal states.
    Only the derived charge stream is stopped/zero extended at first 1.
    """
    T=native_relaxation(x,n);b,B=prefix_envelope(x);r=[];R=0;live=[];first=None
    if x==1:first=0
    for z in T["centered"]:
        if z["status"]=="live":
            assert first is None
            c=z["recharge"];live.append(z)
        else:
            c=0
            if z["status"]=="merger":
                assert first is None;first=z["clock"]+1
        r.append(c);R+=c;i=len(r)
        assert R<=2*i+B
        if first is None:assert R>=i+1-b
    H=harmonic_lanes(r)
    for i,z in enumerate(H["rows"],1):
        if i<=len(live):assert z["harmonic_total"]>=harmonic(i)+1-b
    P=primitive_telescope(live)
    if live:assert P["harmonic_charge"]==H["harmonic_total"]
    eps=F(0) if first is not None else oil_tail_bound(B,n,R)
    return dict(source=T,charges=tuple(r),first_merger=first,initial_depth=b,
                envelope_constant=B,lanes=H,primitive=P,
                gamma=gamma_bracket(n),oil_limit_interval=add(H["finite_part"],(F(0),eps)),
                oil_tail=eps)

def abel_window(T,t):
    """Exact finite Abel normalized charge and rigorous unseen-tail envelope."""
    t=F(t)
    if not 0<t<1:raise ValueError("Abel parameter")
    r=T["charges"];M=len(r);R=sum(r);B=T["envelope_constant"];b=T["initial_depth"]
    value=(1-t)*sum((a*t**i for i,a in enumerate(r)),F(0))
    eps=F(0) if T["first_merger"] is not None else t**M*((1-t)*(2*(M+1)+B-R)+2*t)
    upper=min(value+eps,2+(1-t)*B)
    assert value<=upper
    lower=max(F(0),1-(1-t)*(b-1)) if T["first_merger"] is None else None
    # No certificate claims to skip the actual observed source tape.
    return dict(parameter=t,partial=value,tail_upper=eps,upper=upper,
                hypothetical_survivor_lower=lower,
                global_unconditional_upper=2+(1-t)*B)

def integer_dirichlet(T,p):
    """Independent exact positive integer exponent finite-zeta ruler."""
    if type(p) is not int or p<2:raise ValueError("integer exponent > 1")
    r=T["charges"];M=len(r);B=T["envelope_constant"];R=sum(r)
    Z=sum((F(a,n**p) for n,a in enumerate(r,1)),F(0));H=harmonic(M,p)
    # Integral against prefix envelope after M, with actual past subtracted.
    eps=F(0) if T["first_merger"] is not None else F(2*p,(p-1)*M**(p-1))+F(B-R,M**p)
    low=H+1-T["initial_depth"] if T["first_merger"] is None else None
    if low is not None:assert Z>=low
    return dict(exponent=p,partial=Z,tail_upper=eps,upper=Z+eps,
                finite_survival_lower=low,harmonic_ruler=H)

def weighted_rz(T,d,c):
    """Full native time-pair geometry with harmonic charge weights.
    Marks, both report lanes, both raw currents, and skipped pairs retained.
    """
    S=T["source"];R=vacuum_rz(S["e"],S["f"],d,c);q=R["modulus"];n=len(T["charges"])
    marks=tuple(a[0] for a in R["anchor"])
    w={m:F(a,i+1) for i,(m,a) in enumerate(zip(marks,T["charges"]))}
    A=defaultdict(F);B=defaultdict(F);W=sum(w.values(),F(0));rows=[]
    for i,m in enumerate(marks):
        A[S["e"][i]%q]+=w[m];B[S["e"][i+1]%q]+=w[m]
    before=sum(z*z for z in A.values());after=sum(z*z for z in B.values())
    J=F(0);X=F(0);perlag=defaultdict(F);lag_excluded=defaultdict(F)
    for row in R["pairs"]:
        m,k,h,delta,g,K,old,new,exclude=row;weight=w[m]*w[k];event=weight*(new-old)
        J+=event;perlag[h]+=event
        if exclude:X+=event;lag_excluded[h]+=event
        rows.append(dict(raw=row,weight=weight,signed_current=event))
    diag=sum(z*z for z in w.values())
    assert after-before==J and sum(perlag.values())==J
    assert sum(z["weight"]*z["raw"][6] for z in rows)+diag==before
    assert sum(z["weight"]*z["raw"][7] for z in rows)+diag==after
    return dict(native=R,marks=marks,weights=tuple(w.items()),mass=W,
                before=tuple(sorted(A.items())),after=tuple(sorted(B.items())),
                diagonal=diag,pairs=tuple(rows),purity_before=None if W==0 else before/W**2,
                purity_after=None if W==0 else after/W**2,
                raw_collision=(before,after),neutral=(before-W**2/q,after-W**2/q),
                signed_current=J,excluded=X,remaining=J-X,lag=tuple(sorted(perlag.items())),
                excluded_lag=tuple(sorted(lag_excluded.items())))

def growing_alias(n,d,c):
    """Actual arbitrary all-a=1 prefix, b_i=1 and charge 1 at each step.
    Distinguish from steady and all-a=2 aliases by absolute anchored report.
    """
    if any(type(v) is not int or v<1 for v in (n,d,c)):raise ValueError("positive lengths")
    x=2**(n+d+2)*3**c-1;T=native_coercivity(x,n)
    assert T["charges"]==(1,)*n and T["initial_depth"]==1
    assert T["source"]["e"][-1]+1==3**(n+c)*2**(d+2)-1
    assert all(e%(2**d*3**c)==(-2)%(2**d*3**c) for e in T["source"]["e"])
    R=weighted_rz(T,d,c)
    assert R["signed_current"]==R["native"]["motion"]["signed_current"]==0
    assert R["purity_before"]==R["purity_after"]==1
    return dict(seed=x,turns=n,aperture=(d,c),history=T,rz=R)

def oily_bbp_reference(n):
    """Separate original #307 four-pole forcing: no joint source assumed."""
    if type(n) is not int or n<2:raise ValueError("cutoff")
    def r(k):
        return F(4,8*k-7)-F(2,8*k-4)-F(1,8*k-3)-F(1,8*k-2)
    ar=tuple(r(i) for i in range(1,n+1));assert ar[0]==F(47,15) and ar[-1]>0
    ratios=tuple(x/y for x,y in zip(ar,ar[1:]));P=prod(ratios,start=F(1))
    assert P==ar[0]/ar[-1]
    H=2*harmonic(n-1);V=add(log_interval(P),(-H,-H))
    return dict(clocks=tuple(nat_address((37,i)) for i in range(1,n+1)),
                source=ar,ratios=ratios,product=P,finite_part=V,scaled_last=n*n*ar[-1])

def rebase_compare(T,m,t):
    """Keep absolute and restarted harmonic clocks; carry exact shift debt."""
    r=T["charges"];n=len(r);t=F(t)
    if type(m) is not int or not 0<=m<n or not 0<t<1:raise ValueError("cut and Abel parameter")
    x=T["source"]["e"][m]+1;S=native_coercivity(x,n-m)
    assert S["charges"]==r[m:] and S["source"]["e"]==T["source"]["e"][m:]
    prefix=sum((F(a,i+1) for i,a in enumerate(r[:m])),F(0));rows=[]
    for j,a in enumerate(r[m:],1):
        local=F(a,j);absolute=F(a,m+j);debt=F(a*m,j*(m+j))
        assert local-absolute==debt
        rows.append(dict(absolute_mark=nat_address((35,m+j-1)),local_mark=nat_address((35,j-1)),
                         absolute_clock=m+j-1,local_clock=j-1,charge=a,
                         local=local,absolute=absolute,shift_debt=debt))
    L=sum(z["local"] for z in rows);A=sum(z["absolute"] for z in rows);D=sum(z["shift_debt"] for z in rows)
    assert L-A==D and prefix+A==T["lanes"]["harmonic_total"]
    z=abel_window(T,t)["partial"];v=abel_window(S,t)["partial"]
    p=(1-t)*sum((a*t**i for i,a in enumerate(r[:m])),F(0))
    assert z==p+t**m*v
    M=n-m;B=S["envelope_constant"];R=sum(r[m:])
    bound=F(0) if S["first_merger"] is not None else m*(F(4,M)+F(B-R,M*M))
    return dict(root=x,cut=m,rows=tuple(rows),local=L,absolute=A,shift_debt=D,prefix=prefix,
                shift_tail_upper=bound,abel=(z,p,t**m,v),restart=S)
