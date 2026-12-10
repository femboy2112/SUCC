from fractions import Fraction as F
from math import factorial, comb
from sympy import bernoulli, factorint

W=(4,-2,-1,-1); c=(7,4,3,2)
def r(n): return sum(F(w,8*n-a) for w,a in zip(W,c))
def M(j): return sum(w*a**j for w,a in zip(W,c))
def hz(m,a):
    return -F(bernoulli(m+1,a))/(m+1)
checks=0
for m in range(9):
    val=F((-1)**m*M(m+1),8*(m+1))
    for j in range(1,m+1):
        val+=(-1)**j*comb(m,j)*M(j)*8**(m-j)*hz(m-j,F(1))
    assert val==sum(w*8**m*hz(m,F(8-a,8)) for w,a in zip(W,c))
    checks+=1
print('Independent shifted/Hurwitz special values:',checks)
U=[F(0)]
for n in range(1,33): U.append(16*U[-1]+r(n))
checks=0
for n in (0,1,7,19,32):
    for L in (4,8,16,32):
        error=U[n]-sum(16**j*r(n-j) for j in range(L))
        assert error.denominator%2==1 and error.numerator%(16**L)==0
        checks+=1
print('Independent backward reciprocal checks:',checks)
checks=0
for n in (7,16,32):
    rows=[(8*t-a,w*16**(n-t)) for t in range(1,n+1) for w,a in zip(W,c)]
    factors={a:factorint(a) for a,_ in rows}
    for p in sorted({p for a in factors for p in factors[a]}):
        A=[(a,v) for a,v in rows if p in factors[a]]
        if len(A)>6: continue
        moments=[sum(v*factors[a][p]*a**m for a,v in A) for m in range(len(A))]
        # Direct rational elimination of the Vandermonde system.
        from sympy import Matrix
        matrix=Matrix([[a**m for a,v in A] for m in range(len(A))])
        ans=matrix.inv()*Matrix(moments)
        assert list(ans)==[v*factors[a][p] for a,v in A]
        checks+=len(A)
print('Independent small-port Vandermonde coefficients:',checks)
