"""Exact rational GI witnesses; no sampled or virtual law is an asymptotic proof."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from pathlib import Path
import json
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
from observational_succ.duck_bbp import forcing, lifted_orbit, tail_interval

B = 16
SIG2 = F(B*B-1, 12)
TAU2 = F((B*B-1)*(B*B-4), 180)


def frac(x):
    return x % 1


def b2(x):
    x = frac(x)
    return x*x-x+F(1, 6)


def kernel(x):
    return b2(x)-b2(B*x)/B**2


def branch(x):
    a = int(B*x)
    t = B*x-a
    c = a-F(B-1, 2)
    return a,t,c,c*c-SIG2


def residue(x, mod):
    return x.numerator*pow(x.denominator, -1, mod) % mod


def crt(x):
    den = x.denominator
    two = den & -den
    odd = den//two
    r = x.numerator*pow(odd, -1, two)%two if two>1 else 0
    u = F(r,two)
    o = frac(x-u)
    assert o.denominator % 2
    return two,r,o,x-u-o


def literal(j):
    return sum((F(w,8*(j-1)+a) for a,w in ((1,4),(4,-2),(5,-1),(6,-1))), F())


def ceil_log(n):
    power, ans = 1, 0
    while power < n:
        power *= B
        ans += 1
    return ans


def rows(N,k):
    assert N>=2 and k>=1
    m=B**k-1
    r=[literal(j) for j in range(1,N+k+3)]
    U=[F()]
    for j,force in enumerate(r,1):
        assert force == forcing(j)
        U.append(B*U[-1]+force)
    delta=[v/F(15*B**j) for j,v in enumerate(r)]
    V=[U[j]+v/15 for j,v in enumerate(r)]
    G=[(r[j]-r[j+1])/15 for j in range(len(r)-1)]
    D=[]; J=0
    for j in range(N):
        while m*B**j*delta[J+1]>=1:
            J+=1
        D.append(J)
        assert m*B**j*delta[J]>=1>m*B**j*delta[J+1]
        assert max(0,j-ceil_log((8*j+6)**2))<=J<=j+k-1
        assert V[J+1]==B*V[J]-G[J]
        assert U[J]==lifted_orbit(J)
        assert F(1,B**J*(8*J+6)**2)<=delta[J]<=F(1,B**J*(8*J+1)**2)
    return m,r,U,V,delta,G,D


def matrix_rank(matrix):
    a=[list(row) for row in matrix]
    rank=0
    for j in range(len(a[0])):
        pivot=next((i for i in range(rank,len(a)) if a[i][j]),None)
        if pivot is None:
            continue
        a[rank],a[pivot]=a[pivot],a[rank]
        v=a[rank][j]
        a[rank]=[x/v for x in a[rank]]
        for i in range(rank+1,len(a)):
            v=a[i][j]
            if v:
                a[i]=[x-v*y for x,y in zip(a[i],a[rank])]
        rank+=1
    return rank


def response(t):
    return [[kernel(F((a+l)%B, B)+t/B)/B for a in range(B)] for l in range(B)]


def response_probe():
    ranks={}
    for t in (F(0),F(1,7),F(1,2),F(2,3),F(1)):
        A=response(t)
        ranks[str(t)]=matrix_rank(A)
        assert ranks[str(t)]==(14 if t==F(1,2) else 15)
        assert all(sum(row)==0 for row in A)
    lo,hi=response(F(1,7)),response(F(2,3))
    slope=[[(y-x)/(F(2,3)-F(1,7)) for x,y in zip(a,b)] for a,b in zip(lo,hi)]
    assert slope==[[2*((a+l)%B-F(B-1,2))/B**3 for a in range(B)] for l in range(B)]
    assert matrix_rank(slope)==15
    ny=[(-1)**a for a in range(B)]
    apply=lambda A,v:[sum(a*x for a,x in zip(row,v)) for row in A]
    assert not any(apply(response(F(1,2)),ny))
    assert sum(x*x for x in apply(slope,ny))>=sum(x*x for x in ny)/F(B**4)
    # Exact rational matrix inequality: test all centered coordinate differences.
    for i in range(1,B):
        v=[int(a==i)-int(a==0) for a in range(B)]
        assert sum(x*x for x in apply(slope,v))>=sum(x*x for x in v)/F(B**4)
    c=[a-F(B-1,2) for a in range(B)]
    assert sum(x*x for x in c)/B==SIG2 and sum((x*x-SIG2)**2 for x in c)/B==TAU2
    p=[F(1,B)]*B
    for a,v in enumerate((1,-3,3,-1)):
        p[a]+=F(v,6*B)
    assert all(x>0 for x in p) and sum(p)==1
    assert sum(x*y for x,y in zip(p,c))==sum(x*(y*y-SIG2) for x,y in zip(p,c))==0
    chi=sum((B*x-1)**2 for x in p)/B
    assert chi>0
    assert all(sum(p[a]*kernel((a+t)/B) for a in range(B))==0 for t in (F(0),F(1,3),F(1)))
    return dict(ranks=ranks,slope_rank=15,nyquist_slope=apply(slope,ny),nonuniform_law=p,nonuniform_chi2=chi)


def conditional(data,L):
    assert data
    bins=defaultdict(list)
    for a,t,c,v,x in data:
        bins[int(B**L*t)].append((a,t,c,v,x))
    rows=[]; M=F(); cov=F(); signed=F(); extra=F()
    for idx,cell in sorted(bins.items()):
        n=len(cell); mass=F(n,len(data))
        a,t,c,v,x=zip(*cell)
        mc=sum(c)/n; mv=sum(v)/n; mt=sum(t)/n
        covariance=sum((u-mc)*(q-mt) for u,q in zip(c,t))/n
        modes=mc**2/SIG2+mv**2/TAU2
        counts=Counter(a)
        chi=sum((F(B*counts[j],n)-1)**2 for j in range(B))/B
        assert chi>=modes
        assert 2*abs(covariance)<=F(B-1,2*B**L)
        M+=mass*modes
        cov+=mass*covariance
        signed+=mass*(mv+(2*mt-1)*mc)
        extra+=mass*(chi-modes)
        rows.append(dict(bin=idx,n=n,counts=[counts[j] for j in range(B)],c=mc,v=mv,t=mt,cov=covariance,modes=modes,remaining=chi-modes))
    mean=sum(kernel(x[-1]) for x in data)/len(data)
    assert B**2*mean==signed+2*cov
    assert max(F(),B**2*abs(mean)-F(B-1,2*B**L))**2<=(TAU2+SIG2)*M
    return dict(L=L,n=len(data),M=M,mean_kernel=mean,signed=signed,cov=cov,chi2_remaining=extra,bins=rows)


def native_probe(N,k):
    m,r,U,V,delta,G,D=rows(N,k)
    marks=[]; retained=[]; pair_count=0; sibling_checks=0; vertical_checks=0
    fine_lo,fine_hi=tail_interval(0,N+k+8)
    fine_energy=kernel(F())/N; fine_budget=F(); reference_budget=F()
    mutation=None; terminal={R:F() for R in {0,1,2,ceil_log(N)}}
    signed={R:F() for R in terminal}; sumK=F()
    for j,J in enumerate(D):
        T=m*B**j*V[J]/B**J
        gamma=frac((B-1)*T)
        phase=[frac(m*(B**j-B**i)*V[J]/B**J) for i in range(j+1)]
        details=[branch(x) for x in phase]
        assert phase[-1]==0
        marks.append(dict(j=j,J=J,r=r[J],next_r=r[J+1],
                          signed_poles=[F(w,8*J+a) for a,w in ((1,4),(4,-2),(5,-1),(6,-1))],
                          U=U[J],V=V[J],delta=delta[J],g=G[J],T=T,gamma=gamma,pairs=[]))
        if j:
            assert J-D[j-1] in (0,1)
        if j+1<N and J<=j:
            e=D[j+1]-J
            g=G[J] if e else F()
            H=m*B**(j-J)*g
            T1=m*B**(j+1)*V[J+e]/B**(J+e)
            assert T1==B*T-H
            assert frac((B-1)*T1)==frac(B*gamma-(B-1)*H)
        for i in range(j):
            p=m*(B**j-B**i)*V[J]/B**J
            x=phase[i]
            a,t,c,v=details[i]
            ell=int(t<gamma)
            assert phase[i+1]==frac(B*x-gamma)
            assert B**2*kernel(p)==v+c*(2*t-1)
            assert t==phase[i+1]+gamma-ell
            sumK+=kernel(p); pair_count+=1
            q=m*(B**j-B**i)
            # Independent finer interval, with the global 1-Lipschitz K bound.
            assert U[J]/B**J<=fine_lo<=fine_hi<=V[J]/B**J
            factor=F(2,N**2)
            fine_energy+=factor*kernel(q*fine_lo)
            fine_budget+=factor*q*(fine_hi-fine_lo)
            reference_budget+=factor*min(F(1,2),q*(V[J]/B**J-fine_lo))
            two,R,odd,wind=crt(p)
            assert frac(F(R,two)+odd)==x
            d=J-i
            marks[-1]['pairs'].append(dict(i=i,p=p,two=two,R=R,odd=odd,wind=wind,a=a,t=t,wrap=ell))
            if J<=j and d>=2:
                mod=B**d
                assert two==mod and R==residue(-m*V[J],mod)
                assert R%B==(3 if J%2 else 15)
                siblings=[(R+l*(mod//B))%mod for l in range(B)]
                for L in range(max(0,4*(d-1)-1),4*d+2):
                    assert len({z%2**L for z in siblings})==2**min(4,max(0,L-4*(d-1)))
                    sibling_checks+=1
                for l in range(B):
                    raw=B*(x+F(l,B))-gamma
                    base=B*x-gamma
                    assert frac(raw)==phase[i+1] and raw//1-base//1==l
                if j+1<N:
                    e=D[j+1]-J; lift=G[J] if e else F()
                    mod1=B**(d+e)
                    p1=m*(B**(j+1)-B**i)*V[J+e]/B**(J+e)
                    rr=(B**e*R+residue(m*lift,mod1))%mod1
                    assert crt(p1)[:2]==(mod1,rr)
                    for l,z in enumerate(siblings):
                        z1=(B**e*z+residue(m*lift,mod1))%mod1
                        assert (z1-rr)%mod1==l*(mod1//B)
                        assert z1%(mod1//B)==(B**e*(z%(mod//B))+residue(m*lift,mod1//B))%(mod1//B)
                    vertical_checks+=1
                if mutation is None:
                    bad=p+F(m*(B**j-B**i),7 if m%7 else 11)
                    assert crt(bad)[:2]==(two,R)
                    if kernel(bad)!=kernel(p):
                        mutation=dict(i=i,j=j,original=p,mutated=bad,dyadic=R,delta_kernel=kernel(bad)-kernel(p))
                if j and J>D[j-1]:
                    retained.append((a,t,c,v,x))
            for lag in terminal:
                h=min(lag,j-i-1)
                tail=2*c*(phase[i+h+1]-F(1,2))/B**h
                core=v+2*c*(gamma-ell)
                for z in range(1,h+1):
                    _,tt,cc,_=details[i+z]
                    core+=2*c*(cc+gamma-int(tt<gamma))/B**z
                assert core+tail==B**2*kernel(p)
                terminal[lag]+=tail*F(2,B**2*N**2)
                signed[lag]+=core*F(2,B**2*N**2)
    assert pair_count==N*(N-1)//2
    assert mutation is not None and retained
    plateau=sum(a==b for a,b in zip(D,D[1:]))
    assert plateau==N-1-(D[-1]-D[0])<=D[0]+ceil_log((8*(N-1)+6)**2)
    energy=kernel(F())/N+2*sumK/N**2
    assert abs(energy-fine_energy)<=reference_budget
    assert reference_budget<=F(128,N)
    assert fine_energy+fine_budget>=0
    for lag,tail in terminal.items():
        assert abs(tail)<=F(B-1,2*B**(lag+2))+F(1,B*N)
        assert energy==kernel(F())/N+signed[lag]+tail
    return dict(N=N,k=k,cuts=D,plateaus=plateau,pairs=pair_count,retained=len(retained),
                sibling_checks=sibling_checks,vertical_checks=vertical_checks,mutation=mutation,
                energy_reference=energy,fine_interval=[fine_lo,fine_hi],
                fine_energy_center=fine_energy,fine_energy_radius=fine_budget,
                reference_error_budget=reference_budget,terminal=terminal,signed_core=signed,
                conditional=[conditional(retained,L) for L in (0,1,2)],marks=marks)


def run():
    return dict(scope="exact finite diagnostics; no asymptotic or physical claim",
                response=response_probe(),
                native=[native_probe(N,k) for N,k in ((15,1),(20,2),(23,3))])


if __name__=="__main__":
    print(json.dumps(run(),default=str,indent=2,sort_keys=True))
