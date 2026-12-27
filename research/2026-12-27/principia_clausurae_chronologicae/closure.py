"""Exact fixed-source closure gates; no global reserve bound is asserted."""
from fractions import Fraction as Q
from math import comb, lcm
from pathlib import Path
import sys
from observational_succ.cucc import actual_step
from observational_succ.marked_affine import Affine23, MarkedPath, diagonal
from observational_succ.ascensio_observers import gamma, first_birth, masked_family, decode_signed
SISTER=Path(__file__).resolve().parents[1]/"principia_rigiditatis_spectralis"
sys.path.insert(0,str(SISTER))
from rigidity import Edge, idx, boundary_coefficients, coefficient_witness
sys.path.remove(str(SISTER))

def trace(x,limit=10000):
    idx(x)
    states=[x];w=[]
    for _ in range(limit):
        if x==1:break
        a,x=actual_step(x)
        w.append(a);states.append(x)
    if x!=1:raise ValueError("no bounded root witness")
    return tuple(w),tuple(states)

def replay(x,w,epoch=0):
    states=tuple(int(c.arch) for c in MarkedPath(diagonal(x,"chronological-closure",epoch),tuple(w)).replay())
    A=Affine23.word(tuple(w))
    assert 2**A.V*states[-1]==3**A.n*x+A.C
    return states,A

def renormalizers():
    """Full native affine carry, formal root-centering distinguished from actual actions."""
    ground=Affine23.word((2,))
    rail=Affine23(0,-4,5*Q(2)**-4) # R^2(x)=16x+5
    virtual=rail.then(Affine23.word((6,)))
    converse_loop=Affine23.word((-6,6))
    shift=Affine23(0,0,2)
    w=Affine23.word((1,4))
    causal=shift.then(w)
    half=causal.then(ground.then(ground).inverse())
    assert virtual==ground and converse_loop==Affine23()
    assert (causal.affine.slope,causal.affine.offset)==(Q(9,32),Q(23,32))
    assert (half.affine.slope,half.affine.offset)==(Q(1,2),Q(1,2))
    return ground,virtual,converse_loop,shift,w,causal,half

def root_cospan(x,w,t):
    """Root word versus equal-length ground word; exact actual lifts."""
    if type(t) is not int or t<0:raise ValueError("nonnegative deck index")
    states,A=replay(x,w)
    if states[-1]!=1:raise ValueError("word does not reach root")
    P,H=2**A.V,3**A.n
    upper=x+2*P*t
    lower=1+2*4**A.n*t
    a,_=replay(upper,w)
    b,_=replay(lower,(2,)*A.n)
    assert a[-1]==b[-1]==1+2*H*t
    return a,b,A

def debt(x):
    w,_=trace(x)
    return sum(w)-2*len(w)

def translated_defect(x):
    e=Edge.at(x)
    return debt(x+2)-debt(e.y+2)-(e.a-2)

def moments(poly,d):
    if d<0:raise ValueError("nonnegative order")
    return tuple(sum(c*comb(k,r) for k,c in poly.items()) for r in range(d+1))

def residual(k,chain):
    raw={0:-1,k:1} if k else {}
    for j,c in boundary_coefficients(chain).items():raw[j]=raw.get(j,0)-c
    return {j:c for j,c in raw.items() if c}

def sparse_gate(poly,S):
    """Exact zero certificate after S consecutive Taylor coefficients."""
    if S<1 or len(poly)>S:raise ValueError("support bound not paid")
    jets=moments(poly,S-1)
    assert any(jets) or not poly
    return not any(jets)

def finite_mask_alias(modulus,d):
    """Two-support nonzero polynomial with all finite reported jets zero mod D."""
    M=modulus*lcm(*range(1,d+1)) if d else modulus
    f={M:1,0:-1}
    assert all(j%modulus==0 for j in moments(f,d))
    return f

def paid_moment_receipt(k,N):
    """Actual short coefficient witness, exact retrospective moment lanes."""
    chain=coefficient_witness(k,N)
    f=residual(k,chain)
    jets=moments(f,2)
    bank=((3,4),(7,1))
    epoch=max(first_birth(p,r) for p,r in bank)
    bound=max(map(abs,jets))
    if bound*2>=567:raise ValueError("bank inadequate for actual signed moments")
    for r in range(3):
        contributions=(comb(k,r)-comb(0,r),)+tuple(
            -sign*(comb(idx(e.x),r)-comb(idx(e.y),r)) for sign,e in chain)
        assert sum(contributions)==jets[r]
        assert gamma(gamma(contributions,Q(3,2),16),Q(-3,2),16)==contributions
    report=masked_family(epoch,bank,{r:j for r,j in enumerate(jets)})
    actual=tuple(decode_signed(tuple(zip((81,7),turns)),bound) for _,turns in report.rows)
    assert actual==jets
    for _,e in chain:e.native(epoch)
    return epoch,jets,bound,f

