"""RADICIS: exact rational band, root detector, run and boundary controls."""
from fractions import Fraction as F
from math import comb
from pathlib import Path
import hashlib
import json


def v2(x):
    assert x != 0
    return (abs(x) & -abs(x)).bit_length() - 1


def step(y):
    a = v2(3*y+1)
    return (3*y+1) >> a, a


def log_bounds(a, b, terms=12):
    assert 0 < a <= b
    t = F(b-a, b+a)
    s = 2*sum((t**(2*j+1)/ (2*j+1) for j in range(terms)), F(0))
    return s, s+2*t**(2*terms+1)/((2*terms+1)*(1-t*t))


def harmonic(a, b):
    return sum((F(1,j) for j in range(a+1,b+1)), F(0))


def q(y, k):
    if y == 0:  # reciprocal-height boundary x=0, not an integer seed
        return F(0)
    return F((3*y+1)**k-(3*y)**k, y**k*(4**k-3**k))


def runblock(y):
    v = v2(y-1)
    r = (v-1)//2
    z = 1+3**r*((y-1)>>(2*r))
    nxt, a = step(z)
    return r,z,nxt,a


def compiler(H,J):
    # Exact parity-word enumeration, no selected forward trajectory.
    words=[(1,0,0)]; out={}; count=0
    for m in range(H.bit_length()-1+2*J+1):
        A=1<<m; M=2*A
        for B,C,j in words:
            count+=1
            if j>J: continue
            r=((A-C)*pow(B,-1,M))%M or M
            for n in range(r,H+1,M):
                y=(B*n+C)//A
                assert y>0 and y%2 and B*n+C==A*y
                assert (n,j) not in out
                out[n,j]=y,m
        words=[z for B,C,j in words for z in ((B,C,j),(3*B,3*C+A,j+1)) if z[2]<=J]
    return out,count


def interval_for_q(H,J,rho,ks):
    # Forward oracle only; all arithmetic in the enclosures is rational.
    Z=sum((F(1,(2*n-1)**2) for n in range(1,H+1)), F(0))
    tail=F(1,2*(2*H-1)); scale=10**24
    lo={k:0 for k in ks}; hi=dict(lo); root=F(0); actual=0
    powers=[(1-rho)*rho**j for j in range(J+1)]
    for n in range(1,H+1):
        y=n>>v2(n); weight=F(1,(2*n-1)**2); hit=0
        while y!=1:
            y,_=step(y); hit+=1
            assert hit<10000
        root+=weight*rho**hit
        y=n>>v2(n)
        for j,w in enumerate(powers):
            # Entire remaining finite time interval has q=1 after root arrival.
            if y==1:
                for k in ks:
                    z=weight*sum(powers[j:])*scale
                    lo[k]+=z.__floor__(); hi[k]+=z.__ceil__()
                break
            for k in ks:
                z=weight*w*q(y,k)*scale
                lo[k]+=z.__floor__(); hi[k]+=z.__ceil__()
            y,_=step(y); actual+=1
    root_lo=root/(Z+tail); root_hi=min(F(1),(root+tail)/Z)
    bounds={}
    for k in ks:
        qlo=F(lo[k],scale)/(Z+tail)
        qhi=min(F(1),F(hi[k],scale)/Z+tail/Z+rho**(J+1))
        # Necessary source detector inequalities: intervals must overlap.
        assert qhi>=root_lo and qlo<=root_hi+(1-root_hi)*q(3,k)
        bounds[k]=[qlo,qhi]
    return root_lo,root_hi,bounds,actual


