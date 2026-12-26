"""Marked neighboring-pair Collatz macro and BBP birth-chart resonance."""
from fractions import Fraction


def v2(n):
    if n<=0: raise ValueError("positive integer required")
    return (n & -n).bit_length()-1


def odd_step(x):
    if x<=0 or x%2==0: raise ValueError("positive odd integer required")
    a=v2(3*x+1)
    return (3*x+1)//2**a,a


def pair_word(x):
    y,a=odd_step(x)
    z,b=odd_step(y)
    return z,(a,b),y


def collatz(n,cap=10000):
    """Finite receipt only; ordinary unshortened step count."""
    if n<1: raise ValueError("positive integer required")
    path=[n]
    while path[-1]!=1 and len(path)<=cap:
        x=path[-1]
        path.append(x//2 if x%2==0 else 3*x+1)
    if path[-1]!=1: raise RuntimeError("cap exceeded; no verdict")
    return path


def pair_depth(c):
    if c<=0: raise ValueError("positive c required")
    return (v2(c)+2)//3


def pair_family(c):
    if c<=0 or c%2: raise ValueError("positive even c required")
    x,y=8*c-7,8*c-5
    return (x,y),(9*c-7,9*c-5)


def swap_fixed_gap(a,b):
    """Candidate right minus left gap for words (a,b) and (b,a)."""
    if min(a,b)<1: raise ValueError("positive valuations required")
    return Fraction(2**a-2**b,9-2**(a+b))


def birth_chart(x):
    if x<1 or x%2==0: raise ValueError("positive odd address required")
    if x%8==1: return (x+7)//8,7
    if x%8==5: return (x+3)//8,3
    return (x+1)//4,2


def unchart(t,i):
    if t<1 or i not in (7,3,2): raise ValueError("invalid chart")
    return (8*t-i)//(2 if i==2 else 1)


def chart_edge(t,i):
    x=unchart(t,i)
    y,a=odd_step(x)
    u,j=birth_chart(y)
    return u,j,a


def word_affine(word):
    B=S=0
    for a in word:
        if a<1: raise ValueError("positive depth required")
        B=3*B+2**S
        S+=a
    return B,S


def word_cylinder(word):
    B,S=word_affine(word)
    modulus=2**(S+1)
    return ((2**S-B)*pow(3**len(word),-1,modulus))%modulus,modulus


def adjacent_swap_gap(w,i):
    """i is zero-based index of adjacent transposition."""
    if i<0 or i+1>=len(w) or w[i]==w[i+1]:
        raise ValueError("nontrivial adjacent swap required")
    v=list(w);v[i],v[i+1]=v[i+1],v[i]
    B,S=word_affine(w)
    C,_=word_affine(v)
    return Fraction(C-B,2**S-3**len(w)),tuple(v)
