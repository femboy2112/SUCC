"""History-preserving mixed-radix refinement on the marked BBP tape.

The complementary-only READOUT is from the actual carried state at every
depth. It is not an alternative dynamics with the primary overflow erased.
All bank weights in finite rank probes are exact positive integer weights.
"""
from collections import Counter,defaultdict
from dataclasses import dataclass
from fractions import Fraction as F

from observational_succ.talisman_tensor import source_states
from observational_succ.talisman_memory import lag_deletion
from observational_succ.talisman_longitudinal import rank_energy


@dataclass(frozen=True)
class Atom:
    winding:int
    complement:int
    primary:int

    def integer(self,L,Q):
        return (L*self.winding+self.complement)*Q+self.primary


@dataclass(frozen=True)
class Refinement:
    child:Atom
    digit:int
    readout:int
    overflow:int
    seam:int


def atom(Z,L,Q):
    q,b=divmod(Z,Q);J,c=divmod(q,L)
    return Atom(J,c,b)


def refine(a:Atom,L:int,Q:int)->Refinement:
    """Integer exact refinement, including winding; works with negative lift."""
    if L<16 or Q<1 or not 0<=a.complement<L or not 0<=a.primary<Q:
        raise ValueError("invalid mixed radix")
    k,b=divmod(16*a.primary,Q)
    e,c=divmod(16*a.complement+k,L)
    f=16*a.complement//L
    s=e-f
    assert s in (0,1) and 0<=e<16 and 0<=f<16
    if s: assert c<15
    child=Atom(16*a.winding+e,c,b)
    assert child.integer(L,Q)==16*a.integer(L,Q)
    # Inverse paid on the image; a wrapped child alone need not recover a.
    assert (child.winding-e)%16==0
    assert (L*e+c-k)%16==0 and (Q*k+b)%16==0
    assert Atom((child.winding-e)//16,(L*e+c-k)//16,(Q*k+b)//16)==a
    return Refinement(child,e,f,k,s)


@dataclass(frozen=True)
class Diagonal:
    n:int
    depth:int
    signed_lanes:tuple[F,...]
    complement_impulse:int
    winding_overflow:int
    depth_atom:Atom
    time_atom:Atom


def diagonal_packet(o,n,j,*,scaled=None):
    """An individual interior square with all four signed Gamma lanes."""
    if j<1 or not o.start<=n<n+j<=o.end:raise ValueError("unpaid diagonal")
    zs=source_states(o) if scaled is None else tuple(scaled)
    if len(zs)!=o.N:raise ValueError("unpaid chronology")
    a,b=zs[n-o.start],zs[n+j-o.start]
    if a%o.Q!=o.scaled[n]%o.Q or b%o.Q!=o.scaled[n+j]%o.Q:
        raise ValueError("unpaid bank")
    lanes=tuple(sum((16**(n+j-i)*o.taps[i][k] for i in range(n+1,n+j+1)),F(0))
                for k in range(4))
    f=o.L*sum(lanes)
    if f.denominator!=1 or b-16**j*a!=o.Q*f:
        raise ValueError("unpaid literal impulse")
    u=atom(16**j*a,o.L,o.Q);v=atom(b,o.L,o.Q)
    carry,c=divmod(u.complement+int(f),o.L)
    assert v==Atom(u.winding+carry,c,u.primary)
    return Diagonal(n,j,lanes,int(f),carry,u,v)


@dataclass(frozen=True)
class ContactBound:
    aperture:int
    epsilon:F
    radius:F
    repulsion:int
    max_starts:int
    certified:bool


def contact_bound(o,d):
    """Uniform upper bound on all-depth primary-trigger boundary marks.

    Uses OT-06's literal source envelope by integrating its derivative.
    No conclusion about arbitrary nonliteral tape or upper seam.
    """
    if d<1 or o.start<2 or o.L<16:raise ValueError("invalid depth or bank")
    M=16**d
    eps=F(15*M,o.L)
    rad=eps+F(M,8*o.start**2)
    valid=F(15*M,64*o.end**2)>eps and rad<=F(1,2)
    s=0
    if valid:
        while s<o.N-1 and rad*16**(s+1)<=F(1,2):s+=1
    return ContactBound(M,eps,rad,s,1+(o.N-1)//(s+1) if valid else o.N,valid)


@dataclass(frozen=True)
class History:
    words:tuple[tuple[int,...],...]
    readouts:tuple[tuple[int,...],...]
    seams:tuple[tuple[int,...],...]
    complements:tuple[tuple[int,...],...]
    primary:tuple[tuple[int,...],...]
    contact_starts:tuple[int,...]
    seam_starts:tuple[int,...]
    projection_words:tuple[tuple[int,...],...]  # actual entry C, fixed-start lower projection
    projection_thresholds:tuple[int,...]      # 0=no difference; first depth otherwise
    force_mismatches:int
    internal_diagonals:int
    bound:ContactBound


def history(o,d,*,scaled=None):
    """All N starts at every depth; with explicit paid interior diagonals.

    words[k][i] is the k-digit raw prefix (k=0,...,d).
    complements[k] and primary[k] are actual carried residues.
    readout/seam rows index transitions k->k+1.
    """
    if d<1:raise ValueError("invalid refinement depth")
    zs=source_states(o) if scaled is None else tuple(scaled)
    if len(zs)!=o.N or any((z-o.scaled[n])%o.Q for n,z in zip(range(o.start,o.end+1),zs)):
        raise ValueError("unpaid prime bank or chronology")
    D,Q,L=o.D,o.Q,o.L
    bound=contact_bound(o,d)
    forces=tuple(o.complement_force(n) for n in range(o.start,o.end))
    mismatch=sum(zs[i+1]-16*zs[i]!=Q*f for i,f in enumerate(forces))
    rows=tuple(atom(z,L,Q) for z in zs)
    words=[(0,)*o.N];readouts=[];seams=[]
    C=[tuple(a.complement for a in rows)];B=[tuple(a.primary for a in rows)]
    shift=[0]*o.N;diags=0
    for k in range(d):
        refined=tuple(refine(a,L,Q) for a in rows)
        rows=tuple(r.child for r in refined)
        words.append(tuple(16*w+r.digit for w,r in zip(words[-1],refined)))
        readouts.append(tuple(r.readout for r in refined))
        seams.append(tuple(r.seam for r in refined))
        C.append(tuple(a.complement for a in rows));B.append(tuple(a.primary for a in rows))
        # Exact diagonal Gamma/Talisman sewing on the common paid interval.
        # f is the full combined signed force on the quotient (integer).
        # No extrapolation outside I. k+1 trailing starts remain in the
        # radix refinement itself, but have no claimed interior diagonal.
        for i in range(max(0,o.N-k-1)):
            shift[i]=16*shift[i]+forces[i+k]
            actual=zs[i+k+1]
            expected=rows[i].integer(L,Q)+Q*shift[i]
            if not mismatch:assert expected==actual
            assert B[-1][i]==actual%Q
            diags+=1
    contacts=tuple(o.start+i for i,a in enumerate(rows)
        if Q*a.complement+a.primary<15*bound.aperture*Q)
    marks=tuple(o.start+i for i in range(o.N) if any(row[i] for row in seams))
    # The fixed-start lower projection is distinct from successive
    # readouts of the already-carried C_j. Do not replace chronology.
    projections=tuple(tuple(16**j*c//L for c in C[0]) for j in range(d+1))
    thresholds=[0]*o.N
    if bound.epsilon<=1:
        assert set(marks)<=set(contacts)
        assert all(sum(row[i] for row in seams)<=1 for i in range(o.N))
        for i in range(o.N):
            for j in range(1,d+1):
                diff=words[j][i]-projections[j][i]
                assert diff in (0,1)
                if diff and not thresholds[i]:thresholds[i]=j
                assert diff==int(thresholds[i]>0)
            if thresholds[i]:assert o.start+i in contacts
    else:
        # Threshold encoding not certified outside this small-aperture domain.
        thresholds=[]
    if not mismatch and bound.certified:
        assert all(y-x>bound.repulsion for x,y in zip(contacts,contacts[1:]))
        assert len(contacts)<=bound.max_starts
    return History(tuple(words),tuple(readouts),tuple(seams),tuple(C),tuple(B),
                   contacts,marks,projections,tuple(thresholds),mismatch,diags,bound)


def seam_control(o):
    """Full-window-grid positive seam, NOT certified historical entry grid.

    Backsolve one primary-trigger under the literal force and bank.
    This tests the seam detector without claiming the entry is authentic.
    """
    from math import gcd
    if o.L<16 or gcd(16,o.L)!=1:raise ValueError("need invertible complement radix")
    target=next((n for n in range(o.start,o.end+1) if o.overflow(n)>0),None)
    if target is None:raise ValueError("bank has no positive overflow")
    inv=pow(16,-1,o.L)
    c=(-inv)%o.L
    for n in range(target-1,o.start-1,-1):
        c=(inv*(c-o.overflow(n)-o.complement_force(n)))%o.L
    row=o.row(o.start)
    out=[(row.winding*o.L+c)*o.Q+row.residue]
    for n in range(o.start,o.end):
        out.append(16*out[-1]+o.Q*o.complement_force(n))
    assert refine(atom(out[target-o.start],o.L,o.Q),o.L,o.Q).seam==1
    return tuple(out),target


def readout_words(H:History):
    result=[0]*len(H.words[0])
    for Frow in H.readouts:
        result=[16*w+f for w,f in zip(result,Frow)]
    return tuple(result)


@dataclass(frozen=True)
class Split:
    cross_rank:F
    compression:F
    cross_time:F
    parent_rank:F
    child_rank:F
    parent_time:F
    child_time:F


def rank_split(o,parent,child,weights):
    """Exact history-preserving refinement Ward law, true lag vs rank."""
    N=o.N
    if len(parent)!=N or len(child)!=N:raise ValueError("wrong chronology")
    seen={}
    for a,b in zip(parent,child):
        if b in seen and seen[b]!=a:raise ValueError("not a refinement")
        seen[b]=a
    missing=lag_deletion(o,weights);W=sum(weights)
    groups=defaultdict(list)
    for i,(p,c) in enumerate(zip(parent,child)):groups[p].append((i,c))
    cross_r=Counter();cross_t=Counter();old_r=Counter();new_r=Counter()
    for entries in groups.values():
        counts=Counter();ranks=[]
        for i,c in entries:
            ranks.append(counts[c]);counts[c]+=1
        for i,(a,c) in enumerate(entries):
            for j in range(i+1,len(entries)):
                b,e=entries[j];h=b-a;r=j-i;w=W-missing[h]
                if c!=e:
                    cross_r[r]+=w;cross_t[h]+=w
                else:
                    t=ranks[j]-ranks[i]
                    assert 1<=t<=r
                    old_r[r]+=w;new_r[t]+=w
    def total(C):return sum((F(v,N*W*k) for k,v in C.items()),F(0))
    C=total(cross_r);K=total(new_r)-total(old_r);T=total(cross_t)
    a=rank_energy(o,parent,weights);b=rank_energy(o,child,weights)
    assert C-K==a.rank-b.rank and T==a.chronological-b.chronological
    assert min(C,K,T)>=0
    return Split(C,K,T,a.rank,b.rank,a.chronological,b.chronological)
