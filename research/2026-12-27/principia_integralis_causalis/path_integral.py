"""Exact arithmetic path sums, affine phase orders and pole diagnostics."""
from fractions import Fraction as Q
from pathlib import Path
from math import gcd
import sys
SA=Path(__file__).resolve().parents[1]/"principia_signi_affinis"
sys.path.insert(0,str(SA))
from affine_signal import Signal, actual_history, v, critical
sys.path.remove(str(SA))
from observational_succ.ascensio_observers import gamma, first_birth, masked_family

def character_sum(p,d,h):
    """Exact normalized cyclotomic sum using Z[X]/Phi_(p^d), p=2 or 3.
    Intended small-window independent control, never floating phase rounding.
    """
    if p not in (2,3) or d<0:raise ValueError("binary/ternary conductor")
    if d==0:return Q(1)
    q=p**d;half=q//p;degree=(p-1)*half
    counts=[0]*q
    for j in range(q):counts[(j*h)%q]+=1
    # X^(degree+i) = −sum_(b=0)^(p−2) X^(b*half+i).
    for i in range(half):
        c=counts[degree+i]
        for b in range(p-1):counts[b*half+i]-=c
    assert not any(counts[1:degree])
    return Q(counts[0],q)

def legal(s,k):
    return int((s.H*k+s.B)%s.P==0)

def contact(s):return int(s.B%s.H==0)

def tape(w):
    V=0;S=1
    for a in w:
        if type(a) is not int or a<1:raise ValueError("positive valuations")
        V+=a;S+=2**V
    return S

def decode_tape(S):
    if type(S) is not int or S<1 or S%2==0:raise ValueError("positive odd tape")
    w=[]
    while S!=1:
        a=v(S-1,2);w.append(a);S=(S-1)//2**a
    return tuple(w)

def compositions(n,budget):
    """All positive n-part compositions of total at most budget."""
    if n==0:
        if budget>=0:yield ()
        return
    for a in range(1,budget-n+2):
        for tail in compositions(n-1,budget-a):yield (a,)+tail

def source_budget(x,n):
    if type(x) is not int or x<1 or x%2==0 or n<0:raise ValueError("positive odd source, finite horizon")
    return 2*n+x.bit_length()-1

def path_sum(x,n):
    """Finite exact all-word sum, excluding only provably impossible words."""
    k=(x-1)//2;total=0;root=0;hits=[]
    for w in compositions(n,source_budget(x,n)):
        s=Signal.word(w)
        a=legal(s,k)
        if a:
            total+=a;y=(s.H*k+s.B)//s.P
            assert y>=0
            root+=int(y==0)
            hits.append((w,y,contact(s)))
    assert total==1
    return total,root,hits[0]

def conductor(s):
    return s.H//gcd(s.H,s.B)

def shallow_depth(k,n):
    """3^m >= (3/2)^n(k+1); m need not be <=n for short windows."""
    m=0;bound=(k+1)*3**n
    while 3**m*2**n<bound:m+=1
    return m

def phase_history(x,n,alpha=Q(3,2),s=2):
    states,sigs=actual_history(x,n)
    k=(x-1)//2
    q=tuple(conductor(w) for w in sigs)
    mass=tuple(Q(1,c**s) for c in q)
    ground=tuple(int(y==1) for y in states)
    error=tuple(z-g for z,g in zip(mass,ground))
    for j,(y,w,c,z,g,d) in enumerate(zip(states,sigs,q,mass,ground,error)):
        l=(y-1)//2
        assert c==w.H//gcd(w.H,l)
        if l:
            assert c>Q(2**j,k+1)
            assert 0<d<Q(k+1,2**j)**s
        else:assert c==1 and z==g==1 and d==0
        m=shallow_depth(k,j)
        if m<=j:
            assert int(w.B%3**m==0)==g
        if w.P>k:assert contact(w)==g
    observed=gamma(mass,alpha,1)
    assert gamma(observed,-alpha,1)==mass
    Gground=gamma(ground,alpha,1);Gerr=gamma(error,alpha,1)
    assert observed==tuple(a+b for a,b in zip(Gground,Gerr))
    return states,sigs,q,mass,ground,error

def paid_phases(words,depth):
    """Read exactly the declared phase aperture, not a signed carry estimate."""
    bank=((3,depth),);epoch=first_birth(3,depth)
    sigs=[Signal.word(w) for w in words]
    family=masked_family(epoch,bank,{i:s.B for i,s in enumerate(sigs)})
    q=3**depth;receipt=[]
    for key,turns in family.rows:
        i,B=key
        t,=turns
        assert B==sigs[i].B and t==Q(B%q,q)
        receipt.append((i,B,str(t),t.denominator))
    return epoch,receipt

def periodic_receipt(cycle,s=1):
    """Formal positive nonroot periodic endpoint control, no actual Collatz claim.
    Numerator of scaled phase conductor generating series on a periodic tail.
    """
    if not cycle or any(k<=0 for k in cycle):raise ValueError("positive nonroot addresses")
    return tuple(Q(1,3**(s*v(k,3))) for k in cycle)
