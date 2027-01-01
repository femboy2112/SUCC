"""Finite arithmetic quantum-code bridge on declared paid odd decks.

This is a constructed coherent quantum-information model, not a physical
state preparation or a gravitational claim. Arithmetic marks and payload
are retained beside the quantum register (never cloned as unknown states).
"""
from collections import Counter, defaultdict
from dataclasses import dataclass
from fractions import Fraction as F
from itertools import combinations, product
from math import prod, lcm

from observational_succ.talisman_entanglement import nat_address


@dataclass(frozen=True)
class Deck:
    moduli: tuple
    def __post_init__(self):
        if not self.moduli or any(type(q) is not int or q<1 for q in self.moduli):
            raise ValueError("positive finite moduli")
    @property
    def size(self):return prod(self.moduli)
    @property
    def period(self):return lcm(*self.moduli)
    @property
    def odd(self):return all(q%2 for q in self.moduli)
    def elements(self):return tuple(product(*(range(q) for q in self.moduli)))
    def reduce(self,x):
        x=tuple(x)
        if len(x)!=len(self.moduli) or any(type(z) is not int for z in x):
            raise ValueError("integer lift with correct dimension")
        return tuple(z%q for z,q in zip(x,self.moduli))
    def canonical(self,x):
        x=tuple(x)
        if self.reduce(x)!=x:raise ValueError("noncanonical deck coordinate")
        return x
    def add(self,x,y):return self.reduce(tuple(a+b for a,b in zip(self.canonical(x),self.canonical(y))))
    def scale(self,n,x):
        if type(n) is not int:raise ValueError("integral multiplier")
        return self.reduce(tuple(n*z for z in self.canonical(x)))
    def sub(self,x,y):return self.add(x,self.scale(-1,y))
    def divide(self,n,x):
        x=self.canonical(x)
        try:return tuple(a*pow(n,-1,q)%q if q>1 else 0 for a,q in zip(x,self.moduli))
        except ValueError as e:raise ValueError("nonunit slope difference") from e
    def character(self,k,x):
        """Full dual phase IN TURNS, no approximate roots or exterior alias."""
        k=self.canonical(k);x=self.canonical(x)
        return sum((F(a*b,q) for a,b,q in zip(k,x,self.moduli)),F(0))%1


