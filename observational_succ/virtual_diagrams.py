"""Exact marked arithmetic Feynman rules and observer-frame Ward identities.

Finite directed affine contractions, NOT a Euclidean Wick or physical QFT claim.
The odd-conductor character calculation is always separate from binary legality.
See research/2026-12-27/principia_diagrammatum_virtualium.
"""
from __future__ import annotations

from dataclasses import dataclass
from fractions import Fraction as Q
from itertools import product
from math import gcd, lcm, prod

from .ascensio_observers import gamma
from .cucc import Context
from .klein_collatz import gamma_port, quadratic_sign, slope_triad
from .quartic_coercivity import Bank, paid_read


def _int(x, minimum=0):
    if type(x) is not int or x < minimum:
        raise ValueError("integer outside declared domain")


def _exact(x):
    if type(x) not in (int,Q):
        raise ValueError("exact rational required")
    return Q(x)


def _modulus(M):
    _int(M,3)
    if M%2==0:
        raise ValueError("odd conductor required")


def _mod(x,M):
    x=_exact(x)
    if gcd(x.denominator,M)!=1:
        raise ValueError("nonunit frame denominator at port")
    return x.numerator*pow(x.denominator,-1,M)%M


def _vint(x,p):
    if not x:
        raise ValueError("zero has infinite valuation")
    v=0
    while x%p==0:
        x//=p
        v+=1
    return v


def valuation(x,p):
    _int(p,2)
    x=_exact(x)
    return _vint(x.numerator,p)-_vint(x.denominator,p)


def unit_sign(x,p):
    """Quadratic sign of the normalized p-unit, including p-divisible values."""
    x=_exact(x)
    return quadratic_sign(_mod(x/Q(p)**valuation(x,p),p),p)


@dataclass(frozen=True)
class WordDiagram:
    word: tuple[int,...]

    def __post_init__(self):
        if type(self.word) is not tuple or any(type(a) is not int or a<1 for a in self.word):
            raise ValueError("ordered positive accelerated exponents required")

    @property
    def gains(self):
        return tuple(Q(3,2**a) for a in self.word)

    @property
    def sources(self):
        return tuple(Q(1,2**a) for a in self.word)

    @property
    def prefixes(self):
        A,B,C=1,1,0
        out=[(A,B,C)]
        for a in self.word:
            A,B,C=3*A,B<<a,3*C+B
            out.append((A,B,C))
        return tuple(out)

    @property
    def matrix(self):
        A,B,C=self.prefixes[-1]
        return A,C,0,B

    @property
    def binary_class(self):
        A,B,C=self.prefixes[-1]
        return (B-C)*pow(A,-1,2*B)%(2*B),2*B

    def then(self,other):
        if not isinstance(other,WordDiagram):
            raise ValueError("typed ordered diagram required")
        return WordDiagram(self.word+other.word)

    def bind(self,source):
        _int(source,1)
        if source%2!=1:
            raise ValueError("positive odd source required")
        x=source
        states=[x]
        for a in self.word:
            t=3*x+1
            if _vint(t,2)!=a:
                raise ValueError("illegal word on selected source")
            x=t>>a
            states.append(x)
        return Worldline(self,source,tuple(states))


@dataclass(frozen=True)
class Worldline:
    diagram: WordDiagram
    source:int
    states:tuple[int,...]

    def __post_init__(self):
        if not isinstance(self.diagram,WordDiagram):
            raise ValueError("marked diagram required")
        _int(self.source,1)
        if (type(self.states) is not tuple or len(self.states)!=len(self.diagram.word)+1 or
                self.states[0]!=self.source or any(type(x) is not int or x<1 or x%2!=1 for x in self.states)):
            raise ValueError("positive odd marked states required")
        for x,y,a in zip(self.states,self.states[1:],self.diagram.word):
            if 2**a*y!=3*x+1:
                raise ValueError("mutated state/valuation/carry")
        for y,(A,B,C) in zip(self.states,self.diagram.prefixes):
            if B*y!=A*self.source+C:
                raise ValueError("prefix carry mismatch")

    @property
    def altitudes(self):
        return tuple(Q(A*self.source,B) for A,B,C in self.diagram.prefixes)

    @property
    def carries(self):
        return tuple(C for A,B,C in self.diagram.prefixes)


def actual_worldline(x,n):
    _int(x,1)
    _int(n)
    if not x%2:
        raise ValueError("positive odd source required")
    source=x
    word=[]
    for _ in range(n):
        a=_vint(3*x+1,2)
        word.append(a)
        x=(3*x+1)>>a
    return WordDiagram(tuple(word)).bind(source)


