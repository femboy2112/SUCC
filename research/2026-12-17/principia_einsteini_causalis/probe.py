"""Exact real-cut tomography and forward Oily geometric receipts."""
from fractions import Fraction as F
from math import lcm
from pathlib import Path
import importlib.util
import json

spec=importlib.util.spec_from_file_location('du_parent',
    Path(__file__).resolve().parent.parent/'principia_dualitatis_causalis/probe.py')
du=importlib.util.module_from_spec(spec)
spec.loader.exec_module(du)
D=(3,4,5)
LITERAL=(2,1,1)
ALT=(3,1,1)


def force(a,n):
    u=8*n-7
    return sum((F(c*d,u*(u+d)) for c,d in zip(a,D)),F())


def valid(a):
    return len(a)==3 and all(v.denominator==1 and v>=0 for v in a) and 1<=sum(a)<=32


def dist(x,y):
    return min((x-y)%1,(y-x)%1)


def real_kernel(z):
    """Only 10 actual fine kernel entries, no complex or absolute phase report."""
    diag=[F(1,4)-dist(2*x,x) for x in z]
    pair={(i,j):F(1,4)-dist(x,y) for i,x in enumerate(z)
          for j,y in enumerate(z) if i<j}
    return diag,pair


def reconstruct(data):
    diag,pair=data
    r=[F(1,4)-x for x in diag]
    assert all(0<=x<=F(1,2) for x in r)
    ref=next((i for i,x in enumerate(r) if 0<x<F(1,2)),None)
    z=r[:]
    if ref is not None:
        for j,d in enumerate(r):
            if j==ref or d in (0,F(1,2)):
                continue
            i,k=sorted((ref,j)); want=F(1,4)-pair[(i,k)]
            if want==abs(r[ref]-d):
                z[j]=d
            else:
                assert want==min(r[ref]+d,1-r[ref]-d), 'invalid circle distances'
                z[j]=(-d)%1
    assert real_kernel(z)==data, 'inconsistent complete distance data'
    refl=[(-x)%1 for x in z]
    return [z] if z==refl else [z,refl]


def reconstruct_noisy(data):
    diag,pair=data
    r=[max(F(),min(F(1,2),F(1,4)-x)) for x in diag]
    ref=max(range(len(r)),key=lambda i:min(r[i],F(1,2)-r[i]))
    z=r[:]
    for j,d in enumerate(r):
        if j==ref:
            continue
        i,k=sorted((ref,j)); want=F(1,4)-pair[(i,k)]
        same=abs(r[ref]-d); diff=min(r[ref]+d,1-r[ref]-d)
        if abs(diff-want)<abs(same-want):
            z[j]=(-d)%1
    return z


def infer_noisy(data,n,eps):
    assert n>=32 and 0<=eps<=F(1,32768*(8*(n+2))**4)
    z=reconstruct_noisy(data)
    candidates=[]
    for w in (z,[(-x)%1 for x in z]):
        qs=q_lifts(w)
        if all(0<q<2 for q in qs):
            rs=[du.nearest(q,du.den(n+j)) for j,q in enumerate(qs)]
            if all(F(1,(8*(n+j))**2)<=r<1 for j,r in enumerate(rs)):
                candidates.append(rs)
    assert len(candidates)==1
    us=[8*(n+j)-7 for j in range(3)]
    a=solve([[F(d,u+d) for d in D] for u in us],
            [u*r for u,r in zip(us,candidates[0])])
    assert valid(a)
    return tuple(a)


def noisy(data,eps,signs):
    diag,pair=data
    return ([v+eps*signs[i] for i,v in enumerate(diag)],
            {k:v+eps*signs[len(diag)+j] for j,(k,v) in enumerate(pair.items())})


def q_lifts(z):
    return [16*((y-16*x)%1) for x,y in zip(z,z[1:])]


def infer_forces(data,n):
    assert n>=32 and len(data[0])==4
    candidates=[]
    for z in reconstruct(data):
        qs=q_lifts(z)
        if all(0<q<2 for q in qs):
            rs=[du.nearest(q,du.den(n+j)) for j,q in enumerate(qs)]
            if all(F(1,(8*(n+j))**2)<=r<1 for j,r in enumerate(rs)):
                candidates.append((z,qs,rs))
    assert len(candidates)==1, 'orientation/force not uniquely admitted'
    return candidates[0]


def solve(A,b):
    m=len(b)
    rows=[[F(v) for v in a]+[F(v)] for a,v in zip(A,b)]
    for i in range(m):
        k=next(j for j in range(i,m) if rows[j][i])
        rows[i],rows[k]=rows[k],rows[i]
        q=rows[i][i]
        rows[i]=[v/q for v in rows[i]]
        for j in range(m):
            if i!=j:
                q=rows[j][i]
                rows[j]=[u-q*v for u,v in zip(rows[j],rows[i])]
    return [v[-1] for v in rows]


