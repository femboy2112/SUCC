"""Exact vacuum-subtracted Gamma, centered PP recharge and RZ pair dynamics.

Compulsory relaxation is conditional on an explicit excitation bound or
finite basin certificate; no unbounded such bound is inferred.
"""
from fractions import Fraction as F
from math import prod
from observational_succ.talisman_entanglement import odd_arrow,lag_one,nat_address,silent_parameter
from observational_succ.talisman_aperture_decoder import v2
from observational_succ.talisman_bridge_dynamics import report_motion,time_dirichlet,geometry_motion,STAR
Q=F(3,4)

def vp3(x):
    if type(x) is not int or x==0:raise ValueError("nonzero integer")
    c=0
    while x%3==0:x//=3;c+=1
    return c

def vacuum_run(x):
    """Exact maximal consecutive a=2 prefix, computed before stepping."""
    a,y=odd_arrow(x)
    if x==1:return dict(source=x,steady=True,run=None,exit=None)
    e=x-1;b=v2(e);c=vp3(e);u=e//2**b;t=(b-1)//2
    gap=3**t*2**(b-2*t)*u;z=gap+1
    A,Y=odd_arrow(z)
    if b%2:
        assert A==1 and Y-1==3**(t+1)*u+1
    else:
        v=v2(3**(t+1)*u+1)
        assert A==2+v and Y-1==(3**(t+1)*u+1)//2**v-1
    assert vp3(gap)==c+t and v2(gap)==b-2*t
    return dict(source=x,steady=False,initial_depth=(b,c),odd_mantissa=u,run=t,
                exit=z,exit_letter=A,after_exit=Y,exit_depth=(b-2*t,c+t),
                ratio=Q**t)

def centered_edge(x,i=0):
    """Actual PP against fixed reference 1, not the lag-one reference."""
    a,y=odd_arrow(x);e=x-1;E=y-1;c=min(a,2)
    f=F(4-2**a,2**a)*F(3*x+1,4) # equivalent (1-2^(a-2))*y
    # Direct source forcing from affine comparison with vacuum q.
    assert f==E-Q*e==(1-F(2**a,4))*y
    K=(4-2**c)-(2**a-2**c)*y
    assert 2**c*E==3*e+K
    raw=dict(mark=nat_address((29,i)),clock=i,x=x,y=y,letter=a,e=e,next_e=E,
             vacuum_drive=f,center_carry=4-2**a,pp_min=c,pp_K=K,
             unwrapped=3*e+4-2**a,delta=x-y)
    if e==0:
        assert a==2 and E==f==0
        raw.update(status="steady",correction=None,recharge=None)
    elif E==0:
        assert 3*e+K==0
        raw.update(status="merger",correction=F(0),recharge=None,before_depth=(v2(e),vp3(e)))
    else:
        b,B=v2(e),v2(E);d,D=vp3(e),vp3(E)
        u=e//(2**b*3**d);U=E//(2**B*3**D)
        r=a+B-b;s=d+1-D;rho=F(2**a*E,3*e);pp=F(2**c*E,3*e)
        assert rho==1+F(4-2**a,3*e)==F(2)**r*F(3)**(-s)*F(U,u)
        pp_r=c+B-b
        assert r==pp_r+max(a-2,0) and r>=0
        assert (r==0)==(a==2)
        if a==2:assert B==b-2 and D==d+1 and s==0 and pp_r==0
        elif a==1:assert b==1 and r==B and D==0
        else:
            assert b==2 and r==B+a-2
            if a%2:assert D==0
        raw.update(status="live",before_depth=(b,d),after_depth=(B,D),primitive=(u,U),
                   correction=rho,pp_correction=pp,recharge=r,pp_recharge=pp_r,
                   skew=max(0,a-2),ternary_loss=s)
    return raw