def rail_index(k,j):
    return (4**j*(3*k+2)-2)//3

def averaged_tail(k,N,start=1):
    """Rational splitting of actual co-terminal cospans, never integralized."""
    if N<1 or k<1:raise ValueError("positive N and non-root address")
    result={}
    chain=[]
    e=Edge.at(2*k+1);root=Edge.at(1)
    for j in range(start,start+N):
        a=Edge.at(2*rail_index(k,j)+1)
        b=Edge.at(2*rail_index(0,j)+1)
        assert a.y==e.y and b.y==1
        chain.extend(((Q(1,N),e),(-Q(1,N),a),(-Q(1,N),root),(Q(1,N),b)))
    f={k:Q(1),0:Q(-1)}
    for i,c in boundary_coefficients(chain).items():f[i]=f.get(i,Q())-c
    return {i:c for i,c in f.items() if c},tuple(chain)

def jump_intervals(k,N):
    """If b_(k-1)=0,b_k=1, each disjoint interval forces a unit jump."""
    if k<1 or N<0:raise ValueError("positive boundary address")
    out=[];j=0
    while rail_index(k,j)<=N:
        lo,hi=rail_index(k-1,j),rail_index(k,j)
        assert not out or lo>out[-1][1]
        out.append((lo,hi));j+=1
    return tuple(out)

def reserve_horizon(k,m=3):
    """Independent RC-01 rational horizon, not importing the archived compiler."""
    if k<1 or m<3:raise ValueError("positive level and floor")
    b=Q(4*m,3*m+1);g=Q(3*(m+1),2*(2*m+1));R=Q(2*m+1,m+1)
    n=k-1
    while b**n<=2**(k-1) and g**n*R**(k-1)>=1:n+=1
    return n

def first_passage(x,k):
    """Exact actual first descent or reserve k, whichever comes first."""
    if x<3 or x%2!=1:raise ValueError("odd seed >=3")
    y=x;r=0;w=[];states=[x]
    for _ in range(reserve_horizon(k)):
        a,y=actual_step(y);r+=2-a;w.append(a);states.append(y)
        if y<x:return False,tuple(w),tuple(states)
        if r==k:return True,tuple(w),tuple(states)
    raise AssertionError("RC horizon exceeded")

def reserve_minimum(k):
    """Exact small-level minimum by independent literal scan and all-one upper bound."""
    for x in range(3,2**(k+1),2):
        yes,w,st=first_passage(x,k)
        if yes:return x,w,st
    raise AssertionError("all-one witness missing")

def cap_certificate(X,k):
    """Construct exact rooted histories if finite RC gate M(k)>X holds."""
    if X<1:raise ValueError("positive cap")
    # Certify the finite gate using every seed; no infinite frontier claimed.
    histories={1:()}
    h=reserve_horizon(k)
    for x in range(3,X+1,2):
        yes,w,states=first_passage(x,k)
        if yes:raise ValueError("reserve gate not paid at source "+str(x))
        assert states[-1]<x and states[-1] in histories
        histories[x]=w+histories[states[-1]]
        assert len(histories[x])<=idx(x)*h
        ss,_=replay(x,histories[x])
        assert ss[-1]==1
        assert max(ss)+1<=Q(3,2)**h*(X+1)
    return histories

def determinant(rows):
    """Exact Gaussian elimination for small moment certificates."""
    a=[list(map(Q,row)) for row in rows]
    n=len(a);det=Q(1)
    for j in range(n):
        k=next((k for k in range(j,n) if a[k][j]),None)
        if k is None:return Q(0)
        if k!=j:a[j],a[k]=a[k],a[j];det=-det
        pivot=a[j][j];det*=pivot
        for i in range(j+1,n):
            c=a[i][j]/pivot
            for l in range(j,n):a[i][l]-=c*a[j][l]
    return det

def hankel_receipt(poly):
    """Power moment rank certificate (signed coefficients, no positivity assumed)."""
    s=len(poly)
    if s==0:return Q(1)
    ks=tuple(sorted(poly))
    power=tuple(sum(poly[k]*k**r for k in ks) for r in range(2*s-1))
    det=determinant(tuple(tuple(power[i+j] for j in range(s)) for i in range(s)))
    target=1
    for i,k in enumerate(ks):
        target*=poly[k]
        for j in range(i):target*=(k-ks[j])**2
    assert det==target!=0
    return det

def rail_control(k,base=1):
    """A rail invariant Boolean model, NOT invariant under all Collatz edges."""
    while k>=2 and k%4==2:k=(k-2)//4
    return int(k==base)
