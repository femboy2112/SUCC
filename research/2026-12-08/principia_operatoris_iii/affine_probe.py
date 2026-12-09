"""Local exact Taylor/moment checks and finite-clock high-precision diagnostics."""
from fractions import Fraction as F
from math import factorial
import mpmath as mp

# Independent series arithmetic in x through cubic order.
def product(a, b):
    return [sum((a[k]*b[j-k] for k in range(j+1)), F(0)) for j in range(4)]

def reciprocal(a):
    res = [1/a[0]]
    for j in range(1, 4):
        res.append(-sum(a[k]*res[j-k] for k in range(1, j+1))/a[0])
    return res

def add(a, b, scale=1):
    return [x+scale*y for x,y in zip(a,b)]

def log_quadratic(a):
    return a[2]/a[0] - (a[1]/a[0])**2/2

def gamma_moment(r,k):
    return F(factorial(r+k-1),factorial(r-1))

one=[F(1), F(0), F(0), F(0)]
t=[F((-1)**k, factorial(k)) for k in range(4)]
v=[c/2 for c in product(t,t)]
u=add(t,v,-1)
inverse_den=[c/4 for c in reciprocal(product(add(one,u,-1),add(one,v,-1)))]
for lags in ((),(1,),(2,),(1,3),(3,5,7)):
    a=product(product(t,[F((-1)**j, factorial(j+1)) for j in range(4)]),inverse_den)
    for lag in lags:
        a=product(a,[F((-8*lag)**j,factorial(j+1)) for j in range(4)])
    assert a[0]==1 and a[1]==-F(7+sum(8*k for k in lags),2)
    assert log_quadratic(a)==F(73+sum((8*k)**2 for k in lags),24)
    r=2+len(lags)
    residual=[r*(r+1),-2*(r+1),1]
    for h in (0,1):
        assert sum(v*gamma_moment(r,j+h) for j,v in enumerate(residual))==0
    assert sum(x*y*gamma_moment(r,i+j) for i,x in enumerate(residual) for j,y in enumerate(residual))==2*r*(r+1)
print('Exact rational cubic kernel expansion, lag coefficients and Gamma projections passed for five fixed lag lists.')

mp.mp.dps=42
def source_quantities(t):
    # Factored positive numerator P(t)/(1-t) from the original four lanes.
    numerator = 4 + 4*t + 4*t**2 + 2*t**3 + t**4
    denominator = 16 - t**8
    numerator_prime = 4 + 8*t + 6*t**2 + 4*t**3
    return numerator/denominator, numerator_prime/numerator + 8*t**7/denominator

def measured(n, lag, coord):
    N=8*n
    k=8*lag
    upper=mp.mpf(N) if coord=='linear' else mp.inf
    def p_and_score(y):
        if y==0 or y>=upper:
            return mp.mpf(0),mp.mpf(0)
        x=y/N
        if coord=='log':
            t=mp.exp(-x)
            one_minus_t=-mp.expm1(-x)
            c,dp=source_quantities(t)
            base=mp.exp(-y-x)
            tail=-mp.expm1(-k*x)
            score=1-y-x+x*t/one_minus_t-x*t*dp+k*x*mp.exp(-k*x)/tail
        else:
            t=1-x
            one_minus_t=x
            c,dp=source_quantities(t)
            base=t**N
            tail=-mp.expm1(k*mp.log1p(-x))
            score=2-y/t-x*dp+k*x*t**(k-1)/tail
        return N*N*base*one_minus_t*c*tail/k,score
    def integral(fun):
        return mp.quad(lambda y: fun(y,*p_and_score(y)),[0,1,4,16,64,upper])
    z=integral(lambda y,p,s: p)
    # Subtract an affine score before calculating centered moments.
    # It drops out of the two-by-two covariance determinant exactly.
    r=3
    el=integral(lambda y,p,s:p*y)/z
    el2=integral(lambda y,p,s:p*y*y)/z
    eg=integral(lambda y,p,s:p*(s-r+y))/z
    eyg=integral(lambda y,p,s:p*y*(s-r+y))/z
    eg2=integral(lambda y,p,s:p*(s-r+y)**2)/z
    return ((el2-el*el)*(eg2-eg*eg)-(eyg-el*eg)**2)/4

for coord in ('linear','log'):
    for n in (100,1000,4000):
        pred=18 if coord=='linear' else 2*9*4*(mp.mpf(137)/24)**2
        limit_ratio=measured(n,1,coord)*(8*n)**(2 if coord=='linear' else 4)/pred
        print('FLOAT fixed lag n={} {} rescaled/limit={}'.format(n,coord,mp.nstr(limit_ratio,14)))
        assert abs(limit_ratio-1)<(0.25 if n==100 else 0.04)
target=37*mp.pi**4/810-mp.mpf(40)/9
for n in (100,1000):
    d=measured(n,n,'log')
    print('FLOAT macroscopic n={} delta={} limit={}'.format(n,mp.nstr(d,14),mp.nstr(target,14)))
    assert abs(d-target)<mp.mpf('0.001')

def finite_partition(exponent, lags, terms):
    """Integrate the positive partial sum of the original lane kernel exactly."""
    coefficients = {0: 4, 3: -2, 4: -1, 5: -1}
    for lag in lags:
        updated = coefficients.copy()
        for power, weight in coefficients.items():
            shifted = power + 8*lag
            updated[shifted] = updated.get(shifted, 0) - weight
        coefficients = updated
    return sum(
        sum(F(weight, exponent + 8*j + power + 1)
            for power, weight in coefficients.items()) / 16**(j+1)
        for j in range(terms)
    )

def squared_affinity_interval(n, other, lags, terms=16):
    left = finite_partition(8*n, lags, terms)
    right = finite_partition(8*other, lags, terms)
    middle = finite_partition(4*(n+other), lags, terms)
    center = middle**2/(left*right)
    retained = 1 - F(1, 16**terms)
    return center*retained**2, min(F(1), center/retained**2)

for lags in ((), (1,), (1, 3)):
    r = 2 + len(lags)
    n = 4096
    lo, hi = squared_affinity_interval(n, n+1, lags)
    measured_lo, measured_hi = n*n*(1-hi), n*n*(1-lo)
    native_limit = F(r, 4)
    assert native_limit*F(99,100) < measured_lo <= measured_hi < native_limit*F(101,100)
    print('RATIONAL adjacent n={} lags={} n^2*(1-H^2) in ({:.9f}, {:.9f}), limit={}'
          .format(n, lags, float(measured_lo)-1e-9, float(measured_hi)+1e-9, native_limit))
    lo, hi = squared_affinity_interval(n, 2*n, lags)
    doubling_limit = F(8, 9)**r
    assert doubling_limit*F(99,100) < lo <= hi < doubling_limit*F(101,100)
    print('RATIONAL doubled n={} lags={} H^2 in ({:.9f}, {:.9f}), limit={}'
          .format(n, lags, float(lo)-1e-9, float(hi)+1e-9, doubling_limit))
