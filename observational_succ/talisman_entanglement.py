"""Finite marked purification and exact Riemann--Zappa geometry.

Every state here is a declared mathematical encoding, not a physical state
of integers. No selected infinite bound or spacetime dual is implied.
"""
from collections import Counter
from dataclasses import dataclass
from fractions import Fraction as F
from itertools import combinations
from math import isqrt, prod


def pair_nat(a,b):
    """Cantor pairing on N; exact inversion, no quotient of source IDs."""
    if any(type(x) is not int or x<0 for x in (a,b)):
        raise ValueError("natural coordinates required")
    t=a+b
    return t*(t+1)//2+b


def unpair_nat(n):
    if type(n) is not int or n<0:raise ValueError("natural address")
    t=(isqrt(8*n+1)-1)//2
    b=n-t*(t+1)//2
    return t-b,b


def nat_address(parts):
    """Length-framed natural tuple. Payload is separate from the address."""
    parts=tuple(parts);n=0
    for a in reversed(parts):n=pair_nat(a,n)
    return pair_nat(len(parts),n)


def decode_address(n):
    length,v=unpair_nat(n);out=[]
    for _ in range(length):
        a,v=unpair_nat(v);out.append(a)
    if v:raise ValueError("noncanonical natural address")
    return tuple(out)


def zigzag(z):
    if type(z) is not int:raise ValueError("signed integer")
    return 2*z if z>=0 else -2*z-1


def unzigzag(n):
    if type(n) is not int or n<0:raise ValueError("natural coordinate")
    return n//2 if n%2==0 else -(n+1)//2


def neutral_pair(a,b,x,y,q):
    """Marked J*0 reference: delta_[x-y]-u_q, with raw signed difference
    and ordered occurrence address retained.  a,b are natural rail IDs.
    Returns exact neutral coefficient at zero and sparse impulse/reference.
    """
    key=nat_address((a,b))
    if any(type(n) is not int for n in (x,y,q)) or q<1:
        raise ValueError("signed integers and positive finite quotient")
    d=x-y;r=d%q
    return dict(address=key,marks=(a,b),operands=(x,y),delta=d,
                delta_code=zigzag(d),q=q,impulse=r,uniform=F(1,q),
                at_zero=F(int(r==0))-F(1,q),normalized=q*int(r==0)-1)


def native_bridge(tag,origin,clocks,words,depth):
    """Declared tag and origin plus immutable absolute chronology on N.
    The caller must authenticate the actual source journal independently.
    """
    return MarkedBridge(tuple(nat_address((tag,origin,n)) for n in clocks),
                        tuple(words),depth)


