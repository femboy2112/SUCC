"""Native incidence, exact capacity controls, and certified continuum patch.

No nontrivial zero locations. Numpy is a *candidate factor generator*;
each claimed finite inequality is verified by exact integer products and
directed dyadic interval arithmetic. No floating eigenvalue certifies a sign.
"""
from fractions import Fraction as F
import importlib.util
import sys
from pathlib import Path
import json
from functools import lru_cache

ROOT=Path(__file__).resolve().parents[1]
def load(name,path):
    spec=importlib.util.spec_from_file_location(name,path)
    mod=importlib.util.module_from_spec(spec)
    sys.modules[name]=mod
    spec.loader.exec_module(mod)
    return mod
P=load("native_scaling",ROOT/"principia_frobenii_scaling_site/probe.py")
V=load("native_vol_cert",ROOT/"principia_observatoris_volumetrici/certificate.py")
I,S=P.I,P.S


def exp_i(x):
    x=I.of(x)
    return I(P.exponential(F(x.lo,S)).lo,P.exponential(F(x.hi,S)).hi)


def weighted_incidence(h,K,indices,**mutation):
    """Explicit internal and grounded boundary incidence rows and conductances."""
    n=len(indices);span=max(indices)-min(indices)
    bank,marks,_=P.source_contacts(h,span,**mutation)
    zero=I.of(0)
    edges=[]
    def add(i,j,w,label):
        assert w.lo>=0
        row=[0]*n
        if i is not None:row[i]-=1
        if j is not None:row[j]+=1
        edges.append((row,w,label))
    # Gamma internal complete graph and aggregated exact infinite exterior.
    g={r:zero for r in range(1,span+1)}
    gamma_diag=zero
    for k in range(K):
        a=F(4*k+1,2);b=2+(a*h)**2
        disc=I.of(b*b-4).sqrt();rho=2/(I.of(b)+disc)
        pref=2*a*h*h/disc
        power=rho
        for r in range(1,span+1):
            g[r]+=pref*power
            power*=rho
        gamma_diag+=2*pref*rho/(1-rho)
    # Prime edges: retain each individual label even if mesh locations collide.
    for r,labels in marks.items():
        for p,k in labels:
            w=P.logint(p)*(mutation.get("weight2",1) if p==2 else 1)
            w=w*(I.of(F(1,p)) if mutation.get("wrong_half",False) else P.invsqrt(p))**k
            for i,x in enumerate(indices):
                y=x+r
                mark=(p,k)
                if y in indices:add(i,indices.index(y),w,("prime",r,mark))
                else:add(i,None,w,("prime_out",r,mark))
                if x-r not in indices:add(None,i,w,("prime_in",r,mark))
    for i,x in enumerate(indices):
        total=zero
        for j,y in enumerate(indices):
            if i==j:continue
            w=g[abs(x-y)];total+=w
            if i<j:add(i,j,w,("Gamma",abs(x-y)))
        ext=gamma_diag-total
        assert ext.lo>0
        add(i,None,ext,("Gamma_exterior",x))
    M=[[zero for _ in indices] for _ in indices]
    for row,w,label in edges:
        active=[i for i,v in enumerate(row) if v]
        for i in active:
            for j in active:M[i][j]+=row[i]*row[j]*w
    mu=2*sum(bank.values(),zero)-P.gamma_constant()
    maxerr=F(0)
    signed=[]
    for i,x in enumerate(indices):
        line=[]
        for j,y in enumerate(indices):
            r=abs(x-y)
            pole=h*(P.exponential(r*h/2)+P.exponential(-r*h/2))
            q=M[i][j]-int(i==j)*mu+pole
            reference=P.gamma_partial(h,K,r)-bank.get(r,zero)+pole
            err=q-reference
            assert err.lo<=0<=err.hi
            maxerr=max(maxerr,err.absupper())
            line.append(q)
        signed.append(line)
    return M,mu,signed,marks,edges,maxerr


