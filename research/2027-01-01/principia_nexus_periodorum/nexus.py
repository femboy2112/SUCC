"""Exact finite comparison and signed Chebyshev transport; standard library only."""
from fractions import Fraction as Q
from dataclasses import dataclass



def mat(a):
    return tuple(tuple(map(Q, row)) for row in a)


def eye(n):
    return tuple(tuple(Q(i == j) for j in range(n)) for i in range(n))


def mm(a, b):
    return tuple(tuple(sum(x*y for x,y in zip(row,col)) for col in zip(*b)) for row in a)


def sub(a,b):
    return tuple(tuple(x-y for x,y in zip(ar,br)) for ar,br in zip(a,b))


def mv(a,x):
    return tuple(sum(aij*xj for aij,xj in zip(row,x)) for row in a)


def flat(a):
    return tuple(x for row in a for x in row)


def gauge(n, x):
    result = [list(row) for row in eye(n)]
    slots = [(i,j) for i in range(n) for j in range(i+1,n)]
    if len(x) != len(slots):
        raise ValueError("wrong gauge coordinate count")
    for (i,j),v in zip(slots,x):
        result[i][j] = Q(v)
    return mat(result)


def invg(a):
    n = len(a)
    result = [list(row) for row in eye(n)]
    for i in reversed(range(n)):
        for j in range(i+1,n):
            result[i][j] = -sum(a[i][k]*result[k][j] for k in range(i+1,j+1))
    return mat(result)


@dataclass(frozen=True)
class Ledger:
    a: tuple
    b: tuple
    rref: tuple
    transform: tuple
    inverse: tuple
    coordinates: tuple
    pivots: tuple
    particular: tuple | None
    kernel: tuple
    certificates: tuple

    @property
    def syndrome(self):
        return self.coordinates[len(self.pivots):]

    def reconstruct(self):
        return mv(self.inverse,self.coordinates)


def eliminate(a,b,n):
    """Store all row operations, even if no shared witness exists."""
    a = mat(a)
    b = tuple(map(Q,b))
    m = len(a)
    if len(b) != m or any(len(row) != n for row in a):
        raise ValueError("shape mismatch")
    r = [list(row) for row in a]
    t = [list(row) for row in eye(m)]
    ti = [list(row) for row in eye(m)]
    pivots = []
    k = 0
    for j in range(n):
        h = next((i for i in range(k,m) if r[i][j]),None)
        if h is None:
            continue
        r[k],r[h] = r[h],r[k]
        t[k],t[h] = t[h],t[k]
        for row in ti:
            row[k],row[h] = row[h],row[k]
        z = r[k][j]
        r[k] = [x/z for x in r[k]]
        t[k] = [x/z for x in t[k]]
        for row in ti:
            row[k] *= z
        for i in range(m):
            if i == k or not r[i][j]:
                continue
            z = r[i][j]
            r[i] = [x-z*y for x,y in zip(r[i],r[k])]
            t[i] = [x-z*y for x,y in zip(t[i],t[k])]
            # Invert elementary row operation by right multiplication.
            for row in ti:
                row[k] += z*row[i]
        pivots.append(j)
        k += 1
    r,t,ti = mat(r),mat(t),mat(ti)
    c = mv(t,b)
    certs = tuple(t[i] for i in range(k,m) if c[i])
    free = [j for j in range(n) if j not in pivots]
    ker = []
    for j in free:
        x = [Q(0)]*n
        x[j] = Q(1)
        for i,p in enumerate(pivots):
            x[p] = -r[i][j]
        ker.append(tuple(x))
    x = None
    if not certs:
        x = [Q(0)]*n
        for i,p in enumerate(pivots):
            x[p] = c[i]
        x = tuple(x)
    return Ledger(a,b,r,t,ti,c,tuple(pivots),x,tuple(ker),certs)


def comparison(periods, galois=()):
    """Common rational upper-unitriangular gauges, not independent local gauges.

    Inputs are already identified rational coordinate models in common
    bases. A place can supply multiple rational coefficient matrices, but
    identity constants must be represented consistently by the caller.
    """
    periods = tuple((mat(a),mat(b)) for a,b in periods)
    galois = tuple((mat(a),mat(b)) for a,b in galois)
    if not periods:
        raise ValueError("need at least one comparison")
    n = len(periods[0][0])
    if n < 1 or any(len(m)!=n or any(len(row)!=n for row in m)
                   for pair in periods+galois for m in pair):
        raise ValueError("matrices must be square, common dimension")
    h = n*(n-1)//2
    def residual(x):
        B,E = gauge(n,x[:h]),gauge(n,x[h:])
        return tuple(v for a,b in periods for v in flat(sub(mm(E,b),mm(a,B)))) + tuple(
            v for a,b in galois for v in flat(sub(mm(a,B),mm(B,b))))
    zero = residual([0]*(2*h))
    columns = []
    for j in range(2*h):
        e = [0]*(2*h)
        e[j] = 1
        columns.append(tuple(x-y for x,y in zip(residual(e),zero)))
    A = tuple(zip(*columns)) if columns else tuple(() for _ in zero)
    return eliminate(A,tuple(-v for v in zero),2*h)


# Formal germs, represented by every coefficient through the declared order.
def mul(a,b):
    if len(a)!=len(b):
        raise ValueError("different truncation")
    return tuple(sum(a[i]*b[k-i] for i in range(k+1)) for k in range(len(a)))


def exp(h):
    if h[0]:
        raise ValueError("expected zero logarithmic constant")
    u = [Q(1)]
    for n in range(1,len(h)):
        u.append(sum(k*h[k]*u[n-k] for k in range(1,n+1))/n)
    return tuple(u)


def inverse(u):
    if u[0]!=1:
        raise ValueError("expected normalized unit")
    v = [Q(1)]
    for n in range(1,len(u)):
        v.append(-sum(u[k]*v[n-k] for k in range(1,n+1)))
    return tuple(v)


def log(u):
    if u[0]!=1:
        raise ValueError("expected normalized unit")
    h = [Q(0)]
    for n in range(1,len(u)):
        h.append(u[n]-sum((k*h[k]*u[n-k] for k in range(1,n)), Q(0))/n)
    return tuple(h)


def cheb(u):
    v = inverse(u)
    return tuple((a+b)/2 for a,b in zip(u,v)),tuple((a-b)/2 for a,b in zip(u,v))


def transport(x,y,m):
    """Powering via signed hyperbola group law; negative steps reverse sign."""
    order = len(x)
    one = (Q(1),)+(Q(0),)*(order-1)
    zero = (Q(0),)*order
    if m < 0:
        y,m = tuple(-v for v in y),-m
    a,b = one,zero
    for _ in range(m):
        a,b = tuple(p+q for p,q in zip(mul(a,x),mul(b,y))),tuple(
            p+q for p,q in zip(mul(a,y),mul(b,x)))
    return a,b


def powmod_unit(u, m, p):
    """Integral unit-pair transport reduced mod p, without dividing by 2."""
    if not u or u[0] % p != 1 or m < 0:
        raise ValueError("expected normalized unit and nonnegative exponent")
    u=tuple(v % p for v in u)
    acc=(1,)+(0,)*(len(u)-1)
    for _ in range(m):
        acc=tuple(v % p for v in mul(acc,u))
    return acc


def ghost_mod(u,p):
    """Coefficients of t*u'/u mod p, with no division by degree."""
    if not u or u[0] % p != 1:
        raise ValueError("expected normalized unit")
    e=[0]
    for n in range(1,len(u)):
        e.append((n*u[n]-sum(u[n-k]*e[k] for k in range(1,n)))%p)
    return tuple(e)
