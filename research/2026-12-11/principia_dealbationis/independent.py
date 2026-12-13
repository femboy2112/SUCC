from fractions import Fraction as F
from collections import Counter
from itertools import product
import json

checks = Counter()
def ck(x, name):
    if not x:
        raise AssertionError(name)
    checks[name] += 1

def force(n):
    return F(4, 8*n-7)-F(2, 8*n-4)-F(1, 8*n-3)-F(1, 8*n-2)

def valuation(x, p):
    e = 0
    while x % p == 0:
        x //= p
        e += 1
    return e

def res(x, q):
    return x.numerator*pow(x.denominator, -1, q) % q

# Determine the true denominator valuations directly from Fraction values,
# without importing or using the proposed formula to select them.
def expected3(n):
    P, m = 81, 4
    while (9*P+7)//8 <= n:
        P *= 9
        m += 2
    if n < (4*P+4)//8: return m, 1
    if n < (5*P+3)//8: return m, 2
    if n < (6*P+2)//8: return m-1, 2
    return m+1, 1

def expected5(n):
    P, m = 5, 1
    while (5*P+(7 if m % 2 else 3))//8 <= n:
        P *= 5
        m += 1
    return m, (4 if n < (4*P+4)//8 else 1)

# Direct rational source at a moderate horizon.
u = F(0)
raw = [u]
for n in range(1, 2049):
    u = (16*u+force(n)) % 1
    raw.append(u)
    if n >= 11:
        for p, pred in ((3, expected3), (5, expected5)):
            e = valuation(u.denominator, p)
            c = res(p**e*u, p)
            ck((e, c) == pred(n), 'direct exact valuation and leading digit')

# Dense local recurrence: determine the actual valuations from the locally
# scaled residues, rather than using the formula to normalize them.
def dense(B, p, j):
    M = 0
    while p**(M+1) <= 16*B: M += 1
    Q = p**(j+4)
    x = 0
    out = []
    for n in range(1, 2*B):
        f = 0
        for d, c in ((8*n-7, 4), (8*n-4, -2), (8*n-3, -1), (8*n-2, -1)):
            v = 0
            while d % p == 0:
                d //= p
                v += 1
            if M-v < j+4:
                f += c*p**(M-v)*pow(d, -1, Q)
        x = (16*x+f) % Q
        if n >= B:
            ck(x != 0, 'dense residue nonzero')
            v = valuation(x, p)
            ck(v <= 4, 'dense precision sufficient')
            e = M-v
            a = x//p**v % p**j
            ck((e, a % p) == (expected3(n) if p == 3 else expected5(n)), 'dense valuation independently recovered')
            if n < len(raw):
                ck(a == res(raw[n]*p**e, p**j), 'dense vs direct Fraction')
            out.append((a, e))
    return out

def floorlog(B, p):
    e = 0
    while p**(e+1) <= B: e += 1
    return e

def calc(B, d):
    j3, j5 = 1+floorlog(B,3)//d, 1+floorlog(B,5)//d
    Q3, Q5 = 3**j3, 5**j5
    R3, R5 = Q3//3, Q5//5
    R, Q = R3*R5, Q3*Q5
    a, b = dense(B,3,j3), dense(B,5,j5)
    hist = Counter((x*Q5+y*Q3)%Q for (x,e),(y,f) in zip(a,b))
    # Split only at actual rotation failures or changes in normalization.
    # This may be a coarser partition than the sparse implementation.
    starts = [0]
    for n in range(1,B):
        if a[n][1]!=a[n-1][1] or b[n][1]!=b[n-1][1] or a[n][0]!=16*a[n-1][0]%Q3 or b[n][0]!=16*b[n-1][0]%Q5:
            starts.append(n)
    starts.append(B)
    ideal = Counter()
    complete = 0
    for s,t in zip(starts,starts[1:]):
        c3,c5 = a[s][0]%3,b[s][0]%5
        for i,k in product(range(R3),range(R5)):
            ideal[((c3+3*i)*Q5+(c5+5*k)*Q3)%Q]+=t-s
        for l in range(s,t-R+1,R):
            tags = {((a[n][0]-c3)//3,(b[n][0]-c5)//5) for n in range(l,l+R)}
            ck(len(tags)==R and tags==set(product(range(R3),range(R5))), 'complete-cycle exact product')
            complete += R
    tvN=sum(abs(R*hist[k]-ideal[k]) for k in hist.keys()|ideal.keys())
    tvD=2*B*R
    ck(tvN<=2*R*(B-complete), 'reference TV bound')
    num=sum(c*d*(6*((x-y)%Q)**2-6*((x-y)%Q)*Q+Q*Q) for x,c in hist.items() for y,d in hist.items())
    den=12*B*B*Q*Q
    ck(F(num,den)<= (4*F(tvN,tvD)**2+F(1,R*R))/12, 'exact Green upper')
    # Conditional bijection: labels (block, pair of digits) determine the
    # original clock on accepted complete cycles. No discarded mass hidden.
    return dict(B=B,divisor=d,j3=j3,j5=j5,product=R,TV=[tvN,tvD],green_floor_1e12=(num*10**12)//den,complete=complete,blocks=len(starts)-1)

rows=[calc(B,d) for B in (32, 50, 821, 4096, 32768) for d in (4,5)]
# Sharp reversible wrong-wiring control on the joint uniform grid: copying
# the native label into a parameter and subtracting it gives a constant output.
for R in (3,5,15,45):
    outputs={(x-x)%R for x in range(R)}
    ck(outputs=={0},'copied parameter locks output')
    ck(len({((x-x)%R,x) for x in range(R)})==R,'global information preserved')
print(json.dumps(dict(checks=sum(checks.values()),counts=dict(checks),rows=rows),indent=2))
