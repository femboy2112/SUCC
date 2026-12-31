"""Marked Gamma character births and finite dynamical horizon channels.

Quantum statements refer to declared coherent registers and gates. The
original-zero source authenticates the affine maps, not a physical state
or a stochastic ensemble. All raw source coordinates remain on the N rail.
"""
from collections import Counter
from dataclasses import dataclass
from fractions import Fraction as F
from itertools import product, combinations
from math import gcd

from observational_succ.talisman_chronological import verify_tower
from observational_succ.talisman_transcendence import conductor_tower
from observational_succ.talisman_origin_rigidity import raw_word, quotient_step
from observational_succ.talisman_entanglement import nat_address, decode_address, vp, lag_one
from observational_succ.talisman_perfect_bridge import (
    eisenstein_deck, affine_ports, recover, pad_statistics, phase_exponent, Deck)
from observational_succ.talisman_riemann_zappa import frame_current

def first_raw_birth(k):
    """First 3^k in the UNSCALED original-zero conductor (not TL paid tick)."""
    if type(k) is not int or k<0:raise ValueError("natural depth")
    if k==0:return 0
    q=3**k
    return (q+7)//8 if k%2==0 else (2*q+2)//8

def ternary_component(D,numerator):
    """CRT projection of the torsion rational numerator, not divide raw D mod 3."""
    if type(D) is not int or D<1 or D%2==0 or type(numerator) is not int:
        raise ValueError("odd integral conductor and numerator")
    q=3**vp(D,3);u=D//q
    return q,(numerator*pow(u,-1,q))%q if q>1 else 0

@dataclass(frozen=True)
class Birth:
    start:int
    end:int
    q:int
    Q:int
    h:int
    shift:int
    raw_force:F
    full_shift:int
    left:object
    right:object
    source_mark:int

    @property
    def ratio(self):return self.Q//self.q
    def forward(self,a):
        if type(a) is not int or not 0<=a<self.q:raise ValueError("paid primal label")
        return (self.ratio*self.h*a+self.shift)%self.Q
    def parent(self,j):
        if type(j) is not int or not 0<=j<self.Q:raise ValueError("paid character")
        return self.h*j%self.q
    def children(self,k):
        if type(k) is not int or not 0<=k<self.q:raise ValueError("paid early character")
        r=(k*pow(self.h,-1,self.q))%self.q if self.q>1 else 0
        return tuple(r+l*self.q for l in range(self.ratio))
    def phase(self,j):
        self.parent(j)
        return F(self.shift*j,self.Q)%1
    def split(self,j):
        k=self.parent(j)
        r=self.children(k)[0]
        return k,(j-r)//self.q
    def join(self,k,l):
        if type(l) is not int or not 0<=l<self.ratio:raise ValueError("paid birth label")
        return self.children(k)[l]

def birth(tower,start,end,*,_verified=False):
    """Authentic affine Gamma restriction to 3-primary torsion characters.
    Compute each source increment from the actual tape, not endpoints.
    """
    if not _verified:verify_tower(tower)
    if any(type(z) is not int for z in (start,end)) or not 0<=start<=end<len(tower):
        raise ValueError("paid clocks")
    a,b=tower[start],tower[end];h0=16**(end-start)
    F0=F(0)
    for r in tower[start+1:end+1]:F0=16*F0+r.force
    n=b.D*F0
    if n.denominator!=1 or F(b.scaled,b.D)!=h0*F(a.scaled,a.D)+F0:raise ValueError("unpaid force")
    q,x=ternary_component(a.D,a.scaled);Q,y=ternary_component(b.D,b.scaled)
    _,s=ternary_component(b.D,int(n))
    B=Birth(start,end,q,Q,h0%Q,s,F0,int(n),a,b,nat_address((3,0,start,end)))
    assert B.forward(x)==y
    return B

def exact_fourier_coefficient(B,k,j):
    """Exact Fourier-conjugated coefficient, as (squared magnitude, phase).
    Sum primitive characters by residue counts; independent direct formula
    via the geometric-series cancellation on the early cyclic group.
    """
    if not 0<=k<B.q or not 0<=j<B.Q:raise ValueError("character outside group")
    # F_Q V F_q^*: sum exp(2pi i a*(h*j-k)/q) * exp(2pi i shift*j/Q)
    delta=(B.h*j-k)%B.q
    residues=Counter((a*delta)%B.q for a in range(B.q))
    # For a nonzero delta the subgroup sum vanishes. Validate uniform orbit.
    if delta:
        g=gcd(delta,B.q)
        assert residues==Counter({i:g for i in range(0,B.q,g)})
        return F(0),F(0)
    assert residues==Counter({0:B.q})
    return F(1,B.ratio),B.phase(j)

