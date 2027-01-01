"""Integer Dirac cuts, marked Pascal growth and exact character-pair receipts.

The integer reference cohort and the selected chronological tape are distinct.
All native character traces here use algebraic cyclotomic coordinates.
"""
from collections import Counter, defaultdict
from dataclasses import dataclass
from fractions import Fraction as F
from math import comb

from observational_succ.talisman_history import atom, refine, history
from observational_succ.talisman_tensor import source_states
from observational_succ.talisman_logarithm import native_stride, log_ward
from observational_succ.talisman_memory import completed_words, seam_threshold


def radix_polynomial(radices):
    """Exact coefficients of product of place-resolved digit enumerators."""
    poly = (1,)
    stride = 1
    for b in radices:
        if type(b) is not int or b < 2:
            raise ValueError("nontrivial integer radix")
        out = [0]*(stride*b)
        for j in range(b):
            for i,c in enumerate(poly):
                out[i+j*stride] += c
        poly = tuple(out)
        stride *= b
    assert poly == (1,)*stride
    return poly


def cyclo_eval(coeffs, frequency, m):
    """Evaluate at primitive 2-power root symbol z, z^(m/2)=-1.

    Returns integer/rational coordinates; no floating complex values.
    """
    if m < 2 or m & (m-1):
        raise ValueError("power-of-two root order required")
    out = [0]*(m//2)
    for i,c in enumerate(coeffs):
        k = i*frequency % m
        s,j = divmod(k,m//2)
        out[j] += (-1 if s else 1)*c
    return tuple(out)


def cyclo_product(a,b):
    if len(a)!=len(b) or not a:
        raise ValueError("matched root coordinates")
    d=len(a);out=[0]*d
    for i,x in enumerate(a):
        if x:
            for j,y in enumerate(b):
                if y:
                    s,t=divmod(i+j,d)
                    out[t]+=(-1 if s else 1)*x*y
    return tuple(out)


def root_squares(coeffs,m):
    """All nontrivial exact Fourier magnitudes squared; signed coordinates."""
    if len(coeffs)!=m:
        raise ValueError("matched chart")
    return tuple(cyclo_product(cyclo_eval(coeffs,k,m),cyclo_eval(coeffs,-k,m))
                 for k in range(1,m))


def root_trace(coeffs,m):
    """Nonzero-character sum = m*sum(count^2)-sum(count)^2."""
    rows=root_squares(coeffs,m);s=tuple(map(sum,zip(*rows)))
    target=m*sum(c*c for c in coeffs)-sum(coeffs)**2
    assert s==(target,)+(0,)*(m//2-1)
    return target,rows


def integer_zero_cut(m):
    """J_m zero at nontrivial roots; its integer-weighted derivative isn't."""
    if m<2 or m&(m-1):raise ValueError("power-of-two cutoff")
    J=radix_polynomial((2,)*(m.bit_length()-1))
    weighted=tuple(range(m))
    zeros=tuple(cyclo_eval(J,k,m) for k in range(1,m))
    marked=tuple(cyclo_eval(weighted,k,m) for k in range(1,m))
    assert all(not any(x) for x in zeros)
    assert all(any(x) for x in marked)
    # (z^k-1) W(z^k)=m, exact at every nontrivial root.
    for k,v in enumerate(marked,1):
        z=cyclo_eval((-1,1),k,m)
        assert cyclo_product(z,v)==(m,)+(0,)*(m//2-1)
    return J,weighted,zeros,marked


@dataclass(frozen=True)
class AffineMark:
    elapsed:int
    rank:int
    carry:int

    def then(self,other):
        return AffineMark(self.elapsed+other.elapsed,self.rank+other.rank,
            3**other.rank*self.carry+2**self.elapsed*other.carry)


def parity_mark(bits):
    mark=AffineMark(0,0,0)
    for b in bits:
        if b not in (0,1):raise ValueError("binary parity word")
        mark=mark.then(AffineMark(1,b,b))
    return mark


def parity_replay(n,A):
    if A<0:raise ValueError("nonnegative depth")
    x=n;bits=[];states=[x]
    for _ in range(A):
        b=x%2;bits.append(b)
        x=(3*x+1)//2 if b else x//2
        states.append(x)
    mark=parity_mark(bits)
    assert 2**A*x==3**mark.rank*n+mark.carry
    return tuple(bits),mark,tuple(states)


def seed_for_bits(bits):
    bits=tuple(bits);a=parity_mark(bits);mod=2**a.elapsed
    seed=(-pow(3**a.rank,-1,mod)*a.carry)%mod if mod>1 else 0
    assert parity_replay(seed,a.elapsed)[0]==bits
    return seed,a


def integer_parity_cohort(start,length,A):
    """Consecutive integer cohort, NOT a single Collatz or BBP orbit."""
    if length<1 or A<0:raise ValueError("nonempty cohort")
    q,r=divmod(length,2**A);rank=Counter();words=Counter();journal=[]
    for n in range(start,start+length):
        bits,mark,states=parity_replay(n,A)
        rank[mark.rank]+=1;words[bits]+=1;journal.append((n,bits,mark,states))
    assert len(words)<=2**A
    expected=tuple(q*comb(A,k) for k in range(A+1))
    assert all(rank[k]>=expected[k] for k in range(A+1))
    assert sum(rank[k]-expected[k] for k in range(A+1))==r
    if not r:assert all(c==q for c in words.values()) and len(words)==2**A
    return tuple(rank[k] for k in range(A+1)),tuple(journal),(q,r)


@dataclass(frozen=True)
class Growth:
    depth:int
    parent_collision:F
    child_collision:F
    collision_factor:F
    mass_excess:F
    square_excess:F
    diagonal:F
    root_rows:tuple
    counts:tuple


def growth(parent,child,depth=0,m=16):
    """Two distinct exact growth metrics on the SAME occurrence marks.

    mass_excess uses parent mass; square_excess uses squared parent mass.
    No synthetic sampling of a native source.
    """
    W,Y=tuple(parent),tuple(child);N=len(Y)
    if not N or len(W)!=N or m<2 or m&(m-1) or any(type(y)!=int or not 0<=y<m for y in Y):
        raise ValueError("invalid marked chart")
    groups=defaultdict(Counter)
    for w,y in zip(W,Y):groups[w][y]+=1
    p2=c2=0;mass=F(0);root_tot=0;rows=[]
    for w,group in groups.items():
        c=tuple(group[a] for a in range(m));t=sum(c)
        s=sum(x*x for x in c)
        trace,roots=root_trace(c,m)
        assert trace==m*s-t*t
        p2+=t*t;c2+=s;root_tot+=trace;mass+=F(trace,N*t)
        rows.append((w,t,c,trace,roots))
    factor=F(m*c2,p2);square=F(root_tot,p2)
    assert factor==1+square and 1<=factor<=m and 0<=mass<=m-1
    diagonal=F((m-1)*len(groups),N)
    return Growth(depth,F(p2,N*N),F(c2,N*N),factor,mass,square,diagonal,
                  tuple(rows),tuple((w,tuple(sorted(c.items()))) for w,c in groups.items()))


def ladder(words,d,m=16):
    words=tuple(words)
    if not words or d<1 or any(not 0<=w<m**d for w in words):
        raise ValueError("invalid word chart")
    rows=[];product=F(1)
    for j in range(d):
        W=tuple(w//m**(d-j) for w in words)
        E=tuple(w//m**(d-j-1)%m for w in words)
        g=growth(W,E,j,m)
        assert (g.parent_collision==rows[-1].child_collision if rows else g.parent_collision==1)
        product*=g.collision_factor
        assert product==m**(j+1)*g.child_collision
        rows.append(g)
    return tuple(rows)


@dataclass(frozen=True)
class LagReceipt:
    N:int
    diagonal:F
    mass_excess:F
    signed_lags:tuple
    raw_lag_counts:tuple
    exception_lags:tuple
    exception_value:F
    exception_bound:F
    remaining:F


def pair_lags(parent,child,exception_lags=(),m=16):
    """Exact signed pair growth by positive lag and parent multiplicity.

    Efficient finite census retaining counts of same/different child for
    each (lag, parent size); original ordered marks recover the pairs.
    """
    W,Y=tuple(parent),tuple(child);N=len(Y)
    if not N or len(W)!=N or m<2 or any(not 0<=a<m for a in Y):
        raise ValueError("invalid occurrence chart")
    exceptions=tuple(sorted(set(exception_lags)))
    if any(not 1<=h<N for h in exceptions):raise ValueError("lag outside chart")
    fibers=defaultdict(list)
    for i,w in enumerate(W):fibers[w].append(i)
    hist=[defaultdict(lambda:[0,0]) for _ in range(N)]
    for ids in fibers.values():
        t=len(ids)
        for a,i in enumerate(ids):
            y=Y[i]
            for k in ids[a+1:]:
                counts=hist[k-i][t]
                counts[int(Y[k]==y)]+=1
    signed=[F(0)];raw=[]
    for h,counts in enumerate(hist[1:],1):
        signed.append(sum((F(2*((m-1)*s-d),N*t) for t,(d,s) in counts.items()),F(0)))
        raw.append((h,tuple((t,d,s) for t,(d,s) in sorted(counts.items()))))
    diag=F((m-1)*len(fibers),N);mass=diag+sum(signed)
    # Independently derive the score without Fourier arithmetic or pairs.
    direct=sum((F(m*sum(x*x for x in Counter(Y[i] for i in ids).values())-len(ids)**2,
                        N*len(ids)) for ids in fibers.values()),F(0))
    assert mass==direct>=0
    e=sum((signed[h] for h in exceptions),F(0))
    bound=2*(m-1)*min(F(1,2),F(len(exceptions)*len(fibers),N))
    assert abs(e)<=sum(abs(signed[h]) for h in exceptions)<=bound
    return LagReceipt(N,diag,mass,tuple(signed),tuple(raw),exceptions,e,bound,sum(signed)-e)


def return_profile(o,h):
    """Exact nontrivial port returns; primary label, not real proximity."""
    if not 1<=h<o.N:raise ValueError("lag outside overlap")
    return tuple((p.p,p.order,h%p.order==0) for p in o.ports)


def native_pair(o,n,h,tape=None):
    """Paid Gamma pair, exact mixed-radix lift, primary port labels."""
    vals=source_states(o) if tape is None else tuple(tape)
    if not o.start<=n<n+h<=o.end:raise ValueError("unpaid pair")
    marks,winding,edge=native_stride(o,n,h,scaled=vals)
    a,b=vals[n-o.start],vals[n+h-o.start]
    change=b-a
    force=sum(edge.signed_lanes)*o.D
    assert change==(16**h-1)*a+force+edge.residual*o.D
    J,rem=divmod(change,o.D);C,B=divmod(rem,o.Q)
    assert change==(J*o.L+C)*o.Q+B
    ports=[]
    for p in o.ports:
        x=p.label(n);y=p.label(n+h)
        r=(y-x)%p.p
        assert (r==0)==(h%p.order==0)
        assert (change%p.p==0)==(r==0)
        ports.append((p.p,p.order,x,y,r))
    return (n,h,a,b,change,J,C,B,force,tuple(ports),marks,winding,edge)


def native_ladder(o,d,tape=None):
    """Raw and completed charts separately; retain every seam and threshold."""
    vals=source_states(o) if tape is None else tuple(tape)
    hist=history(o,d,scaled=vals)
    done=completed_words(o,d,scaled=vals)
    assert hist.words[-1]==done.raw
    a=ladder(done.raw,d);b=ladder(done.completed,d)
    thresholds=tuple(seam_threshold(w,z,d,c) for w,z,c in zip(done.raw,done.completed,done.carry))
    for j,g in enumerate(a):
        ward=log_ward(hist,j)
        assert g.mass_excess==16*ward.bias
    return hist,done,thresholds,a,b


@dataclass(frozen=True)
class FourierBand:
    depth:int
    prefix_energy:F
    suffix_energy:F
    fine_energy:F
    new_band:F
    boundary:F
    dropped:int
    added:int
    prefix_counts:tuple
    suffix_counts:tuple
    fine_counts:tuple


def completed_bands(words,d,m=16):
    """Character-order tower uses suffix residues, not prefix addresses.

    Completed overlap converts the two with exactly one boundary exchange.
    """
    words=tuple(words);N=len(words)
    if not N or d<1 or m<2 or any(not 0<=w<m**d for w in words):
        raise ValueError("invalid completed chart")
    if any(a%m**(d-1)!=b//m for a,b in zip(words,words[1:])):
        raise ValueError("not one completed overlap")
    energy=lambda counts,M:F(M*sum(c*c for c in counts.values()),N*N)
    result=[]
    for j in range(d):
        M=m**j
        fine=tuple(w//m**(d-j-1) for w in words)
        prefix=tuple(w//m for w in fine);suffix=tuple(w%M for w in fine)
        assert suffix[:-1]==prefix[1:]
        p,s,f=Counter(prefix),Counter(suffix),Counter(fine)
        test=p.copy();test[prefix[0]]-=1;test[suffix[-1]]+=1
        assert +test==s
        P,S,T=energy(p,M),energy(s,M),energy(f,m*M)
        band=T-S;bound=S-P
        assert band>=0 and abs(bound)<=F(2*M,N)
        assert T-P==band+bound
        result.append(FourierBand(j,P,S,T,band,bound,prefix[0],suffix[-1],
                    tuple(sorted(p.items())),tuple(sorted(s.items())),tuple(sorted(f.items()))))
    assert result[-1].fine_energy-1==sum(r.new_band+r.boundary for r in result)
    return tuple(result)
