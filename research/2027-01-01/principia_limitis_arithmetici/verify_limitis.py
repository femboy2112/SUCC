"""Development controls for LA-01–03; no finite test certifies transcendence."""
from fractions import Fraction as F
import mpmath as mp

mp.mp.dps = 60
B = 16
b = mp.log(B)

def r(n):
    return F(4, 8*n-7)-F(2, 8*n-4)-F(1, 8*n-3)-F(1, 8*n-2)

def mf(f):
    return mp.mpf(f.numerator)/f.denominator

def Q(x):
    # separate signed lanes, cancellation-stable
    return -2*mp.expm1(-3*x)-mp.expm1(-4*x)-mp.expm1(-5*x)

def W(x):
    return mp.exp(-x)*Q(x)/(B-mp.exp(-8*x))

def aq(x):
    return b+8*x

def A(s):
    return mp.quad(lambda x: W(x)*(-mp.expm1(-aq(x)*s)), [0, 1, mp.inf])

def T(s):
    # independent OMC kernel on [0,1]
    return mp.quad(lambda y: y**(8*s)*(1-y)/((2-y*y)*((y-1)**2+1)), [0, 1])

def C(s):
    return 64*A(s)/(-mp.expm1(-b*s))

def R(s,k):
    # scale the integration coordinate to keep the boundary layer resolved
    scale=1+8*s*(k-1)
    return B**s/scale*mp.quad(
        lambda u: mp.exp(-8*s*(k-1)*u/scale)*W(u/scale)*
        (-mp.expm1(-aq(u/scale)*s)), [0, 1, mp.inf])

def near(x,y,tol=mp.mpf('1e-48')):
    assert abs(x-y) <= tol*max(1,abs(x),abs(y)), (x,y)

def main():
    # 1. Positive source / independent two-variable OMC form.
    alpha=mp.pi/16
    near(mp.quad(W,[0,1,mp.inf]),alpha)
    for s in map(mp.mpf,['0.01','0.125','0.5','1','1.375','2.2','7','19']):
        near(A(s)+mp.exp(-b*s)*T(s),alpha)
        near(C(s)-4*mp.pi,64*mp.exp(-b*s)*(alpha-T(s))/(-mp.expm1(-b*s)))
    print('source and independent OMC tail: 8 clocks + BBP mass PASS')

    # 2. Rational original integer clocks; independently reconstruct R_g(k).
    for g in range(1,10):
        alpha_g=sum((r(j)/B**j for j in range(1,g+1)),F(0))
        cg=64*alpha_g/(1-F(1,B**g))
        near(C(mp.mpf(g)),mf(cg))
        for k in (1,2,4):
            block=sum((B**(g-j)*r(g*(k-1)+j) for j in range(1,g+1)),F(0))
            near(R(mp.mpf(g),k),mf(block))
    print('exact rational clock anchors: 9 normalizations + 27 blocks PASS')

    # 3. Exact fractional semigroup/carry tests, choose q=v**6 and t=n/6.
    for v in (F(1,2),F(2,3),F(3,5)):
        q=v**6
        for i in range(1,7):
            for j in range(1,7):
                qi,qj=v**i,v**j
                si,sj=(1-qi)/(1-q),(1-qj)/(1-q)
                assert si+qi*sj==(1-qi*qj)/(1-q)
                assert (1-q)*si==1-qi
                h=F(7,13)*qi
                d=h*(1-qj)
                x=F(7,13)-h
                assert (x+d)+(h-d)==F(7,13)
                assert x+d!=F(7,13) # discarded nonzero complement
    print('exact fractional carry: 108 semigroup/uniqueness and dropped-tail controls PASS')

    # 4. Real fractional clock order, endpoint and exact signed carry.
    clocks=list(map(mp.mpf,['0.000001','0.1','0.25','0.5','0.9','1.4','2.1','3.5','5','9','15']))
    vals=[C(s) for s in clocks]
    assert all(x>y for x,y in zip(vals,vals[1:]))
    assert all(x>4*mp.pi for x in vals)
    c0=64*mp.quad(lambda x:W(x)*aq(x)/b,[0,1,mp.inf])
    near(C(mp.mpf('1e-16')),c0,mp.mpf('1e-14'))
    for s,t in [(mp.mpf('0.3'),mp.mpf('1.6')),(mp.mpf('2.25'),mp.mpf('0.125'))]:
        d=mp.quad(lambda x:W(x)*mp.exp(-aq(x)*s)*(-mp.expm1(-aq(x)*t)),[0,1,mp.inf])
        near(A(s+t)-A(s),d)
        near(mp.exp(-b*s)*T(s)-mp.exp(-b*(s+t))*T(s+t),d)
    print('fractional clock monotonicity, zero boundary, complementary carry PASS')

    # 5. Harmonic finite parts at noninteger shape, two progressively larger N.
    for s in map(mp.mpf,['0.25','0.75','1.3','2.7']):
        target=mp.euler-mp.log(C(s))/2
        def approximation(n):
            return mp.harmonic(n-1)+mp.log(s)-mp.log(R(s,1)/R(s,n))/2
        e1=abs(approximation(100)-target)
        e2=abs(approximation(2000)-target)
        assert e2<e1 and e2<mp.mpf('0.004'), (s,e1,e2)
        asym=R(s,2000)*64*s*s*2000**2/(B**s-1)
        assert abs(asym-1)<mp.mpf('0.004'), (s,asym)
        print(f'  shape {s}: error N=100 {mp.nstr(e1,6)}, N=2000 {mp.nstr(e2,6)}')
    print('noninteger harmonic finite-part and asymptotic, 4 shapes PASS')

    # 6. Exact affine carry, inverse, and negative control.
    for a,z,c,d,u,v in [(F(2,3),F(7,11),F(-4,5),F(13,7),F(2,9),F(5,6)),
                         (F(-2),F(3,7),F(14,3),F(-3,5),F(-3,11),F(2,7))]:
        p=a+z*u+d*v
        moved=(a-d*c)+z*u+d*(v+c)
        assert p==moved and (v+c)-c==v
        assert p!=a+z*u+d*(v+c) # untransported dual
    print('exact affine dual-pairing and missing-connection mutations PASS')

    print('C(0+)=',mp.nstr(c0,16),' C(1)=',mp.nstr(C(mp.mpf(1)),16),
          ' C(∞)=',mp.nstr(4*mp.pi,16))
    print('6 development groups PASS; no external arithmetic or Lean admission inferred')

if __name__=='__main__':
    main()
