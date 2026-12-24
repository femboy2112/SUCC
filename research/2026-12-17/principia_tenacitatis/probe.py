"""Exact finite Tenacious CUCC controls. Counts, integer/Fraction arithmetic."""
from fractions import Fraction as F
from collections import Counter
from itertools import product
from math import lcm
import json


def words(q,w,k):
    n=len(w)
    if k==0:return {():n}
    return Counter(tuple(w[(i+j)%n] for j in range(k)) for i in range(n))

def energy(q,w,k):
    return F(q**k*sum(v*v for v in words(q,w,k).values()),len(w)**2)-1

def orthogonal(q,w,k):
    # Direct complete q^(k+1) word bank. f is Haar relative density.
    N=len(w);n=k+1
    d=words(q,w,n);a=words(q,w,k);m=words(q,w,k-1)
    v=[F(0)]*7
    for e in product(range(q),repeat=n):
        f=F(q**n*d.get(e,0),N)
        s=F(q**k*a.get(e[:-1],0),N)
        t=F(q**k*a.get(e[1:],0),N)
        o=F(q**(k-1)*m.get(e[1:-1],0),N)
        H=f-t;L=f-s;I=f-s-t+o;S=s-o;T=t-o
        for j,x in enumerate(((H+L)**2/2,(H-L)**2/2,I*I,H*H,L*L,S*T,(f-1)**2)):
            v[j]+=x
    M,D,I,H,L,ST,E=[x/q**n for x in v]
    assert ST==0
    assert M-D==2*I
    assert I==energy(q,w,k+1)-2*energy(q,w,k)+energy(q,w,k-1)
    assert H==L==energy(q,w,k+1)-energy(q,w,k)
    assert D==energy(q,w,k)-energy(q,w,k-1)
    assert E==energy(q,w,k+1)
    return I


def check_apertures():
    cases=0
    banks=[]
    for q,maxn,ap in ((2,7,5),(3,4,4)):
        for n in range(1,maxn+1):
            for w in product(range(q),repeat=n):
                banks.append((q,w,ap))
    banks.extend([(16,tuple(range(16)),3),(16,(0,)*16,3),
                  (16,tuple([0,15,2,7,0,1,2,7]),3)])
    for q,w,ap in banks:
        E=[energy(q,w,k) for k in range(ap+1)]
        I=[orthogonal(q,w,k) for k in range(1,ap)]
        for m in range(1,ap+1):
            assert E[m]==m*E[1]+sum((m-k)*I[k-1] for k in range(1,m))
            assert sum(E[1:m+1])==F(m*(m+1),2)*E[1]+sum(F((m-k)*(m-k+1),2)*I[k-1] for k in range(1,m))
            for k in range(1,m+1): assert E[m]*k>=E[k]*m
            assert E[m]+1>=F(q**m,len(w))
            cases+=1
    # Perfect single-digit marginals, periodic successor lock.
    w=tuple(range(16))
    assert energy(16,w,1)==0 and orthogonal(16,w,1)==15
    return dict(cyclic_words=len(banks),aperture_checks=cases,periodic_cycle_I1=15)


def reconstruction():
    cases=0
    for q,w,m in ((2,(0,1,1,0,1),5),(3,(0,2,1,0,1),4),(16,tuple(range(16)),3),(16,(15,)*8,3)):
        N=len(w);d={k:words(q,w,k) for k in range(m+1)}
        f=lambda x:F(q**len(x)*d[len(x)].get(x,0),N)
        for e in product(range(q),repeat=m):
            v=1+sum(f((x,))-1 for x in e)
            for a in range(m):
                for b in range(a+1,m):
                    x=e[a:b+1]
                    v+=f(x)-f(x[:-1])-f(x[1:])+f(x[1:-1])
            assert v==f(e)
            cases+=1
    return cases

def grid_green(q,w,k):
    # Independent centered primitive integration: J_grid = 2 Var(F).
    p=words(q,w,k);N=len(w);K=q**k;z=F(0);mean=F(0);sq=F(0)
    for i in range(K):
        dz=F(p.get(word_digits(i,q,k),0),N)-F(1,K)
        mean+=(z+dz/2)/K
        sq+=(z*z+z*dz+dz*dz/3)/K
        z+=dz
    assert z==0
    return 2*(sq-mean*mean)

def spectral_bridge():
    cases=0
    for q,w in ((2,(0,1,1,0,1)),(3,(0,2,1,0,1)),(16,tuple(range(16))),(16,(15,)*8),(16,(0,)*4)):
        n=len(w);v=0
        for x in w:v=v*q+x
        den=q**n-1
        xs=[F((v*q**i)%den,den) for i in range(n)]
        J=green(xs)
        for k in (1,2,3):
            Jg=grid_green(q,w,k)
            assert 0<=Jg<=energy(q,w,k)/18 # pi>3
            c=F(2,q**k)
            z=J+Jg-c
            assert z<=0 or z*z<=4*J*Jg
            cases+=1
    return cases

def p_force(n):
    return F(4,8*n-7)-F(2,8*n-4)-F(1,8*n-3)-F(1,8*n-2)

def frac(x):return x%1
def dist(x,y):
    t=frac(x-y);return min(t,1-t)
def b2(x):
    t=frac(x);return t*t-t+F(1,6)

