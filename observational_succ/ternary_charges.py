"""Marked inverse-rail cubic charges, seven-phase synchronization and addresses.

Exact integer/Fraction arithmetic. A full first-hit address certifies membership
in the basin, never that all positive integers belong to that basin.
"""
from dataclasses import dataclass
from fractions import Fraction as Q
from math import lcm

from .virtual_diagrams import WordDiagram, Worldline, valuation
from .klein_collatz import WordMark, literal_history, canonical_vertex, farey_map, gamma_port
from .ascensio_observers import gamma
from .quartic_coercivity import Bank, paid_read
from .cucc import Context


def integer(x, lower=0):
    if type(x) is not int or x < lower:
        raise ValueError("integer below declared bound")


def odd(x):
    integer(x,1)
    if x%2==0:
        raise ValueError("positive odd state required")


def initial_exponent(y):
    odd(y)
    if y%3==0:
        raise ValueError("terminal inverse vertex")
    return 1 if y%3==2 else 2


# Z[omega] in the basis (1,omega), omega^2=-1-omega. No float phases.
OMEGA = ((1,0),(0,1),(-1,-1))
CHI7 = {pow(3,i,7):i%3 for i in range(6)}


def character7(u):
    integer(u,1)
    v=valuation(u,7)
    return CHI7[u//7**v%7]


@dataclass(frozen=True)
class RailVertex:
    parent:int
    index:int

    def __post_init__(self):
        initial_exponent(self.parent)
        integer(self.index)

    @property
    def exponent(self):
        return initial_exponent(self.parent)+2*self.index

    @property
    def state(self):
        return (2**self.exponent*self.parent-1)//3

    @property
    def pole_numerator(self):
        return 3*self.state+1

    @property
    def seven_depth(self):
        return valuation(self.parent,7)

    @property
    def seven_unit(self):
        return self.pole_numerator//7**self.seven_depth

    @property
    def phase(self):
        return self.state%3

    @property
    def relative_phase(self):
        return (character7(self.pole_numerator)-self.phase)%3

    @property
    def shell(self):
        return divmod(self.index,3)

    @property
    def discharge_deficit(self):
        return Q(2,2**self.exponent)

    @property
    def current(self):
        # (3x+1)(1-kappa_a) omega^x, in Z[omega].
        amp=self.pole_numerator*self.discharge_deficit
        if amp!=2*self.parent:
            raise AssertionError("pole Ward weight")
        return tuple(int(amp)*v for v in OMEGA[self.phase])

    @property
    def worldline(self):
        return WordDiagram((self.exponent,)).bind(self.state)


def triple(y,k):
    """Consecutive rail triple, including the root backtrack if k=0,y=1."""
    rows=tuple(RailVertex(y,k+j) for j in range(3))
    if (set(r.phase for r in rows)!={0,1,2} or
        len({r.relative_phase for r in rows})!=1 or
        tuple(map(sum,zip(*(r.current for r in rows))))!=(0,0)):
        raise AssertionError("cubic neutrality")
    return rows


def rail_residue(y,k,m):
    """Compute X_y(k) modulo m without materializing 4**k."""
    a=initial_exponent(y)
    integer(k)
    integer(m,1)
    # Divide only after paying a factor 3.
    return ((2**a*y*pow(4,k,3*m)-1)%(3*m))//3


def normalized_seven(y,k,j):
    a=initial_exponent(y)
    integer(k)
    integer(j,1)
    return (2**a*(y//7**valuation(y,7))*pow(4,k,7**j))%7**j


def joint_period(y,h,j,*,normalized=True):
    initial_exponent(y)
    integer(h,1)
    integer(j,1)
    d=0 if normalized else valuation(y,7)
    return 3**h*7**max(0,j-d-1)


def joint_rank(y,h,j,r3,r7,*,normalized=True):
    """Rank modulo joint_period. Reject incompatible phase reports.

    Normalized r7 is (3*x+1)/7^v mod 7^j, raw r7 is x mod 7^j.
    Decode by at most 3 tests per ternary digit and 7 per seven digit.
    """
    initial_exponent(y)
    integer(h,1)
    integer(j,1)
    integer(r3)
    integer(r7)
    if r3>=3**h or r7>=7**j:
        raise ValueError("noncanonical report")
    k,m=0,1
    for i in range(1,h+1):
        k,=(k+d*m for d in range(3)
            if rail_residue(y,k+d*m,3**i)==r3%3**i)
        m*=3
    if not normalized:
        v=valuation(y,7)
        u=(3*r7+1)%7**j
        if u%7**min(v,j):
            raise ValueError("wrong seven-pole depth")
        if j<=v:
            return k,m
        r7=u//7**v
        j-=v
    if normalized_seven(y,k,1)!=r7%7:
        raise ValueError("incompatible shared cubic phase or unit")
    for i in range(2,j+1):
        candidates=[k+d*m for d in range(7)
                    if normalized_seven(y,k+d*m,i)==r7%7**i]
        if len(candidates)!=1:
            raise ValueError("incompatible seven lift")
        k=candidates[0]
        m*=7
    return k,m


def klein_rotate(vertex):
    """Actual determinant-one action on the 24 primitive cusp classes."""
    a,b=vertex
    return canonical_vertex(2*a+4*b,4*b)


def klein_orbits():
    vertices,edges,faces=farey_map()
    todo=set(vertices)
    orbits=[]
    while todo:
        v=min(todo)
        cycle=(v,klein_rotate(v),klein_rotate(klein_rotate(v)))
        if len(set(cycle))!=3 or klein_rotate(cycle[-1])!=v:
            raise AssertionError("order-three cusp action")
        todo.difference_update(cycle)
        orbits.append(cycle)
    if ({tuple(sorted(map(klein_rotate,e))) for e in edges}!=set(edges) or
        {tuple(sorted(map(klein_rotate,f))) for f in faces}!=set(faces)):
        raise AssertionError("not a Klein map automorphism")
    return tuple(orbits)


def carry_bounds(n,V):
    integer(n)
    integer(V)
    if V<n or (n==0 and V!=0):
        raise ValueError("impossible accelerated rank")
    if n==0:
        return 0,0
    # All early a=1 minimizes; all excess in first a maximizes.
    return 3**n-2**n, 3**(n-1)+2**(V-n+1)*(3**(n-1)-2**(n-1))


def decode_word(n,V,C):
    lo,hi=carry_bounds(n,V)
    integer(C)
    if not lo<=C<=hi:
        raise ValueError("carry outside rank interval")
    original=(n,V,C)
    out=[]
    while n>1:
        d=C-3**(n-1)
        if d<=0:
            raise ValueError("missing carry tail")
        a=valuation(d,2)
        if a<1 or V-a<n-1:
            raise ValueError("illegal accelerated digit")
        out.append(a)
        C=d//2**a
        V-=a
        n-=1
    if n:
        if C!=1 or V<1:
            raise ValueError("incorrect last letter")
        out.append(V)
    word=WordDiagram(tuple(out))
    r,t,c=original
    if word.matrix!=(3**r,c,0,2**t):
        raise ValueError("noncanonical order address")
    return word


@dataclass(frozen=True)
class ChargeAddress:
    rank:int
    ticks:int
    carry:int

    def __post_init__(self):
        decode_word(self.rank,self.ticks,self.carry)

    @classmethod
    def from_word(cls,w):
        return cls(len(w.word),sum(w.word),w.matrix[1])

    @property
    def word(self):
        return decode_word(self.rank,self.ticks,self.carry)

    def then(self,later):
        return ChargeAddress(self.rank+later.rank,self.ticks+later.ticks,
                             3**later.rank*self.carry+2**self.ticks*later.carry)

    def bind_endpoint(self,y,*,first_hit=False):
        odd(y)
        num=2**self.ticks*y-self.carry
        if num<=0 or num%3**self.rank:
            raise ValueError("address does not bind an integer")
        world=self.word.bind(num//3**self.rank)
        if world.states[-1]!=y or (first_hit and (y!=1 or 1 in world.states[:-1])):
            raise ValueError("wrong terminal boundary or root backtrack")
        return world


def root_world(indices):
    """Ordered inverse address from 1. The root self-loop is excluded."""
    if type(indices) is not tuple:
        raise ValueError("ordered immutable indices required")
    x=1
    reverse=[]
    for k in indices:
        r=RailVertex(x,k)
        if r.state==1:
            raise ValueError("root backtrack is not a first-hit address")
        reverse.append(r.exponent)
        x=r.state
    w=WordDiagram(tuple(reversed(reverse))).bind(x)
    if w.states[-1]!=1 or 1 in w.states[:-1]:
        raise AssertionError("first-hit boundary")
    return w


def root_indices(world):
    if world.states[-1]!=1 or 1 in world.states[:-1]:
        raise ValueError("not a first-hit root worldline")
    return tuple((a-initial_exponent(y))//2 for a,y in
                 reversed(tuple(zip(world.diagram.word,world.states[1:]))))


def binary_address(x):
    integer(x,1)
    L=x.bit_length()
    _,bits=literal_history(x,L)
    return L,sum(bits),WordMark(bits).carry


def decode_binary_address(L,s,C):
    integer(L,1)
    integer(s)
    integer(C)
    if s>L:
        raise ValueError("invalid parity count")
    x=(-C*pow(3,-s,2**L))%2**L
    if x==0 or binary_address(x)!=(L,s,C):
        raise ValueError("not a canonical positive binary address")
    return x


def recover_paid_address(n,V,y,bank,residues,*,first_hit=False):
    """Carry-only paid decoder with a public endpoint and rank.

    Use C ≡ B*y mod A to reduce the bounded interval before CRT. The bank
    is coprime to A=3**n. No source or word is passed into this decoder.
    """
    odd(y)
    lo,hi=carry_bounds(n,V)
    A,B=3**n,2**V
    # Positive odd source x imposes C=B*y-A*x. Use x=1+2z.
    base=B*y-A
    zlo=max(0,-((hi-base)//(2*A)))   # ceil((base-hi)/(2A))
    zhi=(base-lo)//(2*A)
    if zhi<zlo:
        raise ValueError("empty positive odd source band")
    M=bank.modulus
    if M<=zhi-zlo:
        raise ValueError("unpaid carry-address band")
    z=((base-bank.sew(residues))*pow(2*A,-1,M)-zlo)%M+zlo
    if z>zhi:
        raise ValueError("no compatible carry lift")
    addr=ChargeAddress(n,V,base-2*A*z)
    return addr.bind_endpoint(y,first_hit=first_hit)


def paid_charge_tape(world,context,bank,epoch,order):
    """Native Gamma/Talisman dressing of supplied, validated chronology."""
    if not isinstance(world,Worldline) or not isinstance(context,Context):
        raise ValueError("literal worldline and CUCC context required")
    if type(order) is not int:
        raise ValueError("integral Gamma shape required")
    rows=tuple(RailVertex(y,(a-initial_exponent(y))//2)
               for a,y in zip(world.diagram.word,world.states[1:]))
    if tuple(r.state for r in rows)!=world.states[:-1]:
        raise AssertionError("rail binding")
    raw={"states":world.states,"carries":world.carries,
         "ticks":tuple(B.bit_length()-1 for A,B,C in world.diagram.prefixes)}
    if rows:
        raw.update({
            "a":tuple(r.exponent for r in rows),
            "index":tuple(r.index for r in rows),
            "shell":tuple(r.shell[0] for r in rows),
            "slot":tuple(r.shell[1] for r in rows),
            "phase":tuple(r.phase for r in rows),
            "relative":tuple(r.relative_phase for r in rows),
            "pole":tuple(r.pole_numerator for r in rows),
            "seven_depth":tuple(r.seven_depth for r in rows),
            "seven_unit":tuple(r.seven_unit for r in rows),
            "cleared_force":tuple(2**r.exponent-2 for r in rows),
            "current0":tuple(r.current[0] for r in rows),
            "current1":tuple(r.current[1] for r in rows)})
    M=bank.modulus
    dressed={key:tuple(map(int,gamma(tape,order,16))) for key,tape in raw.items()}
    reports={key:paid_read(bank,epoch,tape) for key,tape in dressed.items()}
    recovered={key:gamma_port(tuple(bank.sew(row) for row in data),-order,M)
               for key,data in reports.items()}
    if recovered!={key:tuple(v%M for v in tape) for key,tape in raw.items()}:
        raise AssertionError("native paid charge square")
    for i,(a,r) in enumerate(zip(world.diagram.word,rows)):
        x,y=recovered["states"][i:i+2]
        phase=recovered["phase"][i]
        rel=recovered["relative"][i]
        if (phase not in (0,1,2) or rel not in (0,1,2) or
            (2**a*y-3*x-1)%M or
            (recovered["a"][i]-a)%M or
            (recovered["index"][i]-3*recovered["shell"][i]-recovered["slot"][i])%M or
            (recovered["pole"][i]-3*x-1)%M or
            (recovered["pole"][i]-7**r.seven_depth*recovered["seven_unit"][i])%M or
            (recovered["cleared_force"][i]-2**a+2)%M or
            (2**a*recovered["current0"][i]-2*recovered["pole"][i]*OMEGA[phase][0])%M or
            (2**a*recovered["current1"][i]-2*recovered["pole"][i]*OMEGA[phase][1])%M):
            raise AssertionError("paid vertex current residual")
        if M%7==0:
            unit=recovered["seven_unit"][i]%7
            if unit not in CHI7 or (CHI7[unit]-phase)%3!=rel:
                raise AssertionError("paid relative seven phase")
    for x,(A,B,C),c in zip(recovered["states"],world.diagram.prefixes,recovered["carries"]):
        if (B*x-A*world.source-c)%M:
            raise AssertionError("paid carry residual")
    return {"context":context,"source":world.source,"word":world.diagram.word,
            "epoch":epoch,"order":order,"modulus":M,"raw":raw,"dressed":dressed,
            "reports":reports,"recovered":recovered}


def rail_flux(y,start,count):
    """Boundary current of a contiguous rail interval; full triples cancel."""
    integer(start)
    integer(count)
    return tuple(sum(r) for r in zip((0,0),*(RailVertex(y,start+i).current
                                           for i in range(count%3))))


def rank_character_sum(h,j,u,v):
    """Exact two-clock Fourier selection rule on normalized joint rank.

    Sum over k mod P of exp(2pi i (u*k/3^h + v*k/(3*7^(j-1)))).
    Output integer (0 or P), not a floating-point phase.
    """
    integer(h,1)
    integer(j,1)
    integer(u)
    integer(v)
    A,B=3**h,3*7**(j-1)
    if u>=A or v>=B:
        raise ValueError("noncanonical rank characters")
    P=A*7**(j-1)
    return P if (u*(P//A)+v*(P//B))%P==0 else 0


def same_rank_alias(bank):
    """Two genuine first-hit root words with identical n,V,C mod bank.

    Existence for every finite good-prime bank, not a Collatz counterexample.
    Euler's totient multiple is used rather than a minimal multiplicative order.
    """
    L=6
    for p,d in bank.powers:
        L=lcm(L,p**(d-1)*(p-1))
    a=WordDiagram((1+L,4))
    b=WordDiagram((1,4+L))
    # This routine constructs literal integers; caller controls bank size.
    # For very large banks use the symbolic witness in CT-06 instead.
    u=ChargeAddress.from_word(a).bind_endpoint(1,first_hit=True)
    v=ChargeAddress.from_word(b).bind_endpoint(1,first_hit=True)
    if u.source==v.source or u.carries[-1]%bank.modulus!=v.carries[-1]%bank.modulus:
        raise AssertionError("finite conductor alias")
    return u,v