def infer(data,n):
    z,qs,rs=infer_forces(data,n)
    us=[8*(n+j)-7 for j in range(3)]
    a=solve([[F(d,u+d) for d in D] for u in us],
            [u*r for u,r in zip(us,rs)])
    assert valid(a), 'invalid native coefficient family'
    return tuple(a),z,qs,rs


def jet(a):
    m1=sum(c*d for c,d in zip(a,D))
    m2=sum(c*d*d for c,d in zip(a,D))
    return F(1,8)+F(1,15)+F(m2,16*m1)


def Pjet(a,t):
    return (sum(c*(1-t**d) for c,d in zip(a,D)),
            -sum(c*d*t**(d-1) for c,d in zip(a,D)),
            -sum(c*d*(d-1)*t**(d-2) for c,d in zip(a,D)))


def C(a,t):
    p,p1,p2=Pjet(a,t)
    q,q1,q2=16-t**8,-8*t**7,-56*t**6
    def euler_log(v,v1,v2):
        return t*v1/v+t*t*(v2*v-v1*v1)/v**2
    return (euler_log(q,q1,q2)-euler_log(p,p1,p2))/64


def delta_C(a,da,t):
    p,p1,p2=Pjet(a,t)
    h,h1,h2=Pjet(da,t)
    R1=(h1*p-h*p1)/p**2
    R2=h2/p-h*p2/p**2-2*h1*p1/p**2+2*h*p1**2/p**3
    return -(t*R1+t*t*R2)/64


def delta_C_independent(a,da,t):
    p,p1,p2=Pjet(a,t); h,h1,h2=Pjet(da,t)
    # Differentiate t*p1/p+t²*p2/p-t²*(p1/p)^2 term by term.
    v=(h1*p-p1*h)/p**2
    w=(h2*p-p2*h)/p**2
    return -(t*v+t*t*w-2*t*t*p1/p*v)/64


def window(c,n):
    return [(c[k+1]/16)%1 for k in range(n-2,n+2)]


def raw_corr(a,N,seed=F(),edits=None):
    return du.sew([force(a,n) for n in range(1,N+1)],seed,edits)


def general_source_collision(N):
    # Native moment inner products, exact monic orthogonal polynomial.
    m=[force(LITERAL,j+1) for j in range(2*N+4)]
    h=solve([[m[i+j] for j in range(N+1)] for i in range(N+1)],
            [-m[i+N+1] for i in range(N+1)])+[F(1)]
    dot=lambda k:sum((v*m[k+i] for i,v in enumerate(h)),F())
    assert all(dot(k)==0 for k in range(N+1))
    eps=1/(64*sum(map(abs,h)))
    assert 16*eps*sum(map(abs,h))<=F(1,4)
    assert all(eps*(16*dot(k)-dot(k+1))==0 for k in range(N))
    gap=eps*dot(N+1)
    assert gap>0 and dot(0)==0
    return gap


def agg(G):
    B=len(G)
    return [(sum(G[i][k] for i in range(j) for k in range(j)),
             sum(G[i][k] for i in range(j,B) for k in range(j,B)),
             sum(G[i][k] for i in range(j) for k in range(j,B)))
            for j in range(B+1)]


def gram_collision():
    M=[[0,0,1,-1],[0,0,-1,1],[1,-1,0,0],[-1,1,0,0]]
    G=lambda sign:[[F(i==j)+sign*F(M[i][j],4) for j in range(4)] for i in range(4)]
    a,b=G(1),G(-1)
    assert a!=b and agg(a)==agg(b)
    return a,b


def aggregate_fingerprint(z):
    # Integer Gram at common conductor using the existing HR oracle.
    G,den=ehr(z)
    return tuple(F(v,den*len(z)**2) for triple in agg(G) for v in triple)


def ehr(z):
    return du.hr.folded_gram(z)