def green(xs):
    return sum((b2(x-y) for x in xs for y in xs),F())/len(xs)**2

def cross(xs,ys):
    return sum((b2(x-y) for x in xs for y in ys),F())/(len(xs)*len(ys))

def word_digits(m,b,B):
    return tuple((m//b**(B-1-i))%b for i in range(B))

def test_terminal():
    b=16;H=1;V=F(0);Cs=[F(0)];gs=[1];es=[F(0)]
    # Actual LC/TR/AS anchor formula: gamma1=2/15, gamma_n=r_P(n).
    for n in range(1,81):
        g=lcm(3,2*n-1);H=lcm(H,g)
        V=b*V+(F(2,15) if n==1 else p_force(n))
        C=F((H*V)//1,H)
        Cs.append(C);gs.append(g);es.append(C-b*Cs[-2])
    out=[]
    for B in (4,8,16,24,40):
        N=2*B;m=Cs[N]//1
        w=word_digits(m,b,B);num=m%b**B;den=b**B-1
        W=[F(m%b**(N-n),b**(N-n)) for n in range(B,N)]
        periodic=[frac(F((num*b**i)%den,den)) for i in range(B)]
        C=[frac(Cs[n]) for n in range(B,N)]
        A=sum(gs[t]**2*es[t]**2 for t in range(B+1,N+1))
        z=[]
        for n in range(B,N):
            z0=-sum((F(1,b**(t-n))*es[t] for t in range(n+1,N+1)),F())
            assert Cs[n]==Cs[N]/b**(N-n)+z0
            assert dist(W[n-B],periodic[n-B])<=F(1,b**(N-n))
            z.append(z0)
        assert sum(x*x for x in z)<=A/((b-1)**2*(2*B+1)**2)
        # Squared Green-vector difference, exact normalized Bernoulli.
        actual=green(C)+green(periodic)-2*cross(C,periodic)
        assert actual>=0
        out.append(dict(B=B,word_hex=''.join(format(i,'x') for i in w),raw_green_floor_1e6=(green(periodic)*10**6)//1,
                        vector_error_floor_1e6=(actual*10**6)//1,
                        aperture_E2=str(energy(b,w,2)),aperture_I1=str(orthogonal(b,w,1))))
    return out


def joint_norm(p,q,k):
    # Probability density projections (k>=2), general nonstationary cloud.
    def mar(lo,hi):
        d=Counter()
        for e,v in p.items():d[e[lo:hi]]+=v
        return d
    s=mar(0,k-1);t=mar(1,k);m=mar(1,k-1)
    return sum((q**k*p.get(e,F(0))-q**(k-1)*(s[e[:-1]]+t[e[1:]])+q**(k-2)*m[e[1:-1]])**2 for e in product(range(q),repeat=k))/q**k

def hist(xs,b,k):
    c=Counter()
    for x in xs:
        s=(frac(x)*b**k)//1
        c[word_digits(s,b,k)]+=F(1,len(xs))
    return c

def boundary(x,b,k):
    z=frac(x*b**k)
    return min(z,1-z)/b**k

def test_action():
    b=16;cases=0;contacts=0
    for B in (3,5,8,12):
        N=2*B;g=[lcm(3,2*t-1) for t in range(N+1)]
        for bank in (0,1,2):
            e={t:F(((t+bank)%5)-2,g[t]) for t in range(B+1,N+1)}
            A=sum(g[t]**2*e[t]**2 for t in e)
            zz=[-sum((e[t]/b**(t-n) for t in range(n+1,N+1)),F()) for n in range(B,N)]
            assert sum(z*z for z in zz)<=A/((b-1)**2*(2*B+1)**2)
            w=[F((n*17+bank)%97,97) if bank else F(0) for n in range(B,N)]
            a=[frac(x+z) for x,z in zip(w,zz)]
            for k in (2,3):
                for eps in (F(1,2*b**k),F(1,4*b**k)):
                    R=F(sum(boundary(x,b,k)<=eps for x in w),B)
                    changed=F(sum((frac(x)*b**k)//1!=(frac(y)*b**k)//1 for x,y in zip(w,a)),B)
                    bound=R+A/(eps**2*B*(b-1)**2*(2*B+1)**2)
                    assert changed<=bound
                    p=hist(w,b,k);r=hist(a,b,k);df={e:r.get(e,0)-p.get(e,0) for e in set(p)|set(r)}
                    assert joint_norm(df,b,k)<=2*b**k*changed**2
                    cases+=1
                    contacts+=int(R>0)
    # Unit final edit and a formal reference at the contact. Bulk action
    # is 1 but all hard digit buckets change for arbitrarily tiny shifts.
    B=16;N=2*B;g=lcm(3,2*N-1)
    original=[F(0)]*B
    stitched=[F(-1,g*b**(N-n)) for n in range(B,N)]
    assert all((frac(x)*b**2)//1==0 for x in original)
    assert all((frac(x)*b**2)//1!=0 for x in stitched)
    return dict(action_contact_cases=cases,nonzero_contact_controls=contacts,unit_edit_boundary_mutant=True)


def receipt():
    return dict(aperture=check_apertures(),reconstruction_cases=reconstruction(),spectral_bridge_cases=spectral_bridge(),literal_terminal=test_terminal(),action=test_action())

if __name__=="__main__":
    print(json.dumps(receipt(),indent=2,sort_keys=True))
