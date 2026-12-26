"""Exact born-envelope restarts, fresh-primary exclusion, and two-clock curves.

Fractions and modular arithmetic certify finite identities. Ridge norms
are explicitly finite numerical diagnostics; no external digit data.
"""
from fractions import Fraction as F
from math import gcd, isqrt, lcm
from pathlib import Path
import importlib.util
import json

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("absolutae_probe", HERE/"absolutae_probe.py")
A = importlib.util.module_from_spec(spec); spec.loader.exec_module(A)
RP, CP, DC = A.RP, A.CP, A.RP.DC
b = 16


def born_envelopes(s):
    H = M = 1
    for n in range(1, s+1):
        H = lcm(H, 2*n-1)
        M = lcm(M, 2*n-1, 4*n-1, 8*n-7, 8*n-3)
    return H, M


def strip15(Q):
    for p in (3, 5):
        while Q % p == 0:
            Q //= p
    return Q


def odd_floor_seed(x, Q):
    k = (Q*x).__floor__()
    return F(k if k % 2 else k-1, Q)


def restart_control(B, normalized=False):
    z = A.fixture(B, 1)
    U, raw, q, d = z["U"], RP.raw_cofactor(z["U"]), z["q"], z["d"]
    s, N = z["clocks"][0], z["Nend"]
    H, M = born_envelopes(s)
    Q = strip15(born_envelopes(s-1)[0] if normalized else M)
    assert M % Q == 0 and gcd(Q, 30) == 1
    if normalized:
        assert H % Q == 0
    delta = odd_floor_seed(-U[N]/b**(N-s), Q)
    assert delta.numerator % 2 and (delta/b).denominator % 2 == 0
    # Absolute winding is retained; no earlier odd-denominator predecessor.
    assert (U[s-1]+delta/b).denominator % 2 == 0
    changed = [U[n]+b**(n-s)*delta for n in range(s, N+1)]
    for n in range(s, N+1):
        diff = changed[n-s]-U[n]
        assert Q % diff.denominator == 0
        assert RP.ppart(diff, 3) == RP.ppart(diff, 5) == 0
        if n>s:
            assert changed[n-s]-b*changed[n-s-1] == DC.r(n)
        if normalized:
            Hn, th, _, m, _, c = raw[n]
            assert (Hn*changed[n-s]) % 1 == th
            assert (Hn*changed[n-s]-m-th).denominator == 1
            if n:
                lam = Hn//raw[n-1][0]
                assert int(Hn*diff) % lam == 0
    target_L = 2*B//3 if normalized else B
    L = target_L
    while L>0 and Q < 2*b**(B+L-2-s)*B*B:
        L -= 1
    assert L>0
    # Actual birth-relative query t-J, J=1. Finite completion error
    # |T_N| <= 1/(8N+1)^2, inherited CA-06 bound.
    errors = [abs(U[N]/b**(N-t+1)+b**(t-1-s)*delta)
              + F(1,b**(N-t+1)*(8*N+1)**2)
              for t in range(B,B+L)]
    assert max(errors) <= F(2,B*B)
    phase = [CP.char(q*b*changed[n-s]+D) for n,D in zip(z["clocks"],z["D"])]
    return {"B":B,"cut":s,"normalized":normalized,"bits":Q.bit_length(),
            "locked_queries":L,"target_queries":target_L,"exact_phase_error_bound":str(max(errors)),
            "odd_predecessor_rejected":True,"all_suffix_raw_envelopes_kept":True,
            "all_suffix_normalized_birth_reports_kept":normalized,
            "ridge_norm2_numeric":A.norm2(A.project(phase,max(1,B//32))),
            "completed_prefix_trace_modulus_numeric":abs(sum(
              CP.char(U[N]/b**(N-t+1)+b**(t-1-s)*delta)
              for t in range(B,B+L))/L),
            "calibration_only":True}


def isprime(p):
    return p>=2 and all(p%d for d in range(2,isqrt(p)+1))


def birth(p):
    if not isprime(p) or p<=3:
        raise ValueError("odd prime >3 required")
    if p%8==1: return (p+7)//8, 5, F(4)
    if p%8==5: return (p+3)//8, -3, F(-1)
    return (p+1)//4, -5, F(-1,2)


def fresh_probe(p,h=1):
    n,a,w=birth(p)
    if p<1024 or h%p==0:
        raise ValueError("nonvacuous guarded prime, unit harmonic")
    L=isqrt(p)//32
    U=CP.rational_history(n+L+1)
    q=h*b**3
    residue=int(w.numerator*pow(w.denominator,-1,p))%p
    for j in range(-L,L+1):
        m=n+j
        assert ((16*m-9)**2-73)%p
        W=q*(b*U[m-1]+A.C.conic(m))
        if j<=0:
            assert RP.ppart(W,p)==0
        else:
            assert RP.ppart(W,p)==F(q*pow(b,j,p)*residue%p,p)
    assert RP.ppart(DC.r(n),p)==F(residue,p)
    return {"p":p,"clock":n,"guard_radius":L,"newborn_residue":residue,
            "checked_rows":2*L+1,"unit_harmonic":h}


def guard_coverage(B):
    R=isqrt(B)//32
    assert R>0
    limit=8*B
    prime=bytearray(b"\x01")*(limit+1)
    prime[0:2]=b"\x00\x00"
    for p in range(2,isqrt(limit)+1):
        if prime[p]:
            prime[p*p:limit+1:p]=b"\x00"*((limit-p*p)//p+1)
    diff=[0]*(B+1);N=0
    for p in range(4*B+4*R,8*B-8*R+1):
        if prime[p] and p%4==3:
            n=(p+1)//4
            assert B<=n+1<=n+R<2*B
            diff[n+1-B]+=1;diff[n+R+1-B]-=1
            N+=1
    f=cover=total=mx=0
    for a in diff[:-1]:
        f+=a;cover+=int(f>0);total+=f;mx=max(mx,f)
    assert total==N*R and f+diff[-1]==0 and cover*mx>=total
    return {"B":B,"radius":R,"prime_births":N,"incidences":total,
            "max_multiplicity":mx,"covered":cover,"fraction":str(F(cover,B)),
            "finite_only":True}


def E_rhs(x): return x*(x*x+110*x+5329)
def square(x,p): return x*x%p

def points(p):
    return [(x,y) for x in range(p) for y in range(p)
            if (y*y-E_rhs(x))%p==0]


def hensel_g(k):
    g=4; m=11
    for _ in range(1,k):
        g+=m*(-((g*g-g-1)//m)*pow(2*g-1,-1,11)%11)
        m*=11
    assert (g*g-g-1)%m==0
    return g


def f121_probe():
    # F11[i], i^2=2; 2 is a quadratic nonresidue modulo 11.
    p=11
    def add(a,b): return ((a[0]+b[0])%p,(a[1]+b[1])%p)
    def mul(a,b): return ((a[0]*b[0]+2*a[1]*b[1])%p,(a[0]*b[1]+a[1]*b[0])%p)
    assert pow(2,5,11)==10
    elems=[(a,b) for a in range(p) for b in range(p)]
    squares={}
    for y in elems:
        squares.setdefault(mul(y,y),[]).append(y)
    count=1+sum(len(squares.get(mul(x,add(add(mul(x,x),mul((110%p,0),x)),(5329%p,0))),[])) for x in elems)
    assert count==144
    for n in range(p):
        a=((16*n-9)**2-73)%p
        b=((16*(n+1)-9)**2-73)%p
        assert a and b and len(squares[(a,0)])==len(squares[(b,0)])==2
    return count

def field_probe():
    rivals=[]
    for p in (11,19):
        g=15%p
        assert (g*g-g-1)%p==0 and (g*g-16)%p==0
        roots=[n for n in range(p) if ((16*n-9)**2-73)%p==0]
        rivals.append({"p":p,"g":g,"conic_poles":roots,"E_points":len(points(p))+1})
    # Full two-sheet model: exact transformations on chart v !=0, v^2 !=64, X !=0.
    checked=0
    for p in (5,7,11,13,19,23,41):
        for u in range(p):
            for y0 in range(p):
                if (y0*y0-((u-8)**2-73))%p:continue
                for y1 in range(p):
                    if (y1*y1-((u+8)**2-73))%p:continue
                    v=(y1+y0)*pow(2,-1,p)%p
                    w=(y1-y0)*pow(2,-1,p)%p
                    assert (v*w-8*u)%p==0
                    assert ((v*v-64)*(w*w-64)-64*73)%p==0
                    z=w*(v*v-64)*pow(8,-1,p)%p
                    assert (z*z-(v*v+9)*(v*v-64))%p==0
                    X=(2*(z+v*v)-55)%p;Y=2*v*X%p
                    assert (Y*Y-E_rhs(X))%p==0
                    if X and (v*v-64)%p:
                        vv=Y*pow(2*X,-1,p)%p
                        zz=((X+55)*pow(2,-1,p)-vv*vv)%p
                        ww=8*zz*pow(vv*vv-64,-1,p)%p
                        assert (vv,ww)==(v,w)
                        assert ((vv*ww*pow(8,-1,p))%p,(vv-ww)%p,(vv+ww)%p)==(u,y0,y1)
                        checked+=1
    lifts=[]
    for k in range(1,7):
        g=hensel_g(k);M=11**k
        rho=g*g*pow(16,-1,M)%M
        order=11**(k-1)
        assert pow(rho,order,M)==1
        if k>1:
            assert pow(rho,order//11,M)!=1
            assert (g*g-16)%121!=0
        lifts.append({"depth":k,"golden_root":g,"ratio":rho,"ratio_order":order})
    return {"rivals":rivals,"sheet_birational_checks":checked,
            "F11_points":points(11),"F11_order":12,"F121_order":f121_probe(),
            "F5_order":len(points(5))+1,"golden_lifts":lifts}


def main():
    print(json.dumps({"status":"proved local arithmetic and geometric maps; selected zero-origin gate OPEN",
        "restarts":[restart_control(B,mode) for B in (128,256,512) for mode in (False,True)],
        "fresh":[fresh_probe(p,h) for p,h in ((1031,1),(1061,1),(4099,-1),(4129,5),(8191,1))],
        "field":field_probe(),"guard_coverage":[guard_coverage(B) for B in (16384,65536,262144)]},indent=2,sort_keys=True))


if __name__=="__main__":main()