@dataclass(frozen=True)
class Frame:
    """Translation of chart at EACH cut: u_i=x_i-c_i."""
    centers:tuple[Q,...]

    def __post_init__(self):
        if type(self.centers) is not tuple or not self.centers:
            raise ValueError("nonempty frame tape required")
        object.__setattr__(self,"centers",tuple(map(_exact,self.centers)))

    @classmethod
    def constant(cls,n,c):
        _int(n)
        return cls((_exact(c),)*(n+1))

    def validate(self,w):
        if len(self.centers)!=len(w.word)+1:
            raise ValueError("one origin per cut required")

    def forcing(self,w):
        self.validate(w)
        return tuple(b+g*c-d for b,g,c,d in zip(w.sources,w.gains,self.centers,self.centers[1:]))

    def coarse_marks(self,w):
        self.validate(w)
        return tuple((A,B,Q(C)+A*self.centers[0]-B*c)
                     for (A,B,C),c in zip(w.prefixes,self.centers))

    def translate(self,world):
        self.validate(world.diagram)
        return tuple(Q(x)-c for x,c in zip(world.states,self.centers))


@dataclass(frozen=True)
class MarkedSegment:
    """A cut of one validated literal tape in a declared occurrence context.

    A longer extension is not silently identified with the old complete tape.
    This conservative interface requires equal tape and boundary frame.
    """
    context:Context
    world:Worldline
    start:int
    stop:int
    frame:Frame

    def __post_init__(self):
        if not isinstance(self.context,Context) or not isinstance(self.world,Worldline):
            raise ValueError("native declared context and literal worldline required")
        _int(self.start)
        _int(self.stop)
        if not self.start<=self.stop<=len(self.world.diagram.word):
            raise ValueError("nonchronological segment")
        self.frame.validate(self.diagram)

    @property
    def diagram(self):
        return WordDiagram(self.world.diagram.word[self.start:self.stop])

    def then(self,later):
        if (not isinstance(later,MarkedSegment) or later.context!=self.context or
            later.world!=self.world or later.start!=self.stop or
            later.frame.centers[0]!=self.frame.centers[-1]):
            raise ValueError("incompatible marked source/occurrence/frame seam")
        return MarkedSegment(self.context,self.world,self.start,later.stop,
                             Frame(self.frame.centers+later.frame.centers[1:]))

    def evaluate(self):
        src,terms,end=diagram_terms(self.diagram,self.world.states[self.start],self.frame)
        if src+sum(terms)+end!=self.world.states[self.stop]:
            raise AssertionError("marked cut evaluation")
        return src,terms,end


def propagator(w,j,n):
    """Retarded gain from cut j to cut n, j<=n."""
    _int(j)
    _int(n)
    if not j<=n<=len(w.word):
        raise ValueError("unlawful chronology")
    return prod(w.gains[j:n],start=Q(1))


def diagram_terms(w,x,frame):
    """Full source line and all retarded insertions at the terminal cut."""
    frame.validate(w)
    n=len(w.word)
    source=(_exact(x)-frame.centers[0])*propagator(w,0,n)
    terms=tuple(b*propagator(w,i+1,n) for i,b in enumerate(frame.forcing(w)))
    return source,terms,frame.centers[-1]


def pulled_zero(w,frame):
    """Coarse output zero in the input OBSERVER coordinate, not a fixed point."""
    A,B,C=w.prefixes[-1]
    frame.validate(w)
    return (B*frame.centers[-1]-C)/A-frame.centers[0]


@dataclass(frozen=True)
class PoleRecord:
    cut:int
    ticks:int
    carry:int
    pole:Q
    displacement:Q
    binary_depth:int
    ternary_depth:int
    displacement_signs:tuple[int,...]
    endpoint_signs:tuple[int,...]
    relative_signs:tuple[int,...]
    good_prime_depths:tuple[int,...]


