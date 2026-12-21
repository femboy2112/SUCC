#!/usr/bin/env python3
"""Exact finite receipts for the marked elliptic formal-jet rail.

The rational-function oracle computes group law independently of the
valuation predictions. No floating arithmetic, random inputs, or assumed
termination. SymPy is the existing repository test extra.
"""
from fractions import Fraction as Q
from functools import lru_cache
from math import lcm
from itertools import product
import json

from sympy import GF


def vp(n, p):
    if n == 0:
        return None
    n = abs(n)
    k = 0
    while n % p == 0:
        n //= p
        k += 1
    return k


def chi(a, p):
    a %= p
    return 0 if a == 0 else (1 if pow(a, (p-1)//2, p) == 1 else -1)


@lru_cache(None)
def trace(p):
    return -sum(chi(x*x*x-x, p) for x in range(p))


@lru_cache(None)
def height(p):
    if p == 2:
        raise ValueError("bad reduction at 2")
    return 1 if trace(p) % p else 2


def predicted_jet(n, m, p):
    """First nonzero degree and coefficient of [n](t)-[m](t), or equality."""
    if n == m:
        return None
    k = vp(n-m, p)
    h = height(p)
    c = trace(p) % p if h == 1 else p-1
    return p**(h*k), ((n-m)//p**k * pow(c, k, p)) % p


def jet_equal(n, m, p, L):
    """Equality modulo t**L (degrees strictly below L are observable)."""
    if L < 1:
        raise ValueError("positive aperture required")
    if n == m:
        return True
    return predicted_jet(n, m, p)[0] >= L


def required_exponent(p, L):
    if L < 1:
        raise ValueError("positive aperture required")
    base = p**height(p)
    k, d = 0, 1
    while d < L:
        d *= base
        k += 1
    return k


class CurveOracle:
    """Point arithmetic on the generic curve over F_p(x)[y]/(y^2-f).

    Store (X,Y) meaning (X(x), y*Y(x)). Rational functions over F_p
    suffice because the multiplication maps commute with [-1].
    """
    def __init__(self, p):
        self.p = p
        self.K = GF(p).frac_field("x")
        self.x = self.K.gens[0]
        self.f = self.x**3-self.x

    def add(self, P, R):
        if P is None:
            return R
        if R is None:
            return P
        X, Y = P
        U, V = R
        # Compare differences, not raw FracElement normalizations.
        if not X-U:
            if not Y+V:
                return None
            assert not Y-V
            c = (3*X**2-1)/(2*self.f*Y)
        else:
            c = (V-Y)/(U-X)
        W = self.f*c*c-X-U
        return W, c*(X-W)-Y

    @lru_cache(None)
    def mul(self, n):
        if n < 0:
            X, Y = self.mul(-n)
            return X, -Y
        if n == 0:
            return None
        if n == 1:
            return self.x, self.K.one
        P = self.mul(n//2)
        P = self.add(P, P)
        return self.add(P, self.mul(1)) if n % 2 else P

    @lru_cache(None)
    def r(self, n):
        if n == 0:
            return self.K.zero
        X, Y = self.mul(n)
        assert not self.f*Y**2-(X**3-X)
        return X/Y

    def first_jet(self, n, m):
        # t_n-t_m = -(r_n-r_m)/y. In uniformizer t at O,
        # x=t^-2+..., y=-t^-3+...; degree gives exact order.
        v = self.r(n)-self.r(m)
        if not v:
            return None
        d = 3-2*(v.numer.degree()-v.denom.degree())
        c = int(v.numer.LC)*pow(int(v.denom.LC), -1, self.p) % self.p
        return d, c


def formal_receipt():
    rows = []
    for p in (3, 5, 7, 11, 13):
        O = CurveOracle(p)
        pairs = [(0,1),(1,0),(0,p),(p,0),(1,1+p),(1+p,1),
                 (2,2+p),(0,2*p),(1,1),(1,-1)]
        if p == 3:
            pairs += [(0,9),(1,10),(1,7),(1,19),(9,18),(-9,9)]
        for n,m in pairs:
            expected = predicted_jet(n,m,p)
            actual = O.first_jet(n,m)
            assert actual == expected, (p,n,m,actual,expected)
            rows.append([p,n,m,list(actual) if actual is not None else None])
            if actual is not None:
                d,c = actual
                assert c and jet_equal(n,m,p,d) and not jet_equal(n,m,p,d+1)
        if p == 3:
            X,Y = O.mul(3)
            assert not X-O.x**9 and not Y+O.f**4
            assert O.first_jet(3,0) == (9,2)  # rejects +t^9, or order 3
    # Digit-by-digit jet readout from independent exact rational functions.
    # The oracle computes [n]-[known_prefix]; it does not look at v_p(n-prefix).
    decodes=[]
    for p,n,k in ((3,19,3),(3,-9,3),(3,7,3),(5,6,2),(5,-1,2),(7,8,2)):
        O=CurveOracle(p)
        h=height(p)
        c=trace(p)%p if h==1 else p-1
        a=0;digits=[]
        for j in range(k):
            z=O.first_jet(n,a)
            d=p**(h*j)
            assert z is None or z[0]>=d
            coeff=0 if z is None or z[0]>d else z[1]
            digit=coeff*pow(pow(c,j,p),-1,p)%p
            a+=digit*p**j
            digits.append(digit)
        assert a==n%p**k
        decodes.append([p,n,k,digits,a])
    return rows,decodes


def gamma_mod(n, p, k):
    """Morita Gamma at integer representative n mod p**k."""
    M = p**k
    n %= M
    a = (-1)**n
    for j in range(1,n):
        if j%p:
            a = a*j % M
    return a % M


def gamma_receipt():
    rows = []
    for p in (5,13,17,29,37,41,53,61,73,89,97):
        g = next(g for g in range(2,p) if len({pow(g,j,p) for j in range(p-1)})==p-1)
        exp = {pow(g,j,p):j%4 for j in range(p-1)}
        a=b=0
        for u in range(1,p):
            x,y = ((1,0),(0,1),(-1,0),(0,-1))[exp[u]]
            c=chi(1-u,p)
            a+=x*c; b+=y*c
        assert a*a+b*b == p and trace(p) == -2*a
        # psi=omega^-((p-1)/4); orient i to psi(g), Hensel lift modulo p^2.
        M=p*p
        i0=pow(g,-((p-1)//4),p)
        i=next(i0+j*p for j in range(p) if ((i0+j*p)**2+1)%M==0)
        q=pow(4,-1,M)
        ratio=(-gamma_mod(q,p,2)*gamma_mod(2*q,p,2)*pow(gamma_mod(3*q,p,2),-1,M))%M
        assert ratio==(a+b*i)%M
        iquot=-a*pow(b,-1,p)%p
        assert (iquot**2+1)%p==0 and (a+b*iquot)%p==0
        assert (a-b*iquot)%p!=0
        rows.append([p,a,b,trace(p),p+1-trace(p),ratio,iquot])
    return rows


def T(n):
    x=Q(n)
    assert x.denominator%2
    return (3*x+1)/2 if x.numerator%2 else x/2


def parity(x):
    return Q(x).numerator%2


def shadow(u):
    q=Q(1,3) if u%2 else Q(4)
    d=q.denominator
    D=d*(Q(u)-q)
    assert D.denominator==1
    D=int(D)
    if D==0:
        return q,d,None,None
    r=vp(D,2)
    return q,d,r,D//2**r


def rail(u, q, d, r):
    """Replay chosen sources with a declared common clearing scale."""
    x,y=Q(u),Q(q)
    D0=d*(x-y)
    assert D0.denominator==1
    D0=int(D0)
    s=0
    for j in range(r):
        e=parity(x)
        assert e==parity(y)
        x,y=T(x),T(y)
        s+=e
        Dj=d*(x-y)
        assert Dj.denominator==1 and 2**(j+1)*Dj==3**s*D0
        if D0:
            assert vp(int(Dj),2)==vp(D0,2)-(j+1)
            assert vp(int(Dj),3)==vp(D0,3)+s
            assert predicted_jet(int(Dj),0,3)[0]==9**s*predicted_jet(D0,0,3)[0]
    return x,y,s,int(d*(x-y))


def excess_modulus(r,s,apertures):
    """Effective source discrepancy divisor from parity and endpoint jets."""
    M=2**r
    for p,L in sorted(apertures.items()):
        k=required_exponent(p,L)
        M*=p**max(0,k-(s if p==3 else 0))
    return M


def shadow_receipt():
    states=steps=odd=0
    for u in range(1,10001):
        q,d,r,k=shadow(u)
        if r is None:
            assert u==4
            continue
        x,y,s,D=rail(u,q,d,r)
        assert parity(x)!=parity(y) and D==3**s*k
        assert y in (1,2)
        if u%2:
            assert s==1+r//2 and x-y==3**(r//2)*k
            assert vp(k,3)==0
            assert predicted_jet(D,0,3)==(9**s,(-1)**s*k%3)
            assert k%3==(-(-1)**r)%3
            odd+=1
        else:
            assert s==(r-1)//2 and x-y==3**s*k
        states+=1;steps+=r
        # Finite jet agreement at its exact first nonzero degree (not after).
        A={p:predicted_jet(D,0,p)[0] for p in (3,5,7)}
        assert all(jet_equal(D,0,p,L) for p,L in A.items())
        M=excess_modulus(r,s,A)
        assert (d*u-int(d*q))%M==0 and abs(d*u-int(d*q))>=M
    # Literal SX control; no termination inferred from this local descent.
    q,d,r,k=shadow(107)
    x,y,s,D=rail(107,q,d,r)
    assert (r,x)==(6,137)
    q,d,r,k=shadow(2308)
    x,y,s,D=rail(2308,q,d,r)
    assert (r,x)==(8,244)
    return {"states":states,"shared_ticks":steps,"odd_reference_rows":odd,
            "controls":[[107,6,137],[2308,8,244]]}


def mismatch_receipt():
    rows=0
    for a in range(1,84):
        for b in (1,2,7,19,41,83,101):
            x,y=Q(a),Q(b)
            for j in range(21):
                e,f=parity(x),parity(y)
                z=2*(T(x)-T(y))-3**f*(x-y)
                assert z==(e-f)*(2*x+1)
                assert (z==0)==(e==f)
                if z:
                    assert int(z)%2
                rows+=1
                x,y=T(x),T(y)
    # Mutate odd affine translation: the binary mismatch survives but its
    # actual value must be the authentic 2x+1, not just any odd number.
    x,y=Q(7),Q(2)
    assert 2*(T(x)-T(y))-3**parity(y)*(x-y)==15
    assert (5*x+1)-y-(x-y)!=15
    return rows


def hostile_receipt():
    rows=[]
    # Arbitrarily deep joint apparent closure; choose a legal shared word
    # from 1 and multiply its cylinder spacing by prime powers on demand.
    for r in (1,2,7,16,31,64):
        for k in (1,2,4):
            M=3**k*5**k*7**k
            u=1+2**r*M
            x,y,s,D=rail(u,1,1,r)
            assert D==3**s*M and D!=0
            A={3:9**(s+k),5:5**k,7:49**k}
            assert all(jet_equal(D,0,p,L) for p,L in A.items())
            P=excess_modulus(r,s,A)
            assert u-1==P  # equality at the threshold, so strictness matters
            assert x>=y and x!=y and parity(x)!=parity(y)
            # No further iterate or eventual fate is assumed.
            rows.append([r,k,s,P,D])
    # Same slope and zero higher ordinary derivatives, different marked words.
    w1=(parity(1),parity(T(1))); w2=(parity(2),parity(T(2)))
    assert w1!=(w2) and sum(w1)==sum(w2)==1 and T(T(1))!=T(T(2))
    return rows


def word_pair(word):
    S=B=0
    for j,e in enumerate(word):
        assert e in (0,1)
        B=3**e*B+e*2**j
        S+=e
    return S,B


def word_decode(r,S,B):
    # First chronological bit is the parity of the marked translation.
    word=[]
    for _ in range(r):
        e=B%2
        word.append(e)
        if e:
            assert S>=1
            B-=3**(S-1)
            S-=1
        assert B>=0 and B%2==0
        B//=2
    assert S==B==0
    return tuple(word)


def word_receipt():
    words=mutations=0
    for r in range(1,11):
        M=3**r
        signatures=set()
        for word in product((0,1),repeat=r):
            s,B=word_pair(word)
            assert 0<=B<=M-2**r
            # By EJ-02, jets modulo t**(9**(r-1)+1) are *exactly*
            # these residue signatures; not an expansion of enormous jets.
            sig=(pow(3,s,M),B)
            assert sig not in signatures
            signatures.add(sig)
            a=sig[0]
            recovered_s=r if a==0 else vp(a,3)
            assert word_decode(r,recovered_s,sig[1])==word
            if r<=5:
                # All one-bit mutations must be detected.
                for i in range(r):
                    other=word[:i]+(1-word[i],)+word[i+1:]
                    t,C=word_pair(other)
                    assert (pow(3,t,M),C)!=sig
                    mutations+=1
            words+=1
    return {"distinct_word_signatures":words,"one_bit_mutations":mutations,
            "largest_word_length":10}


def bbp_receipt():
    from observational_succ.bbp_natural_carrier import exact_forcing, orbit_prefix
    from observational_succ.succ_internal_matrix_walk import authentic_r, original_state
    A=0;D=1;U=Q(0); shifted=1
    shifts=0
    prefix=orbit_prefix(129)
    for n in range(1,129):
        r=exact_forcing(n)
        assert r==authentic_r(n)
        U=16*U+r
        E=lcm(D,r.denominator)
        m=16*(E//D);f=int(E*r)
        A=m*A+f
        shifted=m*shifted+f
        # No digits or irrational seed approximation enter the state.
        assert Q(A,E)==U==original_state(n)
        assert prefix[n].rational==U
        assert shifted-A==16**n*E
        for p in (3,5,7):
            assert vp(shifted-A,p)==vp(E,p)
            # Increasing denominator-cleared jet agreement is entirely a
            # conductor effect for this nonzero *integer* seed difference.
            assert predicted_jet(shifted,A,p)[0]==p**(height(p)*vp(E,p))
            shifts+=1
        D=E
    return {"source_steps":128,"seed_conductor_checks":shifts,"denominator_bits":D.bit_length()}


def ternary_window(u, limit):
    """Yield exact signed certificates along the alternating mod-3 rail.

    The gate consumes only u, cycle orientation, prefix length and odd count
    after checking first-jet alignment. Endpoint and signed residual are
    separate validation, not inputs to the bound.
    """
    y0=u%3
    if y0==0:
        return
    x,y=u,y0
    S=R=0
    D0=u-y0
    for j in range(limit):
        e=x%2
        z=int(T(x));v=3-y
        if z%3!=v:
            break
        assert not (y==2 and e==1)
        skip=int(y==1 and e==0)
        assert 2*(z-v)==3**e*(x-y)-3*skip
        R=3**e*R+3*skip*2**j
        S+=e
        assert 2**(j+1)*(z-v)==3**S*D0-R
        assert z>=v and R>=0
        yield (j+1,S,v,z,R,3**S*D0+v*2**(j+1))
        x,y=z,v


def advance(u,r):
    for _ in range(r):
        u=int(T(u))
    return u


def ternary_receipt():
    comparisons=rows=0
    witnesses=[]
    # Fixed original-source control from RN-72: compare at SAME prefix.
    for n,j in ((27,46),(31,43)):
        u=advance(n,j)
        assert u==2308
        q,d,r,k=shadow(u)
        x,y,s,D=rail(u,q,d,r)
        assert r==8 and x==244 and x>=n
        w=list(ternary_window(u,32))
        assert len(w)==13
        L,S,v,z,R,upper=w[-1]
        assert (L,S,v,z)==(13,4,2,23)
        assert upper<n*2**L and z<n
        witnesses.append([n,j,u,r,int(x),L,S,v,z,R,upper,2**L])
    # Fresh held-out positive ternary roots; test same-prefix gates, not
    # purported coverage. Scan bounded 96 ticks and rail length <=24.
    first_extra=[]
    extra=0
    for n in range(1005,12000,6):
        u=n
        for j in range(96):
            if u<=2:
                break
            if u>=n and u!=4:
                q,d,r,k=shadow(u)
                sx=advance(u,r)
                for L,S,v,z,R,upper in ternary_window(u,24):
                    comparisons+=1
                    if upper<n*2**L:
                        assert z<n
                        if sx>=n:
                            extra+=1
                            if len(first_extra)<8:
                                first_extra.append([n,j,u,r,sx,L,S,z])
                        break
            u=int(T(u))
            rows+=1
    # High formal-jet persistence detects every mismatch: modulo 9
    # alignment on two consecutive ticks forces common parity. Exact
    # reset has v3=1 or 0 for the two orientations when D is 0 mod 9.
    resets=0
    for y in (1,2):
        for k in range(1,151):
            x=y+9*k
            if x%2==y%2:
                continue
            D=int(T(x)-T(y))
            assert vp(D,3)==(1 if y==1 else 0)
            assert predicted_jet(D,0,3)[0]==(9 if y==1 else 1)
            assert not jet_equal(int(T(x)),int(T(y)),3,10)
            resets+=1
    assert list(ternary_window(10,4))[-1][0]==1  # one small jet match not persistence
    assert advance(16,2)==4 and len(list(ternary_window(16,8)))==8
    assert extra>0
    return {"native_control_witnesses":witnesses,"reset_checks":resets,
            "holdout_actual_ticks":rows,"holdout_window_comparisons":comparisons,
            "holdout_same_prefix_extra_gates":extra,"first_extra":first_extra}


def run():
    formal,decodes=formal_receipt()
    gamma=gamma_receipt()
    rail_rows=shadow_receipt()
    mismatch=mismatch_receipt()
    hostile=hostile_receipt()
    bbp=bbp_receipt()
    return {"status":"PASS","explicit_scope":"finite exact probes, not Collatz or pi normality",
            "formal_function_jet_pairs":formal,"decoded_formal_residues":decodes,"gamma_jacobi_rows":gamma,
            "words":word_receipt(),"ternary_rail":ternary_receipt(),
            "shadow":rail_rows,"signed_mismatch_ticks":mismatch,
            "hostile_joint_closure":hostile,"bbp":bbp}


if __name__=="__main__":
    print(json.dumps(run(),sort_keys=True,indent=2))
