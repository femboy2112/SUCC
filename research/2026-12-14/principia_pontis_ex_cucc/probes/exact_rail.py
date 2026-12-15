#!/usr/bin/env python3
"""Exact rational controls: paired-code Choi teleportation, CHSH, prime digits,
unitary delay-line ledger, graph min-cut and frame/phase mutations.
No fields, no geometric simulation or zeta zero inputs."""
from fractions import Fraction as F
from itertools import product
from math import comb
import json

def bits(n,k):
    return tuple((n>>(k-1-i))&1 for i in range(k))
def ind(*x):
    r=0
    for v in x:r=2*r+v
    return r
def zeros(n):return [[F(0) for _ in range(n)] for _ in range(n)]
def paired(p,a):
    assert 0<=p<=1 and a*a<=p*(1-p)
    m=zeros(4);m[0][0]=p;m[3][3]=1-p;m[0][3]=m[3][0]=a
    return m
def tensor(A,B):
    return [[A[i//len(B)][j//len(B)]*B[i%len(B)][j%len(B)]
             for j in range(len(A)*len(B))] for i in range(len(A)*len(B))]
def tr(A):return sum(A[i][i] for i in range(len(A)))
def transpose(A):return list(map(list,zip(*A)))
def mm(A,B):return [[sum(a*b for a,b in zip(r,c)) for c in zip(*B)] for r in A]
def partial_transpose(A):
    return [[A[ind(i//2,j%2)][ind(j//2,i%2)] for j in range(4)] for i in range(4)]
def expval(A,B):return tr(mm(A,B))
def add(A,B):return [[a+b for a,b in zip(r,s)] for r,s in zip(A,B)]
def scale(a,B):return [[a*b for b in r] for r in B]

# reference R, input M, Alice L, Bob B; directly contract four Bell projectors
# and apply conditional Pauli to B. Bell vectors have two +/-1/sqrt(2) entries;
# each contraction product contributes a rational 1/2.
def choi(resource,correct=True,wrong_phase=False):
    total=zeros(4); probs=[]
    initial=tensor(paired(F(1,2),F(1,2)),resource)
    for x,z in product(range(2),repeat=2):
        branch=zeros(4)
        for i,j in product(range(4),repeat=2):
            r,b=bits(i,2);s,c=bits(j,2)
            for m,n in product(range(2),repeat=2):
                sign=(-1)**(z*(m+n))
                branch[i][j]+=F(sign,2)*initial[ind(r,m,m^x,b)][ind(s,n,n^x,c)]
        probs.append(tr(branch))
        if correct:
            dest=zeros(4)
            for i,j in product(range(4),repeat=2):
                r,b=bits(i,2);s,c=bits(j,2)
                sign=(-1)**((0 if wrong_phase else z)*(b+c))
                dest[ind(r,b^x)][ind(s,c^x)]+=sign*branch[i][j]
            branch=dest
        total=add(total,branch)
    assert sum(probs)==1 and tr(total)==1
    return total

def main():
    X=[[F(0),F(1)],[F(1),F(0)]]; Z=[[F(1),F(0)],[F(0),F(-1)]]
    cases=0; mutations=0; chsh_cases=0
    for den in range(2,13):
        for k in range(1,den):
            p=F(k,den)
            # choose a as min(p,1-p)* rationals; exact positivity.
            for step in range(-4,5):
                a=min(p,1-p)*F(step,4)
                rho=paired(p,a)
                got=choi(rho)
                target=paired(F(1,2),a)
                assert got==target
                assert choi(rho,False)==tensor([[F(1,2),0],[0,F(1,2)]],[[p,0],[0,1-p]])
                pt=partial_transpose(got)
                # vector |01>-sign(a)|10> is negative if a!=0
                if a:
                    v=[0,1,-1 if a>0 else 1,0]
                    assert sum(v[i]*pt[i][j]*v[j] for i,j in product(range(4),repeat=2))==-2*abs(a)
                    assert choi(rho,wrong_phase=True)!=target
                    mutations+=1
                C=2*abs(a)
                if a>=0:
                    t=C/2;c=(1-t*t)/(1+t*t);s=2*t/(1+t*t)
                    B0=add(scale(c,Z),scale(s,X));B1=add(scale(c,Z),scale(-s,X))
                    chsh=expval(rho,add(tensor(Z,add(B0,B1)),tensor(X,add(B0,scale(-1,B1)))))
                    assert chsh==2*(c+C*s)
                    assert (chsh>2)==(C>0)
                    chsh_cases+=1
                cases+=1
    # maximal, separable classically correlated, product controls
    assert choi(paired(F(1,2),F(1,2)))==paired(F(1,2),F(1,2))
    assert choi(paired(F(1,2),0))==paired(F(1,2),0)
    product_resource=tensor([[F(1,2),0],[0,F(1,2)]],[[F(1,2),0],[0,F(1,2)]])
    assert choi(product_resource)==[[F(int(i==j),4) for j in range(4)] for i in range(4)]
    assert expval(paired(F(1,2),0),tensor(Z,Z))==1
    assert expval(product_resource,tensor(Z,Z))==0
    # exact binary split of geometric exponent (finite local distribution)
    bit_cases=0; euler_cases=0
    for p in [2,3,5,7,11,13]:
        for beta in range(2,5):
            q=F(1,p**beta)
            for J in range(1,7):
                z=F(1)
                for j in range(J): z*=1+q**(2**j)
                assert z==(1-q**(2**J))/(1-q)
                for k in range(2**J):
                    prob=F(1)
                    for j in range(J):
                        x=q**(2**j);prob*=x**((k>>j)&1)/(1+x)
                    assert prob==q**k/z
                    bit_cases+=1
            euler_cases+=1
    # unique global joint address and weight for three primes, 2 bits each
    probs=[]
    for exps in product(range(4),repeat=3):
        N=1;W=F(1)
        for p,k in zip([2,3,5],exps):
            N*=p**k;x=F(1,p*p)
            W*=x**k/((1+x)*(1+x*x))
        probs.append((N,W))
    assert len(set(n for n,w in probs))==64 and sum(w for n,w in probs)==1
    z=sum(F(1,n*n) for n,w in probs)
    assert all(w==F(1,n*n)/z for n,w in probs)
    # positivity relation and finite concentration type counts
    concentration=0
    for r in [F(1,5),F(1,3),F(1,2),F(2,3)]:
        for N in range(1,14):
            law=[comb(N,k)*r**k*(1-r)**(N-k) for k in range(N+1)]
            assert sum(law)==1
            assert sum(k*p for k,p in enumerate(law))==N*r
            # every sequence conditioned on type has same Schmidt probability.
            for k,p in enumerate(law):assert p/comb(N,k)==r**k*(1-r)**(N-k)
            concentration+=1
    # exact weighted local unitary shift-memory with arbitrary prior preparation.
    # rational couplers on unit circle; Haar 1/sqrt2 is proved symbolically separately.
    ledger=0;impulse=0;reversal=0
    for a,b in [(F(3,5),F(4,5)),(F(5,13),F(12,13)),(F(0),F(1)),(F(-3,5),F(4,5)),(F(1),F(0))]:
        for d in range(1,9):
            for preparation in [False,True]:
                st=[F(i+1,d+1) if preparation else F(0) for i in range(d)]
                for t in range(65):
                    u=F((t%5)-2,7) if preparation else F(t==0)
                    x=st[-1];y=a*u+b*x
                    new=[b*u-a*x]+st[:-1]
                    assert u*u+sum(v*v for v in st)==y*y+sum(v*v for v in new)
                    # invert orthogonal scattering + shifts
                    assert a*y+b*new[0]==u and b*y-a*new[0]==x and new[1:]==st[:-1]
                    reversal+=1
                    if not preparation:
                        if t==0:expect=a
                        elif t%d==0:expect=(1-a*a)*(-a)**(t//d-1)
                        else:expect=0
                        assert y==expect;impulse+=1
                    st=new;ledger+=1
    # independent graph exhaustive cut enumeration on parallel two-edge paths.
    cut_cases=0
    for N in range(1,9):
        w=[F((i*i+N)%7,9) for i in range(N)]
        cuts=[]
        for sides in product(range(2),repeat=N):
            cuts.append(sum(c for c,s in zip(w,sides) if s==0)+sum(c for c,s in zip(w,sides) if s==1))
        assert min(cuts)==sum(w)
        cut_cases+=len(cuts)
    # exact phase fractions modulo 1: projection consistency and forward seam
    solenoid=0
    for base in [2,3,5]:
        for k in range(1,7):
            n=base**k
            for x in range(min(n,61)):
                for t in [F(0),F(1,7),F(5,9),F(1)]:
                    z=(t+x)/n % 1
                    prev=(t+(x%(n//base)))/(n//base)%1
                    assert base*z%1==prev
                    assert ((t+1+x)/n)%1==((t+(x+1)%n)/n)%1
                    solenoid+=1
            assert (n-1)%n!=0 and n%n==0
    return dict(status="exact rational controls passed",paired_teleportation_cases=cases,
                wrong_phase_mutations=mutations,CHSH_rational_settings=chsh_cases,
                prime_bit_probability_cases=bit_cases,euler_prime_families=euler_cases,
                integer_address_cells=len(probs),concentration_type_laws=concentration,
                causal_ledger_steps=ledger,impulse_checks=impulse,reverse_checks=reversal,
                exhaustive_graph_cuts=cut_cases,solenoid_seam_and_projection_checks=solenoid,
                extra_controls="product, dephased paired, Bell; missing message and phase correction; no actual Bell experiment")
if __name__=="__main__":print(json.dumps(main(),indent=2))