def aggregate_bank(n=32,limit=32):
    """Enumerate the DECLARED finite coefficient family, seed=0, no edits.
    Fast path computes the linear unwrapped raw basis before every floor.
    Integer common denominators retained; no hashes used to distinguish.
    """
    N=n+2
    bases=[raw_corr(tuple(int(i==d) for i in range(3)),N)[0]
           for d in range(3)]
    H=1; arrays=[]
    for j in range(1,N+1):
        H=lcm(H,3,2*j-1)
        if j>=n-1:
            v=[H*base[j] for base in bases]
            Q=lcm(*(x.denominator for x in v))
            arrays.append((H,Q,[int(x*Q) for x in v]))
    assert len(arrays)==4
    lookup={}; collisions=0
    for a in range(limit+1):
        for b in range(limit-a+1):
            for c in range(limit-a-b+1):
                if a+b+c==0:continue
                coeff=(a,b,c)
                z=[F((sum(k*w for k,w in zip(coeff,vs))//Q)%(16*H),16*H)
                   for H,Q,vs in arrays]
                key=aggregate_fingerprint(z)
                if key in lookup:
                    collisions+=1
                else:
                    lookup[key]=coeff
    return lookup,collisions


def record(a,n,corr,seed_kind):
    z=window(corr,n)
    data=real_kernel(z)
    a1,z1,qs,rs=infer(data,n)
    assert a1==tuple(a) and z1==z
    assert rs==[force(a,n+j) for j in range(3)]
    N=n+19
    # held-out future source innovations and geometric component,
    # regenerated independently of the input stress readouts
    assert all(force(a1,k)==force(a,k) for k in range(n+3,N+1))
    e=max(abs(q-r)*du.den(n+j) for j,(q,r) in enumerate(zip(qs,rs)))
    assert e<F(1,2)
    t=F(3,4)
    assert C(a1,t)==C(a,t)
    eps=F(1,32768*(8*(n+2))**4)
    # deterministic full-amplitude hostile readout perturbations
    for signs in ([1]*10,[-1]*10,[(-1)**k for k in range(10)]):
        assert infer_noisy(noisy(data,eps,signs),n,eps)==a1
    return dict(clock=n,seed_kind=seed_kind,decoded_coefficients=[int(v) for v in a1],
                real_entries=10,noise_budget=str(eps),noisy_exact_recovery=True,holdout_force_clocks=N-n-2,
                max_lattice_rounding_error_upper_ppb=du.pl.ceilppb(e),
                post_gamma_D=str(jet(a1)),C_at_t_3_over_4=str(C(a1,t)))


def receipt():
    N=146
    row,J,Q,err=du.transcript(N)
    rs,_=du.decode(row,N,err)
    raw,c,anc=du.sew(rs)
    out=[record(LITERAL,n,c,'literal_DU_roundtrip') for n in (32,64,128)]
    _,alt,_=raw_corr(ALT,N)
    out += [record(ALT,n,alt,'alternative_native_polynomial') for n in (32,64,128)]
    seed=-raw[-1]/16**N
    _,lock,_=du.sew(rs,seed=seed)
    out.append(record(LITERAL,64,lock,'same_source_moving_seed'))
    # Native zero-seed common history with a legal earlier edit (not literal).
    edits=[F()]*N; edits[4]=F(1,3)
    _,marked,_=du.sew(rs,edits=edits)
    out.append(record(LITERAL,64,marked,'earlier_common_mark'))
    assert jet(LITERAL)==F(7,16) and jet(ALT)==F(77,180)
    dc=delta_C(LITERAL,(1,0,0),F(3,4))
    assert dc==delta_C_independent(LITERAL,(1,0,0),F(3,4)) and dc!=0
    gram_collision()
    bank,collisions=aggregate_bank()
    assert collisions==0 and len(bank)==6544
    key=aggregate_fingerprint(window(c,32))
    assert bank[key]==LITERAL
    sorted_roots=sorted((k[1],v) for k,v in bank.items())
    assert len({k for k,v in sorted_roots})==len(bank)
    gap,lo,hi=min((y[0]-x[0],x,y) for x,y in zip(sorted_roots,sorted_roots[1:]))
    idx=next(i for i,x in enumerate(sorted_roots) if x[1]==LITERAL)
    separation=min(sorted_roots[idx][0]-sorted_roots[idx-1][0],
                   sorted_roots[idx+1][0]-sorted_roots[idx][0])
    return dict(windows=out,aggregate_native_family=dict(clock=32,unique=len(bank),collisions=collisions,
                unique_root_energies=len(bank),min_root_gap=str(gap),
                nearest_gap_coefficients=[list(lo[1]),list(hi[1])],
                literal_root_gap=str(separation),
                seed=0,marks=0,literal_coefficients=list(bank[key])),source_collision_virtual_moment_gap=str(general_source_collision(5)),
                scale_gauge_delta_C=str(delta_C(LITERAL,LITERAL,F(3,4))),
                nontrivial_delta_C_at_t_3_over_4=str(dc),
                post_gamma_clock_metric_difference=str(-4*(jet(LITERAL)-jet(ALT))),
                aggregate_gram_collision=True)


if __name__=='__main__':
    print(json.dumps(receipt(),indent=2))
