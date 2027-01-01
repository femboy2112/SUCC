"""Source-retaining finite certificates for the chronological augmentation subgroup."""
from dataclasses import dataclass
from math import comb
from fractions import Fraction as Q
from observational_succ.cucc import actual_step
from observational_succ.marked_affine import Affine23, MarkedPath, diagonal
from observational_succ.ascensio_observers import gamma, first_birth, masked_family

def idx(x):
    if type(x) is not int or x<1 or x%2!=1:
        raise ValueError("positive odd lift required")
    return (x-1)//2

@dataclass(frozen=True)
class Edge:
    x:int
    a:int
    y:int
    def __post_init__(self):
        idx(self.x); idx(self.y)
        if actual_step(self.x)!=(self.a,self.y):
            raise ValueError("not an actual forward edge")
    @classmethod
    def at(cls,x):
        a,y=actual_step(x)
        return cls(x,a,y)
    def pair(self,m):
        return idx(self.x)%m,idx(self.y)%m
    def lift(self,m,floor):
        """Preserve both residues and label; keep BOTH endpoints above floor."""
        if m<1 or floor<0:
            raise ValueError("positive modulus, nonnegative index floor")
        i,j=idx(self.x),idx(self.y)
        dx,dy=2**self.a*m,3*m
        t=max(0,(floor-i+dx-1)//dx,(floor-j+dy-1)//dy)
        return Edge(self.x+2*dx*t,self.a,self.y+2*dy*t)
    def jet(self,n,d):
        """Coefficient slots 0..n-1; Taylor coefficients (not derivatives) 1..d at 1."""
        i,j=idx(self.x),idx(self.y)
        return tuple(int(i==k)-int(j==k) for k in range(n))+tuple(
            comb(i,k)-comb(j,k) for k in range(1,d+1))
    def native(self,epoch=0):
        a=Affine23.word((self.a,))
        states=MarkedPath(diagonal(self.x,"spectral-rigidity",epoch),(self.a,)).replay()
        assert int(states[-1].arch)==self.y and 2**a.V*self.y==3**a.n*self.x+a.C
        return a

def hub_data(m):
    if type(m) is not int or m<1:
        raise ValueError("positive address modulus required")
    M=2*m
    B=M&-M
    b=B.bit_length()-1
    q=M//B
    h=(-pow(3,-1,B))%B
    return b,B,q,h

def hub_edge(m,r,a):
    """One actual lift of hub-to-hub edge F_a(r) on the odd q-factor."""
    b,B,q,h=hub_data(m)
    if a<b or not 0<=r<q:
        raise ValueError("bad hub edge")
    binary=2**(a+b)
    u=((2**a*h-1)*pow(3,-1,binary))%binary
    x=u+binary*((r-u)*pow(binary,-1,q)%q) if q>1 else u
    # u is odd and nonzero. CRT at source pays its exact binary valuation.
    e=Edge.at(x)
    assert e.a==a and x%B==e.y%B==h
    assert x%q==r and e.y%q==((3*r+1)*pow(2**a,-1,q))%q
    return e

def phase_edges(m,floor=0):
    """Explicit finite quotient spanning witness set; not a lifted root tree."""
    b,B,q,h=hub_data(m)
    result=[]
    for k in range(m):
        e=Edge.at(2*k+1)
        a=b+int((2**b*e.y-1)%3!=0)
        inv=Edge((2**a*e.y-1)//3,a,e.y)
        assert inv.x%B==h
        result.extend((e.lift(m,floor),inv.lift(m,floor)))
    for r in range(q):
        for a in (b,b+1):
            result.append(hub_edge(m,r,a).lift(m,floor))
    return tuple(result)

def quotient_tree(m,edges):
    """BFS certificate with explicit edge references and reversed-use signs."""
    adj=[[] for _ in range(m)]
    for n,e in enumerate(edges):
        i,j=e.pair(m)
        adj[i].append((j,n,1))
        adj[j].append((i,n,-1))
    parent={0:None}
    queue=[0]
    for i in queue:
        for j,n,sign in adj[i]:
            if j not in parent:
                parent[j]=(i,n,sign)
                queue.append(j)
    return parent

def sibling_pair(k,floor):
    """Difference of TWO actual edges, giving z^k-z^l with l>=floor."""
    e=Edge.at(2*k+1)
    x=e.x
    while idx(x)<floor:
        x=4*x+1
    later=Edge.at(x)
    assert later.y==e.y
    return e,later

def monomial_mod(k,g,p):
    """z^k in F_p[z]/g, monic g low-coefficient first; fast exact exponentiation."""
    d=len(g)-1
    if d==0:
        return ()
    def mul(a,b):
        r=[0]*(2*d-1)
        for i,x in enumerate(a):
            for j,y in enumerate(b):
                r[i+j]=(r[i+j]+x*y)%p
        for i in range(2*d-2,d-1,-1):
            c=r[i]%p
            for j in range(d):
                r[i-d+j]=(r[i-d+j]-c*g[j])%p
        return tuple(r[:d])
    one=(1,)+(0,)*(d-1)
    z=(0,1)+(0,)*(d-2) if d>1 else ((-g[0])%p,)
    out=one
    while k:
        if k%2:
            out=mul(out,z)
        z=mul(z,z)
        k//=2
    return out

def order_z(g,p,cap=100000):
    """Order of z in F_p[z]/g, g has nonzero constant; cap only for computation."""
    d=len(g)-1
    if d==0:
        return 1
    if g[0]%p==0:
        raise ValueError("z not a unit")
    v=[1]+[0]*(d-1)
    one=v[:]
    for j in range(1,cap+1):
        c=v[-1]
        v=[(-c*g[0])%p]+[(v[i-1]-c*g[i])%p for i in range(1,d)]
        if v==one:
            return j
    raise ValueError("finite order search cap exceeded")

def finite_polynomial_edges(g,p):
    """Witnesses for mixed nilpotent/cyclic F_p polynomial window.
    Input g monic and divisible by z-1. Returns (cycle order, floor, edges).
    """
    g=tuple(c%p for c in g)
    if g[-1]!=1 or sum(g)%p:
        raise ValueError("monic augmentation-compatible window required")
    e=next(i for i,c in enumerate(g) if c)
    m=order_z(g[e:],p)
    edges=list(phase_edges(m,e))
    for k in range(e):
        edges.extend(sibling_pair(k,e))
    return m,e,tuple(edges)

def rank_mod(rows,p):
    piv={}
    for raw in rows:
        row=list(x%p for x in raw)
        for i in range(len(row)):
            if not row[i]:
                continue
            if i in piv:
                c=row[i]
                row=[(a-c*b)%p for a,b in zip(row,piv[i])]
            else:
                c=pow(row[i],-1,p)
                piv[i]=[a*c%p for a in row]
                break
    return len(piv)

def polynomial_rank(g,p,edges):
    d=len(g)-1
    # Memoize exponentiation across witnesses, retaining the original exponents.
    cache={}
    def mono(k):
        if k not in cache:
            cache[k]=monomial_mod(k,g,p)
        return cache[k]
    return rank_mod((tuple(a-b for a,b in zip(mono(idx(e.x)),mono(idx(e.y)))) for e in edges),p)

def lattice_index(rows,d):
    """Index of integral row lattice in Z^d, or 0 if rank deficient.
    Only unimodular integer row operations (Euclidean elimination).
    """
    rows=[list(r) for r in rows if any(r)]
    i=0
    index=1
    for col in range(d):
        k=next((k for k in range(i,len(rows)) if rows[k][col]),None)
        if k is None:
            return 0
        rows[i],rows[k]=rows[k],rows[i]
        for k in range(i+1,len(rows)):
            while rows[k][col]:
                if rows[i][col]<0:
                    rows[i]=[-x for x in rows[i]]
                q,_=divmod(rows[k][col],rows[i][col])
                rows[k]=[a-q*b for a,b in zip(rows[k],rows[i])]
                if rows[k][col]:
                    rows[k],rows[i]=rows[i],rows[k]
        index*=abs(rows[i][col])
        i+=1
    return index

def affine_generators():
    """Native signed coordinates: T_a, D and translation commutator."""
    one,two=Affine23.word((1,)),Affine23.word((2,))
    D=one.inverse().then(two)
    G=one.then(D.inverse())
    # D G D^-1 G^-1 in function-composition order.
    comm=G.inverse().then(D.inverse()).then(G).then(D)
    translation=D.then(comm).then(D.inverse())
    assert (D.affine.slope,D.affine.offset)==(Q(1,2),0)
    assert (G.affine.slope,G.affine.offset)==(3,1)
    assert (comm.affine.slope,comm.affine.offset)==(1,Q(-1,2))
    assert (translation.affine.slope,translation.affine.offset)==(1,-1)
    return one,two,D,G,comm,translation

def native_receipt(edges):
    bank=((3,2),(7,1))
    epoch=max(first_birth(p,k) for p,k in bank)
    actions=tuple(e.native(epoch) for e in edges)
    lanes={
        "source":tuple(e.x for e in edges),
        "endpoint":tuple(e.y for e in edges),
        "valuation":tuple(a.V for a in actions),
        "carry":tuple(int(a.C) for a in actions),
        "edge_first_jet":tuple(e.jet(0,1)[0] for e in edges),
        "debt":tuple(13*a.n-8*a.V for a in actions),
    }
    for values in lanes.values():
        assert gamma(gamma(values,Q(3,2),16),Q(-3,2),16)==values
    # Actual source and an actual same-label lift alias in the admitted CRT bank.
    e=edges[0]
    lifted=e.lift(63,idx(e.x)+1)
    lanes={"left":e.x,"alias":lifted.x}
    family=masked_family(epoch,bank,lanes)
    phase_target={k:k[1]%63 for k,_ in family.rows}
    assert len(family.descend(phase_target))==1
    try:
        family.descend({k:k[1] for k,_ in family.rows})
    except ValueError:
        pass
    else:
        raise AssertionError("unwrapped source alias incorrectly admitted")
    return epoch

def word_occurrence(w,t=0):
    """Canonical seed-free finite word cylinder with full native carry."""
    w=tuple(w)
    if any(type(a) is not int or a<1 for a in w) or type(t) is not int or t<0:
        raise ValueError("positive valuation word and nonnegative lift required")
    A=Affine23.word(w)
    P,H,C=2**A.V,3**A.n,int(A.C)
    x=((P-C)*pow(H,-1,2*P))%(2*P)+2*P*t
    y=(H*x+C)//P
    assert P*y==H*x+C
    states=tuple(int(v.arch) for v in MarkedPath(diagonal(x,"word-cylinder",0),w).replay())
    assert states[-1]==y
    return x,y,states,A

def block_component(k):
    """Hostile non-Collatz model: two components with arbitrarily long blocks."""
    if k<16:
        return 0
    return (k.bit_length()-1)%2

def block_map(k):
    c=block_component(k)
    for j in range(k-1,-1,-1):
        if block_component(j)==c:
            return j
    return k

def coefficient_witness(k,N):
    """At most four actual edges, matching z^k-1 mod z^N; all lifts retained."""
    if k<0 or N<0:
        raise ValueError("nonnegative address and projection depth")
    e,h=sibling_pair(k,N)
    r,s=sibling_pair(0,N)
    return ((1,e),(-1,h),(-1,r),(1,s))

def boundary_coefficients(chain):
    coeff={}
    for sign,e in chain:
        for k,c in ((idx(e.x),sign),(idx(e.y),-sign)):
            coeff[k]=coeff.get(k,0)+c
    return {k:v for k,v in coeff.items() if v}
