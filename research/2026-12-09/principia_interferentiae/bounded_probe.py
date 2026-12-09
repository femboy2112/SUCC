"""Certified finite SP-5 signed cross-spectrum, rectangular schedule.

All arithmetic is integer or rational. B is a power of two. Indices run from
0 for the FFT, so both analysis origins shift together. The reflected pairing
cancels their phase factors. The input to each transform is a unit tape.
"""
import json
from fractions import Fraction as F
from functools import lru_cache
from math import isqrt
from prime_probe import S, PI, H as PI_SCALE, root, check, checks, calibrate, mul
from stride_probe import terminal


@lru_cache(maxsize=None)
def twiddles(m, sign):
    return [root(sign*k, m) for k in range(m//2)]


def fft(tape, sign):
    """Normalized transform. Euclidean error <= (3+6 log2 m)/S.

    At each stage the input has exact norm <=1, the rotation errs by <3/S,
    averaging does not increase the previous error, and the final floor
    costs <2/S. The extra unit covers the product of the two errors.
    """
    m = len(tape)
    if m == 1:
        return tape
    left, right = fft(tape[::2], sign), fft(tape[1::2], sign)
    out = [None]*m
    for k, ((x,y), odd, u) in enumerate(zip(left, right, twiddles(m,sign), strict=True)):
        a, b = mul(odd, u)
        out[k] = ((S*x+a)//(2*S), (S*y+b)//(2*S))
        out[k+m//2] = ((S*x-a)//(2*S), (S*y-b)//(2*S))
    return out


def square(z):
    return z[0]*z[0]+z[1]*z[1]


def clip(z, B, R, error):
    # Compare B times the norm squared to [R^-2,R^2].
    low = (square(z)-error)*B
    high = (square(z)+error)*B
    if low*R*R >= S*S and high <= R*R*S*S:
        return 1
    if high*R*R < S*S or low > R*R*S*S:
        return -1
    return 0


def echo(B, R, P, G, X):
    a, g = fft(P, -1), fft(G, 1)
    # Any scalar product or squared modulus has error <3 times the
    # complex radius. All accumulated error units below are 1/S**2.
    rad = 3+6*(B.bit_length()-1)
    error = 3*rad*S
    check(rad < 1000 and all(abs(sum(map(square,t))-S*S) <= B*error
                             for t in (a,g)), 'integer Parseval enclosure')
    deleted = set(sorted(range(B), key=lambda k: -square(g[k]))[:B//R])
    lower, upper, raw, clipped = [0,0], [0,0], 0, 0
    for k, (p, q) in enumerate(zip(a, g, strict=True)):
        term = mul(p,q)[0]
        raw += term
        flag = min(clip(p,B,R,error), clip(q,B,R,error))
        if flag == -1:
            continue
        if not flag:
            checks['ambiguous bins enclosed'] += 1
        clipped += 1
        for i in (0,1):
            if i and k in deleted:
                continue
            lo, hi = term-error, term+error
            lower[i] += lo if flag else min(lo,0)
            upper[i] += hi if flag else max(hi,0)
    direct = sum(x for x,y in X)
    check(abs(raw*B-S*direct) <= B*(B*error+3*S), 'direct signed overlap')
    return lower, upper, clipped


def scaled(interval):
    # Outward integer endpoints in millionths.
    return [int(interval[0]*10**6//1), -int(-interval[1]*10**6//1)]


def evaluate(B, H, R):
    powers, Q, c, z, _ = terminal(B)
    check(B == 1 << (B.bit_length()-1) and H-1 < 3**R, 'FFT and lag support')
    result = {'B':B, 'H':H, 'R':R, 'charts':{}}
    for name,v in (('selected',z),('lock',0)):
        # G is the rephased complement Z-P_p. Writing it this way also
        # checks the CRT split independently of the carry-word formula.
        for Qp in powers:
            cp = c*pow(Q//Qp, -1, Qp) % Qp
            key = name+('_3' if Qp%3 == 0 else '_5')
            lower, upper, count = [F(0),F(0)], [F(0),F(0)], 0
            for d in range(1,H):
                for h in range(1,R+1):
                    ell = h*(16**d-1)
                    a, step, D = ell*cp % Qp, pow(16,-1,Qp), Q
                    num = ell*(v*Q+c)
                    P, G, X = [],[],[]
                    for t in range(B):
                        a, D = a*step % Qp, D*16
                        P.append(root(a,Qp))
                        G.append(root(num-a*(D//Qp),D))
                        X.append(root(num,D))
                    lo, hi, n = echo(B,R,P,G,X)
                    count += n
                    # +/- harmonics use reflected deletions. Their combined
                    # harmonic weight is 1/(pi**2 h**2).
                    w = F(2*(H-d), H**2*h*h*S*S)
                    for i in (0,1):
                        lower[i] += w*lo[i]
                        upper[i] += w*hi[i]
            def bound(i):
                vals = [x*PI_SCALE**2/(PI+j)**2 for x in (lower[i],upper[i]) for j in (0,1)]
                return scaled((min(vals),max(vals)))
            result['charts'][key] = dict(kept_or_ambiguous=count,
                                         clipped=bound(0),deleted=bound(1))
    return result


def controls():
    # A matched pair at opposite nonzero frequencies has full signed
    # pairing. A wrong sign on the synthesis leg gives zero instead.
    m = 64
    P = [root(7*k,m) for k in range(m)]
    G = [root(-7*k,m) for k in range(m)]
    a, g, bad = fft(P,-1), fft(G,1), fft(G,-1)
    value = lambda b: sum(mul(x,y)[0] for x,y in zip(a,b,strict=True))
    check(abs(value(g)-S*S)<10**5*S and abs(value(bad))<10**5*S,
          'reflected sign mutation')
    check(clip((S//64,0),64,8,100*S)==0, 'cutoff boundary ambiguous')
    check(clip((0,0),64,8,100*S)==-1, 'zero omitted')


if __name__ == '__main__':
    calibrate()
    controls()
    # R=8, no fitted cutoffs. H=floor(B**(1/3)) checked by integers.
    cases = [(128,5,8),(512,8,8),(1024,10,8)]
    for B,H,R in cases:
        check(H**3 <= B < (H+1)**3, 'one third power schedule')
    out = [evaluate(*case) for case in cases]
    print(json.dumps(dict(scale=10**6, checks=checks, rows=out,
                          scope='Finite SP-5 signed statistic, symmetric +/- h. '
                          'Deleted removes floor(B/R) largest computed complementary '
                          'powers per positive (d,h), ties by index, negatives reflected.'),
                     indent=2, sort_keys=True))
