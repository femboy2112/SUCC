"""Exact stochastic-rounding and primitive Green controls for CH-3 to CH-5.

Natural logarithms are enclosed using an integer series. The actual selected
inputs are rational leader proxies with a separate analytic tail budget.
"""
from fractions import Fraction as F
from functools import lru_cache
import json

from prime_probe import LANES, check, checks

P = 10**22
S = 10**12


def atanh2(n, d):
    """Lower center in units 1/P of 2 atanh(n/d), 0 <= n/d <= 1/3.

    Floor each power recurrence and each division. Accumulated power
    error is <2 units per step (2/9 propagated, <1 for the floor,
    <=2/3 for replacing n/d by its rounded value). For 26 terms,
    truncation <= 2*3**(-53)/(1-1/9) < 1/P, total error <160/P.
    """
    if not 0 <= 3*n <= d:
        raise ArithmeticError('series range')
    r = x = (n*P)//d
    y = 0
    for j in range(26):
        y += (2*x)//(2*j+1)
        x = (x*r*r)//(P*P)
    return y


L2 = atanh2(1,3)


@lru_cache(maxsize=32768)
def log_ratio(x,y):
    """Return [lo,hi] in 1/P for log(x/y), x,y positive."""
    if x < y:
        lo,hi = log_ratio(y,x)
        return -hi,-lo
    k = x.bit_length()-y.bit_length()
    if (y << k) > x:
        k -= 1
    y = y << k
    lo = L2*k+atanh2(x-y,x+y)
    return lo,lo+160*(k+1)


def rounded(points, D, m):
    # Common denominator len(points)*D even for coincident points.
    a = [0]*m
    for x in points:
        i,u = divmod(x*m,D)
        a[i] += D-u
        a[(i+1)%m] += u
    return a


def green(a):
    # For signed weights on a uniform grid, use prefix sums for |x-y|^j.
    m, n, first, second, z = len(a),0,0,0,0
    for i,x in enumerate(a):
        z += x*((i*i*n-2*i*first+second)-m*(i*n-first))
        n += x
        first += x*i
        second += x*i*i
    return F(n*n,6)+F(2*z,m*m)


def energy(a):
    return green(a)/sum(a)**2-F(1,6*len(a)**2)


def check_identity(points,D,m):
    n = len(points)
    # Re-evaluate the continuous Green energy by direct pair distances.
    J = F(1,6)+F(sum(abs(x-y)*(abs(x-y)-D) for x in points for y in points),
                 (n*D)**2)
    ij = [divmod(m*x,D) for x in points]
    collision = sum(min(u,v)*(D-max(u,v)) for i,u in ij for j,v in ij if i==j)
    a = rounded(points,D,m)
    err = J-energy(a)
    check(err == F(1,6*m*m)-F(2*sum(u*(D-u) for i,u in ij),n*(D*m)**2)
          +F(2*collision,m*(n*D)**2), 'collision identity')
    check(0 <= err <= F(1,2*m)-F(1,3*m*m), 'sharp rounding bound')
    if n==1 and ij[0][1]*2==D:
        check(err == F(1,2*m)-F(1,3*m*m), 'midpoint equality')


def enclose(lo,hi):
    return [int((lo*S)//1),int(-((-hi*S)//1))]


def score(points,D,M):
    # Resolution bM, with b=16.
    a = rounded(points,D,16*M)
    n = sum(a)
    c = [sum(a[j::M]) for j in range(M)]
    check(c == rounded([(16*x)%D for x in points],D,M), 'radix push')
    Z = [16*x-c[i%M] for i,x in enumerate(a)]
    v = F(sum(map(abs,Z)),32*n)
    J = green(Z)/(16*n)**2
    check(J == energy(a)-energy(c)/256, 'primitive split')
    check(0 <= 2*J <= v*v, 'Green diameter')
    l = u = 0
    for i,x in enumerate(a):
        if x:
            low,high = log_ratio(16*x,c[i%M])
            l += x*low
            u += x*high
    lo,hi = F(l,n*P), F(u,n*P)
    check((v == 0 and lo <= 0 <= hi) or lo >= 2*v*v, 'Pinsker enclosure')
    return J,lo,hi


def run(name,points,D):
    last_j = last_lo = 0
    rows = []
    for M in (1,2,4,8,16,32,64,128,256):
        J,lo,hi = score(points,D,M)
        check(J >= last_j, 'monotone primitive')
        check(hi >= last_lo, 'no certified KL reversal')
        last_j,last_lo = J,lo
        rows.append({'M':M,'primitive':enclose(J,J),'K':enclose(lo,hi)})
    return {'name':name,'rows':rows}


def main():
    check(2*9*P < 8*3**53, 'series tail')
    for m in (1,2,3,7,16,29):
        D = 8*m
        for x in range(D):
            check_identity([x],D,m)
        for x in range(min(D,25)):
            check_identity([0,x,x,D-1,(7*x+3)%D],D,m)
    results = [run('lock',[0],1),run('uniform4096',list(range(4096)),4096)]
    check(all(row['primitive']==[0,0] for row in results[-1]['rows']), 'Haar grid')
    check(all(row['primitive']==enclose(F(255,1536),F(255,1536))
              for row in results[0]['rows']), 'lock equality')
    # An incorrect omission of the uniform grid energy gives a false signal.
    check(green([1]*16)/256 == F(1,1536) and energy([1]*16)==0,
          'uniform floor mutation')
    for B in (31,128,257,1024):
        N = 2*B+1
        R = F()
        for n in range(1,N+1):
            R = 16*R+sum(F(c,8*n-8+j) for c,j in LANES)
        D = R.denominator*16**B
        points = [(R.numerator*16**(B-t))%D for t in range(1,B+1)]
        if B==31:
            for m in (1,2,5,16,64):
                check_identity(points,D,m)
        row = run('leader_'+str(B),points,D)
        tau = F(15,(8*N+1)*(8*N+2))
        # TV under linear rounding at m is <= m times mean circle error.
        row['tv_per_bin_upper'] = enclose(0,tau/(15*B))[1]
        results.append(row)
    print(json.dumps(dict(scale=S,checks=checks,results=results,
                          scope='Rational R_N/16^t proxy. K in nats. M denotes '
                          'future resolution. Primitive uses the 16M grid.'),
                     sort_keys=True,indent=2))


if __name__ == '__main__':
    main()