def prime_weight(p):
    return P.logint(p)*P.invsqrt(p)


def mixed_probe():
    p,q=prime_weight(2),prime_weight(3)
    s=2*(p+q)
    # Four outward ports: +2,-2,+3,-3. Local conservation only.
    w=[p,p,q,q]
    cov=[[int(i==j)*w[i]-w[i]*w[j]/s for j in range(4)] for i in range(4)]
    corr=[[cov[i][j]/(cov[i][i]*cov[j][j]).sqrt() for j in range(4)] for i in range(4)]
    for row in cov:
        a=sum(row,I.of(0));assert a.lo<=0<=a.hi
    assert corr[0][1].lo>corr[2][3].hi  # unequal native port correlations
    assert corr[0][1].lo>-S//3 and corr[2][3].hi<-S//3
    # Primitive arithmetic diamond (1,2,3,6), two series paths.
    cycle_variance=1/(2/p+2/q)
    resistance=1/(2*p*q/(p+q))
    fake=prime_weight(6)
    false_resistance=1/(2*p*q/(p+q)+fake)
    assert false_resistance.hi<resistance.lo
    # The compositional displacement of the fake composite is real,
    # but that does not authenticate its primitive source mark.
    assert (P.logint(2)+P.logint(3)-P.logint(6)).lo<=0<=(P.logint(2)+P.logint(3)-P.logint(6)).hi
    return dict(w2=p.display(12),w3=q.display(12),
                local_covariance=[[v.display(12) for v in row] for row in cov],
                local_correlation=[[v.display(12) for v in row] for row in corr],
                diamond_cycle_variance=cycle_variance.display(12),
                diamond_resistance=resistance.display(12),
                fake6_resistance=false_resistance.display(12),
                diamond_cycle_rank=1,diamond_fake_diagonal_cycle_rank=2,
                three_prime_cube_cycle_rank=5)


def small_patch():
    # Exact translation-chain bound. First-prime-free independent cross-check.
    R=F(1,14);H=2*R
    assert P.logint(2).lo>H*S
    pi=16*P.atan(F(1,5))-4*P.atan(F(1,239))
    tail=sum((2/F(4*n+1,2)*P.exponential(-F(4*n+1,2)*H) for n in range(128)),I.of(0))
    gain=I.of(0)
    for n in range(2,21):
        t=pi/(n+1)
        gain+=(t**2/2-t**4/24)*(P.logint(n)-P.logint(n-1))
    pole=P.exponential(R)-P.exponential(-R)-2*R
    lower=P.gamma_constant()+tail+P.exponential(-R)*gain-pole
    assert lower.lo>F(1,50)*S
    return dict(R=str(R),chain_count=20,lower_bound=lower.display(12))