def defect_energy(values,drives):
    """q resolvent finite exact l1/Parseval identity with boundary."""
    v=tuple(map(F,values));f=tuple(map(F,drives))
    if len(v)!=len(f)+1:raise ValueError("complete boundary")
    if any(y-Q*x!=g for x,y,g in zip(v,v[1:],f)):raise ValueError("vacuum recurrence defect")
    E=sum(x*x for x in v[:-1]);D=sum((y-x)**2 for x,y in zip(v,v[1:]))
    B=(1-Q)*(v[-1]**2-v[0]**2);P=sum(x*x for x in f)
    assert P==(1-Q)**2*E+Q*D+B
    l1=sum(abs(x) for x in f);lower=(1-Q)*sum(abs(x) for x in v[:-1])+abs(v[-1])-abs(v[0])
    assert l1>=lower
    return dict(length=len(f),norm_energy=E,gradient_energy=D,boundary=B,drive_energy=P,
                l1=l1,l1_lower=lower,signed_sum=sum(f),initial=v[0],terminal=v[-1])

def polynomial(v,f):
    """Exact coefficients, (1-qz)V=e0-eN*z^N+zF."""
    v=tuple(map(F,v));f=tuple(map(F,f));defect_energy(v,f);n=len(f)
    if n==0:return dict(left=(F(0),),right=(F(0),),values=v,drives=f)
    L=(v[0],)+tuple(v[i]-Q*v[i-1] for i in range(1,n))+(-Q*v[n-1],)
    R=(v[0],)+f[:-1]+(f[-1]-v[-1],)
    assert L==R
    return dict(left=L,right=R,values=v,drives=f)

def native_relaxation(x,n):
    """Actual PP tape, both centered reference and actual lag-one lanes."""
    if type(n) is not int or n<1:raise ValueError("positive finite length")
    t=lag_one(x,n);xs=t["states"][:n+1];edges=tuple(centered_edge(z,i) for i,z in enumerate(xs[:-1]))
    assert all(r["y"]==xs[i+1] and r["letter"]==t["letters"][i] for i,r in enumerate(edges))
    e=tuple(z-1 for z in xs);f=tuple(r["vacuum_drive"] for r in edges)
    J=tuple(z-y for z,y in zip(e,e[1:]));g=tuple(z-y for z,y in zip(f,f[1:]))
    # Independent lag-one PP native signed K (comparison stops at merger).
    pp=[]
    for row in t["edges"]:
        i=row[0]
        if i>=n-1:continue
        c=min(row[5],row[6])
        z=(F(3,2**c)-Q)*row[8]+F(row[7],2**c)
        assert z==g[i] and row[9]==J[i+1]
        pp.append(dict(mark=nat_address((30,i)),raw=row,vacuum_drive_difference=z))
    # Exact convolution through complete chronology using two independent forms.
    C=F(0);V=e[0];conv=[]
    for i,z in enumerate(f):
        C=Q*C+z;V=Q*V+z
        assert V==e[i+1]==Q**(i+1)*e[0]+C
        A=t["frames"][i+1];B=A[5]
        assert A[2]*e[i+1]==A[3]*e[0]+2*B
        # Difference from length-matched vacuum absolute Gamma normalized carry.
        assert F(A[3],A[2])*e[0]+F(2*B,A[2])==e[i+1]
        conv.append(dict(mark=nat_address((31,i+1)),clock=i+1,vacuum_memory=Q**(i+1),
                         driven=C,e=V,raw_gamma=A))
    live=tuple(r for r in edges if r["status"]=="live");R=sum(r["recharge"] for r in live)
    S=sum(r["ternary_loss"] for r in live)
    if live:
        k=len(live);b,c0=live[0]["before_depth"];B,D=live[-1]["after_depth"]
        assert R==sum(r["letter"] for r in live)+B-b
        assert R>=k+1-b
        assert S==k+c0-D
        assert prod((r["correction"] for r in live),start=F(1))*F(3**k,2**sum(r["letter"] for r in live))==F(live[-1]["next_e"],live[0]["e"])
    return dict(source=t,centered=edges,lag_pp=tuple(pp),convolution=tuple(conv),e=e,f=f,delta=J,g=g,
                state_energy=defect_energy(e,f),delta_energy=defect_energy(J,g),
                state_polynomial=polynomial(e,f),delta_polynomial=polynomial(J,g),
                centered_recharge=R,centered_loss=S,live_edges=len(live),
                pp_recharge=sum(r["pp_recharge"] for r in live),skew=sum(r["skew"] for r in live))

