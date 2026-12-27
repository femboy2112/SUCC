"""Exact zero-momentum algebraic Fock Virasoro; no finite cutoff in operators."""
from fractions import Fraction as Q
from collections import Counter
from math import factorial

VAC=()
def ket(state=VAC):return {state:Q(1)}
def add(*vecs):
    out={}
    for v in vecs:
        for k,x in v.items():out[k]=out.get(k,0)+x
    return {k:x for k,x in out.items() if x}
def scale(v,c):return {k:c*x for k,x in v.items() if c*x}
def apply(op,v):
    return add(*(scale(op(k),x) for k,x in v.items()))
def comm(a,b,v):return add(apply(a,apply(b,v)),scale(apply(b,apply(a,v)),-1))
def anti(a,b,v):return add(apply(a,apply(b,v)),apply(b,apply(a,v)))

def norm(state):
    """Squared norm in unnormalized monomial basis; positive matter metric."""
    z=1
    for (_,n),k in Counter(state).items():z*=n**k*factorial(k)
    return z
def level(state):return sum(n for _,n in state)
def charge(state):return sum(1 if i%2==0 else -1 for i,_ in state)

def matter_mode(i,n,state,polar=False):
    """a_n^i. In polar coordinates annihilator is dual to opposite color."""
    if n==0:return {}
    if n<0:return ket(tuple(sorted(state+((i,-n),))))
    label=(i^1 if polar else i,n)
    multiplicity=state.count(label)
    if not multiplicity:return {}
    a=list(state);a.remove(label)
    return {tuple(a):Q(n*multiplicity)}

def matter_pair(i,j,a,b,state,polar=False):
    # Normal ordering: all negative modes to the left, no commutator term.
    if a>0 and b<0:i,j,a,b=j,i,b,a
    return apply(lambda s:matter_mode(i,a,s,polar),matter_mode(j,b,state,polar))

def matter_L(d,m,state,polar=False):
    if type(d) is not int or d<1 or (polar and d%2):raise ValueError("positive real rank, even in polar basis")
    if type(m) is not int or any(not(0<=i<d and n>0) for i,n in state):
        raise ValueError("matter domain")
    if m==0:return scale(ket(state),level(state))
    # Both creation terms have m<h<0; every surviving normal-ordered
    # annihilator must meet an occupied input mode, so all remaining h are
    # among these two finite index families. No hidden energy truncation.
    hs=set(range(m+1,0)) if m<0 else set()
    for _,n in state:hs.update((n,m-n))
    terms=[]
    for i in range(d):
        j=i^1 if polar else i
        for h in hs:
            if h and m-h:
                terms.append(matter_pair(i,j,m-h,h,state,polar))
    return scale(add(*terms),Q(1,2))

def matter_split(d,m,state):
    """Independent positive/negative-mode split in real coordinates."""
    if m==0:return scale(ket(state),level(state))
    out={};a=abs(m)
    if m>0:
        for i,n in set(state):
            if n>a:
                out=add(out,apply(lambda t:matter_mode(i,-(n-a),t),matter_mode(i,n,state)))
        for i in range(d):
            for j in range(1,a):
                out=add(out,scale(apply(lambda t:matter_mode(i,j,t),matter_mode(i,a-j,state)),Q(1,2)))
    else:
        for i,n in set(state):
            out=add(out,apply(lambda t:matter_mode(i,-(n+a),t),matter_mode(i,n,state)))
        for i in range(d):
            for j in range(1,a):
                out=add(out,scale(apply(lambda t:matter_mode(i,-j,t),matter_mode(i,-(a-j),state)),Q(1,2)))
    return out

def rhs(L,c,m,n,v):
    z=scale(apply(lambda k:L(m+n,k),v),m-n)
    if m+n==0:z=add(z,scale(v,Q(c*(m**3-m),12)))
    return z

def vir_residual(L,c,m,n,v):
    return add(comm(lambda k:L(m,k),lambda k:L(n,k),v),scale(rhs(L,c,m,n,v),-1))

# Integer-weight bc ghost system in the SL2-invariant algebraic vacuum.
# b_j creates iff j<=-lambda; c_j creates iff j<=lambda-1.
def creates(kind,j,lam):
    if kind not in ("b","c") or type(lam) is not int or lam<1:
        raise ValueError("integer ghost weights")
    return j<=(-lam if kind=="b" else lam-1)

def ghost_mode(kind,j,state,lam=2):
    label=(kind,j)
    if creates(kind,j,lam):
        if label in state:return {}
        sign=(-1)**sum(x<label for x in state)
        return {tuple(sorted(state+(label,))):Q(sign)}
    dual=("c" if kind=="b" else "b",-j)
    if dual not in state:return {}
    sign=(-1)**state.index(dual)
    a=list(state);a.remove(dual)
    return {tuple(a):Q(sign)}

def normal_bc(j,k,state,lam):
    if not creates("b",j,lam) and creates("c",k,lam):
        return scale(apply(lambda t:ghost_mode("c",k,t,lam),ghost_mode("b",j,state,lam)),-1)
    return apply(lambda t:ghost_mode("b",j,t,lam),ghost_mode("c",k,state,lam))

def ghost_level(state):return -sum(n for _,n in state)

def ghost_L(m,state,lam=2):
    if type(m) is not int or type(lam) is not int or lam<1 or any(not creates(k,n,lam) for k,n in state):
        raise ValueError("ghost domain")
    # Infinite sum is locally finite after normal ordering.
    ns=set(range(1-lam,-lam-m+1))
    for kind,j in state:ns.add(j if kind=="b" else -m-j)
    return add(*(scale(normal_bc(m+n,-n,state,lam),(lam-1)*m-n) for n in ns))

def ghost_charge(lam):
    if type(lam) is not int or lam<1:raise ValueError("integer ghost weight")
    return -2*(6*lam*lam-6*lam+1)

def ghost_vacuum_cocycle(lam,m):
    """Independent scalar finite normal-order sum for m>=1."""
    if type(m) is not int or m<1:raise ValueError("positive mode")
    return sum((-(lam-1)*m-n)*(lam*m-n) for n in range(1-lam,m-lam+1))

def total_L(p,m,state,lam=2):
    """Diagonal chiral matter+ghost algebra. Both summands even."""
    a,b=state
    z={(k,b):v for k,v in matter_L(2*p,m,a,True).items()}
    return add(z,{(a,k):v for k,v in ghost_L(m,b,lam).items()})

def tensor_matter(d_left,d_right,m,state,glue=True):
    """Left minus orientation-reversed right for glue; plus same index for sum."""
    a,b=state
    z={(k,b):v for k,v in matter_L(d_left,m,a).items()}
    if glue:return add(z,{(a,k):-v for k,v in matter_L(d_right,-m,b).items()})
    return add(z,{(a,k):v for k,v in matter_L(d_right,m,b).items()})

def basis_upto(d,N):
    """All finite matter monomials with grade <=N, each exactly once."""
    if min(d,N+1)<1:raise ValueError("positive d and nonnegative bound")
    labels=[(i,n) for n in range(1,N+1) for i in range(d)]
    def walk(start,budget):
        yield VAC
        for j in range(start,len(labels)):
            i,n=labels[j]
            if n<=budget:
                for tail in walk(j,budget-n):yield tuple(sorted(((i,n),)+tail))
    return tuple(walk(0,N))

def coeval(d,N):
    """Finite section of the formal diagonal coevaluation; not normalized."""
    return {(a,a):Q(1,norm(a)) for a in basis_upto(d,N)}

def seam_action(d,m,v):return apply(lambda a:tensor_matter(d,d,m,a),v)
