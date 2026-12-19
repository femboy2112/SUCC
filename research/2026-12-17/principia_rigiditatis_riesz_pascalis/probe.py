"""Exact signed two-rate Riesz bank, native cofactor and prime transverse certificate."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import product
from math import comb, gcd, lcm
from pathlib import Path
import importlib.util
import json


def donor(name, path):
    s=importlib.util.spec_from_file_location(name,Path(__file__).resolve().parent.parent/path)
    m=importlib.util.module_from_spec(s)
    s.loader.exec_module(m)
    return m


coh=donor("coh","principia_rigiditatis_cohaerentiae/probe.py")
tr=donor("tr","principia_rigiditatis_transversae/certificate.py")
rw,cr=coh.rw,coh.cr
CHOICES=((0,0),(1,0),(-1,0),(0,1),(0,-1))


def bank(A,C,v,L):
    assert v and L>=1 and A>0 and C>0
    s={(0,0)}
    for j in range(1,L):
        s={(a+v*d*16**(A*j),b+v*e*16**(C*j))
           for a,b in s for d,e in CHOICES}
    assert len(s)==5**(L-1)
    return sorted(s)


def add(a,b):
    c=defaultdict(F);c.update(a)
    for k,x in b.items():c[k]+=x
    return {k:x for k,x in c.items() if x}


def mul(a,b):
    c=defaultdict(F)
    for (x,y),s in a.items():
        for (z,w),t in b.items():c[x+z,y+w]+=s*t
    return {k:x for k,x in c.items() if x}


def scale(a,s):
    return {k:x*s for k,x in a.items() if x*s}


def f_poly(A,C,v,j):
    R,S=16**(A*j),16**(C*j)
    return {(v*R,0):F(-1,4),(-v*R,0):F(-1,4),
            (0,v*S):F(1,4),(0,-v*S):F(1,4)}


def riesz(A,C,v,t,lo,hi):
    p={(0,0):F(1)}
    for j in range(lo,hi):
        p=mul(p,add({(0,0):F(1)},scale(f_poly(A,C,v,j),t)))
    return p


def polynomial_check(A,C,v,L,t=F(1,2)):
    p=riesz(A,C,v,t,0,L)
    assert len(p)==5**L
    assert sum(x*x for x in p.values())==(1+t*t/4)**L
    q={(0,0):F(1)}
    for j in range(L):
        q=add(q,scale(mul(f_poly(A,C,v,j),riesz(A,C,v,t,j+1,L)),t))
    assert p==q
    assert set(riesz(A,C,v,t,1,L))==set(bank(A,C,v,L))
    return len(p)


def factor_check(A,C,v,L,x,y):
    direct=Counter((a*x+b*y)%1 for a,b in bank(A,C,v,L))
    folded=Counter({F(0):1})
    for j in range(1,L):
        f=Counter((v*a*16**(A*j)*x+v*b*16**(C*j)*y)%1 for a,b in CHOICES)
        nxt=Counter()
        for q,k in folded.items():
            for r,m in f.items():nxt[(q+r)%1]+=k*m
        folded=nxt
    assert direct==folded


def cofactor_replay(N):
    """Use the exact P-Q null, reconstruct the local force, then advance k."""
    rows=tr.chronology(N)
    raw,corr,_=rw.sew(N)
    for n,(P,Q,H,a,k,c) in enumerate(rows):
        assert P==raw[n]
        assert (F(k,H)+a)%1==P%1 and 0<=a<F(1,H)
        if n:
            prior=rows[n-1]
            assert (P-Q)-16*(prior[0]-prior[1])==tr.rp(n)-tr.rq(n)
            assert (16*(H//prior[2])*prior[4]+c)%H==k
            # Original signed null independently selects the fresh P force.
            E_P,E_Q=tr.envelopes(n);g=gcd(E_P,E_Q);l=lcm(E_P,E_Q)
            assert g==lcm(3,2*n-1)
            s=l*((P-Q)-16*(prior[0]-prior[1]));assert s.denominator==1
            d=E_P//g
            gamma=F((int(s)*pow(E_Q//g,-1,d))%d if d>1 else 0,E_P)
            assert gamma==(tr.rp(n) if n>1 else F(2,15))
            if n>1:assert 0<gamma<F(1,g)
    return rows,raw


def mahler_cut(raw,t,p):
    """Exact higher-order fresh-injection witness from the authentic past."""
    assert t>=32 and p==2*t-1
    m=(t-1).bit_length()+6
    assert 2*m<=t
    Q=2**(3*m-m.bit_count())
    def residue(x):
        return x.numerator*pow(x.denominator,-1,Q)%Q
    u=sum((-1)**(m-j)*comb(m,j)*residue(raw[t-2*m+2*j])
          for j in range(m+1))%Q
    assert u==Q//2 and Q>p
    # TF-01: recover the original current numerator using ONLY the past,
    # the inherited signature, and the instantaneous denominator envelope.
    J=tr.envelopes(t)[0]
    T=(4*J)//(t*t)
    past=sum((-1)**(m-j)*comb(m,j)*residue(raw[t-2*m+2*j])
             for j in range(m))%Q
    assert Q>T
    recovered=J*(Q//2-16*residue(raw[t-1])-past)%Q
    actual=J*cr.force(t)
    assert actual.denominator==1 and 1<=actual<=T and recovered==actual
    # At first altered clock the current force has coefficient one.
    assert all((u+j*pow(p,-1,Q))%Q!=u for j in range(1,p))
    return m,Q


def atoms(rows,at,gamma,v,p,t):
    """Two signed arms of D_gamma(j), rational phase plus common-prime bin."""
    a,b=gamma
    out=[]
    for N,M,*_ in rows:
        assert min(N,M)>=t
        X,Y=at(N),at(M)
        nx,my=pow(16,N-t,p),pow(16,M-t,p)
        out.append((1,(a*X+(b+v)*Y)%1,(a*nx+(b+v)*my)%p))
        out.append((-1,((a+v)*X+b*Y)%1,((a+v)*nx+b*my)%p))
    return out


def bins_certificate(rows,at,gamma,v,p):
    A,C=coh.steps(rows);B=len(rows);D=tr.order(p);d=max(A,C)
    t=(p+1)//2; atms=atoms(rows,at,gamma,v,p,t)
    a,b=gamma
    nondegenerate=all((x%p or y%p) for x,y in ((a,b+v),(a+v,b)))
    if nondegenerate:
        z0,w0=pow(16,rows[0][0]-t,p),pow(16,rows[0][1]-t,p)
        for i in range(B):
            z=pow(16,i,p)
            assert atms[2*i][2]==(a*z0*pow(z,A,p)+(b+v)*w0*pow(z,C,p))%p
            assert atms[2*i+1][2]==((a+v)*z0*pow(z,A,p)+b*w0*pow(z,C,p))%p
        c=Counter(l for _,_,l in atms)
        assert max(c.values())<=2*d*(1+(B-1)//D)
        radius=min(F(4),F(4*d,B)+F(4*d,D))
    else:radius=F(4)
    return atms,radius,nondegenerate


def quotient(poly,p):
    """Canonical reduction by sum of p-th roots, separately per phase coset."""
    groups=defaultdict(lambda:defaultdict(F))
    for q,k in poly.items():
        q%=1
        base=q%F(1,p); j=int((q-base)*p)
        groups[base][j]+=k
    ret={}
    for b,g in groups.items():
        ref=g[p-1]
        for j in range(p-1):
            r=g[j]-ref
            if r:ret[b+F(j,p)]=r
    return ret


def direct_parseval(atms,p):
    """Verify exact direct orbit average vs matched-bin pair expansion."""
    direct=defaultdict(F); matched=defaultdict(F)
    for s,q,l in atms:
        for u,r,k in atms:
            if l==k:matched[(q-r)%1]+=s*u
            for j in range(p):
                direct[(q-r+F((l-k)*j,p))%1]+=F(s*u,p)
    assert quotient(direct,p)==quotient(matched,p)


def near_bound(rows,bank_size,K):
    # Partition by actual common conductor prime births on source leg.
    N=[r[0] for r in rows]
    primes=[p for p in range(5,2*N[-1]+1,2) if tr.prime(p)]
    from bisect import bisect_right
    block=[bisect_right(primes,2*n-1) for n in N]
    # Number the actual birth intervals (including empty intervals).
    M=max(Counter(block).values())
    count=sum(abs(a-b)<=K for a in block for b in block)
    assert count<=(2*K+1)*M*len(rows)
    return M,count,F(4*bank_size*count,len(rows)**2)


def receipt():
    results=[]
    path,raw=cofactor_replay(850)
    at=lambda n:F(path[n][4],path[n][2])
    pqs=[]
    for lo,hi,w in ((11,41,(1,1)),(92,365,(1,1)),(92,365,(3,2)),(547,821,(3,2))):
        rows=rw.cohort(lo,hi,w);A,C=coh.steps(rows);B=len(rows)
        for v in (1,-3):
            gamma=bank(A,C,v,2)
            polynomial_check(A,C,v,3)
            factor_check(A,C,v,3,at(rows[0][0]),at(rows[0][1]))
            nmin=min(n for r in rows for n in r[:2])
            # A rigorous squared Euclidean error for the whole raw/cofactor bank.
            # Each arm has one extra |v| of frequency; both errors paid.
            largest=max(abs(a)+abs(b)+abs(v) for a,b in gamma)
            err2=F(len(gamma)*(14*largest)**2,path[nmin][2]**2)
            for r in rows:
                for n in r[:2]:assert coh.dist(raw[n]-at(n))<F(1,path[n][2])
            ps=[p for p in range(max(5,nmin),2*nmin) if tr.prime(p)]
            chosen=ps[:3]+ps[-1:] if len(ps)>3 else ps
            occupancy=F(0);degree=F(0);nondegenerate=0
            for p in chosen:
                for g in gamma:
                    a,radius,nondeg=bins_certificate(rows,at,g,v,p)
                    n=Counter(l for _,_,l in a)
                    occupancy+=F(sum(k*k for k in n.values()),B*B)
                    degree+=radius;nondegenerate+=nondeg
                    if B<=8 and g==(0,0) and p==ps[0]:direct_parseval(a,p)
                if (p+1)//2>=32:
                    m,Q=mahler_cut(raw,(p+1)//2,p)
                    pqs.append(dict(p=p,cut=(p+1)//2,m=m,modulus_bits=Q.bit_length()-1,decoded_original_numerator=True))
            M,count,radius=near_bound(rows,len(gamma),1)
            results.append(dict(lo=lo,hi=hi,word=w,B=B,v=v,bank_size=len(gamma),
                primes_available=len(ps),primes_tested=chosen,
                nondegenerate_prime_bank_cells=nondegenerate,
                occupancy_mean_energy_upper=str(occupancy/len(chosen)),
                degree_mean_energy_upper=str(degree/len(chosen)),
                cofactor_error_squared_below_one=err2<1,
                max_birth_block=M,near_ordered_pairs=count,
                finite_near_bound_may_be_vacuous=radius>4*len(gamma)))
    return dict(parent="f7020038d4eb0ef03703664ac7bbcb935fa4cf2e",
                authenticated_clocks=len(path)-1,bank_cases=results,mahler_cuts=pqs)


if __name__=="__main__":
    print(json.dumps(receipt(),indent=2))