def lag_relaxation(e,f,s=1):
    """Lag differences of the same exact source. Weighted quadratic comparison
    distinct from collision RZ; retain every boundary and sign."""
    if type(s) is not int:raise ValueError("integer lag weight")
    e=tuple(e);f=tuple(f);defect_energy(e,f);n=len(f);rows=[]
    for h in range(1,n):
        v=tuple(e[i+h]-e[i] for i in range(n-h+1))
        g=tuple(f[i+h]-f[i] for i in range(n-h))
        A=defect_energy(v,g);rows.append(dict(lag=h,weight=F(h)**(-s),values=v,drives=g,energy=A))
    total={k:sum(r["weight"]*r["energy"][k] for r in rows) for k in ("drive_energy","norm_energy","gradient_energy","boundary")}
    assert total["drive_energy"]==(1-Q)**2*total["norm_energy"]+Q*total["gradient_energy"]+total["boundary"]
    return dict(s=s,rows=tuple(rows),total=total)

def vacuum_rz(e,f,d,c):
    """Actual temporal RZ plus anchored vacuum witness. No equality between
    collision current and quadratic energy claimed."""
    if any(type(x) is not int or x<0 for x in (d,c)):raise ValueError("finite depth")
    e=tuple(e);f=tuple(map(F,f));defect_energy(e,f);n=len(f);q=2**d*3**c
    marks=[nat_address((32,i)) for i in range(n)]
    A={m:e[i]%q for i,m in enumerate(marks)};B={m:e[i+1]%q for i,m in enumerate(marks)}
    excluded=tuple((m,a) for i,m in enumerate(marks) for j,a in enumerate(marks) if abs(i-j)==1)
    C=report_motion(A,B,q,dict(zip(marks,range(n))),excluded=excluded);rows=[];anchor=[]
    for i,m in enumerate(marks):
        z=3*e[i]+4*f[i];assert z==4*e[i+1]
        anchor.append((m,int(A[m]==0),int(B[m]==0),e[i],f[i],z))
        for j,a in enumerate(marks):
            if i==j:continue
            delta=e[i]-e[j];g=f[i]-f[j];K=3*delta+4*g
            assert K==4*(e[i+1]-e[j+1])
            assert (K%(4*q)==0)==(B[m]==B[a])
            rows.append((m,a,j-i,delta,g,K,int(A[m]==A[a]),int(B[m]==B[a]),(m,a) in excluded))
    assert sum(r[7]-r[6] for r in rows)==C["mergers"]-C["splits"]
    return dict(motion=C,pairs=tuple(rows),anchor=tuple(anchor),lag1=time_dirichlet(C,1),
                remaining_lag1=time_dirichlet(C,1,remaining=True),modulus=q)

def certify_basin(H,cap):
    """Exact finite basin, no extrapolation. Each odd seed receives a full
    terminating trace or a recorded failure at cap."""
    if type(H) is not int or H<1 or type(cap) is not int or cap<0:raise ValueError("finite basin")
    rows=[];fail=[]
    for x in range(1,H+1,2):
        z=x;path=[z];letters=[]
        for _ in range(cap):
            if z==1:break
            a,z=odd_arrow(z);letters.append(a);path.append(z)
        if z!=1:fail.append(x)
        rows.append(dict(mark=nat_address((33,x)),source=x,states=tuple(path),letters=tuple(letters),hit=z==1))
    return dict(bound=H,cap=cap,rows=tuple(rows),failures=tuple(fail),certified=not fail,
                max_turns=max(len(r["letters"]) for r in rows))

