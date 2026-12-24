"""Exact Oily–Pascal transcript, lattice recovery and signed tensor receipts."""
from fractions import Fraction as F
from math import comb, lcm, prod, factorial
from itertools import product
from pathlib import Path
import importlib.util
import json

spec=importlib.util.spec_from_file_location('hr_parent',
    Path(__file__).resolve().parent.parent/'principia_recursionis_holographicae/probe.py')
hr=importlib.util.module_from_spec(spec)
spec.loader.exec_module(hr)
wc=hr.wc; ar=hr.ar; pl=hr.pl
E=(1,2,4,8)
MASS=F(47,15)


def pole_force(n):
    return F(4,8*n-7)-F(2,8*n-4)-F(1,8*n-3)-F(1,8*n-2)


def den(n):
    return lcm(8*n-7,8*n-4,8*n-3,8*n-2)


def lattice(n):
    return lcm(3,2*n-1)


def pascal(ms):
    # Iterated forward difference, independent of the direct beta row.
    L=len(ms)-1
    row=[F(0)]*(L+1)
    d=list(ms)
    for q in range(L+1):
        k=L-q
        row[k]=(-1)**q*comb(L,k)*d[k]
        d=[b-a for a,b in zip(d,d[1:])]
    return row


def f(L,j,k):
    return F(comb(k,j),comb(L,j)) if k>=j else F(0)


def moments(row,J=None):
    L=len(row)-1
    J=L if J is None else J
    return [sum((f(L,j,k)*row[k] for k in range(j,L+1)),F()) for j in range(J+1)]


def beta_row(L,j):
    """Integral B_(L,k)(t^8) t^(8j) P(t) dt.
    Integrate monomial against beta kernel, then exact adjacent ratio.
    Does not call pole_force, pascal, or decoder.
    """
    out=[F() for _ in range(L+1)]
    for d,c in [(0,4),(3,-2),(4,-1),(5,-1)]:
        a=8*j+d+1
        val=F(c*factorial(L)*8**L,prod(a+8*i for i in range(L+1)))
        for k in range(L+1):
            out[k]+=val
            if k<L:
                val*=F(a+8*k,8*(k+1))
    assert all(v>0 for v in out)
    return out


def vrow(L,J):
    out=[F() for _ in range(L+1)]
    for j in range(J):
        out=[a+v/16**(j+1) for a,v in zip(out,beta_row(L,j))]
    return out


def flux_row(v):
    L=len(v)-2
    return [F(16*(L+1-k),L+1)*v[k]+F(15*(k+1),L+1)*v[k+1]
            for k in range(L+1)]


