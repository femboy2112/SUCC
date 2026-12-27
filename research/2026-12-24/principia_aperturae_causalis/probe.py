"""Exact native Gamma/deck aperture encoder and transcript-only decoder.

Carrier uses literal poles; decoder accepts only marked carries, kicks,
denominator bound, chronology and optional anchor winding residue.
No phase oracle is passed to the decoding functions.
"""
from fractions import Fraction as F
from math import lcm
from functools import lru_cache
import json

B = 16

@lru_cache(None)
def force(t):
    return F(4,8*t-7)-F(2,8*t-4)-F(1,8*t-3)-F(1,8*t-2)

def floor(x):
    return x.numerator//x.denominator

def ceil(x):
    return -floor(-x)

def residue(x,mod):
    x=F(x)
    if mod==1:
        return 0
    return x.numerator*pow(x.denominator,-1,mod)%mod

def radix_sum(n):
    return (B**n-1)//(B-1)

def delay_for(M):
    p,s=1,0
    while p<M:
        p*=B
        s+=1
    return s

def denominator_bound(J):
    # The last two odd factors are coprime; their product divides this LCM.
    return lcm(*(v for t in range(1,J+2)
                 for v in (8*t-7,8*t-3,2*t-1,4*t-1)))

def gamma_decode(M, kicks, winding):
    """Anchor fraction as a grid intersection, no actual gamma input."""
    assert len(kicks)==len(winding)
    A=F(0)
    for f,w in zip(kicks,winding):
        A=B*A+f+w
    H=B**len(winding)
    lower=max(0,ceil(M*A/H))
    upper=min(M,ceil(M*(A+1)/H))
    if upper-lower!=1:
        raise ValueError(("empty or ambiguous odd-anchor fibre",lower,upper))
    return F(lower,M)

def horizontal_word(x,gamma,L):
    """Encoder: native horizontal floor output and projected state."""
    out=[]
    for _ in range(L):
        y=B*x-gamma
        z=floor(y)
        out.append(z)
        x=y-z
    return out,x

def aggregate(z):
    Z=0
    for a in z:
        Z=B*Z+a
    return Z

def odd_at(gamma,n):
    M=gamma.denominator
    a=gamma.numerator
    if M==1:
        return F(0)
    return F(a*radix_sum(n)*pow(B**n,-1,M)%M,M)

def decode_grid_with_gamma(d,odd,gamma,z,R0=0,ell=0):
    assert 0<=ell<=d and 0<=R0<B**ell
    h=d-ell
    L=len(z)
    Q=B**L
    start=(aggregate(z)+gamma*radix_sum(L))/Q
    phi=(F(R0,B**d)+odd)%1
    # Unwrapped interval; endpoints differ by 1/Q.
    lo=ceil(B**h*(start-phi))
    hi=ceil(B**h*(start+F(1,Q)-phi))
    if hi-lo!=1:
        raise ValueError(("empty or ambiguous dyadic fibre",hi-lo))
    return (R0+B**ell*(lo%B**h))%B**d

def deck_residue(anchor,ell0,word):
    W=anchor
    for w in word:
        W=B*W+w
    L=ell0+len(word)
    return W%B**L,L

def low_port(W,L,gamma,P,d):
    if L<=P:
        return 0,0
    ell=min(d,L-P)
    scaled=(W+gamma)/B**P
    assert scaled.denominator%2==1
    R=residue(-scaled/(B-1),B**ell)
    return R,ell

def refine_anchor(j0,j,i,J,gamma,R,anchor,ell0,word):
    """Recover the anchor winding modulo b^(j0-i), never the raw deck."""
    assert len(word)==j-j0 and 0<=i<=j0 and J<=j and i<J
    P=j-J
    n=j-i
    target=residue(-(B-1)*B**P*R-gamma,B**n)
    A=aggregate(word)
    factor=B**(j-j0)
    assert (target-A)%factor==0
    ell=max(ell0,j0-i)
    new=(target-A)//factor%B**(j0-i)
    assert new%B**min(ell0,j0-i)==anchor%B**min(ell0,j0-i)
    return (new if j0-i>ell0 else anchor),ell

def phase_from_anchor(j0,j,i,gamma,anchor,ell0,word):
    assert 0<=i<j and len(word)==j-j0
    W,L=deck_residue(anchor,ell0,word)
    n=j-i
    if L<n:
        raise ValueError("winding precision insufficient for entire pair phase")
    return ((W+gamma)*F(radix_sum(n),B**n))%1