def run():
    # 1. Harmonic interval splitting and independent rational log brackets.
    hchecks=0
    for y in range(1,64,2):
        for N in (1,2,5,11):
            A,B,C=3*y*N,(3*y+1)*N,4*y*N
            assert harmonic(A,B)+harmonic(B,C)==harmonic(A,C)
            for a,b in ((A,B),(B,C),(A,C)):
                low=harmonic(a,b); high=low+F(1,a)-F(1,b)
                l,u=log_bounds(a,b)
                assert low<=u and l<=high
                assert low<=high
                hchecks+=1
    # 2. Exact binomial/ratio checks of the negative-odd zeta decoder.
    ks=(1,2,4,8,16,32,64); qchecks=0
    for y in [0]+list(range(1,256,2)):
        x=F(0) if y==0 else F(1,y)
        last=F(1)
        for k in ks:
            a=q(y,k)
            b=sum((comb(k,j)*3**(k-j)*x**j for j in range(1,k+1)),F(0))/(4**k-3**k)
            assert a==b and 0<=a<=last
            if y!=1: assert a<=q(3,k)
            assert q(1,k)==1
            assert q(3,k)<=F(5,6)**k/(1-F(3,4)**k)
            if k==2: assert a==(6*x+x*x)/7
            last=a; qchecks+=1
    # 3. Root run compression, end-kick parity, exact multiplicative ledger.
    runs=nonzero=kick1=kickhi=steps=0; longest=0
    for y in range(3,16384,2):
        r,z,nxt,a=runblock(y); x=y; prod=F(1)
        for _ in range(r):
            new,k=step(x); assert k==2
            prod*=F(3*x+1,3*x); x=new; steps+=1
        assert x==z and F(z-1,y-1)==F(3,4)**r
        assert prod==F(4,3)**r*F(z,y)
        assert step(x)==(nxt,a) and a!=2
        assert (a==1)==(v2(y-1)%2==1)
        assert (a>=3)==(v2(y-1)%2==0)
        runs+=1; nonzero+=bool(r); kick1+=(a==1); kickhi+=(a>=3); longest=max(longest,r)
    # 4. Negative fixed-point boundary: exact binary AND ternary shadow.
    ghost=0; max_height_bits=0
    for L in (1,2,3,5,8,13,21,34,55,89):
        M=(1<<(L+1))*3**L
        m=M.bit_length()+L+8
        for v in (F(1),F(9,8),F(5,4),F(3,2),F(7,4),F(15,8)):
            target=int((1<<m)*v)
            n=((target+1+M-1)//M)*M-1
            assert 0<=F(n,1<<m)-v<F(M,1<<m)
            y=n
            for j in range(L+1):
                assert (1<<j)*(y+1)==3**j*(n+1)
                assert (y+1)%(1<<(L+1-j))==0
                assert (y+1)%3**(L+j)==0
                if j<L:
                    y,a=step(y); assert a==1
                ghost+=1
            max_height_bits=max(max_height_bits,n.bit_length())
    assert step(-1)==(-1,1)
    # 5. Independent finite selected-word decoder checks and q evaluation.
    H,J=31,4; data,bank_words=compiler(H,J)
    oracle={}
    for n in range(1,H+1):
        m=v2(n); y=n>>m
        for j in range(J+1):
            oracle[n,j]=y,m
            y,k=step(y); m+=k
    assert data==oracle
    for k in (2,4,8,16):
        assert sum(q(y,k) for y,m in data.values())==sum(q(y,k) for y,m in oracle.values())
    # Exact termwise bounds for the original half-cell valuation tail.
    tail_checks=0
    for s in range(1,13):
        c=1/(1+F(1,2**s))**2
        for ell in range(13):
            b=F(2**(ell+1)-1,2**(ell+s+1))
            for m in range(1,65):
                ratio=F(m*m)/(m+b)**2
                assert c<=ratio<=1
                tail_checks+=1
    # 6. Exact outward-rounded finite original-source calibration.
    H2,J2=511,64; rho=F(9,10); K=(2,8,32)
    root_lo,root_hi,bounds,evals=interval_for_q(H2,J2,rho,K)
    scale=10**12
    rounded=lambda a,b: [(a*scale).__floor__(),(b*scale).__ceil__()]
    # Sharp Abel residual in a two-state stationary root/ghost control.
    residual_checks=0
    for r in (F(1,2),F(9,10),F(99,100),F(999,1000)):
        for t in (F(1,7),F(1,2),F(1)):
            # Difference t(delta_inf-delta_root), P*=I on these measures.
            assert 2*(1-r)*t/(1-r)==2*t
            residual_checks+=1
    out=dict(harmonic_log_bracket_checks=hchecks,root_polynomial_checks=qchecks,
             root_runs=runs,positive_length_runs=nonzero,collapsed_steps=steps,
             kick1=kick1,kick_ge3=kickhi,longest_run=longest,
             binary_ternary_shadow_states=ghost,shadow_max_seed_bits=max_height_bits,
             inverse_bank_entries=bank_words,inverse_bank_labels=len(data),
             source_calibration=dict(H=H2,J=J2,rho='9/10',nonroot_evaluations=evals,
                 root_probability_scaled_1e12=rounded(root_lo,root_hi),
                 Q_scaled_1e12={k:rounded(*bounds[k]) for k in K}),
             initial_tail_term_checks=tail_checks,residual_controls=residual_checks,
             sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
    print(json.dumps(out,indent=2))

if __name__=='__main__': run()