def eisenstein_deck(ell):
    """Smith chart for O/(1-omega)^ell O; x=a, y=a+b (coefficients)."""
    if type(ell) is not int or ell<0:raise ValueError("finite ramified level")
    return Deck((3**(ell//2),3**((ell+1)//2)))


def smith_lift(a,b):
    if any(type(x) is not int for x in (a,b)):raise ValueError("integral Eisenstein coefficients")
    return (a,a+b)


def chiral_lift(B,D):
    """I(B,D)=B*u+D*v in (1,omega), then Smith chart."""
    return smith_lift(B,B-D)


def exterior(deck,x,y):
    if len(deck.moduli)!=2 or deck.moduli[1]%deck.moduli[0]:
        raise ValueError("ramified Smith chart")
    a,b=deck.canonical(x);c,d=deck.canonical(y);q=deck.moduli[0]
    return (a*d-b*c)%q


def radical(deck):
    """Exact exterior radical; full additive characters resolve it."""
    q,Q=deck.moduli
    if Q%q:raise ValueError("ramified Smith chart")
    return tuple((0,k*q) for k in range(Q//q))


def exterior_weyl(deck,a,basis):
    """W(x,y)=zeta^(-xy) X^x Z^(-2y), on Z/q, phase exponent mod q.
    The extra odd ramified coordinate is NOT represented by this operator.
    """
    x,y=deck.canonical(a);q=deck.moduli[0]
    if type(basis) is not int or not 0<=basis<q or q%2==0:
        raise ValueError("odd exterior modulus and basis")
    return ((basis+x)%q,(-x*y-2*y*basis)%q)


def affine_ports(deck,s,t):
    """Reference s; three shares t,t+s,t+2s."""
    s=deck.canonical(s);t=deck.canonical(t)
    return (s,t,deck.add(t,s),deck.add(t,deck.scale(2,s)))


def invert_ports(deck,i,j,x,y):
    """Reconstruct the full pad/secret from two distinct ports.
    Port 0 is the reference; remaining slopes 0,1,2.
    Reject unavailable inverse rather than infer an erased distinction.
    """
    if any(type(z) is not int or not 0<=z<=3 for z in (i,j)) or i==j:
        raise ValueError("two distinct ports")
    x=deck.canonical(x);y=deck.canonical(y)
    if j<i:return invert_ports(deck,j,i,y,x)
    if i==0:s=x;t=deck.sub(y,deck.scale(j-1,s))
    else:
        s=deck.divide(j-i,deck.sub(y,x));t=deck.sub(x,deck.scale(i-1,s))
    if affine_ports(deck,s,t)[i]!=x or affine_ports(deck,s,t)[j]!=y:
        raise ValueError("inconsistent two-port report")
    return s,t


def phase_exponent(deck,s,t,coefficient=1):
    """Declared coherent phase, scalar bilinear or ESX wedge. Not inferred
    from collisions. Common root modulus is deck.moduli[0].
    """
    if type(coefficient) is not int:raise ValueError("signed integral phase lift")
    q=deck.moduli[0];s=deck.canonical(s);t=deck.canonical(t)
    z=s[0]*t[0] if len(deck.moduli)==1 else exterior(deck,t,s)
    return coefficient*z%q


def recover(deck,i,j,x,y,coefficient=0):
    """Local reversible decoder on two surviving shares, i,j in 1..3.
    Output logical secret and erased-port mask, with explicit inverse phase.
    """
    if not deck.odd or i not in (1,2,3) or j not in (1,2,3) or i==j:
        raise ValueError("odd deck and two distinct surviving shares")
    s,t=invert_ports(deck,i,j,x,y)
    k=6-i-j;z=affine_ports(deck,s,t)[k]
    return (s,z,(-phase_exponent(deck,s,t,coefficient))%deck.moduli[0])


def logical_push(deck,i,j,delta,character):
    """Uniform phase-free code: shift and dual character on two survivors.
    For an exterior-phased code conjugate by the explicit decoder instead.
    """
    if not deck.odd or i not in (1,2,3) or j not in (1,2,3) or i==j:
        raise ValueError("authorized odd-deck pair")
    k=6-i-j
    delta=deck.canonical(delta);character=deck.canonical(character)
    # Z phases on the two shares evaluate chi((u_j-u_i)/(j-i)).
    unit=deck.divide(j-i,character)
    return dict(omitted=k,shift_i=deck.scale(i-k,delta),shift_j=deck.scale(j-k,delta),
                char_i=deck.scale(-1,unit),char_j=unit)


def pad_statistics(deck,counts):
    """A separately declared empirical pad distribution, not a uniform
    quantum reference. Exact collision/leakage/Choi-purity diagnostics.
    """
    c={deck.canonical(k):v for k,v in counts.items()}
    if any(type(n) is not int or n<0 for n in c.values()) or sum(c.values())<=0:
        raise ValueError("nonempty nonnegative integral population")
    n=sum(c.values());d=deck.size;p={k:F(v,n) for k,v in c.items() if v}
    purity=sum(z*z for z in p.values())
    charge=d*purity
    # Choi reference/share marginal for a nonzero unit slope; total variation
    # equals the distance of p from the uniform pad.
    tv=sum(abs(p.get(k,0)-F(1,d)) for k in deck.elements())/2
    return dict(n=n,rank=len(p),purity=purity,charge=charge,chi_square=charge-1,
                trace_distance=tv,half_cut_purity=purity/d,half_cut_rank=d*len(p),
                fidelity_lower=1/charge,fidelity_upper=F(len(p),d))


def recovery_fidelity(deck,amplitudes,erased):
    """Exact canonical decoder entanglement fidelity for normalized rational
    nonnegative amplitude pads. For general positive radical amplitudes
    use the proved formula and rational lower bound in pad_statistics.
    """
    if not deck.odd or erased not in (1,2,3):raise ValueError("odd deck and erased share")
    a={deck.canonical(k):F(v) for k,v in amplitudes.items()}
    if any(x<0 for x in a.values()) or sum(x*x for x in a.values())!=1:
        raise ValueError("normalized nonnegative pad")
    return F(1) if erased==1 else sum(a.values())**2/deck.size


@dataclass(frozen=True)
class Tree:
    nodes: int
    edges: tuple  # (v,port,w,port)
    def __post_init__(self):
        if type(self.nodes) is not int or self.nodes<1 or len(self.edges)!=self.nodes-1:
            raise ValueError("finite tree")
        used=set();adj=[[] for _ in range(self.nodes)]
        for v,i,w,j in self.edges:
            if (any(type(a) is not int for a in (v,i,w,j)) or not 0<=v<self.nodes
                    or not 0<=w<self.nodes or v==w or not 0<=i<4 or not 0<=j<4
                    or (v,i) in used or (w,j) in used):
                raise ValueError("distinct declared tree ports")
            used.update(((v,i),(w,j)));adj[v].append(w);adj[w].append(v)
        seen={0};todo=[0]
        for v in todo:
            for w in adj[v]:
                if w not in seen:seen.add(w);todo.append(w)
        if len(seen)!=self.nodes:raise ValueError("disconnected/cyclic input")
    def adjacency(self):
        a=[[] for _ in range(self.nodes)]
        for v,i,w,j in self.edges:a[v].append((w,i,j));a[w].append((v,j,i))
        return a
    def boundary(self):
        used={(v,i) for v,i,w,j in self.edges}|{(w,j) for v,i,w,j in self.edges}
        return tuple((v,i) for v in range(self.nodes) for i in range(4) if (v,i) not in used)


def tree_cut(tree,region):
    """Exact tree DP. 0/1 sides of tensor vertices; boundary legs fixed."""
    region=frozenset(region);B=tree.boundary()
    if not region<=set(B):raise ValueError("unknown boundary leg")
    adj=tree.adjacency()
    def rec(v,parent):
        ch=[(w,rec(w,v)) for w,_,_ in adj[v] if w!=parent]
        out=[]
        for s in (0,1):
            cost=sum(s!=int(b in region) for b in B if b[0]==v)
            labels={v:s}
            for _,options in ch:
                c,h=min(((cc+int(ss!=s),hh) for ss,(cc,hh) in enumerate(options)),
                        key=lambda z:z[0])
                cost+=c;labels.update(h)
            out.append((cost,labels))
        return out
    cost,labels=min(rec(0,-1),key=lambda z:z[0])
    return cost,tuple(labels[i] for i in range(tree.nodes))


def cut_orientation(tree,region):
    """Construct isometric side maps via capacitated edge-to-head matching.
    Minimality of the cut gives Hall's bound; no arbitrary flow assumption.
    """
    region=set(region);cost,sides=tree_cut(tree,region);B=tree.boundary()
    counts=[0]*tree.nodes;internal=[]
    for v,i in B:
        if sides[v]!=int((v,i) in region):counts[v]+=1
    for v,i,w,j in tree.edges:
        if sides[v]!=sides[w]:counts[v]+=1;counts[w]+=1
        else:internal.append((v,i,w,j))
    if max(counts)>2:raise AssertionError("nonminimal vertex cut")
    slots=[(v,k) for v in range(tree.nodes) for k in range(2-counts[v])]
    match={}
    def augment(e,seen):
        v,i,w,j=internal[e]
        for slot in slots:
            if slot[0] not in (v,w) or slot in seen:continue
            seen.add(slot)
            if slot not in match or augment(match[slot],seen):
                match[slot]=e;return True
        return False
    for e in range(len(internal)):
        if not augment(e,set()):raise AssertionError("Hall orientation failed")
    heads={e:slot[0] for slot,e in match.items()}
    directions=[]
    for e,(v,i,w,j) in enumerate(internal):
        head=heads[e];counts[head]+=1;directions.append((w,v) if head==v else (v,w))
    assert all(c<=2 for c in counts)
    return dict(cut=cost,sides=sides,internal_directions=tuple(directions),inputs=tuple(counts))


def tree_marked_rows(deck,tree,coefficients=None,*,tag=2,origin=0):
    """Finite exact support of a phase-decorated tree of affine perfect
    tensors. Each internal bond is equality/Bell contraction. Return
    normalized-amplitude exponents; every root/child free input paid.
    """
    if not deck.odd:raise ValueError("odd-order deck needed for perfect tensor")
    coeff=(0,)*tree.nodes if coefficients is None else tuple(coefficients)
    if len(coeff)!=tree.nodes or any(type(c) is not int for c in coeff):
        raise ValueError("one declared integral phase per tensor")
    elems=deck.elements();adj=tree.adjacency();order=[(0,None,None,None)]
    for v,parent,_,_ in order:
        for w,i,j in adj[v]:
            if w!=parent:order.append((w,v,i,j))
    boundary=tree.boundary();rows={}
    for clock,free in enumerate(product(elems,repeat=tree.nodes+1)):
        st={};ports={};e=0
        for k,(v,parent,i,j) in enumerate(order):
            if parent is None:s,t=free[:2]
            else:
                target=ports[parent][i];f=free[k+1]
                if j==0:s,t=target,f
                else:s,t=f,deck.sub(target,deck.scale(j-1,f))
            st[v]=(s,t);ports[v]=affine_ports(deck,s,t)
            e+=phase_exponent(deck,s,t,coeff[v])
        row=tuple(ports[v][i] for v,i in boundary)
        if row in rows:raise AssertionError("tree lost a marked free coordinate")
        rows[row]=dict(mark=nat_address((tag,origin,clock)),source=(tag,origin,clock),
                       free=free,local=tuple(st[v] for v in range(tree.nodes)),
                       phase=e%deck.moduli[0])
    return rows


def tree_rows(deck,tree,coefficients=None):
    """Phase-only projection of the complete natural-address rail."""
    return {row:r["phase"] for row,r in tree_marked_rows(deck,tree,coefficients).items()}


def subgroup_rank(rows,region_indices):
    """For uniform zero-phase subgroup support. Rank is exact via local
    subgroup quotient; phases may change this formula in general.
    """
    I=frozenset(region_indices);S=len(rows)
    if S==0:raise ValueError("empty support")
    n=len(next(iter(rows)))
    if not I<=set(range(n)):raise ValueError("bad cut")
    A={tuple(x[i] for i in range(n) if i in I) for x in rows}
    B={tuple(x[i] for i in range(n) if i not in I) for x in rows}
    r=F(len(A)*len(B),S)
    if r.denominator!=1:raise ValueError("not a subgroup support")
    return r.numerator


def phase_purity(rows,region_indices,root):
    """Exact cyclotomic evaluation of Tr rho_A^2 for uniform support with
    phases zeta^e, root 3^m. Return rational if polynomial reduces to a
    constant, reject if nonrational rather than round.
    """
    if type(root) is not int or root<1:raise ValueError("3-power order")
    q=root
    while q>1 and q%3==0:q//=3
    if q!=1:raise ValueError("3-power phase order")
    n=len(next(iter(rows)));I=frozenset(region_indices)
    if not I<=set(range(n)):raise ValueError("invalid cut")
    # Pure state permits swapping sides; choose fewer retained legs.
    if len(I)>n-len(I):I=set(range(n))-I
    groups=defaultdict(list)
    for row,e in rows.items():
        a=tuple(x for i,x in enumerate(row) if i in I)
        b=tuple(x for i,x in enumerate(row) if i not in I)
        groups[b].append((a,e))
    rho=defaultdict(Counter)
    for v in groups.values():
        for a,e in v:
            for b,f in v:rho[a,b][(e-f)%root]+=1
    pol=[0]*root
    for c in rho.values():
        for e,m in c.items():
            for f,k in c.items():pol[(e-f)%root]+=m*k
    if root>1:
        d=root//3
        for i in range(d):
            pol[i]-=pol[i+2*d];pol[i+d]-=pol[i+2*d];pol[i+2*d]=0
    if any(pol[1:]):raise ValueError("nonrational exact cyclotomic purity")
    return F(pol[0],len(rows)**2)


def mark_deck(tag,origin,clock,a,b,ell):
    """Natural source address + exact signed coefficient lift and quotient.
    No quotient or provenance claim granted merely by this function.
    """
    d=eisenstein_deck(ell);raw=smith_lift(a,b)
    return dict(mark=nat_address((tag,origin,clock)),source=(tag,origin,clock),
                coefficients=(a,b),smith=raw,level=ell,residue=d.reduce(raw))


def entropy_one_tree(boundary, entropy_one, anchor):
    """Recover leaf-labeled tree topology from COMPLETE unit-cut splits.

    Orientation by a named anchor leaf makes the splits a laminar hierarchy.
    Only topology is recovered, not port order, tensor phase or dynamics.
    The caller must pay completeness of reports separately.
    """
    B=frozenset(boundary)
    if len(B)<4 or len(B)%2 or anchor not in B:raise ValueError("four-valent tree leaves")
    universe=B-{anchor};clusters=set()
    for region in entropy_one:
        R=frozenset(region)
        if not R or not R<B:raise ValueError("proper nonempty split")
        c=B-R if anchor in R else R
        clusters.add(c)
    if universe not in clusters or any(frozenset((b,)) not in clusters for b in universe):
        raise ValueError("missing leaf splits")
    if any(a&b and not (a<=b or b<=a) for a,b in combinations(clusters,2)):
        raise ValueError("incompatible tree splits")
    parents={}
    for c in clusters-{universe}:
        p=min((a for a in clusters if c<a),key=len)
        parents[c]=p
    for c in clusters:
        if len(c)>1 and sum(p==c for p in parents.values())!=3:
            raise ValueError("missing or non-four-valent internal split")
    return universe,parents


def decoded_bell_witness(deck,coeff=0,*,dephased=False,i=1,j=2):
    """Exact reference/logical Bell-projector overlap on the uniform Choi
    state after the local inverse phase and decoder. Classical comparison
    has identical populations, but no off-diagonal reference terms.
    """
    if not deck.odd:raise ValueError("odd group")
    groups=defaultdict(set)
    for s,t in product(deck.elements(),repeat=2):
        p=affine_ports(deck,s,t);z,w,e=recover(deck,i,j,p[i],p[j],coeff)
        assert z==s and (e+phase_exponent(deck,s,t,coeff))%deck.moduli[0]==0
        groups[w].add(s)
    d=deck.size
    return F(sum(len(g) if dephased else len(g)**2 for g in groups.values()),d**3)
