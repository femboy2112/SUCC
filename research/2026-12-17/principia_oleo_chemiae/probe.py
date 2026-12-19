"""Exact source modular births, phase compiler and certified relative spectral brackets."""
from fractions import Fraction as F
from math import gcd
from pathlib import Path
import importlib.util
import json

spec=importlib.util.spec_from_file_location('chm_parent',
    Path(__file__).resolve().parent.parent/'principia_chemiae/probe.py')
chm=importlib.util.module_from_spec(spec)
spec.loader.exec_module(chm)
du=chm.du


def val(x,p):
    assert x
    v=0
    while x%p==0:
        x//=p; v+=1
    return v


def birth(a):
    assert a>=1
    return (3**a+7)//8 if a%2==0 else (3**a+1)//4


def polynomial(n):
    return 120*n*n-89*n+16,(2*n-1)*(4*n-1)*(8*n-7)*(8*n-3)


def p2force(n,b):
    q=2**b; A,D=polynomial(n)
    return A*pow(D,-1,q)%q


def f2(n,b):
    q=2**b
    return sum(pow(16,j,q)*p2force(n-j,b) for j in range((b+3)//4))%q


def binary_birth(m,b):
    # division by 8 requires 3 extra binary digits
    return ((pow(9,m,2**(b+3))-1)//8+1)%2**b


def invert_binary(fun,target,b):
    n=0
    for l in range(b):
        n=next(x for x in (n,n+2**l) if fun(x,l+1)==target%2**(l+1))
    return n


def scaled_ternary_force(n,a):
    q=3**a
    out=0
    for c,d in ((4,8*n-7),(-2,8*n-4),(-1,8*n-3),(-1,8*n-2)):
        v=val(d,3)
        assert v<=a
        out+=c*3**(a-v)*pow(d//3**v,-1,q)
    return out%q


def scaled_polynomial(n,a):
    q=3**a
    A,D=polynomial(n)
    g=gcd(A,D); A//=g; D//=g
    v=val(D,3); assert v<=a
    return A*3**(a-v)*pow(D//3**v,-1,q)%q


def compiler(b,target,a):
    """target must lie in same unit coset; exact digit lifting in base 3."""
    assert b%3==target%3==1
    j=0
    for k in range(a-1):
        q=3**(k+2)
        j=next(z for t in range(3) if
               b*pow(16,z:=j+t*3**k,q)%q==target%q)
    assert b*pow(16,j,3**a)%3**a==target%3**a
    return j


def first_birth_record(a):
    q=3**a; N=birth(a)
    u=0
    for n in range(1,N+1):
        r=scaled_ternary_force(n,a)
        assert r==scaled_polynomial(n,a)
        u=(16*u+r)%q
        assert (u%3==0 if n<N else u%3==1)
    k=2*N-1; gap=val(3*k+1,2); y=(3*k+1)//2**gap
    sign=(-1)**gap
    j=compiler(u,sign*y,a)
    assert sign*u*pow(16,j,q)%q==y%q
    assert gap>=1 and y%2 and y%3==sign%3
    assert (gap>=2)==bool(N%2)
    if a%2==0:assert val(k,3)==1
    else:assert gap==2+val((a+1)//2,2)
    return dict(a=a,N=N,k=k,collatz_binary_gap=gap,collatz_y=y,q=q,
                BBP_unit=u,phase_orientation=sign,radix_index=j,
                cycle_size=3**(a-1),rotor_even_order=bool(N%2))


def full_address(N):
    A=1
    while birth(A+1)<=N:A+=1
    q=3**A; B=0
    for n in range(1,N+1):
        B=(16*B+scaled_ternary_force(n,A))%q
    k=2*N-1; gap=val(3*k+1,2); y=(3*k+1)//2**gap
    if not B:
        return dict(N=N,historical=A,active=0,b=0,orientation=None,index=None,gap=gap,y=y)
    ell=val(B,3); d=A-ell; b=B//3**ell
    epsilon=1 if b%3==y%3 else -1
    adjust=1 if (epsilon*b)%3==1 else -1
    j=compiler(adjust*epsilon*b,adjust*y,d)
    assert epsilon*b*pow(16,j,3**d)%3**d==y%3**d
    return dict(N=N,historical=A,active=d,b=b,orientation=epsilon,index=j,gap=gap,y=y)


def binary_controls(b=8):
    q=2**b
    def A(m,k):return binary_birth(m,k)
    all_readouts=[f2(n,b) for n in range(q)]
    assert len(set(all_readouts))==q
    all_births=[A(m,b) for m in range(q)]
    assert len(set(all_births))==q
    out=[]
    for s in (0,1,2,3,17,127,255):
        n=invert_binary(f2,s,b)
        m=invert_binary(A,n,b)+q
        assert f2(binary_birth(m,b),b)==s
        out.append(dict(bits=b,readout=s,address_residue=n,exponent=2*m,
                        N_mod_2b=binary_birth(m,b),depth=2*m))
    return out


def secular_above_one(M,E,g=F(1)):
    """Exact sign of g/M * trace (L0-E)^-1 - 1, no float roots.
    C_m=2*2^m T_m(x/4), x=4-E; determinant C_m-2^(m+1).
    Scale C and derivative by powers of denominator to use integers.
    """
    assert M>=1 and E<0 and g>0
    x=4-E; A,B=x.numerator,x.denominator
    c0,c1=2,A
    d0,d1=0,1
    for k in range(2,M+1):
        c0,c1=c1,A*c1-4*B*B*c0
        d0,d1=d1,c0+A*d1-4*B*B*d0
    den=c1-2**(M+1)*B**M
    assert den>0
    return g.numerator*B*d1>g.denominator*M*den


def energy_bracket(M,g=F(1),bits=40):
    lo,hi=-g,F(0)
    for _ in range(bits):
        mid=(lo+hi)/2
        if secular_above_one(M,mid,g):hi=mid
        else:lo=mid
    return lo,hi


def receipt():
    records=[first_birth_record(a) for a in range(1,11)]
    energy=[]
    for a in range(1,8):
        M=3**(a-1); lo,hi=energy_bracket(M)
        energy.append(dict(a=a,cycle=M,g=1,E_lower=str(lo),E_upper=str(hi),
                          exact_width=str(hi-lo)))
    return dict(births=records,full_address_controls=[full_address(n) for n in range(1,65)],
                dyadic_hostile_family=binary_controls(),
                exact_relative_energy_brackets=energy,
                infinite_relative_E="4-sqrt(17) at declared g=1",
                model_boundary="Attractive sign and weights declared; source fixes matching projector.")


if __name__=='__main__':
    print(json.dumps(receipt(),indent=2))