def pole_records(world):
    """Actual zero-origin, forward pullback poles at each nonempty prefix.

    This zero preimage is distinct from the inverse-rail exponent anchor theta.
    """
    out=[]
    x=world.source
    for n,((A,B,C),y) in enumerate(zip(world.diagram.prefixes,world.states)):
        if not n:
            continue
        p=-Q(C,A)
        d=x-p
        V=B.bit_length()-1
        if d!=Q(B*y,A) or valuation(d,2)!=V or valuation(d,3)!=-n:
            raise AssertionError("three-place displacement")
        if valuation(p,3)!=-n:
            raise AssertionError("ordered carry is a ternary unit")
        eps=tuple(unit_sign(d,l) for l in (5,7,11))
        sig=tuple(unit_sign(y,l) for l in (5,7,11))
        rel=tuple(a*b for a,b in zip(eps,sig))
        if rel!=slope_triad(V,n) or rel[1]!=rel[0]*rel[2]:
            raise AssertionError("seven relative-character seam")
        depths=tuple(valuation(y,l) for l in (5,7,11))
        if depths!=tuple(valuation(d,l) for l in (5,7,11)):
            raise AssertionError("good-prime valuation transport")
        if d*Q(3**n,2**V)!=y:
            raise AssertionError("restricted product formula")
        out.append(PoleRecord(n,V,C,p,d,V,-n,eps,sig,rel,depths))
    return tuple(out)


def frame_charges(world,frame):
    """Full rational current: ordinary carry plus exact boundary coboundary."""
    frame.validate(world.diagram)
    h=world.altitudes
    tilted=tuple((Q(y)-c)/z for y,c,z in zip(world.states,frame.centers,h))
    charges=tuple(b-a for a,b in zip(tilted,tilted[1:]))
    ordinary=tuple(1/(3*z) for z in h[:-1])
    boundary=tuple(c/z for c,z in zip(frame.centers,h))
    if charges!=tuple(a+b-d for a,b,d in zip(ordinary,boundary,boundary[1:])):
        raise AssertionError("frame-current Ward identity")
    return charges,ordinary,boundary


def localized_ward(world,frame,weights):
    """Finite summation-by-parts identity, including both end charges."""
    J,J0,b=frame_charges(world,frame)
    weights=tuple(map(_exact,weights))
    if len(J)!=len(weights):
        raise ValueError("one test function value per executed arrow")
    if not J:
        return Q(0),Q(0)
    lhs=sum((f*(x-y) for f,x,y in zip(weights,J,J0)),Q(0))
    rhs=weights[0]*b[0]-weights[-1]*b[-1]+sum(
        ((weights[i]-weights[i-1])*b[i] for i in range(1,len(J))),Q(0))
    if lhs!=rhs:
        raise AssertionError("localized Ward identity")
    return lhs,rhs


def legal_residue_tape(w,r,M):
    """Paid finite path, one binary digit BEYOND the consumed valuation.

    Initial modulus 2^(V+1)*M; each step spends a binary factors.
    A legal residue is a class, not an actual selected integer attestation.
    """
    _modulus(M)
    _,B,_=w.prefixes[-1]
    width=2*B*M
    _int(r)
    if r>=width or r%2!=1:
        raise ValueError("canonical odd initial paid residue required")
    out=[(r,width)]
    for a in w.word:
        z=3*r+1
        if z%(2**(a+1))!=2**a:
            raise ValueError("binary gate rejects word")
        width>>=a
        r=(z>>a)%width
        out.append((r,width))
    return tuple(out)


def sew_binary(w,r,M):
    """Unique initial paid residue with the full word and good-prime class r."""
    _modulus(M)
    _int(r)
    if r>=M:
        raise ValueError("canonical odd residue required")
    a,m=w.binary_class
    return (a+m*((r-a)*pow(m,-1,M)%M))%(m*M)


@dataclass(frozen=True)
class PhaseReceipt:
    modulus:int
    external:tuple[int,...]
    backward:tuple[int,...]
    source_phase:int
    vertex_phases:tuple[int,...]
    frame_phase:int
    exponent:int

    @property
    def turn(self):
        return Q(self.exponent,self.modulus)


def _external(w,external):
    if type(external) is not tuple or len(external)!=len(w.word)+1 or any(type(j) is not int for j in external):
        raise ValueError("integer probe insertion per actual cut required")


def character_rule(w,source,external,M,frame):
    """Exact finite Fourier elimination, including external frame transport."""
    _modulus(M)
    _external(w,external)
    frame.validate(w)
    n=len(w.word)
    g=tuple(_mod(x,M) for x in w.gains)
    b=tuple(_mod(x,M) for x in frame.forcing(w))
    centers=tuple(_mod(x,M) for x in frame.centers)
    ell=[0]*(n+1)
    ell[n]=external[n]%M
    for i in range(n-1,-1,-1):
        ell[i]=(external[i]+g[i]*ell[i+1])%M
    src=ell[0]*(_mod(source,M)-centers[0])%M
    v=tuple(ell[i+1]*b[i]%M for i in range(n))
    f=sum(j*c for j,c in zip(external,centers))%M
    return PhaseReceipt(M,external,tuple(ell),src,v,f,(src+sum(v)+f)%M)


