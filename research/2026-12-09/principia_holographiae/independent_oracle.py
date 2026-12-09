from fractions import Fraction as F
from math import gcd
import json
import sympy as s


def fac(q):
    out = {}
    p = 3
    while p*p <= q:
        Q = 1
        while q % p == 0:
            q //= p
            Q *= p
        if Q > 1:
            out[p] = Q
        p += 2
    if q > 1:
        out[q] = q
    return out


def main():
    R = F(0)
    checks = dict(source_aliases=0, exact_phase_vertices=0, null_tensor=0, null_stress=0)
    for n in range(1, 256):
        R = 16*R+60*F(1,8*n-7)-30*F(1,8*n-4)-15*F(1,8*n-3)-15*F(1,8*n-2)
        if n not in (33,65,129,255):
            continue
        B = (n-1)//2
        q = R.denominator
        a = R.numerator
        f = fac(q)
        Q = f.get(3,1)*f.get(5,1)
        E = q//Q
        S = 16**B
        K = 16**n
        c = a*pow(E,-1,Q)%Q
        u = a*pow(Q,-1,E)%E
        v = a*pow(q,-1,K)%K
        w = (v-u*pow(E,-1,S))%S
        u2 = next(x for k in range(1,4097) for x in (u+k*S,u-k*S) if 0 <= x < E and gcd(x,E)==1)
        ar = (c*E+u2*Q)%q
        a2 = ar+q*((v-ar*pow(q,-1,K))%K)
        R2 = F(a2,q)
        seed = (R2-R)/16**n
        assert q%seed.denominator == 0 and R2.denominator == q and u2 != u
        assert (a2*pow(q,-1,K))%K == v
        assert (v-u2*pow(E,-1,S))%S == w
        for t in range(1,B+1):
            d = 16**t
            P = F(c*pow(d,-1,Q)%Q,Q)
            W = F(w%d,d)
            z = (P+W)%1
            assert (R/d-z-F(u,E*d))%1 == 0
            assert (R2/d-z-F(u2,E*d))%1 == 0
            checks['exact_phase_vertices'] += 1
        checks['source_aliases'] += 1
    a,x,r = s.symbols('a x r', positive=True)
    g = s.Matrix([[r/a**2,1],[1,(r-1)/x**2]])
    inv = g.inv()
    z = (a,x)
    G = [[[s.simplify(sum(inv[i,l]*(s.diff(g[l,k],z[j])+s.diff(g[l,j],z[k])-s.diff(g[j,k],z[l])) for l in range(2))/2) for k in range(2)] for j in range(2)] for i in range(2)]
    y = r-s.Rational(1,2)
    L = s.Matrix([1,-r*y/((r-1)*a**2)])
    H = {x:y/a}
    assert s.factor((L.T*g*L)[0].subs(H)) == 0
    gamma = s.factor(sum(G[0][j][k].subs(H)*L[j]*L[k] for j in range(2) for k in range(2)))
    assert s.factor(gamma+2*r*(3*r-2)/(a*(r-1))) == 0
    checks['null_tensor'] += 2
    for j in range(7):
        radius = s.prod(((a+7)/8+i) for i in range(j+1))/s.factorial(j+1)
        Hll = s.diff(radius,a,2)-gamma*s.diff(radius,a)
        for aa in (1,9,65,513):
            assert Hll.subs({a:aa,r:j+2}) > 0
            checks['null_stress'] += 1
    return checks


if __name__ == '__main__':
    print(json.dumps(main(),sort_keys=True))