class Native:
    """Actual finite source. Encoder only; keep separate from decoder."""
    def __init__(self,k,N):
        self.m=B**k-1
        self.N=N
        self.cut=[]
        J=0
        def eligible(j,J):
            return self.m*F(B)**(j-J)*force(J+1)>=B-1
        for j in range(N+1):
            assert eligible(j,J)
            while eligible(j,J+1):
                J+=1
            self.cut.append(J)
        self.U=[F(0)]
        for t in range(1,J+1):
            self.U.append(B*self.U[-1]+force(t))
        self.V=[u+force(t+1)/(B-1) for t,u in enumerate(self.U)]
        self.om=[(B-1)*self.m*F(B)**(j-J)*self.V[J]
                 for j,J in enumerate(self.cut)]
        self.W=[floor(o) for o in self.om]
        self.gam=[o%1 for o in self.om]
        self.kicks,self.w,self.edges=[],[],[]
        for j in range(N):
            J=self.cut[j]
            e=self.cut[j+1]-J
            assert e in (0,1)
            G=(force(J+1)-force(J+2))/(B-1) if e else F(0)
            f=(B-1)*self.m*F(B)**(j-J)*G
            w=floor(B*self.gam[j]-f)
            assert self.om[j+1]==B*self.om[j]-f
            assert self.W[j+1]==B*self.W[j]+w
            assert self.gam[j+1]==B*self.gam[j]-f-w
            self.kicks.append(f)
            self.w.append(w)
            lanes=[F(c,B-1)*(F(1,8*J+a)-F(1,8*(J+1)+a)) if e else F(0)
                   for a,c in ((1,4),(4,-2),(5,-1),(6,-1))]
            assert sum(lanes)==G
            self.edges.append({"j":j,"J":J,"e":e,"G":str(G),
                               "signed_G_lanes":[str(v) for v in lanes],
                               "f":str(f),"w":w})
    def pair(self,i,j):
        J=self.cut[j]; n=j-i
        assert 0<=i<J<=j
        # Independent literal pair degree formula, then endpoint equivalence.
        p=self.m*(B**j-B**i)*self.V[J]/B**J
        assert p==self.om[j]*F(radix_sum(n),B**n)
        return p
    def true_R(self,i,j):
        J=self.cut[j]
        return residue(-self.m*self.V[J],B**(J-i))

def certify(k,j0,i,ell0,rows,delay=2):
    # Size probe from marked odd denominators alone.
    tmp=Native(k,j0)
    J0=tmp.cut[j0]
    M=denominator_bound(J0)
    s=delay_for(M)
    assert rows and min(rows)>=j0+s
    n=Native(k,max(rows))
    ga=gamma_decode(M,n.kicks[j0:j0+s],n.w[j0:j0+s])
    assert ga==n.gam[j0]
    out=[]
    a=n.W[j0]%B**ell0
    gj=ga
    for j in range(j0,max(rows)+1):
        if j in rows:
            J=n.cut[j]; P=j-J; d=J-i; length=j-i
            W,L=deck_residue(a,ell0,n.w[j0:j])
            assert gj==n.gam[j]
            assert W==n.W[j]%B**L
            assert L>P and d>0
            low,ell=low_port(W,L,gj,P,d)
            h=d-ell
            R=n.true_R(i,j)
            assert R%B**ell==low
            assert h==max(0,j0-i-ell0)
            p=n.pair(i,j); x=p%1
            odd=odd_at(gj,length)
            u=F(R,B**d)
            assert (u+odd)%1==x
            k0=floor(u+odd)
            t2=(B*u)%1; to=(B*odd)%1; k1=floor(t2+to)
            branch=floor(B*u)+floor(B*odd)+k1-B*k0
            phase=t2+to-k1
            assert (branch+phase)/B==x
            wrap=int(phase<gj)
            assert branch-wrap==floor(B*x-gj)
            delta=force(J+1)/((B-1)*B**J)
            source_degree=n.m*(B**j-B**i)
            completion_error=min(source_degree*delta,
                                 source_degree*delta*F(16,(B-1)*(8*J+1)))
            z,xend=horizontal_word(x,gj,h)
            decoded=decode_grid_with_gamma(d,odd,gj,z,low,ell)
            assert decoded==R
            # Full horizontal-only port from the prefix excluding fixed tail.
            hlen=max(0,length-delay)
            if hlen>=d:
                hz,_=horizontal_word(x,gj,d)
                assert decode_grid_with_gamma(d,odd,gj,hz)==R
            out.append({"j":j,"J":J,"P":P,"d":d,"L":L,"ell":ell,
                        "h":h,"gamma":str(gj),"odd":str(odd),
                        "raw_p":str(p),"raw_omega":str(n.om[j]),"raw_winding":str(n.W[j]),
                        "raw_integer_deck":floor(p),"crt_raw_winding":floor(p)-k0,
                        "crt_seam_k0":k0,"crt_seam_k1":k1,
                        "branch":branch,"successor_phase":str(phase),"wrap":wrap,
                        "source_delta":str(delta),"pair_completion_interval":[str(p-completion_error),str(p)],
                        "R":str(R),"low_R":str(low),
                        "anchor_winding_residue":str(a),"W_mod":str(W),
                        "deck_word":z,"post_prefix_phase":str(xend),
                        "horizontal_delay":delay,"horizontal_only_ready":hlen>=d})
        if j<max(rows):
            gj=B*gj-n.kicks[j]-n.w[j]
    return {"k":k,"j0":j0,"J0":J0,"i":i,"ell0":ell0,"M":str(M),
            "odd_anchor_wait":s,"anchor_gamma":str(ga),"rows":out,
            "vertical_kicks":[str(f) for f in n.kicks[j0:max(rows)]],
            "vertical_winding":n.w[j0:max(rows)],"marked_edges":n.edges[j0:max(rows)]}