def forward_character(w,source,external,M):
    """Independent literal odd-conductor delta-kernel contraction."""
    _modulus(M)
    _external(w,external)
    r=_mod(source,M)
    states=[r]
    for a in w.word:
        r=(3*r+1)*pow(2,-a,M)%M
        states.append(r)
    return sum(j*x for j,x in zip(external,states))%M,tuple(states)


def prime_fourier_histogram(w,source,external,p,frame):
    """Literal small finite Fourier sum reduced in Z[z]/(1+...+z^(p-1)).

    Restricted to prime 5/7/11 and <=2 arrows to keep the independent
    enumeration bounded. Gaussian or complex floating arithmetic not used.
    """
    if p not in (5,7,11) or len(w.word)>2:
        raise ValueError("small exact prime histogram only")
    _external(w,external)
    frame.validate(w)
    n=len(w.word)
    c=tuple(_mod(x,p) for x in frame.centers)
    g=tuple(_mod(x,p) for x in w.gains)
    b=tuple(_mod(x,p) for x in frame.forcing(w))
    u0=(_mod(source,p)-c[0])%p
    f=sum(j*a for j,a in zip(external,c))
    hist=[0]*p
    for u in product(range(p),repeat=n):
        states=(u0,)+u
        ext=sum(j*s for j,s in zip(external,states))+f
        defects=tuple(states[i+1]-g[i]*states[i]-b[i] for i in range(n))
        for k in product(range(p),repeat=n):
            hist[(ext+sum(a*x for a,x in zip(k,defects)))%p]+=1
    reduced=tuple(v-hist[-1] for v in hist[:-1])
    return reduced,p**n