def transcript(N,L=None):
    L=N if L is None else L
    assert L>=N>=1
    D=(8*N)**4
    J=1
    while MASS/F(15*16**J)>F(1,128*D):
        J+=1
    Q=128*(L+1)*D
    v=vrow(L,J)
    row=[F((Q*x)//1,Q) for x in v]
    err=MASS/F(15*16**J)+sum((a-b for a,b in zip(v,row)),F())
    assert err<=F(1,64*D)
    return row,J,Q,err


def nearest(x,d):
    z=x*d
    assert z%1!=F(1,2), 'ambiguous lattice midpoint'
    return F((z+F(1,2))//1,d)


def decode(row,N,eps):
    assert len(row)>N and eps<F(1,32*(8*N)**4)
    ts=moments(row,N)
    rs=[16*ts[n-1]-ts[n] for n in range(1,N+1)]
    forces=[nearest(x,den(n)) for n,x in enumerate(rs,1)]
    return forces,rs


def sew(forces,seed=F(),edits=None):
    u=seed; H=1
    raw=[u]; corr=[u]; anchors=[F()]
    for n,r in enumerate(forces,1):
        e=F() if edits is None else edits[n-1]
        assert (e*lattice(n)).denominator==1
        u=16*u+r+e
        H=lcm(H,lattice(n))
        c=F((H*u)//1,H)
        raw.append(u); corr.append(c); anchors.append(u-c)
    return raw,corr,anchors


def folded(corr,B):
    return [(corr[n+1]/16)%1 for n in range(B,2*B)]


def signed_pairs(z):
    # independent direct rational kernel; parent uses integer common denominator.
    return [[sum((F(1,4)-min((s*x-t*y)%1,(t*y-s*x)%1)
                  for s,t in product(E,E)),F()) for y in z] for x in z]


def tensor(z):
    B=len(z)
    G,D=hr.folded_gram(z)
    P=hr.sums(G)
    def cell(a,b,c,d):
        return F(hr.rect(P,a,b,c,d),D*B*B)
    return [(cell(0,j,0,j),cell(j,B,j,B),cell(0,j,j,B))
            for j in range(B+1)]


def dark(z,K):
    """Exact group-algebra representative at a D-th root of unity.
    Real coefficient of L multiplied by signed complementary gate.
    """
    B=len(z)
    D=lcm(*(x.denominator for x in z))
    pol={}
    for i,x in enumerate(z):
        for j,y in enumerate(z):
            w=F(B-max(i,j),B**3)
            for s,t in product(E,E):
                a=int((s*x-t*y)*D)%D
                v=w*(F(1,4)-F(min(a,D-a),D))
                pol[0]=pol.get(0,F())+v
                for h in range(-K+1,K):
                    e=h*a%D
                    pol[e]=pol.get(e,F())-v*F(K-abs(h),K*K)
    return D,{k:v for k,v in pol.items() if v}


def check_tensor(z,T):
    B=len(z)
    G=signed_pairs(z)
    # Exact direct cumulative updates, independent of parent's 2D prefix sum.
    M=sum((sum(row,F()) for row in G),F())/B**2
    S=F(); C=F(); Ff=M
    assert T[0]==(S,Ff,C)
    for j in range(B):
        old_sh=sum(G[j][:j],F())/B**2
        old_fh=sum(G[j][j:],F())/B**2
        h2=G[j][j]/B**2
        S+=2*old_sh+h2
        Ff+=-2*old_fh+h2
        C+=old_fh-old_sh-h2
        assert T[j+1]==(S,Ff,C)
        assert S>=0 and Ff>=0 and S*Ff>=C*C
        assert S+Ff+2*C==M
        # oriented work identity and mixed Ward transport
        prev=T[j]
        assert (S+Ff-prev[0]-prev[1])/2==old_sh-old_fh+h2
        assert (S-Ff-prev[0]+prev[1])/2==old_sh+old_fh
        assert C-prev[2]==old_fh-old_sh-h2
    action=sum((a for a,b,c in T[1:]),F())/B
    assert action==wc.action(z)
    return action


def ppb(x):
    return (x*10**9)//1


def marks(B):
    ps,M=ar.bank(B); y=ar.shadow_y(B,M)
    ar.verify_shadow(B,y,ps,M)
    tape=ar.crt_marks(B,y,ps,M)
    return [F(*tape[n]) if n in tape else F() for n in range(1,2*B+1)],tape


def record(B):
    N=2*B
    row,J,Q,eps=transcript(N)
    force,approx=decode(row,N,eps)
    assert force==[pl.r(n) for n in range(1,N+1)]
    assert all(abs(a-b)<=16*eps for a,b in zip(approx,force))
    raw,corr,anc=sew(force)
    oracle=wc.history(B)
    assert raw==oracle[6] and corr==oracle[7]
    z=folded(corr,B); T=tensor(z); act=check_tensor(z,T)
    G,D=hr.folded_gram(z); P=hr.sums(G); mid=B//2
    defect=hr.meanenergy(P,D,0,B)-F(mid,B)**2*hr.meanenergy(P,D,0,mid)-F(B-mid,B)**2*hr.meanenergy(P,D,mid,B)
    assert 2*T[mid][2]==defect
    tape,td=marks(B)
    mr=pascal(tape+[F()])
    recovered=moments(mr)[:-1]
    assert recovered==tape
    rm,cm,am=sew(force,edits=recovered)
    alt=wc.history(B,td)
    assert rm==alt[6] and cm==alt[7] and am==anc
    zm=folded(cm,B); Tm=tensor(zm); amark=check_tensor(zm,Tm)
    seed=-raw[-1]/16**N
    _,lock,_=sew(force,seed=seed)
    zl=folded(lock,B); Tl=tensor(zl); alock=check_tensor(zl,Tl)
    assert act!=alock and act!=amark
    if B<=16:
        assert dark(z,4)==dark([(oracle[7][n+1]/16)%1 for n in range(B,N)],4)
    smallest_margin=min(F(1,2)-abs(a-b)*den(n) for n,(a,b) in enumerate(zip(approx,force),1))
    assert smallest_margin>F(1,4)
    return dict(B=B,terminal=N,tail_terms=J,quantization_denominator=Q,
                sufficient_uniform_error_bound=str(F(1,64*(8*N)**4)),
                max_rounding_error_in_lattice_units_upper_ppb=pl.ceilppb(F(1,2)-smallest_margin),
                exact_all_forces=True,exact_all_winding_and_cofactors=True,
                signed_tensor_exact_cuts=B+1,
                literal_action_floor_ppb=ppb(act),
                literal_midpoint_cross_floor_ppb=ppb(T[B//2][2]),
                literal_negative_cross_cuts=sum(c<0 for _,_,c in T),
                same_row_changed_seed_action_floor_ppb=ppb(alock),
                marked_common_shadow_action_floor_ppb=ppb(amark),
                marked_midpoint_cross_floor_ppb=ppb(Tm[B//2][2]),
                marked_pascal_l1_numerator_bits=sum(map(abs,mr)).numerator.bit_length())


def receipt():
    return [record(B) for B in (8,16,32,64,128)]


if __name__=='__main__':
    print(json.dumps(receipt(),indent=2))
