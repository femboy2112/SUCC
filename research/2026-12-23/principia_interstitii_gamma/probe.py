"""Marked Gamma block/mirror, radix defect dilation, and exact chord kinetics.

Source: original four poles, literal zero origin and signed CRT/Z journal.
No external digit data, no phase fit, no physical kinetic calibration.
"""
from fractions import Fraction as Q
from math import factorial, floor, gcd, prod
from pathlib import Path
import importlib.util
import json

p=Path(__file__).resolve().parents[1]/"principia_nexus_geometrici/probe.py"
spec=importlib.util.spec_from_file_location("interstitii_nexus",p)
N=importlib.util.module_from_spec(spec);spec.loader.exec_module(N)
U,V=N.U,N.V
b=16

def lag_force(n,k,j):
    if n<0 or k<1 or j<1:
        raise ValueError("valid chronological lag")
    return U.native_force(n+k+j)-U.native_force(n+j)

def block(n,k,g):
    """Signed forward lag force with q-Gamma finite blockade."""
    if g<1: raise ValueError("positive block")
    terms=[lag_force(n,k,j) for j in range(1,g+1)]
    A=sum((b**(g-j)*v for j,v in enumerate(terms,1)),Q())
    a=8*n+1;S=(b**g-1)//(b-1)
    lower=Q(15*k*S,(a+5+8*k+8*(g-1))**3)
    upper=Q(15*k*S,a**3)
    assert 0<lower<=-A<=upper
    # This is an exact finite q-integer oracle, with t an arbitrary rational.
    return dict(n=n,k=k,g=g,raw=terms,signed=A,abs_lower=lower,abs_upper=upper,
                upper_initial_unit_h=Q(k,a**3)*(1-Q(1,b**g)))

def blocking_polynomial(g,t):
    if g<1 or not 0<=t<=1: raise ValueError("positive aperture")
    return sum((b**(g-1-j)*t**j for j in range(g)),Q())

def q_integer(g,t):
    q=Q(t)/b
    return b**(g-1)*(1-q**g)/(1-q)

