"""Exact BBP vacuum first-exit and source-marked coupling instruments.

All probabilities/intervals are rational finite receipts. The infinite law
and normality criterion are paper theorems; no physical vacuum is assumed.
"""
from __future__ import annotations
from dataclasses import dataclass
from fractions import Fraction as Q


def nat(n, lo=0):
    if type(n) is not int or n < lo:
        raise ValueError('exact integer outside domain')
    return n


def rational(x):
    if type(x) not in (int, Q):
        raise ValueError('exact rational required')
    return Q(x)


def force(n):
    nat(n, 1)
    return Q(4,8*n-7)-Q(2,8*n-4)-Q(1,8*n-3)-Q(1,8*n-2)


def raw_state(n):
    nat(n)
    x=Q(0)
    for j in range(1,n+1):
        x=16*x+force(j)
    return x


def rail(n,k):
    nat(n,1); nat(k,n)
    r=force(n); d=r.denominator
    return Q((r.numerator*pow(16,k-n,d))%d,d)


def unresolved(k):
    nat(k)
    return tuple(rail(n,k) for n in range(1,k+1))


def tail_bracket(k,N):
    nat(k); nat(N,k)
    a=sum((force(j)/16**(j-k) for j in range(k+1,N+1)),Q())
    return a,a+Q(1,16**(N-k)*(8*N+1)**2)


@dataclass(frozen=True)
class Piece:
    lo: Q
    hi: Q
    dest: Q
    depth: int
    fate: str

    @property
    def end(self):
        return self.dest+self.hi-self.lo


def rank_pieces(forces,b=16):
    """Finite interval exchange; unresolved last cell is translated intact."""
    nat(b,2)
    s=Q(0); w=Q(1); out=[]
    for n,r in enumerate(forces,1):
        r=rational(r)
        if not 0<=r<=b-1:
            raise ValueError('force outside exit aperture')
        old=s; w/=b; s+=w*r
        cut=w*(1+r)
        if r>0:
            out.append(Piece(w,cut,old,n,'accept'))
        if r<b-1:
            out.append(Piece(cut,b*w,s+w,n,'reject'))
    out.append(Piece(Q(0),w,s,n if out else 0,'unresolved'))
    return tuple(out)


def rank_map(y,pieces,inverse=False):
    y=rational(y)
    if not 0<=y<1:
        raise ValueError('half-open unit interval required')
    for p in pieces:
        if inverse and p.dest<=y<p.end:
            return y-p.dest+p.lo
        if not inverse and p.lo<=y<p.hi:
            return y-p.lo+p.dest
    raise ValueError('incomplete exchange')


def prefix_decision(k,a):
    """BBP Bernoulli decision from k complete hexadecimal digits, or None."""
    nat(k); nat(a)
    M=16**k
    if a>=M:
        raise ValueError('prefix outside aperture')
    if a==0:
        return None
    # Find the first nonzero digit from the left, with leading zeros retained.
    n=k-(a.bit_length()-1)//4
    threshold=(1+force(n))*16**(k-n)
    if a+1<=threshold:
        return True
    if a>=threshold:
        return False
    return None


def noise_moments(k,tail):
    tail=rational(tail)
    if not 0<=tail<=1:
        raise ValueError('tail probability required')
    p=unresolved(k)+(tail,)
    return sum(p,Q()),sum((x*(1-x) for x in p),Q())


def log_window(B):
    """Uniform variance witness window length for the old B source rails."""
    nat(B,1)
    D=(8*B)**4; L=1; v=1
    while v<D:
        L+=1; v*=16
    return L


def phase_law(phases):
    z=tuple(rational(x)%1 for x in phases)
    if not z:
        raise ValueError('nonempty marked clock sample')
    return z


def chi2_tent(phases,b=16):
    nat(b,2); z=phase_law(phases); N=len(z)
    def tent(x):
        x%=1; d=min(x,1-x)
        return max(Q(0),1-b*d)
    return b*sum((tent(x-y) for x in z for y in z),Q())/N**2-1


def joint_table(phases,m,b=16):
    """Exact law of (floor(m U), floor(b{U+phase_clock})) for fresh Haar U."""
    nat(m,1); nat(b,2); z=phase_law(phases)
    cells=[[Q(0) for _ in range(b)] for _ in range(m)]
    for x in z:
        cuts=sorted({Q(j,m) for j in range(m+1)} |
                    {(Q(j,b)-x)%1 for j in range(b)})
        for l,r in zip(cuts,cuts[1:]):
            u=(l+r)/2
            cells[int(m*u)][int(b*((u+x)%1))]+=(r-l)/len(z)
    return tuple(tuple(row) for row in cells)


def chi2_table(table):
    """Pearson divergence from the uniform law on the whole rectangle.

    This measures dependence alone when both marginals are uniform, as in
    joint_table. For arbitrary probability tables it also sees marginal bias.
    """
    rows = tuple(tuple(rational(p) for p in row) for row in table)
    if not rows or not rows[0] or any(len(row) != len(rows[0]) for row in rows):
        raise ValueError('expected a nonempty rectangular table')
    if any(p < 0 for row in rows for p in row) or sum(map(sum, rows)) != 1:
        raise ValueError('expected a nonnegative normalized law')
    return len(rows)*len(rows[0])*sum(p*p for row in rows for p in row)-1


def mutant_force(n,N):
    """Zero-seed rational-limit control: exact BBP prefix, matched leading tail."""
    nat(n,1); nat(N,1)
    if n<=N:
        return force(n)
    return Q(16,(8*n+8*N+1)**2)-Q(1,(8*n+8*N+9)**2)


def mutant_boundary(N):
    nat(N,1)
    return (raw_state(N)+Q(1,(16*N+9)**2))/16**N