def hitting_certificate(e,f,basin):
    """Exact sufficient finite spectral criterion; basin verified separately.
    If criterion fails no claim about convergence."""
    if not basin["certified"]:raise ValueError("uncertified basin")
    if any(type(z) is not int or z<0 or z%2 for z in e) or any(odd_arrow(x+1)[1]!=y+1 for x,y in zip(e,e[1:])):
        raise ValueError("native odd orbit required")
    A=defect_energy(e,f);n=A["length"]
    if n<1:raise ValueError("nonempty interval")
    # Independent recheck of the supplied terminating basin traces.
    H=basin["bound"]
    if tuple(r["source"] for r in basin["rows"])!=tuple(range(1,H+1,2)):raise ValueError("incomplete basin")
    for r in basin["rows"]:
        if not r["states"] or r["states"][0]!=r["source"] or r["states"][-1]!=1 or len(r["states"])!=len(r["letters"])+1:
            raise ValueError("bad basin trace")
        if any(odd_arrow(x)!=(a,y) for x,y,a in zip(r["states"],r["states"][1:],r["letters"])):
            raise ValueError("bad basin arrow")
    gap=(H+1 if H%2 else H) # smallest x-1 for odd x>H
    # no actual minimum used in deciding certificate
    mean=4*(A["signed_sum"]+A["initial"]-A["terminal"])/n
    assert mean==sum(e[:-1],F(0))/n
    ok=mean<gap
    if ok:assert any(z<gap for z in e[:-1])
    return dict(bound=H,window=n,exclusion_gap=gap,mean_excitation=mean,certificate=ok,
                weaker_endpoint_free=4*(A["signed_sum"]+A["initial"])/n<gap)

def silent_alias(n,d,c):
    """Finite exact vacuum report aliases, all a=2, unequal integers."""
    if any(type(x) is not int or x<1 for x in (n,d,c)):raise ValueError("positive aperture")
    x=1+2**(2*n+d+1)*3**c
    T=native_relaxation(x,n)
    assert all(r["letter"]==2 for r in T["centered"])
    assert all(z>0 and z%(2**d*3**c)==0 for z in T["e"])
    assert all(z==0 for z in T["f"])
    C=vacuum_rz(T["e"],T["f"],d,c)
    assert all(r[1:3]==(1,1) for r in C["anchor"])
    return dict(source=x,turns=n,aperture=(d,c),terminal=T["e"][-1]+1,history=T,rz=C)

def valuation_bound(t):
    """Exact integer/log comparison ledger (not numerical asymptotics)."""
    e=t["e"];a=tuple(r["letter"] for r in t["centered"]);n=len(a)
    x=tuple(z+1 for z in e)
    # product(3+1/x)=2^A x_N/x_0.
    P=prod((F(3*z+1,z) for z in x[:-1]),start=F(1));A=sum(a);k=a.count(1)
    assert P==F(2**A*x[-1],x[0]) and A>=2*n-k
    return dict(turns=n,total_valuation=A,positive_kicks=k,product=P,
                origin=x[0],terminal=x[-1],minimum=min(x[:-1]))

def spectral_power(v,f):
    """All Laurent power coefficients exactly: |W|^2=(1+q^2-q(z+z^-1))|V|^2.
    No numerical Fourier evaluation, no selected endpoint removed."""
    P=polynomial(v,f);n=len(f)
    def corr(a):
        n=len(a);return {h:sum(a[i]*a[i+abs(h)] for i in range(n-abs(h))) for h in range(1-n,n)}
    C=corr(tuple(map(F,v[:-1])));D=corr(P["right"])
    keys=set(range(-n,n+1))
    assert all(D.get(h,F(0))==(1+Q*Q)*C.get(h,F(0))-Q*(C.get(h-1,F(0))+C.get(h+1,F(0))) for h in keys)
    return dict(signal=tuple(sorted(C.items())),boundary_adjusted_drive=tuple(sorted(D.items())),
                multiplier=(Q*Q+1,-Q),min_gain=F(16,49),max_gain=F(16))

def vacuum_reference(n):
    if type(n) is not int or n<0:raise ValueError("finite vacuum clock")
    t=lag_one(1,n);rows=[]
    for i,x,P,H,C,B in t["frames"]:
        assert x==1 and P==4**i and H==3**i and C==P-H and B==0
        rows.append(dict(mark=nat_address((34,i)),clock=i,P=P,H=H,C=C,B=B,
                         origin_memory=F(H,P),normalized_force=F(C,P),centered=0))
    return dict(source=t,rows=tuple(rows))

def survivor_floors(H):
    """Necessary asymptotic floors conditional on a certified odd basin <=H.
    The caller must authenticate the finite basin separately."""
    if type(H) is not int or H<1:raise ValueError("finite bound")
    W=H+1 if H%2 else H
    return dict(gap=W,signed_drive=F(W,4),drive_energy=F(W*W,16),
                transverse_l1=F(W,16),transverse_energy=F(W*W,256))
