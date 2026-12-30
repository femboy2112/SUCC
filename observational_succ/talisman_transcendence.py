"""Odd historical completion, transverse Fourier moments, coarse-congruent locks.

No conditional moment estimates evaluate the authentic origin by themselves.
Chronological injections and dual quotient maps are deliberately separate.
"""
from dataclasses import dataclass
from fractions import Fraction as F
from collections import Counter
from math import gcd,lcm,prod,floor

from observational_succ.duck_bbp import forcing,tail_interval
from observational_succ.talisman_overlap import signed_taps,prime
from observational_succ.talisman_extension import historical_conductor
from observational_succ.talisman_activation import native_birth,energy_intervals
from observational_succ.talisman_tensor import source_states


@dataclass(frozen=True)
class ConductorStep:
    n:int
    taps:tuple
    force:F
    D:int
    scaled:int
    ratio:int
    increment:int


def conductor_tower(B):
    """All original-zero historical lifts; never drop winding or taps."""
    if B<0:raise ValueError("nonnegative clock")
    D=1;a=0;out=[ConductorStep(0,(),F(0),1,0,1,0)]
    for n in range(1,B+1):
        taps=signed_taps(n);r=sum(taps,F(0));assert r==forcing(n)
        d=lcm(D,r.denominator);assert d%2==1
        ratio=d//D;f=d*r;assert f.denominator==1
        a=16*ratio*a+int(f)
        out.append(ConductorStep(n,taps,r,d,a,ratio,int(f)))
        D=d
    return tuple(out)


def odd_cofinal(q):
    """Witness q | D_(n+1), from the unique -1/(8n+5) lane."""
    if q<3 or q%2==0:raise ValueError("odd modulus >=3")
    n=(-5*pow(8,-1,q))%q
    taps=signed_taps(n+1);r=sum(taps,F(0))
    assert (8*n+5)%q==0 and all(gcd(q,z)==1 for z in (8*n+1,8*n+4,8*n+6))
    assert r.denominator%q==0
    return n+1,taps,r