def bootstrap(k,j0,ell0,extra):
    """One oldest-row horizontal word upgrades the vertical anchor forever."""
    pre=Native(k,j0)
    M=denominator_bound(pre.cut[j0])
    s=delay_for(M)
    j=j0+s
    n=Native(k,j+extra)
    assert n.cut[j]>0 and n.cut[j]<=j
    # If needed, delay until the low aperture exceeds the conductor factor.
    while j- j0+ell0<=j-n.cut[j]:
        j+=1
        assert j<=n.N
    ga=gamma_decode(M,n.kicks[j0:j0+s],n.w[j0:j0+s])
    gj=ga
    for t in range(j0,j):
        gj=B*gj-n.kicks[t]-n.w[t]
    a=n.W[j0]%B**ell0
    W,L=deck_residue(a,ell0,n.w[j0:j])
    d=n.cut[j]
    lo,ell=low_port(W,L,gj,j-d,d)
    h=d-ell
    z,_=horizontal_word(n.pair(0,j)%1,gj,h)
    R=decode_grid_with_gamma(d,odd_at(gj,j),gj,z,lo,ell)
    upgraded,ell1=refine_anchor(j0,j,0,d,gj,R,a,ell0,n.w[j0:j])
    assert ell1>=j0
    assert upgraded==n.W[j0]%B**ell1
    comparisons=0
    for t in range(j,n.N+1):
        true_g=n.gam[t]
        assert gj==true_g
        for i in range(t):
            x=phase_from_anchor(j0,t,i,gj,upgraded,ell1,n.w[j0:t])
            actual=(n.om[t]*F(radix_sum(t-i),B**(t-i)))%1
            assert x==actual
            comparisons+=1
        if t<n.N:
            gj=B*gj-n.kicks[t]-n.w[t]
    return {"k":k,"j0":j0,"acquisition_row":j,"initial_winding_digits":ell0,
            "horizontal_symbols":z,"upgraded_winding_digits":ell1,
            "upgraded_winding_residue":str(upgraded),"later_pair_checks":comparisons,
            "raw_anchor_deck_residual":"W_anchor = residue + 16^ell1 * K (unselected integer K)"}

def run():
    fixtures=[]
    for k,j0,i,ell0 in ((1,7,1,0),(2,9,2,1),(3,11,3,2)):
        t=Native(k,j0); s=delay_for(denominator_bound(t.cut[j0]))
        start=j0+s
        fixtures.append(certify(k,j0,i,ell0,[start,start+1,start+13,start+57],2))
    # Actual plateau spanning a known source hit. Delay P+1 at start:
    # for a fixed i, horizontal-only readiness is strictly changed by P.
    n=Native(1,140)
    plateau=[j for j in range(20,141) if n.cut[j]==n.cut[j-1]]
    assert plateau
    j=plateau[0]; i=1
    p=n.pair(i,j); J=n.cut[j]; P=j-J; d=J-i
    z,_=horizontal_word(p%1,n.gam[j],d)
    assert decode_grid_with_gamma(d,odd_at(n.gam[j],j-i),n.gam[j],z)==n.true_R(i,j)
    # Aggregation is valid for a coordinate decoder, not a prefix-history quotient.
    alias=[horizontal_word((F(v,16**3)+F(2,7))%1,F(10,13),2)[0] for v in (50,51)]
    assert alias==[[3,15],[4,-1]]
    assert aggregate(alias[0])==aggregate(alias[1])==63
    return {"scope":"exact finite arithmetic controls, not selected limit",
            "aggregate_history_alias":{"v":[50,51],"words":alias,"aggregate":63},
            "fixtures":fixtures,"one_time_bootstrap":[bootstrap(k,j0,ell0,8) for k,j0,ell0 in ((1,7,0),(2,9,1),(3,11,2))],
            "plateau":{"j":j,"J":J,"P_before":j-1-n.cut[j-1],
                        "P_after":P,"fixed_tail_delay":P,
                        "horizontal_symbols_before":j-1-i-P,
                        "depth_before":n.cut[j-1]-i,
                        "horizontal_symbols_after":j-i-P,"depth_after":d}}

if __name__=="__main__":
    print(json.dumps(run(),indent=2,sort_keys=True))