def birth_pad(ell,tower=None):
    """Complete two-stage Gamma character fiber gives the Smith pad.
    Canonical trivialization of cyclic fibers uses mixed radix, NOT a
    product-group isomorphism. Known phases may be inverted coherently.
    """
    d=eisenstein_deck(ell);m=ell//2
    cuts=(0,first_raw_birth(m),first_raw_birth(ell))
    if tower is None:tower=conductor_tower(cuts[-1])
    verify_tower(tower)
    L=birth(tower,*cuts[:2],_verified=True);R=birth(tower,*cuts[1:],_verified=True)
    total=birth(tower,0,cuts[-1],_verified=True)
    if (L.q,L.Q,R.q,R.Q)!=(1,d.moduli[0],d.moduli[0],d.size):
        raise ValueError("incorrect first-birth schedule")
    rows=[]
    for j in range(R.Q):
        k,y=R.split(j);zero,x=L.split(k);assert zero==0
        assert (L.join(0,x),R.join(k,y))==(k,j)
        phase=(L.phase(k)+R.phase(j))%1
        assert total.phase(j)==phase
        rows.append(dict(mark=nat_address((4,0,ell,j)),character=j,intermediate=k,pad=(x,y),
                         phase=phase,probability=F(1,d.size)))
    assert {r["pad"] for r in rows}==set(d.elements())
    return dict(level=ell,deck=d,clocks=cuts,left=L,right=R,total=total,rows=tuple(rows),
                phase_gauge="inverse known character phase",source=tuple(tower[:cuts[-1]+1]))

def digit_add(P,a,b):
    """Cyclic addition transported to birth coordinates, with actual carry.
    Not ordinary componentwise addition in the product code group.
    """
    L,R=P["left"],P["right"];d=P["deck"]
    a=d.canonical(a);b=d.canonical(b)
    ja=R.join(L.join(0,a[0]),a[1]);jb=R.join(L.join(0,b[0]),b[1])
    z=(ja+jb)%R.Q;k,y=R.split(z);_,x=L.split(k)
    # integer winding AND section defect retained, including the h-dependent twist
    defect=(R.children(L.join(0,a[0]))[0]+R.children(L.join(0,b[0]))[0]-R.children(k)[0])//R.q
    assert y==(a[1]+b[1]+defect)%R.ratio
    return dict(output=(x,y),lift=ja+jb,winding=(ja+jb)//R.Q,section_carry=defect,
                operands=(ja,jb),character=z)

def prepared_perfect_rows(P,coefficient=0):
    """Produce perfect-tensor amplitude report from the paid character pad.
    Gauge away known source phases, then add the declared ESX phase.
    The logical register is external; no unknown secret is copied to N.
    """
    d=P["deck"];rows={}
    for s in d.elements():
        for row in P["rows"]:
            t=row["pad"];p=affine_ports(d,s,t)
            rows[p]=dict(basis_address=nat_address((7,0,P["level"],*s,*t)),
                         pad_mark=row["mark"],source_phase=row["phase"],
                         inverse_phase=(-row["phase"])%1,
                         exterior_phase=F(phase_exponent(d,s,t,coefficient),d.moduli[0]),
                         probability=F(1,d.size**2))
    return rows

def masked_branch(x,h,clock=0,origin=None):
    """Actual affine odd Collatz branch intervention on positive integer masks.
    x_h=x+2^(a+1)h remains in the fixed valuation class, unlike varying R.
    """
    if type(x) is not int or x<1 or x%2!=1 or type(h) is not int or h<0:
        raise ValueError("positive odd source and natural mask")
    a=vp(3*x+1,2);X=(3*x+1)//2**a
    z=x+2**(a+1)*h;Z=(3*z+1)//2**a
    assert vp(3*z+1,2)==a and Z==X+6*h
    origin=x if origin is None else origin
    return dict(mark=nat_address((5,origin,clock,h)),clock=clock,origin=origin,
                x=x,X=X,a=a,h=h,masked=z,output=Z,
                input_odd_coordinate=(z-1)//2,output_odd_coordinate=(Z-1)//2,
                C=1,B=2-2**(a-1),D=2**(a-1)-1)