def gamma_inject(D,C,a,lag):
    """Centered forward injection on torsion numerator classes."""
    if min(D,C)<1 or C%D or C%2==0 or lag<0:raise ValueError("nested odd conductors")
    return ((C//D)*pow(16,lag,C)*(a%D))%C if C>1 else 0


def gamma_dual(D,C,x,lag):
    """Dual restriction to earlier conductor; not a raw-history map."""
    if min(D,C)<1 or C%D or C%2==0 or lag<0:raise ValueError("nested odd conductors")
    return pow(16,lag,D)*(x%C)%D if D>1 else 0


def untwist(D,x,clock):
    if D<1 or D%2==0 or clock<0:raise ValueError("odd clock chart")
    return pow(16,clock,D)*x%D if D>1 else 0


def zeno_distance(A,B,depth):
    """Finite prefix ultrametric; depth is the specified integer radix base."""
    A=tuple(A);B=tuple(B)
    if len(A)!=len(B) or depth<2:raise ValueError("common finite depth")
    for i,(a,b) in enumerate(zip(A,B)):
        if a!=b:return F(1,depth**i)
    return F(0)


def reserve_primes(B,b,D,E):
    """Fresh 5 mod 8 (<=8B) and 3 mod 4 (<=4B) denominators.
    A factor of D/E for E=lcm(D_b,Q); excludes p<=max(5,8b).
    """
    if not 0<=b<=B or D%E:raise ValueError("nested coarse conductor")
    marks=[]
    for p in range(max(6,8*b+1),8*B+1):
        if not (p%8==5 or (p<=4*B and p%4==3)) or not prime(p):continue
        n=(p-5)//8 if p%8==5 else (p-3)//4
        assert 0<=n<B
        taps=signed_taps(n+1);r=sum(taps,F(0))
        assert r.denominator%p==0 and D%p==0 and E%p!=0
        marks.append((p,n+1,taps,r))
    P=prod(z[0] for z in marks);assert (D//E)%P==0
    return P,tuple(marks)


def alias_moments(S,h,L):
    """Independent integer resonance count of first and second energy moments.

    For arbitrary phase offsets the known diagonal counts are sufficient
    iff no additional modular equalities occur; otherwise return no
    uniform moment certificate. Do not average out the actual phase.
    """
    if min(S,h,L)<1:raise ValueError("positive grid, mode, block")
    vals=tuple(pow(16,j,S)*(h%S)%S for j in range(L))
    c=Counter(vals)
    z=Counter((a+b)%S for a in vals for b in vals)
    m1=sum(n*n for n in c.values());m2=sum(n*n for n in z.values())
    expected=2*L*L-L
    distinct=S//gcd(S,h);d=16**(L-1)-1
    safe=distinct>2*d
    if safe:assert (m1,m2)==(L,expected)
    return dict(S=S,h=h,L=L,distinct=distinct,degree=d,
                first_alias=m1,second_alias=m2,first_diagonal=L,second_diagonal=expected,
                degree_safe=safe,mean=F(1,L) if m1==L else None,
                second=F(expected,L**4) if m2==expected else None)


def coarse_report(D,Q,Db,N,t,K,L):
    """Exact conditional moments on every affine fiber of E=lcm(Db,Q).
    Coordinates are late numerator congruences, not equality of earlier
    raw tape or chronological inverse maps.
    """
    E=lcm(Db,Q)
    if D%E or D%2==0 or min(N,K,L)<1 or t<0:raise ValueError("coarse grid")
    S=D//E;records=[]
    for i in range(0,N,L):
        j=min(i+L,N);l=j-i
        for k in range(1,K+1):
            a=alias_moments(S,k*16**(t+i),l)
            assert a["distinct"]==S//gcd(S,k)
            records.append((i,j,k,a))
    mean=all(r[3]["mean"] is not None for r in records)
    second=all(r[3]["second"] is not None for r in records)
    mu=F(K*ceil_div(N,L),N) if mean else None
    # Minkowski, per-cell ||H||_2 <= sqrt(2)/l and
    # ||H-1/l||_2 <=1/l. All terminal weights included.
    return dict(D=D,Q=Q,Db=Db,E=E,S=S,N=N,t=t,K=K,L=L,records=tuple(records),
                mu=mu,l2_upper=F(3,2)*mu if mean and second else None,
                residual_l2_upper=mu if mean and second else None)


def ceil_div(a,b):return (a+b-1)//b


@dataclass(frozen=True)
class CoarseLock:
    B:int
    b:int
    D:int
    E:int
    S:int
    coset:int
    delta:F
    offset_numerator:int
    horizon:int
    target:int
    tail:tuple
    turn_bound:F
    chord_bound:F
    block_energy_lower:F
    tape:tuple


def coarse_lock(o,B,b,N,t,K,coset=0,extra=10):
    """Round in historical D_B, match Q and the declared coarse residue.
    This changes the B-entry; it is NOT a trajectory from U_0=0.
    """
    if B!=o.start or not 0<=b<=B or N<1 or t<0 or K<1 or extra<1 or B+N-1+t>o.end:
        raise ValueError("unpaid window")
    D=historical_conductor(o,B);Db=historical_conductor(o,b)
    E=lcm(Db,o.Q);assert D%E==0 and o.D%D==0
    S=D//E
    if S<2 or not 0<=coset<E or coset%o.Q:raise ValueError("no nontrivial bank-compatible coset")
    H=N-1+t
    lo,hi=tail_interval(B,H+extra);mid=(lo+hi)/2
    U=F(o.scaled[B],o.D);x=U+F(coset,D)+mid
    target=floor(x)+1;q=floor(S*(target-x))
    if (coset+E*q)%D==0:q+=1
    shift=F(coset+E*q,D)
    assert shift%1 and (D*shift-coset)%E==0
    assert (D*shift)%o.Q==0
    turn=16**H*(F(2,S)+hi-lo)
    assert abs(U+shift+lo-target)*16**H<=turn
    assert abs(U+shift+hi-target)*16**H<=turn
    chord=min(F(2),8*K*turn);lower=max(F(0),1-chord)**2
    z=o.D*(U+shift);assert z.denominator==1
    z=int(z);out=[z]
    for n in range(B+1,o.end+1):
        f=o.D*o.force(n);assert f.denominator==1
        z=16*z+int(f);out.append(z)
        assert (z-o.scaled[n])%o.Q==0
    return CoarseLock(B,b,D,E,S,coset,shift,int(D*shift),H,target,(lo,hi),
                      turn,chord,lower,tuple(out))


def selected_energy(o,B,N,t,K,L,scaled=None,grid=4096):
    """Separate selected evaluation with certified phase bounds and raw rows."""
    if not 1<=L<=N or K<1 or not o.start<=B<=B+N-1+t<=o.end:
        raise ValueError("unpaid window")
    vals=source_states(o) if scaled is None else tuple(scaled)
    rows=tuple(native_birth(o,n,t,vals,4) for n in range(B,B+N))
    blocks=[];lo=F(0);hi=F(0)
    for i in range(0,N,L):
        j=min(i+L,N)
        e=energy_intervals(tuple(r.completed for r in rows[i:j]),K,grid)
        weight=F(j-i,N);lo+=weight*e[0];hi+=weight*e[1]
        blocks.append((i,j,weight,e))
    return dict(rows=rows,blocks=tuple(blocks),energy=(lo,hi))


def clipped_period(S,k,L):
    """Return min(L,ord_(S/gcd(S,k))(16)); modulus one has period one.
    For a block of length <=L the clipped period completely determines
    the frequency coincidence partition.
    """
    if S<1 or S%2==0 or k<1 or L<1:raise ValueError("odd period grid")
    m=S//gcd(S,k)
    if m==1:return 1
    v=1
    for d in range(1,L):
        v=v*16%m
        if v==1:return d
    return L


def conditional_mode(rows,blocks,k,p,grid=4096):
    """Selected zero-fiber conditional energy interval at a clipped period.
    No averaging across actual chronology: retain all coherent group sums.
    """
    N=len(rows);lo=F(0);hi=F(0);marks=[]
    for i,j,w,_ in blocks:
        l=j-i
        groups=tuple(tuple(range(i+r,j,p)) for r in range(min(l,p)))
        details=[]
        for inds in groups:
            m=len(inds);weight=w*F(m*m,l*l)
            if m==1:a=b=F(1);receipt=()
            else:
                iv=tuple((k*rows[q].completed[0],k*rows[q].completed[1]) for q in inds)
                a,b,receipt=energy_intervals(iv,1,grid)
            lo+=weight*a;hi+=weight*b
            details.append((inds,weight,a,b,receipt))
        marks.append((i,j,tuple(details)))
    return lo,hi,tuple(marks)


def selected_shell_path(tower,Q,energy,B,K,L,grid=4096):
    """Candidate-centered branch E_r=lcm(Q,D_r), inside ONE late grid.
    Literal entry is zero displacement; comparison branch is translated.
    Changing coarse congruence is not changing the historic source state.
    Exact equal partitions give zero increment, otherwise bracket signed
    changes from calibrated group sums. No subtraction of terminal marks.
    """
    if B>=len(tower) or Q<1 or tower[B].D%Q or len(energy["rows"])<1:
        raise ValueError("invalid historical tower")
    D=tower[B].D;rows=energy["rows"];blocks=energy["blocks"];cache={}
    levels=[];events=[];last=None;positive=[F(0),F(0)];first=None
    for r in range(B+1):
        E=lcm(Q,tower[r].D);assert D%E==0
        S=D//E;periods=tuple(clipped_period(S,k,L) for k in range(1,K+1))
        levels.append((r,E,S,periods))
        if periods!=last:
            for k,p in enumerate(periods,1):
                if (k,p) not in cache:cache[k,p]=conditional_mode(rows,blocks,k,p,grid)
            lo=sum(cache[k,p][0] for k,p in enumerate(periods,1))
            hi=sum(cache[k,p][1] for k,p in enumerate(periods,1))
            if first is None:first=(lo,hi)
            if events:
                _,_,oldlo,oldhi,*_=events[-1]
                d=(lo-oldhi,hi-oldlo)
                positive[0]+=max(F(0),d[0]);positive[1]+=max(F(0),d[1])
            else:d=(F(0),F(0))
            events.append((r,periods,lo,hi,d))
            last=periods
    assert levels[-1][-1]==(1,)*K
    # The two calibrated routes can use different quantizations, hence
    # compare intervals by intersection, not identical rounded values.
    alo,ahi=energy["energy"]
    assert events[-1][2]<=ahi and alo<=events[-1][3]
    return dict(levels=tuple(levels),events=tuple(events),cache=cache,first=first,
                positive=tuple(positive),final=events[-1][2:4])