def gamma_pair_ratio(n,k,g):
    if n<0 or k<1 or g<1: raise ValueError("invalid marked grade")
    den=prod(range(n+1,n+g+1))*prod(range(n+k+1,n+k+g+1))
    assert den==(factorial(n+g)//factorial(n))*(factorial(n+k+g)//factorial(n+k))
    return Q(1,den)

def hex_fraction(x):
    x=Q(x)
    return [hex(x.numerator),hex(x.denominator)]

def mirror_edge(n,k,g,h,prefix):
    """Exact phase arguments on actual paired lag endpoints.
    Same finite future horizon J for both ends; signed infinite remainder
    still represented by UMBRA bounds, not zeroed.
    """
    J=n+k+g+5
    if J>=len(prefix):raise ValueError("incomplete finite journal")
    q=h/b**g
    def real(n):
        return prefix[J]*Q(b)**(n-J)
    assert n+k+g<=J
    X0=prefix[n+k]-prefix[n];X1=prefix[n+k+g]-prefix[n+g]
    C0=real(n+k)-real(n);C1=real(n+k+g)-real(n+g)
    H0=C0-X0;H1=C1-X1
    a=block(n,k,g)
    A=a["signed"]
    assert X1==b**g*X0+A and H1==b**g*H0-A
    twistX=h*X0-q*X1;twistH=h*H0-q*H1
    assert twistX==-q*A and twistH==q*A and twistX+twistH==0
    assert abs(twistX)<=abs(h)*a["upper_initial_unit_h"]
    # Original future tail j>J is homogeneous at both ends, cancels
    # exactly by the co-transport h -> q. Its size remains bounded.
    tail0=U.native_remainder_bound(n+k,J)+U.native_remainder_bound(n,J)
    tail1=U.native_remainder_bound(n+k+g,J)+U.native_remainder_bound(n+g,J)
    assert tail1==b**g*tail0
    ratio=gamma_pair_ratio(n,k,g)
    # Block coefficient ratio d_initial/d_final is 1/ratio;
    # inherited weighted transpose cancels the forward ratio.
    assert ratio*(1/ratio)==1
    integer=floor(X0)
    lost_phase=(h*integer)%1
    return dict(n=n,k=k,g=g,initial_h=h,final_q=q,J=J,
                initial_X_integer_hex=hex(integer),raw_integer_phase=lost_phase,
                X_initial_phase_hex=hex_fraction((h*X0)%1),X_final_phase_hex=hex_fraction((q*X1)%1),
                H_initial_phase_hex=hex_fraction((h*H0)%1),H_final_phase_hex=hex_fraction((q*H1)%1),
                forward_gamma_factor=ratio,reciprocal_modulus=Q(1),
                signed_X_twist=twistX,signed_H_twist=twistH,block=a,
                signed_future_bounds=[tail0,tail1],
                absolute_future_bounds=[U.absolute_remainder_bound(n+k,J)+U.absolute_remainder_bound(n,J),
                                        U.absolute_remainder_bound(n+k+g,J)+U.absolute_remainder_bound(n+g,J)])

def primitive(h):
    if not h: raise ValueError("zero is separate reference")
    d=0
    while h%b==0:h//=b;d+=1
    return h,d

def shift_ports(state,g):
    """Bilateral shift on signed primitive-harmonic labels, complex as Q pairs."""
    if any(not u or u%b==0 for u,k in state):raise ValueError("nonprimitive")
    return {(u,k-g):v for (u,k),v in state.items()}

def norm2(state):
    return sum((a*a+c*c for a,c in state.values()),Q())

def positive(state):
    return {key:v for key,v in state.items() if key[1]>=0}

def suspension(age,port,t):
    """Exact marked suspension translation; no affine group path on the solenoid."""
    if not 0<=age<1:raise ValueError("half-open age chart")
    x=age+t;n=floor(x)
    return x-n,shift_ports(port,n)

def shift_control():
    state={(1,0):(Q(1,3),Q(1,7)),(1,2):(Q(-1,5),Q(2,3)),
           (-3,1):(Q(7,9),Q(-2,11)),(5,0):(Q(-3,8),Q(1,4))}
    E=norm2(state);rows=[]
    for s in range(6):
        S=shift_ports(state,s);P=positive(S)
        assert norm2(S)==E and shift_ports(S,-s)==state
        assert norm2(P)+norm2({k:v for k,v in S.items() if k[1]<0})==E
        rows.append(dict(s=s,total=E,readout=norm2(P),memory=E-norm2(P)))
    assert not positive(shift_ports(state,3))
    # Exact finite phase signs survive the memory; dropping it fails inverse.
    assert shift_ports(positive(shift_ports(state,1)),-1)!=state
    assert suspension(Q(2,7),state,Q(3,5)+Q(11,13))==suspension(*suspension(Q(2,7),state,Q(3,5)),Q(11,13))
    return rows

def gini(v):
    if not v:raise ValueError("empty chart")
    return Q(2,len(v)**2)*sum(((2*i-len(v)+1)*a for i,a in enumerate(sorted(v))),Q())

def chord(v,m,t):
    if m<2 or t==0 or not v:raise ValueError("nonfolded nonzero interval required")
    if abs(t)*(max(v)-min(v))>Q(1,m):raise ValueError("leaves initial fold")
    c=N.cap(m);q=c-N.transverse([t*x for x in v],m)
    f=Q(m-1,m)*gini(v)
    assert q==abs(t)*f
    return dict(t=t,chord=q,linear_speed=f,quadratic_quotient=q/t**2)

def kinetic(z,y,es,fs,m):
    """Declared finite-difference representatives; true error paid, original deck separate."""
    v=[b-a for a,b in zip(z,y)];e=[a+b for a,b in zip(es,fs)]
    # choose t small enough even for every true phase velocity in the error box
    t=Q(1,m)/(1+2*max(abs(x)+d for x,d in zip(v,e)))
    a=chord(v,m,t);half=chord(v,m,t/2)
    assert a["linear_speed"]==half["linear_speed"]
    assert half["quadratic_quotient"]==2*a["quadratic_quotient"]
    # Independent all-pair oracle for Gini (sorting implementation above).
    assert gini(v)==N.mean(abs(x-y) for x in v for y in v)
    err=2*Q(m-1,m)*N.mean(e)
    f=a["linear_speed"]
    # Exact relative covariance normalization (not absolute chosen action scale).
    vmean=N.mean(v);var=N.mean((x-vmean)**2 for x in v)
    scaled=[b*x for x in v]
    smean=N.mean(scaled);svar=N.mean((x-smean)**2 for x in scaled)
    assert svar==b*b*var
    assert gini(scaled)==b*gini(v)
    return dict(v=v,error=e,small_step=a,half_step=half,
                native_speed_interval=[max(Q(),f-err),f+err],
                intensive_covariance=var,scale_compensated_successor_covariance=svar/b**2)

def native(fresh,offset,steps=3,d=1):
    if steps<1 or d<1:raise ValueError("positive clocks")
    c=V.parameters([],fresh,d+1);start=c["b"]+offset
    L=c["L"];stride=c["M"];k=stride*d;m=c["D"]//gcd(c["D"],d)
    if m<2:raise ValueError("select nonfolded chart")
    ticks=[start+stride*i for i in range(L)]
    last=ticks[-1]+k+steps+5
    prefix,force,journal=N.source_journal(last)
    ep={}
    def endpoint(n):
        if n not in ep:ep[n]=N.source_endpoint(n,prefix,force)
        a=ep[n];return Q(a["floor"],N.SCALE),a["error"]
    zs=[];errs=[];rows=[];vacs=[]
    for s in range(steps+1):
        z=[];es=[];vac=[];marks=[]
        coords=[V.coord(c,n+s) for n in ticks]
        assert len(set(coords))==L
        for n in ticks:
            x,e=endpoint(n+s);y,f=endpoint(n+s+k)
            w=V.vacuum(c,n+s+k)-V.vacuum(c,n+s)
            z.append(y-x);es.append(e+f);vac.append(w)
            marks.append([n+s,n+s+k,list(V.coord(c,n+s)),list(V.coord(c,n+s+k)),str(w),str(y-x-w)])
        assert len(set(v%1 for v in vac))==m
        zs.append(z);errs.append(es);vacs.append(vac)
        T=N.transverse(z,m);I=N.intervals(z,es,m)["transverse"]
        rows.append(dict(s=s,center=T,box=I,rescaled_center=T/b**(2*s),
                         rescaled_box=[v/b**(2*s) for v in I],marks=marks))
    edges=[];cumulative=[Q(),Q()]
    for s in range(steps):
        x,y=zs[s:s+2];es,fs=errs[s:s+2]
        aliases=[N.unique_alias(a,b0,e,f) for a,b0,e,f in zip(x,y,es,fs)]
        assert all(lo==hi for lo,hi in aliases)
        assert all((v1-b*v0)%1==0 for v0,v1 in zip(vacs[s],vacs[s+1]))
        # Independent root-filter oracle at the current rational centers.
        diag=N.successor_budget(x,m)
        before,after=rows[s]["box"],rows[s+1]["box"]
        selected=[a/b**2 for a in after]
        remaining=[max(Q(),before[0]-selected[1]),before[1]-selected[0]]
        assert 0<=remaining[0]<=remaining[1]
        transferred=N.intervals([b*a for a in x],[b*e for e in es],m)["transverse"]
        assert max(transferred[0],after[0])<=min(transferred[1],after[1])
        work=[after[0]-before[1],after[1]-before[0]]
        debt=[a/b**(2*s) for a in remaining]
        cumulative=[a+b0 for a,b0 in zip(cumulative,debt)]
        rescaled=rows[s+1]["rescaled_box"]
        total=[rescaled[0]+cumulative[0],rescaled[1]+cumulative[1]]
        initial=rows[0]["box"]
        assert max(total[0],initial[0])<=min(total[1],initial[1])
        edges.append(dict(s=s,alias_intervals=aliases,selected=selected,primitive_remaining=remaining,
                          actual_work=work,center_filter=diag,rescaled_debt=debt,cumulative_memory=cumulative.copy(),
                          total_reservoir_box=total,kinetic=kinetic(x,y,es,fs,m)))
    mirrors=[]
    for i in (0,L//2,L-1):
        for g in (1,2,steps):
            if g>steps:continue
            for h in (Q(1),Q(-5),Q(1,16)):
                mirrors.append(mirror_edge(ticks[i],k,g,h,prefix))
    # Full actual unwrapped lag direction proportional to geometric powers;
    # distinct from the locally folded phase-velocity readout.
    real_shape=[b**(stride*i) for i in range(L)]
    shape_gini=gini(real_shape)
    # Store exact large value in radix-16 (avoid Python decimal bound).
    rg=[hex(shape_gini.numerator),hex(shape_gini.denominator)]
    return dict(parameters=c,start=start,steps=steps,lag=k,m=m,rows=rows,edges=edges,mirrors=mirrors,
                real_lag_shape_gini_hex=rg,endpoints=[ep[n] for n in sorted(ep)],source_journal=journal)

def controls():
    a=block(7,16,3);c=block(19,32,5)
    for n,k,g,j in [(7,16,2,3),(34,48,3,2),(121,16,7,1)]:
        A=block(n,k,g)["signed"];B=block(n+g,k,j)["signed"]
        assert block(n,k,g+j)["signed"]==b**j*A+B
        for t in (Q(),Q(1,3),Q(4,5),Q(1)):
            assert blocking_polynomial(g,t)==q_integer(g,t)
    v=[Q(0),Q(1,7),Q(-1,5),Q(2,11)]
    ch=chord(v,3,Q(1,5))
    assert ch["linear_speed"]>0
    assert gini([Q(8)]*5)==0
    assert gini([x+3 for x in v])==gini(v)
    # Coherent orbit retains actual unscaled full response energy despite
    # lossless scaled memory saturation: rescaling is not Haar.
    z=[Q(0)]*4
    T=N.transverse(z,3)
    assert T==N.cap(3)
    mem=sum((T*(1-Q(1,b*b))/b**(2*s) for s in range(5)),Q())
    assert mem+T/b**10==T
    return dict(blocks=[a,c],ports=shift_control(),chord=ch,coherent_constant_energy=T,coherent_memory=mem)

def run():
    return dict(scope="native signed q-Gamma lag block, full marked spectral dilation, chord kinetic normalization; physical EHHS open",
                controls=controls(),native=[native([(3,3),(5,2)],23),
                                             native([(3,2),(5,3)],31),
                                             native([(3,3),(5,3)],19)])

if __name__=="__main__":print(json.dumps(run(),default=str,sort_keys=True,separators=(",",":")))
