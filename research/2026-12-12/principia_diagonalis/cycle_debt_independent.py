"""Independent stdlib replay of cycle-centred Collatz gates and debt."""
from fractions import Fraction as F

def v2(n):
    assert n > 0
    return (n & -n).bit_length() - 1

def v3(n):
    assert n > 0
    p = 0
    while n % 3 == 0:
        n //= 3
        p += 1
    return p

def A(x):
    n = 3*x+1
    k = v2(n)
    return n >> k, k

def credit(k):
    return 2*k-3-(k == 1)

minima = {}
checks = 0
for x in range(3, 65536, 2):
    y,k = A(x)
    p = v3(x-1)
    retain = y == 1 or (y-1) % 3**(p+1) == 0
    assert retain == (pow(2,k,3**(p+1)) == 4 % 3**(p+1))
    assert retain == (k % 2 == 0 and (k-2) % (2*3**p) == 0)
    if k != 2 and y > 1 and retain and p <= 1:
        future = (v2(y-1)-1)//2
        for q in range(min(future,2)+1):
            minima.setdefault((p,q), x)
    checks += 1
for p in range(2):
    for q in range(3):
        y = 1 + 4**(q+1)*3**(p+1)
        x = (2**(2+2*3**p)*y-1)//3
        assert minima[p,q] == x

# Use the closed half-period formula, rather than searching a discrete log.
loans = 0
for r in range(1,11):
    k = 3**r+1
    assert pow(2,k,3**(r+1)) == 3**(r+1)-2
    y = (2**k-1)//3
    x = (2**r*(y+1))//3**r-1
    assert (y+1)%3**r==0 and v2(x+1)==r+1
    z=x
    for _ in range(r):
        z,l=A(z)
        assert l==1
        loans+=1
    assert z==y and A(z)==(1,k)

# Fractional normalization, and a credit envelope over every consecutive
# preterminal segment whose starting states are at least seven.
ledger_checks=credit_checks=seeds=0
for n in range(3,1024,2):
    x=n; a=F(1); total=F(n); E=F(n-1)
    start=None; W=0
    for _ in range(1024):
        assert E==a*(x-1)==total-a
        assert E==0 if x==1 else E>=F(2*n,3)
        ledger_checks+=1
        if x==1:
            seeds+=1
            break
        y,k=A(x)
        if x>=7:
            if start is None:
                start=x-1; W=0
            W+=credit(k)
            assert F(y-1)<=start*F(3,4)**W
            credit_checks+=1
        else:
            start=None; W=0
        E+=a*F(4-2**k,3)
        total+=a/3
        a*=F(2**k,3)
        x=y
    else:
        raise AssertionError('finite replay cap')
print({'one_step':checks,'sharp_minima':{str(k):v for k,v in minima.items()},'loan_returns':loans,'ledger_checks':ledger_checks,'credit_envelopes':credit_checks,'seeds':seeds})
