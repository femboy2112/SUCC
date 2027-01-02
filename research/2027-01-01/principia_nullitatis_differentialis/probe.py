"""Deterministic exact controls; Python standard library only."""
from fractions import Fraction as Q
from math import comb, prod
import json
from pathlib import Path

def B(n, k):
    return comb(n, k) if 0 <= k <= n else 0

def diff(xs, mod):
    return [(b-a) % mod for a,b in zip(xs, xs[1:])]

def residues(x, m):
    return x.numerator * pow(x.denominator, -1, m) % m

def run():
    count=0
    # Test the entire Newton coefficient recovery, not only the fitted last term.
    for m in (2,3,4,5,8,9,17,25):
        for r in range(15):
            for a in range(m):
                ys=[(a*B(n,r+1))%m for n in range(2*r+6)]
                for d in range(r+2):
                    assert ys[0] == (a if d==r+1 else 0)
                    assert all(v == a*B(n,r+1-d)%m for n,v in enumerate(ys))
                    ys=diff(ys,m); count+=1
    # Explicit one-tick flow of the hidden Newton coefficient. Over any
    # ring this is a unitriangular shift, not a differentiation by division.
    shift_checks=0
    for m in (2,3,4,5,8,9,17):
        for r in range(12):
            for a in range(m):
                jet=[0]*(r+1)+[a]
                nxt=[(jet[i]+jet[i+1])%m for i in range(r+1)]+[jet[-1]]
                assert jet[:r+1]==[0]*(r+1)
                assert nxt[:r+1]==[0]*r+[a]
                # Square-zero unit algebra (1+c eta)(1+d eta)=1+(c+d)eta.
                for b in range(m):
                    def mul(x,y):
                        return (x[0]*y[0]%m,(x[0]*y[1]+x[1]*y[0])%m)
                    assert mul((1,a),(1,b))==(1,(a+b)%m)
                    assert mul((1,a),(1,-a%m))==(1,0)
                    assert mul((1,a*B(b+1,r+1)%m),
                               (1,-a*B(b,r+1)%m))==(1,a*B(b,r)%m)
                    shift_checks+=1
    # Authentic, unreset BBP recurrence including separated signed lanes.
    us=[Q(0)]; lanes=[Q(0)]*4
    for n in range(1,512):
        vals=[Q(a,8*n-7+s) for a,s in zip((4,-2,-1,-1),(0,3,4,5))]
        lanes=[16*u+v for u,v in zip(lanes,vals)]
        u=16*us[-1]+sum(vals)
        assert sum(lanes)==u and u.denominator%2==1
        us.append(u)
    cube_count=0; returns=0
    for k in range(1,6):
        for d in range(1,5):
            size=2**(k+d)
            nmax=size
            assert len(set(residues(u,size) for u in us[:nmax]))==size
            fiber=[n for n in range(nmax) if residues(us[n],2**k)==0]
            assert fiber==[j*2**k for j in range(2**d)]
            # Conjugate XOR of true return address by actual BBP residue.
            f={j:residues(us[n],size) for j,n in enumerate(fiber)}
            inv={v:j for j,v in f.items()}
            def T(v,h): return f[inv[v]^h]
            for v in f.values():
                for a in range(2**d):
                    for b in range(2**d):
                        assert T(T(v,a),b)==T(v,a^b)
                        cube_count+=1
            for j in range(2**d):
                bits=tuple(B(j,2**b)%2 for b in range(d))
                assert sum(x<<b for b,x in enumerate(bits))==j
        rows=[]
        for j in range(16):
            n=j*2**k
            chi=(-1)**(residues(us[n],2**(k+1))//2**k)
            psi=(-1)**B(j,2)
            psi_next=(-1)**B(j+1,2)
            assert chi==(-1)**j==psi_next*psi
            rows.append((chi,psi)); returns+=1
        assert len(set(rows[:4]))==4
        assert all(rows[j]==rows[j%4] for j in range(16))
        assert prod(x[0] for x in rows[:2])==-1  # period-two primitive impossible
    # Null rotation law with integer carry. Characteristic-two adverse control.
    def q(u,x,v): return u*v-x*x
    def T(a,s):
        u,x,v=s
        return (u,x+a*u,v+2*a*x+a*a*u)
    lorentz=0
    for u in range(-3,4):
        for x in range(-3,4):
            for v in range(-3,4):
                s=(u,x,v)
                for a in range(-3,4):
                    for b in range(-3,4):
                        assert q(*T(a,s))==q(*s)
                        assert T(b,T(a,s))==T(a+b,s)
                        assert T(-a,T(a,s))==s
                        lorentz+=1
    pair_ranks={}
    for p in (2,3,5,7,11,17):
        cells={(T(a,(0,1,0))[2]%p,T(b,(0,1,0))[2]%p) for a in (0,1) for b in (0,1)}
        assert len(cells)==(1 if p==2 else 4)
        pair_ranks[str(p)]=len(cells)
    # Independent finite transforms: product of exponential Laplace
    # transforms vs integrate the maximum distribution's exact polynomial.
    beta_checks=0
    for N in range(1,33):
        for z in range(0,9):
            a=prod(Q(n,n+z) for n in range(1,N+1))
            b=N*sum(Q((-1)**j*comb(N-1,j),z+j+1) for j in range(N))
            assert a==b
            beta_checks+=1
    # Tail bound for centered log memory; exact finite rational checks.
    variance_checks=0
    for N in (1,2,3,7,16,31,64,127,256):
        total=Q(0)
        for n in range(N+1,2*N+2):
            total+=Q(1,n*n)
            assert total<Q(1,N)-Q(1,n)
            variance_checks+=1
    return {"schema":"ND-01 through ND-04 exact controls v1","newton_difference_rows":count,"one_tick_square_zero_checks":shift_checks,
            "authentic_BBP_marks":len(us),"authentic_fiber_conjugation_law_checks":cube_count,
            "authentic_return_primitive_checks":returns,"first_four_chi_psi":[[1,1],[-1,1],[1,-1],[-1,-1]],
            "lorentz_integer_composition_checks":lorentz,"two_lane_joint_cells_mod_p":pair_ranks,
            "finite_beta_product_checks":beta_checks,"centered_variance_tail_checks":variance_checks,
            "scope":"Finite calibration only. Return cube moves chronological marks; Lorentz product is a model; no actual period-comparison lift or precision/rank theorem."}

if __name__=="__main__":
    print(json.dumps(run(),indent=2,sort_keys=True))