def crt_character(w,source,external,bank,frame):
    """CRT uses D/m inverse dual weights, NOT cloned untransported momenta."""
    M=bank.modulus
    whole=character_rule(w,source,external,M,frame)
    factors=[]
    for p,d in bank.powers:
        m=p**d
        z=pow(M//m,-1,m)
        factors.append(character_rule(w,source,tuple(j*z for j in external),m,frame))
    phase=sum((q.turn for q in factors),Q(0))%1
    if phase!=whole.turn:
        raise AssertionError("CRT Fourier seam")
    for i,e in enumerate(whole.backward):
        for q in factors:
            if q.backward[i]!=(e*pow(M//q.modulus,-1,q.modulus))%q.modulus:
                raise AssertionError("transported charge seam")
    return whole,tuple(factors)


@dataclass(frozen=True)
class LoopReceipt:
    modulus:int
    denominator:int
    carry:int
    count:int
    amplitude_weight:int
    phase:int|None

    @property
    def turn(self):
        return None if self.phase is None else Q(self.phase,self.modulus)


def loop_rule(w,external,M,frame,endpoint_shift=0):
    """Trace or declared shifted boundary; not an integer-cycle certificate.

    endpoint_shift is PHYSICAL y_n-y_0, not a chart shift. For closure use 0.
    Character sum is amplitude_weight * exp(2pi i phase/M).
    """
    _modulus(M)
    _external(w,external)
    if not w.word:
        raise ValueError("nonempty loop required")
    A,B,C=w.prefixes[-1]
    D=B-A
    rhs=C-B*_exact(endpoint_shift)
    # All denominators must be units at the bank.
    r=_mod(rhs,M)
    d=gcd(D,M)
    zero=character_rule(w,0,external,M,frame)
    if r%d:
        return LoopReceipt(M,D,C,0,0,None)
    q=M//d
    x0=0 if q==1 else (r//d)*pow(D//d,-1,q)%q
    phase=(zero.exponent+zero.backward[0]*x0)%M
    if zero.backward[0]%d:
        return LoopReceipt(M,D,C,d,0,None)
    return LoopReceipt(M,D,C,d,d,phase)


def formal_cycle(w):
    if not w.word:
        raise ValueError("nonempty word required")
    A,B,C=w.prefixes[-1]
    return Q(C,B-A)


def cycle_frame_denominator(w,c):
    """Odd denominator in the fixed dyadic lattice; frame shift may change it."""
    c=_exact(c)
    d=(formal_cycle(w)-c).denominator
    return d//(d&-d)


def dressed_system(world,frame,order):
    """G_rows D G_states^-1 on a cleared integer state lane.

    Native Gamma rho=16; separate lengths are important. D is the marked
    rectangular chronological operator 2^a u_next-3u.
    """
    if type(order) is not int or not world.diagram.word:
        raise ValueError("integer shape, nonempty history")
    frame.validate(world.diagram)
    d=lcm(*(c.denominator for c in frame.centers))
    u=tuple(int(v*d) for v in frame.translate(world))
    centers=tuple(int(c*d) for c in frame.centers)
    force=tuple(d+3*c-(2**a)*z for c,z,a in zip(centers,centers[1:],world.diagram.word))
    transformed=gamma(u,order,16)
    back=gamma(transformed,-order,16)
    raw_res=tuple(2**a*y-3*x for x,y,a in zip(back,back[1:],world.diagram.word))
    result=gamma(raw_res,order,16)
    expected=gamma(force,order,16)
    if result!=expected or back!=tuple(map(Q,u)):
        raise AssertionError("dressed rectangular Ward equation")
    return d,u,force,tuple(map(int,transformed)),tuple(map(int,expected))


def paid_diagram(world,frame,order,bank,epoch):
    """Retain all raw lanes and exact Gamma/Talisman residues; paid supplied reads."""
    d,u,force,_,_=dressed_system(world,frame,order)
    if gcd(d,bank.modulus)!=1:
        raise ValueError("frame scale not a unit at paid bank")
    raw={"states":world.states,"carries":world.carries,
         "frame_scaled_states":u,"frame_scaled_centers":tuple(int(d*c) for c in frame.centers),
         "frame_scaled_forcing":force}
    # Full unwrapped integer Gamma lanes (not pre-truncated surrogate).
    dressed={key:tuple(map(int,gamma(values,order,16))) for key,values in raw.items()}
    flat=tuple(v for tape in dressed.values() for v in tape)
    port=paid_read(bank,epoch,flat)
    M=bank.modulus
    recovered={}
    pos=0
    for key,values in raw.items():
        sewn=tuple(bank.sew(r) for r in port[pos:pos+len(values)])
        recovered[key]=gamma_port(sewn,-order,M)
        if recovered[key]!=tuple(x%M for x in values):
            raise AssertionError("paid native inverse failed")
        pos+=len(values)
    x=recovered["states"]
    uc=recovered["frame_scaled_states"]
    centers=recovered["frame_scaled_centers"]
    for i,a in enumerate(world.diagram.word):
        if ((2**a*uc[i+1]-3*uc[i]-recovered["frame_scaled_forcing"][i])%M or
            (2**a*x[i+1]-3*x[i]-1)%M):
            raise AssertionError("paid local residue defect")
    if any((d*y-c-u0)%M for y,c,u0 in zip(x,centers,uc)):
        raise AssertionError("paid frame relation")
    for y,C0,(A,B,_) in zip(x,recovered["carries"],world.diagram.prefixes):
        if (B*y-A*world.source-C0)%M:
            raise AssertionError("paid carry relation")
    return {"scale":d,"epoch":epoch,"modulus":M,"order":order,
            "raw":raw,"dressed":dressed,"reports":port,"recovered":recovered}


@dataclass(frozen=True)
class AnchorPair:
    cut:int
    expansion:Q
    discharge:Q
    separation:Q
    coordinate:Q
    cleared_denominator:int
    cleared_expansion:int
    cleared_discharge:int


def observer_anchors(world):
    """Pullbacks of terminal frames -1 and -1/3; exact affine triangulation.

    Use a common cleared denominator 3^(n+1) even at the initial cut.
    """
    out=[]
    x=world.source
    for n,((A,B,C),y) in enumerate(zip(world.diagram.prefixes,world.states)):
        p=-Q(C+B,A)
        q=-Q(3*C+B,3*A)
        sep=q-p
        coordinate=(x-p)/sep
        if (sep!=Q(2*B,3*A) or coordinate!=Q(3*(y+1),2) or
            valuation(sep,2)!=B.bit_length() or valuation(sep,3)!=-n-1):
            raise AssertionError("two-pole affine transporter")
        L=3*A
        out.append(AnchorPair(n,p,q,sep,coordinate,L,-3*(C+B),-3*C-B))
    return tuple(out)


def paid_anchors(world,bank,epoch,order):
    """Native paid reads of supplied cleared pole numerators, not endpoint lane.

    3^(n+1) and the binary scale are units at 5/7/11. Same original source,
    ranks, origin choices, signed clears and full ordered carry are retained.
    """
    if type(order) is not int:
        raise ValueError("integer Gamma shape required")
    anchors=observer_anchors(world)
    M=bank.modulus
    raw=(tuple(r.cleared_expansion for r in anchors),
         tuple(r.cleared_discharge for r in anchors))
    dressed=tuple(tuple(map(int,gamma(tape,order,16))) for tape in raw)
    port=paid_read(bank,epoch,dressed[0]+dressed[1])
    size=len(anchors)
    recovered=tuple(gamma_port(tuple(bank.sew(r) for r in port[j*size:(j+1)*size]),-order,M)
                    for j in range(2))
    if recovered!=tuple(tuple(v%M for v in tape) for tape in raw):
        raise AssertionError("native Gamma anchor replay")
    out=[]
    for row,p,q in zip(anchors,*recovered):
        sep=(q-p)%M
        if gcd(sep,M)!=1:
            raise ValueError("unpaid/nonunit anchor separation")
        t=(row.cleared_denominator*world.source-p)*pow(sep,-1,M)%M
        out.append((2*t*pow(3,-1,M)-1)%M)
    if tuple(out)!=tuple(y%M for y in world.states):
        raise AssertionError("paid anchor triangulation")
    return {"epoch":epoch,"modulus":M,"order":order,"raw":raw,"dressed":dressed,
            "reports":port,"recovered":recovered,"endpoints":tuple(out)}


def affine_character_rule(w,source,external,M,frame,scales):
    """Time-dependent affine chart u_i=s_i*(x_i-c_i), transported covectors.

    Returned external/backward labels are those in the scaled chart. All
    scales must be nonzero and units at this bank; real/rational affine
    covariance alone does not imply modular invertibility.
    """
    _modulus(M)
    _external(w,external)
    frame.validate(w)
    scales=tuple(map(_exact,scales))
    if len(scales)!=len(frame.centers) or any(s==0 for s in scales):
        raise ValueError("one nonzero oriented scale per cut")
    s=tuple(_mod(v,M) for v in scales)
    if any(gcd(v,M)!=1 for v in s):
        raise ValueError("nonunit chart scale")
    si=tuple(pow(v,-1,M) for v in s)
    j=tuple(a*b%M for a,b in zip(external,si))
    gs=tuple(_mod(g,M)*s[i+1]*si[i]%M for i,g in enumerate(w.gains))
    bs=tuple(_mod(b,M)*s[i+1]%M for i,b in enumerate(frame.forcing(w)))
    ell=[0]*len(j)
    ell[-1]=j[-1]
    for i in range(len(j)-2,-1,-1):
        ell[i]=(j[i]+gs[i]*ell[i+1])%M
    src=ell[0]*s[0]*_mod(_exact(source)-frame.centers[0],M)%M
    vertices=tuple(e*b%M for e,b in zip(ell[1:],bs))
    frame_phase=sum(a*_mod(c,M) for a,c in zip(external,frame.centers))%M
    result=PhaseReceipt(M,j,tuple(ell),src,vertices,frame_phase,(src+sum(vertices)+frame_phase)%M)
    raw=character_rule(w,source,external,M,frame)
    if result.exponent!=raw.exponent or any((e*z-p)%M for e,z,p in zip(ell,s,raw.backward)):
        raise AssertionError("affine Ward covariance")
    return result


def finite_flux(world):
    """Exact exponentiated OS08 finite balance at completed-block horizon.

    beta and eta are finite signed proxies, not singular atom masses.
    No logarithmic numerical approximation used.
    """
    w=world.diagram.word
    if not w or w[-1]==1:
        raise ValueError("complete discharge-block horizon required")
    J=len(w)
    N=sum(a>1 for a in w)
    R=sum(a-1 for a in w)
    beta=1-Q(2*N,J)
    eta=Q(R-2*N,J)
    A=Q(world.states[-1])/world.altitudes[-1]
    lhs=Q(2)**(J-R)*Q(world.source,world.states[-1])*A
    rhs=Q(4,3)**J
    if lhs!=rhs:
        raise AssertionError("finite dual-pole flux balance")
    return {"odd_ticks":J,"blocks":N,"excess_valuation":R,"beta":beta,"eta":eta,
            "height_ratio":Q(world.states[-1],world.source),"carry_product":A,
            "exponentiated_balance":lhs}
