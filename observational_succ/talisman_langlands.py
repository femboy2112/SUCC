"""RL: exact charged-code bridges, not an imported Langlands theorem.

Native marked histories remain in the inherited Word/Gamma/EC carriers.
This module implements finite readouts and an adversarial digit generator.
"""
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations
from math import comb, gcd, isqrt

from observational_succ.talisman_chronological import epoch
from observational_succ.talisman_origin_rigidity import word_aperture
from observational_succ.talisman_overlap import prime

# Characters in order 1, -4, 8, -8; all extended by zero on even integers.
CHARACTERS = {1:(1,1,1,1),3:(1,-1,-1,1),
              5:(1,1,-1,-1),7:(1,-1,1,-1)}
LANES = ((1,4),(4,-2),(5,-1),(6,-1))

def chi(m):
    return CHARACTERS.get(m%8,(0,0,0,0))

def coefficient(m):
    if m<1:raise ValueError("positive denominator")
    return dict(LANES).get(m%8,0)

def character_coefficient(m):
    """Coefficient in the unweighted Dirichlet-series decomposition."""
    if m<1:raise ValueError("positive denominator")
    a,b,c,d=chi(m)
    v=F(3*a+3*b+5*c+5*d,4)
    if m%4==0:v-=2*chi(m//4)[0]
    if m%2==0:
        a,b,_,_=chi(m//2);v-=F(a-b,2)
    return v

def character_poly(j,s,t,n):
    """Sum on 1..n, exact integer exponent s, rational t."""
    t=F(t)
    return sum((chi(m)[j]*t**m/F(m)**s for m in range(1,n+1)),F(0))

def weighted_lanes(N,s,t):
    """Same finite denominator cut 8N and radix weighting t^(8(n-1)).
    Returns separately marked four lanes in original order.
    """
    t=F(t)
    if N<1 or t<=0:raise ValueError("positive finite cut and t")
    A=tuple(character_poly(j,s,t,8*N) for j in range(4))
    return (sum(A)/t,
            -2*F(4)**(-s)*character_poly(0,s,t**4,2*N)/t**4,
            -(A[0]+A[1]-A[2]-A[3])/(4*t**5),
            -F(2)**(-s)*(character_poly(0,s,t**2,4*N)-character_poly(1,s,t**2,4*N))/(2*t**6))

def direct_lanes(N,s,t):
    t=F(t)
    return tuple(sum((c*t**(8*n)/F(8*n+r)**s for n in range(N)),F(0))
                 for r,c in LANES)

def order16(p):
    if p==2 or not prime(p):raise ValueError("odd prime")
    a=16%p;k=1
    while a!=1:a=a*16%p;k+=1
    return k

def splitting_label(p,k):
    """Elementary residue condition for complete Kummer splitting.
    No Galois field implementation or analytic estimate assumed.
    """
    if p==2 or not prime(p) or k<1 or k%p==0:
        raise ValueError("unramified odd prime required")
    return (p-1)%k==0 and pow(16,(p-1)//k,p)==1

def return_clock(p,d):
    if d<1:raise ValueError("positive lag")
    L=order16(p);I=(p-1)//L;k=(p-1)//gcd(p-1,d)
    split=splitting_label(p,k)
    assert split==(I%k==0)==(d%L==0)==(pow(16,d,p)==1)
    return (p,d,L,I,k,split)

def vp(n,p):
    if n<1 or p<2:raise ValueError("valuation domain")
    v=0
    while n%p==0:n//=p;v+=1
    return v

def prime_power_return(p,d):
    _,_,L,_,_,split=return_clock(p,d)
    lift=vp(16**L-1,p)
    val=lift+vp(d//L,p) if split else 0
    return L,lift,val

def prefix_budget(labels,L,M,cold=F(1),delta=F(1,2)):
    """Actual binary prefix charges on equal chronological cells.
    No independence of prefix nodes; every node carries its cell index.
    raw/completed labels are supplied, not resampled. Returns all occupied
    nodes, exact energy path and sufficient hot-node budget.
    """
    W=tuple(labels);B=len(W);cold=F(cold)
    if M<2 or M&(M-1) or not B or L<1 or B%L or cold<0:
        raise ValueError("prefix budget domain")
    if any(not 0<=w<M for w in W):raise ValueError("word labels")
    d=M.bit_length()-1
    deltas=tuple(map(F,delta)) if isinstance(delta,(tuple,list)) else (F(delta),)*d
    if len(deltas)!=d or any(not 0<=v<=1 for v in deltas):raise ValueError("charge schedule")
    hist=[Counter(W[i:i+L]) for i in range(0,B,L)]
    energy=F(1);rows=[];nodes=[];factor=F(1);inhom=F(1)
    for j in range(d):
        delta=deltas[j]
        weight=F(2**j,B*L)
        e=inc=light=heavy_bad=0
        maxrel=F(0)
        for cell,h in enumerate(hist):
            nxt=Counter()
            for w,n in h.items():nxt[w>>(d-j-1)]+=n
            parents=sorted({p>>1 for p in nxt})
            for p in parents:
                a,b=nxt[2*p],nxt[2*p+1];n=a+b;dif=a-b
                e+=n*n;inc+=dif*dif
                is_light=F(n)<=cold*F(L,2**j)
                bad=not is_light and abs(dif)>delta*n
                if is_light:light+=dif*dif
                else:
                    maxrel=max(maxrel,F(abs(dif),n))
                    if bad:heavy_bad+=n*n
                nodes.append((cell,j,p,a,b,is_light,bad))
        assert energy==weight*e
        add=weight*inc;light=weight*light;bad=weight*heavy_bad
        assert light<=cold
        assert add<=delta**2*energy+cold+bad
        factor*=1+delta**2
        inhom+=cold+bad
        rows.append((j,energy,add,light,bad,maxrel))
        energy+=add
    assert energy==F(M,B*L)*sum(n*n for h in hist for n in h.values())
    assert energy<=factor*inhom
    return dict(energy=energy,rows=tuple(rows),nodes=tuple(nodes),
                bound=factor*inhom,bad_budget=sum((r[4] for r in rows),F(0)),
                maxrel_square_sum=sum((r[5]**2 for r in rows),F(0)))

@lru_cache(maxsize=None)
def sparse_columns(d,t):
    """Greedy F2 columns; no nonempty <=t-fold distinct XOR is zero."""
    if not 1<=t<=d:raise ValueError("degree range")
    r=sum(comb(d,j) for j in range(t)).bit_length()
    if r>=d:return tuple(1<<j for j in range(d))
    cols=[]
    for _ in range(d):
        forbidden={0}
        for j in range(1,min(t-1,len(cols))+1):
            for subset in combinations(cols,j):
                z=0
                for x in subset:z^=x
                forbidden.add(z)
        cols.append(next(x for x in range(1,1<<r) if x not in forbidden))
    return tuple(cols)

def alphabet_size(columns):
    return 1<<max(columns).bit_length()

def coded_word(seed,columns):
    if not 0<=seed<alphabet_size(columns):raise ValueError("seed")
    w=0
    for c in columns:w=2*w+((seed&c).bit_count()%2)
    return w

def pair_symbol(S,i):
    """Random-access cyclic order-2 de Bruijn word on S symbols.
    Concatenate [a] then [a,b] for b>a, in increasing a.
    """
    if S<1:raise ValueError("alphabet")
    i%=S*S
    lo,hi=0,S
    while lo+1<hi:
        mid=(lo+hi)//2
        if mid*(2*S-mid)<=i:lo=mid
        else:hi=mid
    j=i-lo*(2*S-lo)
    return lo if j==0 or j%2 else lo+j//2

def stage_parameters(d,t):
    if d%4:raise ValueError("hex word length")
    cols=sparse_columns(d,t);S=alphabet_size(cols);h=d//4
    return cols,S,h*S*S

def stage_digit(d,t,i):
    cols,S,P=stage_parameters(d,t);h=d//4
    symbol=pair_symbol(S,i//h)
    return (coded_word(symbol,cols)>>(4*(h-1-i%h)))&15

def stage_word(d,t,i):
    w=0
    for j in range(d//4):w=16*w+stage_digit(d,t,i+j)
    return w

class ChargedOrigin:
    """One computable radix source: prefix, then absolute dyadic stages.
    It is NOT pi. Can be submitted to RO flat-source construction.
    """
    def __init__(self,prefix_depth,prefix,order=4,growing=False):
        if prefix_depth<1 or not 0<=prefix<16**prefix_depth or order<1:
            raise ValueError("prefix")
        self.prefix_depth=prefix_depth;self.prefix=prefix
        self.order=order;self.growing=growing
        self._depth=prefix_depth;self._numerator=prefix
    def digit(self,pos):
        if pos<1:raise ValueError("one-based digit")
        if pos<=self.prefix_depth:
            return (self.prefix>>(4*(self.prefix_depth-pos)))&15
        n=pos-1;m=n.bit_length()-1
        B,L,K=epoch(m);d=word_aperture(K).bit_length()-1
        t=min(d,max(self.order, isqrt(d) if self.growing else self.order))
        return stage_digit(d,t,n-B)
    def interval(self,depth):
        if depth<self.prefix_depth:raise ValueError("unpaid prefix")
        while self._depth<depth:
            self._depth+=1
            self._numerator=16*self._numerator+self.digit(self._depth)
        q=self._numerator>>(4*(self._depth-depth))
        return F(q,16**depth),F(q+1,16**depth)
    def word(self,n,M):
        if M<16 or (M.bit_length()-1)%4 or M&(M-1):
            raise ValueError("radix word")
        w=0
        for pos in range(n+1,n+1+(M.bit_length()-1)//4):
            w=16*w+self.digit(pos)
        return w

def moment_errors(words,d,t):
    """Exact parity correlations through t distinct coordinate sites.
    Under t-wise independence all nonempty correlations vanish.
    Intended only for small calibrated finite cases.
    """
    W=tuple(words)
    if not W or not 1<=t<=d or any(w<0 or w>=1<<d for w in W):
        raise ValueError("moment domain")
    cnt=Counter(W);out=[]
    for j in range(1,t+1):
        peak=0
        for sites in combinations(range(d),j):
            mask=sum(1<<i for i in sites)
            peak=max(peak,abs(sum(n*(-1 if (w&mask).bit_count()%2 else 1)
                                  for w,n in cnt.items())))
        out.append(F(peak,len(W)))
    return tuple(out)

def coarsen_word(w,j,completed=None):
    """Full smaller dyadic Euclidean quotient and complementary suffix.

    All winding retained. Returns (Q_j, R_j, suffix, raw digit, seam).
    The original Word (D,scaled,Q,R) remains the witness.
    """
    d=w.M.bit_length()-1
    if w.M!=1<<d or not 0<=j<=d:raise ValueError("dyadic refinement")
    k=1<<(d-j);q,s=divmod(w.quotient,k)
    r,z=divmod(w.D*s+w.remainder,k)
    assert z==0 and 0<=r<w.D and (1<<j)*w.scaled==w.D*q+r
    seam=None
    if completed is not None:
        if completed-w.quotient not in (0,1):raise ValueError("unpaid completion")
        seam=completed//k-q
        assert seam in (0,1)
        assert seam==int(completed!=w.quotient and s==k-1)
    return q,r,s,q%(1<<j),seam
