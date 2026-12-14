from fractions import Fraction as F
from itertools import product
from collections import Counter
from hashlib import sha1


def T(x, a):
    return (a*x+1)//2 if x%2 else x//2


def parity(x, a, n):
    out = 0
    for j in range(n):
        out |= (x%2) << j
        x = T(x, a)
    return out


def solve(M, b):
    # Exact Gaussian elimination of the interior stationarity equations.
    A = [list(row)+[rhs] for row, rhs in zip(M,b)]
    n = len(A)
    for i in range(n):
        p = next(j for j in range(i,n) if A[j][i])
        A[i], A[p] = A[p], A[i]
        q = A[i][i]
        A[i] = [x/q for x in A[i]]
        for j in range(n):
            if j != i:
                q = A[j][i]
                A[j] = [x-q*y for x,y in zip(A[j],A[i])]
    return [row[-1] for row in A]


def minimizer(a,c,w,x,y):
    n = len(a)
    M = [[F(0) for _ in range(n-1)] for _ in range(n-1)]
    b = [F(0)]*(n-1)
    for j in range(1,n):
        i = j-1
        M[i][i] = w[j-1]+a[j]**2*w[j]
        b[i] = w[j-1]*c[j-1]-a[j]*w[j]*c[j]
        if j == 1:
            b[i] += w[j-1]*a[j-1]*x
        else:
            M[i][i-1] = -w[j-1]*a[j-1]
        if j == n-1:
            b[i] += a[j]*w[j]*y
        else:
            M[i][i+1] = -a[j]*w[j]
    return [x]+solve(M,b)+[y]


def main():
    # Distinct multipliers and word lengths from the JS probe, including composite a.
    families = reports = labels = 0
    for a,L,k in product((7,9,11),(7,8),(1,2)):
        D = a**k
        m = (D-1).bit_length()
        for seed in (1,3,17,2**L-1):
            p = seed
            s = [0]
            for _ in range(L):
                s.append(s[-1]+p%2)
                p = T(p,a)
            values = []
            for h in range(D):
                x = seed+2**L*h
                hist = [x]
                for _ in range(L):
                    x = T(x,a)
                    hist.append(x)
                assert x == p+a**s[-1]*h
                values.append((hist,parity(x,a,m)))
                labels += 1
            for t in range(L+1):
                d = a**min(k,s[t])
                C = D//d
                depth = (d-1).bit_length()
                for r in range(depth+1):
                    count = Counter((hist[t]%D,code%(2**r)) for hist,code in values)
                    assert len(count) == C*min(d,2**r)
                    assert max(count.values()) == (d+2**r-1)//2**r
                    reports += len(values)
                if depth:
                    assert sum(v==1 for v in Counter((hist[t]%D,code%(2**(depth-1))) for hist,code in values).values()) == C*(2**depth-d)
            families += 1
    # Independent dense elimination, not the closed-form minimizer.
    cases = equations = 0
    for n in range(2,10):
        for mode,offset in product(range(5),range(4)):
            a = [F((-1)**(j%2)*(mode+2),j+1) for j in range(n)]
            c = [F(j-offset,mode+3) for j in range(n)]
            if mode == 4:
                a = [F(16)]*n
                c = [F(4,8*j+1)-F(2,8*j+4)-F(1,8*j+5)-F(1,8*j+6) for j in range(n)]
            w = [F(j+offset+1,mode+1) for j in range(n)]
            x,y = F(offset-2,7),F(3-mode,5)
            path = minimizer(a,c,w,x,y)
            e = [path[j+1]-a[j]*path[j]-c[j] for j in range(n)]
            energy = sum(wj*ej**2 for wj,ej in zip(w,e))/2
            z = x
            for aj,cj in zip(a,c):
                z = aj*z+cj
            K = [F(1)]*n
            for j in range(n-2,-1,-1):
                K[j] = K[j+1]*a[j+1]
            G = sum(kj**2/wj for kj,wj in zip(K,w))
            assert energy == (y-z)**2/(2*G)
            assert sum(kj*ej for kj,ej in zip(K,e)) == y-z
            for j in range(1,n):
                assert w[j-1]*e[j-1] == a[j]*w[j]*e[j]
                equations += 1
            cases += 1
    print(dict(holdout_families=families,integer_labels=labels,report_checks=reports,elimination_cases=cases,adjoint_equations=equations))


if __name__ == '__main__':
    main()