def exact_toeplitz_lower(q,delta,parity=0):
    """Candidate Cholesky, integer residual certification; numpy optional.

    q represents the entire symmetric Toeplitz interval matrix.
    Return a directed rigorous lower bound, not a floating eigenvalue.
    The generator may fail to find a factor; verification never assumes
    it computed one correctly. Exact int64 product cannot overflow by bound.
    """
    import numpy as np
    n=len(q) if parity==0 else len(q)//2
    if parity:assert len(q)==2*n and parity in (-1,1)
    # Floating point used only to find a candidate Gram factor.
    mid=np.array([float(F(v.lo+v.hi,2*S)) for v in q])
    ii=np.arange(n)[:,None];jj=np.arange(n)[None,:]
    A=mid[np.abs(ii-jj)]
    if parity:A+=parity*mid[2*n-1-ii-jj]
    A[np.diag_indices(n)]-=float(delta)
    L=np.linalg.cholesky(A)
    scale=1<<24
    C=np.rint(L*scale).astype(np.int64)
    assert np.all(C[np.triu_indices(n,1)]==0)
    maxc=int(np.max(np.abs(C)))
    assert n*maxc*maxc<(1<<63)-1
    G=C@C.T  # exact integer matrix multiplication, including all partial sums
    # Cross-check selected matrix entries with independent Python integer dots.
    for i,j in [(0,0),(n-1,n-1),(n//2,n//3),(n-1,0)]:
        assert int(G[i,j])==sum(int(a)*int(b) for a,b in zip(C[i],C[j]))
    # Exact intervals are 2^-96; integer Gram denominator 2^48 divides S.
    res=0
    diag=I.of(delta)
    shift=S//(scale*scale)
    for i in range(n):
        row=0
        for j in range(n):
            z=q[abs(i-j)]
            lo,hi=z.lo,z.hi
            if parity:
                t=q[2*n-1-i-j]
                lo+=t.lo if parity==1 else -t.hi
                hi+=t.hi if parity==1 else -t.lo
            if i==j:lo-=diag.hi;hi-=diag.lo
            gij=int(G[i,j])*shift
            row+=max(abs(lo-gij),abs(hi-gij))
        res=max(res,row)
    err=F(res,S)
    return delta-err,err,maxc


def continuum_patch(extended=False):
    """Full continuum, first actual prime crossing (not a lattice shift rounding)."""
    K,m,N=(128,1536,1680) if extended else (64,512,520)
    ell=P.logint(2)
    h=ell/m;R=N*h/2
    # support length is 65/64 log 2 < log 3, so only first winding of 2.
    assert (N*h).lo>ell.hi and (N*h).hi<P.logint(3).lo
    assert N<2*m
    beta=I(V.gamma_constant().lo,V.gamma_constant().hi)+sum((2/F(4*k+1,2) for k in range(K)),F(0))
    gamma=[I.of(0) for _ in range(N)]
    for k in range(K):
        a=F(4*k+1,2);z=a*h;rho=exp_i(-z)
        gamma[0]+=2*(z-1+rho)/(a*a*h)
        coeff=(1-rho)**2/(a*a*h)
        power=I.of(1)
        for r in range(1,N):
            gamma[r]+=coeff*power
            power*=rho
    sinc=(exp_i(h/4)-exp_i(-h/4))/(h/2)
    q=[]
    w=prime_weight(2)
    lam=exp_i(h/2)
    lam_inv=1/lam
    pos=neg=I.of(1)
    for r in range(N):
        val=h*sinc*sinc*(pos+neg)-gamma[r]
        if r==0:val+=beta
        if r==m:val-=w
        q.append(val)
        pos*=lam;neg*=lam_inv
    if extended:
        factors=[exact_toeplitz_lower(q,F(25,100000),parity) for parity in (1,-1)]
        g=min(z[0] for z in factors);err=max(z[1] for z in factors);maxc=max(z[2] for z in factors)
        assert g>F(21,100000), (float(g),float(err))
    else:
        g,err,maxc=exact_toeplitz_lower(q,F(46,100000))
        assert g>F(440,1000000), (float(g),float(err))
    # high diagonal gamma bound via primitive and cell mean zero;
    # norm of negative prime shift <= w, high cross from prime exactly zero.
    sinh=(exp_i(R)-exp_i(-R))/2
    u2=2*(sinh+R);v2=2*(sinh-R)
    assert (u2*v2).hi<S and u2.hi<4*S # ||u||||v||<1; ||v'||²<1
    high=beta-w-h*h*(F(K*(2*K-1),4)+F(1,8))
    cross2=h*h*F((K+1)**2,8)
    eps=F(1,20000)
    assert high.lo>eps*S
    margin=(I.of(g)-eps)*(high-eps)-cross2
    assert margin.lo>0
    return dict(K=K,cells=N,cells_per_log2=m,R=R.display(12),beta=beta.display(12),
                Galerkin_certified_lower=I.of(g).display(12),
                exact_integer_residual=I.of(err).display(15),
                largest_integer_factor_entry=maxc,
                high_block_lower=high.display(12),cross_norm_squared_upper=cross2.display(12),
                shifted_Schur_margin=margin.display(12),continuum_lower=str(eps),
                actual_source_marks=[2],parity_factorization=extended)


def interval_inertia(A):
    # Interval symmetric LDL, no pivoting: abstain when pivot contains zero.
    from collections import Counter
    B=[row[:] for row in A];n=len(B);signs=[]
    for i in range(n):
        d=B[i][i]
        if d.lo<=0<=d.hi:return None
        signs.append(1 if d.lo>0 else -1)
        for j in range(i+1,n):
            for k in range(j,n):
                B[j][k]-=B[i][j]*B[i][k]/d
                B[k][j]=B[j][k]
    c=Counter(signs)
    return [c[1],c[-1],0]


def parity_probe():
    results=[]
    for h,N,K in [(F(1,16),2,128),(F(1,16),4,128),(F(1,32),16,128),(F(1,16),12,128)]:
        coords=list(range(-N,N+1))
        bank,marks,_=P.source_contacts(h,2*N)
        x=[];q=[]
        for r in range(2*N+1):
            x.append(P.gamma_partial(h,K,r)-bank.get(r,I.of(0)))
            q.append(x[-1]+h*(P.exponential(r*h/2)+P.exponential(-r*h/2)))
        E=[{0:1}]+[{j:1,-j:1} for j in range(1,N+1)]
        O=[{j:1,-j:-1} for j in range(1,N+1)]
        def compress(t,b):
            return [[sum((a*c*t[abs(i-j)] for i,a in v.items() for j,c in w.items()),I.of(0))
                      for w in b] for v in b]
        ix=[interval_inertia(compress(x,E)),interval_inertia(compress(x,O))]
        iq=[interval_inertia(compress(q,E)),interval_inertia(compress(q,O))]
        results.append(dict(h=str(h),R=str(h*N),K=K,X=ix,Q=iq))
    assert results[0]["X"][0]==[2,1,0] and results[0]["Q"][0]==[3,0,0]
    assert results[2]["Q"][0][1]>0 and results[2]["Q"][1][1]==0
    return results


def run(include_patch=True):
    h=F(1,16);K=64;indices=[-16,-11,0,11,16]
    M,mu,Q,marks,edges,err=weighted_incidence(h,K,indices)
    fake,mu_fake,Qfake,badmarks,_,ferr=weighted_incidence(h,K,indices,fake6=True)
    wrong,muw,Qwrong,_,_,_=weighted_incidence(h,K,indices,wrong_half=True)
    assert mu_fake.lo>mu.hi and mu.lo>muw.hi
    # A fixed integer test with contact at rounded log6: offdiag Q changes.
    # Choose indices ensuring mark contact in source registry, then compare shift entry.
    assert any([6,1] in values for values in badmarks.values())
    assert not any([6,1] in values for values in marks.values())
    # Matched analytic E vs M source control from FS-09 and VO-06 over full cubic.
    diff,terms=V.matched_delta(V.polynomial(3),F(1))
    assert diff.hi<0 and terms[6].hi<0 and terms[5].lo==terms[5].hi==0
    result=dict(native_graph=dict(h=str(h),K=K,indices=indices,marks=marks,edge_rows=len(edges),
        mu=mu.display(12),max_factorization_difference=str(err),
        max_fake_factorization_difference=str(ferr),fake_mu=mu_fake.display(12),wrong_half_mu=muw.display(12),
        matched_conductor25_diff=diff.display(12),matched_composite6=terms[6].display(12)),
        mixed=mixed_probe(),elementary_patch=small_patch(),parity=parity_probe(),RH_PROVED=False)
    if include_patch:
        result["continuum_prime_crossing"]=continuum_patch()
        result["extended_continuum_crossing"]=continuum_patch(extended=True)
    return result

if __name__=="__main__":
    print(json.dumps(run(),indent=2,sort_keys=True))