@dataclass(frozen=True)
class MarkedBridge:
    """Mark and word are separate. Bits are low-to-high, not leading digits."""
    marks: tuple
    words: tuple
    depth: int

    def __post_init__(self):
        if (type(self.depth) is not int or self.depth < 0 or not self.marks
                or len(self.words) != len(self.marks)
                or len(set(self.marks)) != len(self.marks)
                or any(type(w) is not int or not 0 <= w < 2**self.depth
                       for w in self.words)):
            raise ValueError("unique paid marks and bounded dyadic words required")

    def fibres(self, j):
        if type(j) is not int or not 0 <= j <= self.depth:
            raise ValueError("unpaid aperture")
        out = {}
        for a, w in zip(self.marks, self.words):
            out.setdefault(w % 2**j, []).append(a)
        return tuple((r, tuple(v)) for r, v in sorted(out.items()))

    def probabilities(self, j):
        return tuple((r, F(len(v), len(self.marks))) for r, v in self.fibres(j))

    def purity(self, j):
        return sum((p*p for _, p in self.probabilities(j)), F(0))

    def normalized_charge(self, j):
        return 2**j*self.purity(j)

    def rank(self, j):
        return len(self.fibres(j))

    def imbalance(self, j):
        """Full ordered pair shell including diagonal, exact Haar contrast."""
        if not 1 <= j <= self.depth:
            raise ValueError("noninitial paid aperture")
        p = dict(self.probabilities(j))
        q = 2**(j-1)
        # iterate occupied parent classes, not the entire empty address space
        parents = {r % q for r in p}
        return q*sum((p.get(r,0)-p.get(r+q,0))**2 for r in parents)

    def bonds(self):
        """One minimal bond dimension per prefix/history bipartition."""
        return tuple(self.rank(j) for j in range(self.depth+1))

    def transitions(self, j):
        """Sparse squared amplitudes of prefix tensor T_j (r,b,r',p).
        The square root is nonnegative; each row is normalized.  Empty
        prefixes have no virtual leg.  No phase is inferred from occupancy.
        """
        if not 1 <= j <= self.depth:
            raise ValueError("noninitial paid aperture")
        q = 2**(j-1)
        prev = {r:len(v) for r,v in self.fibres(j-1)}
        return tuple((r%q, r//q, r, F(len(v),prev[r%q]))
                     for r,v in self.fibres(j))

    def leaf_tensor(self):
        return tuple((w,a,F(1,len(v))) for w,v in self.fibres(self.depth)
                     for a in v)

    def path_probability(self, mark):
        i = self.marks.index(mark)
        w = self.words[i]
        factors = [dict((r,p) for _,_,r,p in self.transitions(j))[w%2**j]
                   for j in range(1,self.depth+1)]
        factors.append(dict(((r,a),p) for r,a,p in self.leaf_tensor())[w,mark])
        return prod(factors, start=F(1))

    def cuts(self):
        """All marked non-diagonal cuts; depth+1 means terminal alias."""
        return tuple((a,b, next((j for j in range(1,self.depth+1)
                                  if w%2**j != v%2**j),self.depth+1))
                     for (a,w),(b,v) in combinations(zip(self.marks,self.words),2))


def restore_fibres(marks, cuts, depth):
    """Recover nested equivalence relations from a COMPLETE marked cut tape.
    Reject missing/duplicate pairs and failure of transitivity.
    The output deliberately omits absolute residue labels.
    """
    marks=tuple(marks); cuts=tuple(cuts)
    if type(depth) is not int or depth<0 or not marks or len(set(marks))!=len(marks):
        raise ValueError("invalid marks or depth")
    paid={}
    for a,b,c in cuts:
        key=frozenset((a,b))
        if len(key)!=2 or a not in marks or b not in marks or key in paid or type(c) is not int or not 1<=c<=depth+1:
            raise ValueError("invalid pair cut")
        paid[key]=c
    if len(paid)!=len(marks)*(len(marks)-1)//2:
        raise ValueError("incomplete comparison tape")
    out=[]
    for j in range(depth+1):
        def same(a,b):
            return a==b or paid[frozenset((a,b))]>j
        blocks=[]; unused=set(marks)
        for a in marks:
            if a not in unused:continue
            v=tuple(b for b in marks if same(a,b))
            if not set(v)<=unused or not all(same(b,c) for b,c in combinations(v,2)):
                raise ValueError("non-equivalence cut tape")
            blocks.append(v);unused.difference_update(v)
        out.append(tuple(blocks))
    return tuple(out)


@dataclass(frozen=True)
class EntropicAtlas:
    cells: tuple
    L: int
    M: int
    H: int
    full: tuple      # complete ordered comparison q*purity
    debt: tuple      # exact diagonal plus short-pair charge at each cut
    long: tuple
    imbalance: tuple

    @property
    def variation(self):
        return sum(self.long[:-1], F(0))

    @property
    def debt_total(self):
        return sum(self.debt[:-1], F(0))

    @property
    def full_variation(self):
        return sum(self.full[:-1], F(0))

    @property
    def weighted_imbalance(self):
        d=len(self.full)-1
        return sum(((d-j)*z for j,z in enumerate(self.imbalance,1)),F(0))

    @property
    def signed_shells(self):
        return tuple(b-a for a,b in zip(self.long,self.long[1:]))


def entropic_atlas(labels, L, M, H, *, start=0):
    labels=tuple(labels);B=len(labels)
    if (any(type(n) is not int for n in (L,M,H,start)) or not B or L<1 or B%L
            or M<2 or M&(M-1) or not 0<=H<L or start<0):
        raise ValueError("complete bounded chronological atlas required")
    d=M.bit_length()-1
    cells=tuple(MarkedBridge(tuple(range(start+i,start+i+L)),labels[i:i+L],d)
                for i in range(0,B,L))
    # Include actual short pairs and diagonal; exact independently enumerated
    # excluded population, NOT a bound substituted for the debt.
    norm=F(1,B*L)
    full=tuple(sum((c.normalized_charge(j) for c in cells),F(0))/len(cells)
               for j in range(d+1))
    debt=tuple(norm*2**j*sum(B0==B1 for c in cells
               for i,w in enumerate(c.words)
               for k in range(max(0,i-H),min(L,i+H+1))
               for B0,B1 in [(w%2**j,c.words[k]%2**j)])
               for j in range(d+1))
    long=tuple(a-b for a,b in zip(full,debt))
    imbalance=tuple(sum((c.imbalance(j) for c in cells),F(0))/len(cells)
                    for j in range(1,d+1))
    assert imbalance==tuple(b-a for a,b in zip(full,full[1:]))
    assert all(0<=b<=a and b<=F(2**j*(2*H+1),L)
               for j,(a,b) in enumerate(zip(full,debt)))
    out=EntropicAtlas(cells,L,M,H,full,debt,long,imbalance)
    assert out.variation==out.full_variation-out.debt_total
    assert out.variation==d+out.weighted_imbalance-out.debt_total
    assert out.long[-1]==1+sum(out.imbalance,F(0))-out.debt[-1]
    assert out.debt_total<=F((M-1)*(2*H+1),L)
    return out


def lag_counts(words, depth, H=0):
    """Independent all-lag equality histogram, including terminal aliases."""
    a=tuple(words)
    return tuple(tuple(sum((a[i]-a[i+l])%2**j==0
                      for i in range(len(a)-l))
                      for l in range(H+1,len(a))) for j in range(depth+1))


def mc_pure(vector):
    """Exact maximally-correlated state from rational Gaussian amplitudes.
    vector[(r)] = (real,imag); returns Hermitian C with state sum C_rs|rr><ss|.
    This is a preparation rule, not a positivity claim about arbitrary data.
    """
    v=tuple((F(a),F(b)) for a,b in vector)
    if not v or sum(a*a+b*b for a,b in v)!=1:
        raise ValueError("normalized coherent preparation required")
    return tuple(tuple((a*c+b*d,b*c-a*d) for c,d in v) for a,b in v)


def mc_uniform(k, *, phases=None, dephased=False):
    """Uniform Schmidt spectrum; phases are exact fourth roots of unity."""
    if type(k) is not int or k<1:raise ValueError("positive dimension")
    phases=(0,)*k if phases is None else tuple(phases)
    if len(phases)!=k or any(p not in (0,1,2,3) for p in phases):
        raise ValueError("fourth-root phases require declared basis")
    units=((1,0),(0,1),(-1,0),(0,-1))
    return tuple(tuple((F(0),F(0)) if dephased and r!=s else
                       tuple(F(t,k) for t in units[(phases[r]-phases[s])%4])
                       for s in range(k)) for r in range(k))


def mc_diagnostics(C):
    """For a *prepared* MC state: exact sector populations, Fourier
    equal/conjugate-outcome probability, two quadrature visibilities and
    partial-transpose negative-block determinants. Not a general PSD check.
    """
    k=len(C)
    if not k or any(len(row)!=k for row in C):
        raise ValueError("square prepared MC matrix required")
    p=tuple(C[r][r][0] for r in range(k))
    if sum(p)!=1 or any(x<0 for x in p) or any(C[r][r][1]!=0 for r in range(k)):
        raise ValueError("invalid diagonal")
    vis=[]
    for r,s in combinations(range(k),2):
        a,b=C[r][s]
        if C[s][r]!=(a,-b) or a*a+b*b>p[r]*p[s]:
            raise ValueError("invalid coherence block")
        # X=|rr><ss|+h.c.; Y=i|rr><ss|+h.c. in declared orientation.
        vis.append((r,s,2*a,2*b,-(a*a+b*b)))
    equal=F(sum(C[r][s][0] for r in range(k) for s in range(k)),k)
    if not 0<=equal<=1:raise ValueError("invalid Fourier readout")
    return dict(populations=p,purity=sum(x*x for x in p),fourier_equal=equal,
                quadratures=tuple(vis),entangled=any(v[-1]<0 for v in vis))


def vp(x,p):
    if type(x) is not int or p not in (2,3):raise ValueError("signed integer / prime")
    if not x:return None
    x=abs(x);n=0
    while x%p==0:x//=p;n+=1
    return n


def pair_rank(x,y,modulus):
    if any(type(v) is not int for v in (x,y,modulus)) or modulus<=0:
        raise ValueError("integer operands and positive modulus")
    return 1+int((x-y)%modulus!=0)


def pair_profile(x,y,p,cap):
    if type(cap) is not int or cap<0 or p not in (2,3):raise ValueError("paid cap")
    return tuple(pair_rank(x,y,p**j) for j in range(1,cap+1))


def joint_pair_rank(x,y,b,t):
    if any(type(v) is not int or v<0 for v in (b,t)):
        raise ValueError("nonnegative paid depths")
    return pair_rank(x,y,2**b*3**t)


def signed_crt_lift(r2,r3,b,t,bound):
    """Unique signed integer when a separately paid height bound allows it.
    Rejects underpaid or inconsistent residues; never turns censored rank
    one into a merger merely by declaring a larger modulus.
    """
    if any(type(v) is not int or v<0 for v in (r2,r3,b,t,bound)):
        raise ValueError("natural residues, depths and independent height bound")
    q2,q3=2**b,3**t;Q=q2*q3
    if r2>=q2 or r3>=q3 or Q<=2*bound:
        raise ValueError("unpaid CRT uniqueness or invalid residues")
    w=(r2+q2*((r3-r2)*pow(q2,-1,q3)%q3))%Q if q3>1 else r2
    if w>Q//2:w-=Q
    if abs(w)>bound:raise ValueError("residues inconsistent with the bound")
    return w


def odd_arrow(x):
    if type(x) is not int or x<1 or x%2!=1:raise ValueError("positive odd")
    a=vp(3*x+1,2)
    return a,(3*x+1)//2**a


def lag_one(source, turns):
    """Literal independent PP-coordinate reference. Entire chronological
    rank, both affine carries and each transverse impulse retained.
    Stop *comparison* at true merger, not at a finite rank-one report.
    The source chronology is retained through the requested cap.
    """
    if type(turns) is not int or turns<0:raise ValueError("finite turn cap")
    odd_arrow(source)
    states=[source];frames=[(0,source,1,1,0,0)];letters=[]
    P=H=1;C=B=0
    for i in range(turns+1):
        a,y=odd_arrow(states[-1]);letters.append(a)
        C=3*C+P;B=3*B+P*(2-2**(a-1));P*=2**a;H*=3
        assert P*y==H*source+C
        assert P*((y-1)//2)==H*((source-1)//2)+B
        states.append(y);frames.append((i+1,y,P,H,C,B))
    edges=[];stopped=None;A=D=J=rank=0;Q=F(1)
    # Rebase the second presentation independently, including C and B.
    right=[(0,states[1],1,1,0,0)]
    anchor=frames[1];Pr=Hr=1;Cr=Br=0
    for i in range(turns):
        a=letters[i+1]
        Cr=3*Cr+Pr;Br=3*Br+Pr*(2-2**(a-1));Pr*=2**a;Hr*=3
        absolute=frames[i+2]
        assert (absolute[2],absolute[3],absolute[4],absolute[5])==(
            anchor[2]*Pr,anchor[3]*Hr,Hr*anchor[4]+anchor[2]*Cr,
            Hr*anchor[5]+anchor[2]*Br)
        right.append((i+1,states[i+2],Pr,Hr,Cr,Br))
    if source==states[1]:stopped=0
    for i in range(turns):
        if stopped is not None:break
        x,y,X,Y=states[i:i+2]+states[i+1:i+3]
        a,b=letters[i:i+2];c=min(a,b);delta=x-y;out=X-Y
        K=(2**b-2**c)*Y-(2**a-2**c)*X
        assert 2**c*out==3*delta+K
        u,v=vp(delta,2),vp(delta,3);U,V=vp(out,2),vp(out,3)
        R=F(3*delta+K,3*delta)
        if out==0:
            assert R==0
            edges.append((i,x,y,X,Y,a,b,K,delta,out,u,v,U,V,None,None,R))
            stopped=i+1;break
        r=0 if a==b else U;t=v+1-V
        assert U==u-c+r and V==v+1-t
        assert vp(R.numerator,2)-vp(R.denominator,2)==r
        assert vp(R.numerator,3)-vp(R.denominator,3)==-t
        assert sum(s==1 for s in pair_profile(X,Y,2,U+1))==U
        assert sum(s==1 for s in pair_profile(X,Y,3,V+1))==V
        edges.append((i,x,y,X,Y,a,b,K,delta,out,u,v,U,V,r,t,R))
        A+=r;D+=t;J+=max(a-b,0);rank+=c;Q*=R
    live=[e for e in edges if e[9]]
    N=len(live)
    if source!=states[1]:
        u0=vp(states[0]-states[1],2)
        uN=vp(states[N]-states[N+1],2)
        assert A+J+u0-uN==sum(letters[:N])
        assert A>=N-u0+uN
        assert F(states[N]-states[N+1],states[0]-states[1])==F(3**N,2**rank)*Q
    # The signed Gamma lanes are derived separately from both prefix tapes.
    Cdiff=tuple(l[4]-r[4] for l,r in zip(frames,right))
    Bdiff=tuple(l[5]-r[5] for l,r in zip(frames,right))
    Ci=tuple([Cdiff[0]]+[b-3*a for a,b in zip(Cdiff,Cdiff[1:])])
    Bi=tuple([Bdiff[0]]+[b-3*a for a,b in zip(Bdiff,Bdiff[1:])])
    for values,impulses in ((Cdiff,Ci),(Bdiff,Bi)):
        acc=0
        for v,z in zip(values,impulses):
            acc=3*acc+z
            assert acc==v
    return dict(source=source,states=tuple(states),letters=tuple(letters),
                mark_addresses=tuple(nat_address((1,source,n)) for n in range(len(states))),
                C_delta=Cdiff,B_delta=Bdiff,C_impulse_delta=Ci,B_impulse_delta=Bi,
                frames=tuple(frames),right_frames=tuple(right),edges=tuple(edges),
                stopped=stopped,recharge=A,signed_loss=D,downward=J,
                correction=Q,nonmerge=N)


def silent_parameter(R):
    """Independent bounded-lift replay of RH-04; no huge seed necessary."""
    if type(R) is not int or R<1:raise ValueError("positive recharge")
    target=2**(R+4)-7;e=0
    for k in range(4,R+6):
        if pow(3,e,2**k)!=target%2**k:e+=2**(k-3)
        assert pow(3,e,2**k)==target%2**k
    L=e-2;period=2**(R+3)
    while L<4:L+=period
    return L