def kernel_dilation(multiplier,p,depth):
    """Full finite arithmetic homomorphism for an integral p-local scalar.
    Reversible output and kernel label, exact group capacity, no erasure
    of unwrapped multiplication/winding. For d=0 the group is trivial.
    """
    z=F(multiplier)
    if p not in (2,3) or type(depth) is not int or depth<0 or not z or z.denominator%p==0:
        raise ValueError("nonzero integral p-local scalar")
    q=p**depth;a=z.numerator*pow(z.denominator,-1,q)%q if q>1 else 0
    g=gcd(a,q);m=q//g
    rows=[]
    for h in range(q):
        y=a*h%q;k=h//m
        j=(y//g)*pow(a//g,-1,m)%m if m>1 else 0
        assert j+k*m==h
        rows.append((h,y,k,z*h))
    assert len({(y,k) for _,y,k,_ in rows})==q
    return dict(p=p,depth=depth,order=q,image=m,kernel=g,scalar=z,rows=tuple(rows),
                image_purity=F(1,m),kernel_purity=F(1,g))

def correction_capacity(R,p,depth):
    """Relative lattice channel on the fixed *recorded* correction scalar.
    Expansion uses the inverse direction; not a claim on varied PP sources.
    """
    R=F(R)
    if not R:raise ValueError("true merger has no invertible correction")
    k=vp(R.numerator,p)-vp(R.denominator,p)
    T=kernel_dilation(R if k>=0 else 1/R,p,depth)
    return dict(valuation=k,direction=1 if k>=0 else -1,
                outgoing=max(k,0),incoming=max(-k,0),
                censored=abs(k)>depth,channel=T)

def entropy_transport(before,after,modulus,pairs_excluded=()):
    """Joint marked reports, a reversible controlled residence update,
    and exact complete collision currents plus marked excluded chronology.
    Shannon conditional entropies are expressed as exact log-integer weights.
    """
    if set(before)!=set(after) or not before or type(modulus) is not int or modulus<1:
        raise ValueError("complete common marked report domain")
    marks=tuple(before)
    if any(type(v) is not int or not 0<=v<modulus for v in (*before.values(),*after.values())):
        raise ValueError("report outside aperture")
    N=len(marks);A=Counter(before.values());B=Counter(after.values())
    J=Counter((before[m],after[m]) for m in marks)
    allpairs=tuple((a,b) for a in marks for b in marks if a!=b)
    excluded=set(pairs_excluded)
    if not excluded<=set(allpairs):raise ValueError("unpaid exclusion")
    current=frame_current(before,after,allpairs)
    e=sum(row[-1] for row in current if row[:2] in excluded)
    m=sum(row[-1]==1 for row in current);s=sum(row[-1]==-1 for row in current)
    PA=F(sum(v*v for v in A.values()),N*N);PB=F(sum(v*v for v in B.values()),N*N)
    PJ=F(sum(v*v for v in J.values()),N*N)
    assert PB-PA==F(m-s,N*N)
    assert PA-PJ==F(s,N*N) and PB-PJ==F(m,N*N)
    # Conditional H(B|A)=sum joint n/N log(A[a]/n), H(A|B) analog.
    # A coherent joint branch state retains the full old/new report.
    return dict(N=N,modulus=modulus,A=tuple(sorted(A.items())),B=tuple(sorted(B.items())),
                joint=tuple(sorted(J.items())),purities=(PA,PB,PJ),mergers=m,splits=s,
                complete_current=modulus*(PB-PA),excluded_current=F(modulus*e,N*N),
                remaining_current=F(modulus*(m-s-e),N*N),
                forward_conditional=tuple((F(n,N),F(A[a],n)) for (a,b),n in sorted(J.items())),
                reverse_conditional=tuple((F(n,N),F(B[b],n)) for (a,b),n in sorted(J.items())),
                update=tuple((m,before[m],after[m],(after[m]-before[m])%modulus) for m in marks),
                pairs=current,excluded=tuple(sorted(excluded)))

def native_report_step(atlas,*,completed=False,depth=None):
    """Same base marks n -> n+1, each full raw word and signed Gamma carry.
    Both reports are raw or both certified, never mixed. Use in-cell edges
    with separate complete/excluded pair counts; last mark of each cell is
    kept on boundary tape, not quietly assigned a successor outside cell.
    """
    h=atlas.real if completed else atlas.raw
    d=h.depth if depth is None else depth
    if type(d) is not int or not 0<=d<=h.depth:raise ValueError("unpaid depth")
    q=2**d;out=[]
    for base in range(0,h.B,h.L):
        W=atlas.words[base:base+h.L]
        labels=h.labels[base:base+h.L]
        clocks=[w.clock for w in W[:-1]]
        marks=[nat_address((0,0,n)) for n in clocks]
        old={m:v%q for m,v in zip(marks,labels[:-1])}
        new={m:v%q for m,v in zip(marks,labels[1:])}
        excl=tuple((m,z) for i,m in enumerate(marks) for j,z in enumerate(marks)
                   if i!=j and abs(i-j)<=h.H)
        t=entropy_transport(old,new,q,excl)
        carries=[]
        for i,(a,b) in enumerate(zip(W,W[1:])):
            force=atlas.tower[b.clock].force
            k=quotient_step(a,b,force)
            ca=atlas.completed[base+i]-a.quotient;cb=atlas.completed[base+i+1]-b.quotient
            completed_carry=k+cb-16*ca
            assert atlas.completed[base+i+1]-16*atlas.completed[base+i]==completed_carry
            carries.append(dict(mark=marks[i],left=a,right=b,force=force,carry=k,
                                seam=(ca,cb),completed_carry=completed_carry))
        out.append(dict(transport=t,carries=carries,boundary=W[-1],
                        boundary_completed=atlas.completed[base+h.L-1],chart="completed" if completed else "raw"))
    return tuple(out)


def refine_ports(ell,s0,t0,u,v):
    """One true ramified Smith refinement, with reversible mixed-radix carry.
    Returns (fine ports, coarse ports, high ports, carry) in canonical
    product coordinates. No splitting of the cyclic group is presumed.
    """
    if type(ell) is not int or ell<0:raise ValueError("natural level")
    D=eisenstein_deck(ell);E=eisenstein_deck(ell+1)
    s0=D.canonical(s0);t0=D.canonical(t0)
    k=next(i for i in range(2) if E.moduli[i]!=D.moduli[i]);q=D.moduli[k]
    if type(u) is not int or type(v) is not int or not 0<=u<3 or not 0<=v<3:
        raise ValueError("newborn trits")
    s=list(s0);t=list(t0);s[k]+=q*u;t[k]+=q*v
    low=affine_ports(D,s0,t0);fine=affine_ports(E,tuple(s),tuple(t))
    c1=(t0[k]+s0[k])//q;c2=(t0[k]+2*s0[k])//q
    high=(u,v,(v+u+c1)%3,(v+2*u+c2)%3)
    assert all(tuple(z[i]%D.moduli[i] for i in range(2))==w and z[k]//q==h
               for z,w,h in zip(fine,low,high))
    return fine,low,high,(c1,c2)


def layer_geometry(ell):
    """Exact carry-sector Schmidt spectrum for phase-free/gauge-fixed tensor.
    High support cosets are disjoint iff carry residues mod 3 differ.
    """
    D=eisenstein_deck(ell);E=eisenstein_deck(ell+1)
    counts=Counter();rows=[]
    for i,(s,t) in enumerate(product(D.elements(),repeat=2)):
        _,low,_,c=refine_ports(ell,s,t,0,0)
        key=tuple(z%3 for z in c);counts[key]+=1
        rows.append(dict(mark=nat_address((6,0,ell,i)),coarse=low,secret=s,pad=t,carry=c,sector=key))
    N=D.size**2
    k=next(i for i in range(2) if E.moduli[i]!=D.moduli[i]);q=D.moduli[k]
    # Closed carry-sector census (other Smith coordinate contributes equally).
    probs={(0,0):F((q+1)**2,4*q*q),(0,1):F(q*q-1,4*q*q),
           (1,1):F(q*q-1,4*q*q),(1,2):F((q-1)**2,4*q*q)}
    assert {c:F(n,N) for c,n in counts.items()}=={c:p for c,p in probs.items() if p}
    purity=F((q*q+1)**2,4*q**4)
    assert purity==F(sum(n*n for n in counts.values()),N*N)
    return dict(ell=ell,coarse_dimension=D.size,fine_dimension=E.size,rows=tuple(rows),
                sectors=tuple(sorted(counts.items())),spectrum=tuple(F(n,N) for _,n in sorted(counts.items())),
                purity=purity,rank=len(counts),refined_coordinate=k,coarse_radix=q,
                closed_spectrum=probs,
                area_increment_dimension=3)


def bipolar_volume(R,inert_depth,ramified_depth):
    """Eisenstein scalar correction, finite capped relative lattice volume.
    RAD signed thermal contrasts, translated to Bell capacity exponents.
    Branch correction is fixed, not a channel on varied Collatz sources.
    """
    if any(type(d) is not int or d<0 for d in (inert_depth,ramified_depth)):raise ValueError("paid depths")
    R=F(R)
    if not R:raise ValueError("true merger is separate")
    k=vp(R.numerator,2)-vp(R.denominator,2)
    l=2*(vp(R.numerator,3)-vp(R.denominator,3))
    return dict(inert_contrast=k,ramified_contrast=l,
                inert_kernel=4**min(abs(k),inert_depth),
                ramified_kernel=3**min(abs(l),ramified_depth),
                inert_direction=(k>0)-(k<0),ramified_direction=(l>0)-(l<0),
                inert_censored=abs(k)>inert_depth,ramified_censored=abs(l)>ramified_depth)
