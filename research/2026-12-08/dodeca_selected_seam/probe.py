from fractions import Fraction as F
from math import lcm, isqrt, prod, comb
from itertools import permutations
import json

D=(0,3,4,5); W=(4,-2,-1,-1)
def R(a): return sum((F(w,a+d) for w,d in zip(W,D)),F(0))
def low(a): return F(615*a+2486,a*(41*a*a+327*a+622))
def high(a): return F(18645*a+76603,1243*a**3+9996*a*a+19181*a-60)
def Q(a): return prod(a+d for d in D)
def e_low(a): return F(120,Q(a)*(41*a*a+327*a+622))
def e_high(a): return F(14400,Q(a)*(1243*a**3+9996*a*a+19181*a-60))
def C(a,j,f): return sum(((-1)**k*comb(j,k)*f(a+8*k) for k in range(j+1)),F(0))
def det(M):
    n=len(M)
    return sum((-1)**sum(p[i]>p[j] for i in range(n) for j in range(i+1,n))*prod(M[i][p[i]] for i in range(n)) for p in permutations(range(n)))
def laurent(numer,denom,n):
    # input ascending coefficients of reversed polynomials in t=1/a
    out=[]
    for k in range(n):
        out.append(F((numer[k] if k<len(numer) else 0)-sum(denom[i]*out[k-i] for i in range(1,min(k+1,len(denom)))),denom[0]))
    return out

def beta_num(k,H):
    k%=H
    return H*H-6*k*(H-k)

def energy_num(values,H):
    v=sorted(values); n=len(v)
    gap=sum((2*i-n+1)*x for i,x in enumerate(v))
    sq=n*sum(x*x for x in v)-sum(v)**2
    return n*n*H*H-12*(H*gap-sq)

def bound_pass(C,A,delta2):
    # sqrt(C) <= sqrt(A)+sqrt(delta2), exactly.
    assert C>=0 and A>=0 and delta2>=0
    u=C-A-delta2
    return u<=0 or u*u<=4*A*delta2

def tail(n,K=12): return sum((F(1,16**j)*R(8*(n+j)-7) for j in range(1,K+1)),F(0))

def phase_bank(B):
    L=isqrt(B); N=2*B+4*(L-1)
    kicks=[R(8*n-7) for n in range(1,N+1)]
    H=lcm(*(r.denominator for r in kicks))
    vals=[0]
    for r in kicks: vals.append((16*vals[-1]+r.numerator*(H//r.denominator))%H)
    base=F(energy_num(vals[B:2*B],H),6*H*H*B*B)
    out={}
    for s in (1,3,4):
        A=F(sum(energy_num([vals[n+s*i] for i in range(L)],H) for n in range(B,2*B)),6*H*H*B*L*L)
        S=F(1,6*L)+F(2,L*L)*sum((L-d)*F(sum(beta_num(vals[n+s*d]-vals[n],H) for n in range(B,2*B)),6*H*H*B) for d in range(1,L))
        shift=F(s*(L-1)*(L-2),12*B*L)
        error=min(F(L-1,L*(8*B+1)**2),F(16*s*(L*L-1),3*L*(8*B+1)**3))
        assert abs(A-S)<=shift
        delta2=F(s*s*(L-1)**2,6*B*B)
        assert bound_pass(max(F(0),base-F(2,(8*B+1)**2)),A+error,delta2)
        # Direct raw Hilbert VdC with endpoint transport, no analytic tails needed.
        assert bound_pass(base,A,delta2)
        # Locked seed x_n=-T_n. Exact truncated rational tails give a lower certificate.
        # b(d)>=1/6-|d| and all pair gaps are at most the proven tail upper bound.
        locked_floor=F(1,6)-F(1,(8*B+1)**2)
        assert A<locked_floor
        out[str(s)]={'window_energy':format(float(A),'.10g'),'signed_lag_energy':format(float(S),'.10g'),'tail_error_upper':format(float(error),'.10g'),'end_shift_upper':format(float(shift),'.10g'),'locked_lower':format(float(locked_floor),'.10g')}
    # Independent Fraction check, direct double sum on a small window and direct rational recurrence.
    if B==79:
        u=F(0); vs=[u]
        for r in kicks:
            u=(16*u+r)%1;vs.append(u)
        assert all(v==F(k,H) for v,k in zip(vs,vals))
        for s in (1,3,4):
            for n in (B,B+1,2*B-1):
                v=[vs[n+s*i] for i in range(L)]
                direct=sum(((d:=((x-y)%1))**2-d+F(1,6) for x in v for y in v),F(0))/(L*L)
                assert direct==F(energy_num([vals[n+s*i] for i in range(L)],H),6*H*H*L*L)
    return {'B':B,'L':L,'raw_energy':format(float(base),'.10g'),'lag_banks':out,'denominator_bits':H.bit_length()}

def v2(q):
    assert q!=0
    n=abs(q.numerator); d=q.denominator
    return (n&-n).bit_length()-(d&-d).bit_length()

def main():
    M=[sum(w*d**k for w,d in zip(W,D)) for k in range(8)]
    assert det([[M[i+j] for j in range(4)] for i in range(4)])==-115200
    assert det([[M[i+j] for j in range(3)] for i in range(3)])==9944
    # Reversed-polynomial series at infinity, independent of direct partial fractions.
    orig=[(-1)**k*m for k,m in enumerate(M)]
    lower=laurent([0,0,615,2486],[41,327,622],8)[1:]
    upper=laurent([0,0,18645,76603],[1243,9996,19181,-60],9)[1:]
    assert lower[:5]==orig[:5] and lower[5]!=orig[5]
    assert upper[:6]==orig[:6] and upper[6]!=orig[6]
    # The unrestricted moment-fit polynomial has three real roots in disjoint brackets.
    p=lambda x:1243*x**3-9996*x*x+19181*x+60
    assert p(-1)<0<p(0) and p(3)>0>p(4) and p(5)>0
    q=lambda x:41*x*x-327*x+622
    assert q(3)>0>q(4) and q(5)>0
    comparisons=0
    for a in range(1,65):
        assert low(a)<R(a)<high(a)
        assert R(a)-low(a)==e_low(a) and high(a)-R(a)==e_high(a)
        for j in range(7):
            assert C(a,j,R)-C(a,j,low)==C(a,j,e_low)>0
            assert C(a,j,high)-C(a,j,R)==C(a,j,e_high)>0
            comparisons+=2
    # Local-versus-real hiding: zero-seeded chronological residuals preserve v2.
    ul=uh=F(0); binary_checks=0
    for n in range(1,513):
        a=8*n-7
        el=e_low(a); eh=e_high(a)
        assert v2(el)==-1 and v2(eh)==0
        ul=16*ul+el; uh=16*uh+eh
        assert v2(ul)==-1 and v2(uh)==0
        binary_checks+=4
    # Exact raw lag algebra, and the finite-tail cancellation bound.
    tail_checks=0
    for n in range(1,33):
        for s in (1,3,4,12):
            D0=tail(n)-tail(n+s)
            assert 0<D0<F(16*s,(8*n+1)**3)
            # finite tail recurrence defect is exactly the terminal kick
            assert 16*tail(n)-tail(n+1)-R(8*(n+1)-7)==-F(1,16**12)*R(8*(n+13)-7)
            tail_checks+=1
    print(json.dumps({'moments':M,'H3':9944,'H4':-115200,'extruded_mass_checks':comparisons,'tail_checks':tail_checks,'binary_checks':binary_checks,'shells':[phase_bank(B) for B in (79,149,293,587)]},indent=2,sort_keys=True))

if __name__=='__main__':main()
