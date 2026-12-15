"""Exact finite material stiffness, renormalization and strain checks, OB-23--30."""
from fractions import Fraction as Q
from math import lcm
from collections import defaultdict
import json, sys
b=16
A=Q(41,64)
C=Q(1703,4096)

def poles(n):
    p=Q(4,8*n-7)
    q=Q(2,8*n-4)+Q(1,8*n-3)+Q(1,8*n-2)
    s=p+q
    r=p-q
    k=4*p*q/s
    assert s-r*r/s==k and k>Q(1,n)
    if n>=2:
        assert 0<s-Q(1,n)<=Q(41,36*n*n)
        assert abs(k-Q(1,n)-A/n**2)<=Q(1,n**3)
    return p,q,s,r,k

def r(n): return poles(n)[3]

def tape(last):
    u=[Q(0)]
    for n in range(1,last+1): u.append(b*u[-1]+r(n))
    return u

def K(x):
    t=x%1
    return t*t-t+Q(1,6)

def scaled_cloud(xs):
    xs=[x%1 for x in xs]
    D=lcm(*(x.denominator for x in xs))
    return D,sorted(x.numerator*(D//x.denominator) for x in xs)

def energy(xs):
    D,coords=scaled_cloud(xs);N=len(coords)
    # Common integer denominator calculation instead of pairwise Fractions.
    ds=N*sum(x*x for x in coords)-sum(coords)**2
    linear=sum((2*i-N+1)*x for i,x in enumerate(coords))
    return Q(N*N,6)+Q(2*(ds-D*linear),D*D)

def solve(A,b):
    m=[row[:]+[v] for row,v in zip(A,b)]
    n=len(b)
    for j in range(n):
        pivot=next(i for i in range(j,n) if m[i][j])
        m[j],m[pivot]=m[pivot],m[j]
        p=m[j][j];m[j]=[x/p for x in m[j]]
        for i in range(n):
            if i==j: continue
            v=m[i][j]
            if v:m[i]=[x-v*y for x,y in zip(m[i],m[j])]
    x=[row[-1] for row in m]
    assert all(sum((a*v for a,v in zip(row,x)),Q(0))==y for row,y in zip(A,b))
    return x

def prime_factors(d):
    out=[];p=2
    while p*p<=d:
        if d%p==0:
            out.append(p)
            while d%p==0:d//=p
        p=3 if p==2 else p+2
    if d>1:out.append(d)
    return out

def primary(x,p):
    d=x.denominator;v=1
    while d%p==0:d//=p;v*=p
    return Q(x.numerator*pow(d,-1,v)%v,v) if v>1 else Q(0)

def floor(x):return x.numerator//x.denominator

def lock_origin(u,B,last):
    J=last+4
    v=-u[last]/b**last
    return Q(floor(v*b**J),b**J)%Q(1,b**B)

def graph(B,N):
    u=tape(B+N-1);s=lock_origin(u,B,B+N-1)
    cs=list(range(B,B+N))
    # Actual denominators get factored via their bounded original taps,
    # not via the large chronological lcm. Every possible odd primary
    # is present in a past tap denominator.
    primes=sorted({p for j in range(1,B+N) for d in (8*j-7,8*j-4,8*j-3,8*j-2) for p in prime_factors(d) if p>2})
    edges=[];signed=[]
    for p in primes:
        bank=[(i,primary(u[n],p)) for i,n in enumerate(cs) if primary(u[n],p)]
        for n in cs: assert primary(u[n],p)==primary(u[n]+b**n*s,p)
        for (i,x),(j,y) in zip(bank,bank[1:]):
            edges.append((i,j,Q(1,p)))
            orientation=(1 if x<Q(1,2) else -1)*(1 if y<Q(1,2) else -1)
            signed.append((i,j,Q(1,p),orientation))
    coeff=[poles(n) for n in cs]
    d=[n*v[2] for n,v in zip(cs,coeff)]
    f=[n*v[3] for n,v in zip(cs,coeff)]
    S=sum(d,Q(0))
    local=sum((n*v[4] for n,v in zip(cs,coeff)),Q(0))
    glob=S-sum(f,Q(0))**2/S
    def schur(es):
        M=[[d[i] if i==j else Q(0) for j in range(N)] for i in range(N)]
        for i,j,w,sgn in es:
            M[i][i]+=w;M[j][j]+=w;M[i][j]-=w*sgn;M[j][i]-=w*sgn
        c=solve(M,f)
        val=S-sum((a*x for a,x in zip(f,c)),Q(0))
        direct=sum((di*(1+x*x)-2*fi*x for di,fi,x in zip(d,f,c)),Q(0))+sum((w*(c[i]-sgn*c[j])**2 for i,j,w,sgn in es),Q(0))
        assert val==direct and local<=val<=S
        diag=[solve(M,[Q(int(i==j)) for j in range(N)])[i] for i in range(N)]
        bound=2+4*sum((Q(1,j) for j in range(1,8*(B+N)+1)),Q(0))
        assert min(diag)>=1/bound and max(diag)<=1
        assert max(diag)/min(diag)<=bound
        return val, max(diag)/min(diag),bound
    val,compliance,bound=schur([(i,j,w,1) for i,j,w in edges])
    assert val<=glob
    twist,twist_compliance,_=schur(signed)
    return dict(B=B,N=N,edges=len(edges),odd_rails=len(primes),local_display=float(local),unsigned_display=float(val),signed_display=float(twist),common_display=float(glob),upper_display=float(S),all_odd_primary_same=True,compliance_ratio_display=float(compliance),twist_compliance_ratio_display=float(twist_compliance),compliance_bound_display=float(bound))

def flux_stats(xs):
    D,coords=scaled_cloud(xs);N=len(coords)
    center=N*D-2*sum(coords) # primitive mean, scaled by 2D
    counts=defaultdict(int)
    for x in coords:counts[x]+=1
    cuts=sorted(set([0,D]+coords))
    total=0;m2=0;m3=0;ends=[]
    for lo,hi in zip(cuts,cuts[1:]):
        total+=counts[lo]
        l=2*D*total-2*N*lo-center;h=2*D*total-2*N*hi-center
        ends.extend((l,h))
        m2+=(hi-lo)*(l*l+l*h+h*h)
        m3+=(hi-lo)*(l**3+l*l*h+l*h*h+h**3)
    m2=Q(m2,3*D*(2*D)**2)
    m3=Q(m3,4*D*(2*D)**3)
    assert 2*m2==energy(xs)
    # Independent unit-jump cell distribution: exact rank midpoints.
    # Coincident points are split into successive unit jumps.
    mids=[2*D*i-2*N*x-center+D for i,x in enumerate(coords)]
    assert sum(mids)==0
    assert m2==Q(1,12)+Q(sum(z*z for z in mids),N*(2*D)**2)
    assert m3==Q(sum(z**3 for z in mids),N*(2*D)**3)
    return m2,m3,Q(min(ends),2*D),Q(max(ends),2*D)

def stationary_check(xs,kap,upper):
    N=len(xs)
    m2,m3,lo,hi=flux_stats(xs)
    e=2*m2
    gap=kap-2*e
    base=dict(J_display=float(e/N**2),E_display=float(e),gap_display=float(gap),hessian_stable=gap>0,
              gibbs_log_contrast_lower_display=float(e/upper),
              gibbs_log_contrast_upper_display=float(2*(hi-lo)**2/kap))
    if gap<=0:return dict(base,interior=False,min_length_display=None,
                          all_network_interior_failure=(upper<=2*e))
    beta=m3/m2
    def a(j):return 1-2*(j*j-m2)/kap-2*beta*j*(1/gap-1/kap)
    low=min(a(lo),a(hi))
    # Concave scalar quadratic, so minimum over all flux values is attained
    # at one of the two global extremes. Certify by exact sign.
    M=max(abs(lo),abs(hi))
    robust=1-2*max(m2,abs(M*M-m2))/kap-2*abs(beta)*M*(1/gap-1/kap)
    assert robust<=low
    # Rigorous upper bound on a*(endpoint) uniformly on [kap, upper]:
    # both coefficient magnitudes decrease with stiffness. Choose extrema
    # by the signs separately. If negative, EVERY candidate fails.
    def a_upper(j):
        t=j*j-m2; z=beta*j
        ka=upper if t>=0 else kap
        kb=upper if z>=0 else kap
        return 1-2*t/ka-2*z*(1/(kb-2*e)-1/kb)
    fail=max(a(lo)-a_upper(lo),a(hi)-a_upper(hi))
    assert fail<=0
    fail_bound=min(a_upper(lo),a_upper(hi))
    return dict(base,interior=low>0,min_length_display=float(low),uniform_lower_display=float(robust),all_rail_stable=robust>0,
                all_network_interior_failure=fail_bound<=0,
                failure_upper_display=float(fail_bound))

def shell(u,B):
    last=2*B-1
    s=lock_origin(u,B,last)
    direct=list(range(B,last+1))
    ret=list(range(B+1,last-1))
    out={}
    for label,ns in (('raw',direct),('return',ret)):
        if label=='raw':
            def read(n,seed):return (u[n]+b**n*seed)%1
        else:
            def read(n,seed):return ((u[n+2]-u[n])/b+(b*b-1)*b**(n-1)*seed)%1
        xs=[read(n,Q(0)) for n in ns]
        ys=[read(n,s) for n in ns]
        kap=sum((n*poles(n)[4] for n in ns),Q(0))
        upper=sum((n*poles(n)[2] for n in ns),Q(0))
        cert=stationary_check(xs,kap,upper)
        locked_e=energy(ys)
        # No post-hoc fitted kappa. Assert the lock negative control;
        # the honest outcome is reported, not assumed.
        assert upper<2*locked_e
        out[label]=dict(N=len(ns),kappa_display=float(kap),upper_display=float(upper),
                         selected=cert,locked_J_display=float(locked_e/len(ns)**2),
                         locked_unstable_all_couplings=True,locked_gibbs_log_contrast_lower_display=float(locked_e/upper))
    return dict(B=B,**out)

def log2_bounds(terms=64):
    # log(2)=2 atanh(1/3); geometric remainder.
    x=Q(1,3)
    lo=2*sum((x**(2*k+1)/(2*k+1) for k in range(terms)),Q(0))
    hi=lo+2*x**(2*terms+1)/((2*terms+1)*(1-x*x))
    return lo,hi

def log_bounds(n):
    e=n.bit_length()-1
    y=Q(n,2**e)
    x=(y-1)/(y+1);terms=64
    lo=2*sum((x**(2*k+1)/(2*k+1) for k in range(terms)),Q(0))
    hi=lo+2*x**(2*terms+1)/((2*terms+1)*(1-x*x))
    l,h=log2_bounds()
    return lo+e*l,hi+e*h

def outward(lo,hi,digits=6):
    q=10**digits
    return [str(Q(floor(lo*q),q)),str(Q(-floor(-hi*q),q))]

def renorm(N):
    # Exact finite parts and provable tails, no floating point in certificates.
    H=sum((Q(1,n) for n in range(1,N+1)),Q(0))
    S=sum((poles(n)[4] for n in range(1,N+1)),Q(0))
    T=sum((n*poles(n)[4] for n in range(1,N+1)),Q(0))
    lo,hi=log_bounds(N+1)
    glo=H-hi+Q(1,2*(N+1));ghi=H-lo+Q(1,2*N)
    # gamma_material=gamma + sum(k_n-1/n), tail positive <=41/(36N)
    L=glo+S-H;U=ghi+S-H+Q(41,36*N)
    # Extensive finite part = A*gamma+sum(n*k_n-1-A/n).
    P=A*glo+T-N-A*H-Q(1,N);R=A*ghi+T-N-A*H+Q(1,N)
    assert L>1
    return dict(N=N,gamma_material_interval=outward(L,U),extensive_finite_part_interval=outward(P,R),
                material_display_interval=[float(L),float(U)],extensive_display_interval=[float(P),float(R)])

def clock_normalization(N):
    # Rank-one clock alternatives on a locked same-position cloud.
    xs=[Q(0)]*N; E=energy(xs)
    assert E==Q(N*N,6)
    kap=sum((n*poles(n)[4] for n in range(8,8+N)),Q(0))
    # Diagonal-preserving M=(1-lambda)I+lambda 11^T;
    # for identical j, exact negative-curvature threshold = N/3 times eigenvalue.
    cases=[]
    for lam in (Q(0),Q(1,N),Q(1)):
        threshold=Q(N,3)*(1+(N-1)*lam)
        cases.append(dict(lambda_=str(lam),threshold=str(threshold),stable=kap>threshold))
    assert cases[0]['stable'] and cases[1]['stable'] and not cases[2]['stable']
    # Exact Gibbs ratio exponents; no transcendental approximation needed for ordering.
    # For the perfectly locked field j=N*(1/2-x); equal spacing j repeats unit sawtooth.
    assert energy([Q(i,N) for i in range(N)])==Q(1,6)
    lock_exp=Q(N*N,2)/kap; uniform_exp=Q(1,2)/kap
    assert lock_exp==N*N*uniform_exp
    return dict(N=N,kappa_display=float(kap),cases=cases,
                lock_log_contrast_display=float(lock_exp),equal_grid_log_contrast_display=float(uniform_exp))

if __name__=='__main__':
    # Known control shells through 128; holdout 256,512,1024. A failure
    # for the literal source is retained and reported. No parameter fit.
    Bs=(8,16,32,64,128,256,512,1024)
    u=tape(2*max(Bs)-1)
    for xs in ([Q(0)]*8,[Q(i,8) for i in range(8)],[u[n]%1 for n in range(8,16)]):
        assert energy(xs)==sum((K(x-y) for x in xs for y in xs),Q(0))
        flux_stats(xs)
    output=dict(renormalization=renorm(1024),
                graphs=[graph(4,4),graph(8,8),graph(32,12)],
                clock=[clock_normalization(N) for N in (8,32,128)],
                shells=[])
    for B in Bs:
        row=shell(u,B); output['shells'].append(row)
        print('shell',B,[(k,row[k]['selected']['interior'],row[k]['selected']['all_rail_stable'] if 'all_rail_stable' in row[k]['selected'] else False) for k in ('raw','return')],file=sys.stderr,flush=True)
    print(json.dumps(output,indent=2))
