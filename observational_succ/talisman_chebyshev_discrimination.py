"""Exact rational-turn probes for signed causal Chebyshev discrimination.

No floating trigonometric evaluation; pointwise phase equality and finite
harmonic rank are exact. Continuous energy limits are paper theorems.
"""
from fractions import Fraction as F
from math import gcd
from observational_succ.duck_bbp import forcing
from observational_succ.talisman_overlap import signed_taps
from observational_succ.talisman_tensor import gamma_one, gamma_inverse
from observational_succ.talisman_entanglement import nat_address


def half_distance(x):
    """Distance in turns to (1/2) Z."""
    z=(2*F(x))%1
    return min(z,1-z)/2


def cosine_equal(x,y):
    x,y=F(x),F(y)
    return (x-y).denominator==1 or (x+y).denominator==1


def sheet_step(theta,twist,b=16):
    """Observe cos before/after the exact power/rotation of two mirror sheets."""
    if type(b) is not int or b<1: raise ValueError("positive integral fold")
    theta,twist=F(theta),F(twist)
    left=b*theta+twist; right=-b*theta+twist
    d=half_distance(twist); e=half_distance(b*theta)
    split=not cosine_equal(left,right)
    assert split==bool(d and e)
    coalesced=(left-right).denominator==1
    assert coalesced==(e==0)
    # |cos(2pi left)-cos(2pi right)|=2|sin(2pi twist)sin(2pi b theta)|.
    # 4 d <= |sin(2pi x)| <= 8 d, using pi<4.
    return dict(theta=theta,twist=twist,b=b,left=left,right=right,
                left_phase=left%1,right_phase=right%1,
                left_winding=left//1,right_winding=right//1,
                split=split,coalesced=coalesced,distances=(d,e),
                gap_lower=32*d*e,gap_upper=min(F(2),128*d*e))


def lag_sheets(theta,twists,b=16):
    """Exact Gamma composition, all ordered forces and both unreduced sheets."""
    if type(b) is not int or b<1: raise ValueError("positive integral fold")
    theta=F(theta);twists=tuple(map(F,twists))
    left,right=theta,-theta;g=F(0);rows=[]
    for k,t in enumerate(twists,1):
        left=b*left+t;right=b*right+t;g=b*g+t
        z=sheet_step(theta,g,b**k)
        assert (z["left"],z["right"])==(left,right)
        rows.append(dict(clock=k,mark=nat_address((45,k)),force=t,accumulated=g,**z))
    return tuple(rows)


def harmonic_rank(twist,H):
    """Rank of odd response to even harmonics C_1,...,C_H."""
    if type(H) is not int or H<0: raise ValueError("nonnegative aperture")
    t=F(twist);q=t.denominator;m=q//gcd(q,2)
    inactive=tuple(h for h in range(1,H+1) if (2*h*t).denominator==1)
    assert inactive==tuple(range(m,H+1,m))
    return dict(twist=t,H=H,period=m,inactive=inactive,
                rank=H-H//m,
                harmonic_turns=tuple((h,h*t) for h in range(1,H+1)))


def laurent_seam():
    """Independent exact formal Laurent test of cos(A+B)-cosA cosB."""
    def multiply(a,b):
        out={}
        for (i,j),x in a.items():
            for (k,l),y in b.items():
                key=(i+k,j+l);out[key]=out.get(key,F(0))+x*y
        return {k:v for k,v in out.items() if v}
    ca={(1,0):F(1,2),(-1,0):F(1,2)}
    cb={(0,1):F(1,2),(0,-1):F(1,2)}
    cab={(1,1):F(1,2),(-1,-1):F(1,2)}
    diff=dict(cab)
    for k,z in multiply(ca,cb).items():diff[k]=diff.get(k,F(0))-z
    rhs=multiply({(1,0):F(1,2),(-1,0):F(-1,2)},
                 {(0,1):F(1,2),(0,-1):F(-1,2)})
    assert diff==rhs
    return tuple((k,v) for k,v in sorted(diff.items()))


def two_step_seam(t1,t2,h=1,b=16):
    """Even compression seam for first F1 then F2, on mode h."""
    if type(h) is not int or h<1 or type(b) is not int or b<1:
        raise ValueError("positive harmonic and fold")
    a=b*h*F(t1);c=h*F(t2)
    return dict(first=F(t1),second=F(t2),h=h,b=b,turns=(a,c),
                total=a+c,nonzero=bool(half_distance(a)*half_distance(c)),
                signed_laurent=laurent_seam())


def native_fold(N,H):
    """Literal original-zero four-pole positive forcing, not RTP negative clock."""
    if type(N) is not int or N<1: raise ValueError("positive native prefix")
    taps=tuple(signed_taps(n) for n in range(1,N+1))
    forces=(F(0),)+tuple(sum(row,F(0)) for row in taps)
    states=gamma_one(forces)
    assert gamma_inverse(states)==forces
    rows=[]
    for n in range(1,N+1):
        t=forces[n]; assert t==forcing(n)
        s=sheet_step(states[n-1],t)
        assert s["left"]==states[n]
        assert half_distance(t)>0
        if n>=4:
            assert F(31,512*n*n)<=t<=F(47,15*n*n)<F(1,4)
        rows.append(dict(mark=nat_address((46,n)),clock=n,
                         taps=tuple((nat_address((46,n,j)),z) for j,z in enumerate(taps[n-1])),
                         state_before=states[n-1],state_after=states[n],
                         scaled_force=n*n*t,sheet=s,
                         rank=harmonic_rank(t,H)))
    return tuple(rows)


def wrong_seed_prefix(N):
    """Rational finite wrong-seed control: identical literal forcing, terminal zero.
    Moves the origin with N; NOT an authentic source. The paper also supplies
    the fixed real seed -alpha with entire future equal to minus the tail.
    """
    from observational_succ.duck_bbp import tail_interval
    if type(N) is not int or N<1: raise ValueError("positive prefix")
    f=tuple(forcing(n) for n in range(1,N+1))
    initial=-sum((v/F(16)**n for n,v in enumerate(f,1)),F(0))
    states=gamma_one((initial,)+f)
    assert states[-1]==0 and gamma_inverse(states)==(initial,)+f
    rows=[]
    for n,z in enumerate(states):
        lo,hi=tail_interval(n,N-n)
        assert z==-lo and -hi<=z<=0
        rows.append(dict(clock=n,mark=nat_address((47,N,n)),state=z,
                         forcing=f[n-1] if n else None,tail_interval=(lo,hi)))
    return dict(N=N,initial=initial,rows=tuple(rows))


def inverse_fibre(beta,twist,degree):
    """Circle antecedents of a cosine endpoint under the marked monomial map.
    The unwrapped winding is NOT recovered by this finite fibre.
    """
    if type(degree) is not int or degree<1: raise ValueError("positive degree")
    beta,twist=F(beta),F(twist)
    signs=(1,) if half_distance(beta)==0 else (1,-1)
    rows=tuple(dict(sign=s,deck=j,theta=((s*beta-twist+j)/degree)%1)
               for s in signs for j in range(degree))
    assert len({r["theta"] for r in rows})==len(rows)
    assert all(cosine_equal(degree*r["theta"]+twist,beta) for r in rows)
    return dict(beta=beta,twist=twist,degree=degree,rows=rows,
                count=len(rows),extra_bits=(len(rows)-1).bit_length())
