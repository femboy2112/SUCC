"""Independent exact finite source and symbolic scalar-tensor checks."""
from fractions import Fraction as Q
from math import gcd, lcm
import json
import sympy as s


def forcing(n):
    return 60*Q(1,8*n-7)-30*Q(1,8*n-4)-15*Q(1,8*n-3)-15*Q(1,8*n-2)


def v(n,p):
    n=abs(n); k=0
    assert n
    while n%p==0:
        n//=p; k+=1
    return k


def main():
    out=dict(cofinal=0,activation=0,screen_seeds=0,hidden_phase=0,null_identities=0,scalar_obstruction=0,old_active=0,old_vertices=0,general_no_go=0)
    for p in (3,5,7,11,17,31,101):
        for k in (1,2,3,4):
            n=(p**(2*k)+7)//8
            g=forcing(n)
            assert v(g.numerator,p)-v(g.denominator,p)==v(60,p)-2*k
            out['cofinal']+=1
    R=Q(0); D=1; rows=[]
    for n in range(1,258):
        g=forcing(n); D=lcm(D,g.denominator); R=16*R+g
        K=16**n*D; c=int(D*g); x=int(D*R)%K
        rows.append((R,D,K,c,x))
    for N in (33,65,129,257):
        KN=rows[N-1][2]; last=0; oldK=1
        for R,D,K,c,x in rows[:N]:
            assert K%oldK==0
            assert x*(KN//K)==(last+c*(KN//K))%KN
            last=x*(KN//K); oldK=K; out['activation']+=1
        # Same-forcing, same terminal denominator and complete elapsed binary
        # register, without pretending the alternative is the zero seed.
        R,D,_,_,_=rows[N-1]; q=R.denominator; a=R.numerator
        Q0=1; z=q
        for p in (3,5):
            while z%p==0: z//=p; Q0*=p
        E=q//Q0; u=a*pow(Q0,-1,E)%E
        for k in range(32):
            if gcd(u+16**N*k,E)!=1: continue
            alt=R+16**N*Q(k,E)
            assert alt.denominator==q
            assert (alt.numerator-a)%16**N==0
            assert alt.numerator*pow(E,-1,Q0)%Q0==a*pow(E,-1,Q0)%Q0
            out['screen_seeds']+=1
        B=(N-1)//2; L=gcd(E,rows[B-1][1]); C=E//L
        for k in range(8):
            if gcd(u+16**N*C*k,E)!=1: continue
            alt=R+16**N*Q(k,L)
            assert alt.denominator==q and (alt.numerator-a)%16**N==0
            out['old_active']+=1
            for n in range(B,N+1):
                Rn,Dn,_,_,_=rows[n-1]
                shifted=Rn+16**n*Q(k,L)
                assert Dn%shifted.denominator==0
                assert int(Dn*(shifted-Rn))%16**n==0
                out['old_vertices']+=1
    # Exact root-of-unity cancellation certificate on a hidden lift fiber.
    for K0,K1 in ((1,16),(3,48),(15,240),(9,45)):
        M=K1//K0
        for d in range(K1):
            order=M//gcd(d,M)
            hist=[0]*M
            for j in range(M): hist[j*d%M]+=1
            assert sum(c>0 for c in hist)==order
            assert all(c in (0,M//order) for c in hist)
            assert (order==1)==(d%M==0)
            out['hidden_phase']+=1
    a,x,r=s.symbols('a x r',positive=True)
    g=s.Matrix([[r/a**2,1],[1,(r-1)/x**2]])
    inv=g.inv(); cs=(a,x)
    gamma=[[[s.factor(sum(inv[i,l]*(s.diff(g[l,k],cs[j])+s.diff(g[l,j],cs[k])-s.diff(g[j,k],cs[l])) for l in range(2))/2) for k in range(2)] for j in range(2)] for i in range(2)]
    delta=1-r*(r-1)/(a*x)**2
    assert s.factor(gamma[0][0][0]-r*(r-1)/(a**3*x**2*delta))==0
    assert s.factor(gamma[0][1][1]+(r-1)/(x**3*delta))==0
    assert gamma[0][0][1]==0
    out['null_identities']+=3
    # After the two-null-direction equations force F*Phi constant, the
    # Einstein-frame base is Phi^-2*g. Its curvature is nonzero at the horizon.
    yh=r-s.Rational(1,2)
    rho=2*r*(r-1)*(a*x)/((a*x)**2-r*(r-1))**2
    for j in range(5):
        P=s.prod((a+7)/8+i for i in range(j+1))/s.factorial(j+1)
        f=s.log(P)
        # Laplacian of f(a), using divergence form.
        C=(r-1)/x**2
        box=-C*s.diff(f,a,2)/delta+(C*s.diff(delta,a)-s.diff(delta,x))*s.diff(f,a)/(2*delta**2)
        expr=s.factor((rho+2*box).subs(x,yh/a).subs(r,j+2))
        expected=16*r*(r-1)*(2*r-1)-8*(r-1)*a*a*s.diff(f,a,2)-16*r*(r-1)*a*s.diff(f,a)
        assert s.factor(expr-expected.subs(r,j+2))==0
        for aa in (1,9,65,513):
            assert expr.subs(a,aa)>0
            out['scalar_obstruction']+=1
    u,vv=s.symbols('u vv',real=True)
    C=(r-1)/x**2
    box=-C*vv/delta+(C*s.diff(delta,a)-s.diff(delta,x))*u/(2*delta**2)
    poly=-x*x*vv+(r/a**3-r*u/a**2)*x+r*(r-1)*vv/a**2+r*(r-1)*u/a**3
    assert s.factor(x**4*delta**2*(rho+2*box)/(2*(r-1))-poly)==0
    coeff=s.Poly(poly,x).all_coeffs()
    assert s.factor(coeff[2].subs({vv:0,u:1/a}))==r*(r-1)/a**4
    out['general_no_go']+=2
    return out


if __name__=='__main__':
    print(json.dumps(main(),sort_keys=True))
