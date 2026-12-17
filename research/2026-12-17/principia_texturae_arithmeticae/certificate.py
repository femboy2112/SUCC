"""Integer-directed dyadic interval certificate for completed theta curvature.
No floating-point arithmetic in certification; no zeta zeros or fitted values.
Every interval is [lo/2**BITS, hi/2**BITS]. See MANUSCRIPT for analytic tails.
"""
from fractions import Fraction as F
from math import factorial, comb
import json
BITS=96
Q=1<<BITS

def ceildiv(a,b): return -((-a)//b)
def enclose(x):
    x=F(x)
    return (x.numerator*Q//x.denominator, ceildiv(x.numerator*Q,x.denominator))
def add(a,b): return a[0]+b[0],a[1]+b[1]
def sub(a,b): return a[0]-b[1],a[1]-b[0]
def mul(a,b):
    terms=[i*j for i in a for j in b]
    return min(terms)//Q,ceildiv(max(terms),Q)
def scale(a,n):
    return mul(a,enclose(n))
def div_int(a,n):
    assert n>0
    return a[0]//n,ceildiv(a[1],n)
def recip(a):
    assert a[0]>0
    return Q*Q//a[1],ceildiv(Q*Q,a[0])
def power(a,n):
    out=enclose(1)
    for _ in range(n): out=mul(out,a)
    return out

def exp_pos_point(x):
    """Enclose exp(x/Q), x>=0. Reduce argument to [0,1], Taylor then square."""
    assert x>=0
    k=0
    while x>Q*(1<<k):
        k+=1
    r=x//(1<<k),ceildiv(x,1<<k)
    assert r[1]<=Q
    total=term=enclose(1)
    # Taylor terms positive; exact analytic tail <=2/33!.
    for i in range(1,33):
        term=div_int(mul(term,r),i)
        total=add(total,term)
    total=(total[0], total[1]+ceildiv(2*Q,factorial(33)))
    for _ in range(k):
        total=mul(total,total)
    return total

def exp_neg_point(x):
    """Enclose exp(-x/Q) via reciprocal; fast rigorous underflow bound."""
    assert x>=0
    # e>2, so e^-x < 2^-BITS if x>=BITS.
    if x>=BITS*Q: return (0,1)
    return recip(exp_pos_point(x))

def exp_pos(a):
    assert a[0]>=0
    return exp_pos_point(a[0])[0],exp_pos_point(a[1])[1]

def exp_neg(a):
    assert a[0]>=0
    return exp_neg_point(a[1])[0],exp_neg_point(a[0])[1]

def atan_recip(d):
    # 40 terms, next positive; alternating-series rational bounds.
    val=sum((F((-1)**j,(2*j+1)*d**(2*j+1)) for j in range(40)),F(0))
    return val,val+F(1,81*d**81)

def pi_interval():
    a,b=atan_recip(5); c,d=atan_recip(239)
    lo,hi=16*a-4*d,16*b-4*c
    return enclose(lo)[0],enclose(hi)[1]

def tails(j):
    # For x>=2, e^(2x)>50(1+2(x-2)), pi>3; y_n/2>=75 n+150(x-2).
    # Bound 4y²e^-y <=64e^-y/2. e<3,e>2, geometric sum denominator>1/2.
    # Even extension doubles the one-sided moment.
    tail_x=2*384*F(1,2**75)*sum((F(comb(j,k)*2**(j-k)*factorial(k),149**(k+1)) for k in range(j+1)),F(0))
    # On [0,2], n>=6: y_n/2>=54+18(n-6). e^(x/2)<3.
    tail_n=F(2*2*64*3*2**j,2**54)*(1/(1-F(1,2**18)))
    return tail_x+tail_n

def interval_moments(mesh):
    assert mesh>0 and (mesh & (mesh-1))==0
    h=F(1,mesh)
    # Compute positive exp at dyadic mesh endpoints by a rigorous recurrence.
    es=exp_pos(enclose(2*h))
    et=exp_pos(enclose(h/2))
    e2=e1=enclose(1)
    pi=pi_interval()
    assert pi[0]>3*Q
    assert sum((F(4**j,factorial(j)) for j in range(8)),F(0))>50
    totals={j:enclose(0) for j in [0,2,4]}
    minlo=10**100
    for i in range(2*mesh):
        nexte2=mul(e2,es); nexte1=mul(e1,et)
        exp2=(e2[0],nexte2[1]); exp1=(e1[0],nexte1[1])
        phi=enclose(0)
        for n in range(1,6):
            y=scale(mul(pi,exp2),n*n)
            # 4y²-6y increases for y>=3; enclose using endpoints.
            assert y[0]>3*Q
            def poly_at(t):
                return sub(scale(mul((t,t),(t,t)),4),scale((t,t),6))
            polynomial=(poly_at(y[0])[0],poly_at(y[1])[1])
            term=mul(mul(polynomial,exp1),exp_neg(y))
            phi=add(phi,term)
        minlo=min(minlo,phi[0])
        x=(enclose(i*h)[0],enclose((i+1)*h)[1])
        for j in totals:
            totals[j]=add(totals[j],scale(mul(power(x,j),phi),2*h))
        e2,e1=nexte2,nexte1
    assert minlo>=0
    return {j:(t[0],t[1]+enclose(tails(j))[1]) for j,t in totals.items()}

def interval_curvature(m):
    # V=M2/M0, kappa4=M4/M0-3V^2, K=-2*kappa4/V^2 at a=0.
    v=mul(m[2],recip(m[0]))
    k4=sub(mul(m[4],recip(m[0])),scale(mul(v,v),3))
    K=scale(mul(k4,recip(mul(v,v))),-2)
    return v,k4,K

def outward_decimal(a,digits=10):
    p=10**digits
    return [str(F(a[0]*p//Q,p)),str(F(ceildiv(a[1]*p,Q),p))]

def trigamma_ladder(b,j,N=1024):
    total=enclose(0)
    for n in range(1,N+1):
        total=add(total,enclose(F(1,(b+2*n)**j)))
    # Positive decreasing sequence; integral N+1 <= tail <= integral N.
    lo=F(1,2*(j-1)*(b+2*(N+1))**(j-1))
    hi=F(1,2*(j-1)*(b+2*N)**(j-1))
    return add(total,(enclose(lo)[0],enclose(hi)[1]))

def prime_derivative_bound(b,j):
    # Mangoldt(n)<=log(n)<=n/2. W_j=sum Lambda(n)log(n)^(j-1)n^-b.
    # Thus W_j<=2^-j sum_(n>=2)n^(-b+j).
    assert b>j+1
    return (0,enclose(F(1,2**b)*(1+F(2,b-j-1)))[1])

def exterior_completed_curvature(b=14):
    s2,s3,s4=(trigamma_ladder(b,j) for j in (2,3,4))
    V=add(sub(s2,enclose(F(1,(b-1)**2))),prime_derivative_bound(b,2))
    dV=sub(add(scale(s3,-2),enclose(F(2,(b-1)**3))),prime_derivative_bound(b,3))
    ddV=add(sub(scale(s4,6),enclose(F(6,(b-1)**4))),prime_derivative_bound(b,4))
    det=sub(mul(V,ddV),mul(dV,dV))
    assert V[0]>0 and det[0]>0
    K=scale(mul(det,recip(power(V,3))),-2)
    assert K[1]<0
    return {"b":b,"centered_a":str(F(b)-F(1,2)),"curvature":outward_decimal(K),
            "strict_negative_curvature":True,"ladder_terms":1024}

def certificate(mesh=1024):
    m=interval_moments(mesh)
    v,k4,K=interval_curvature(m)
    assert m[0][0]>0 and v[0]>0
    # Exact inequalities on intervals, not midpoint calculations.
    assert k4[1]<0 and K[0]>0
    return {"mesh":mesh,"bits":BITS,"moments":{str(j):outward_decimal(x) for j,x in m.items()},
            "V":outward_decimal(v),"fourth_cumulant":outward_decimal(k4),
            "gaussian_curvature":outward_decimal(K),
            "tail_bounds":{str(j):str(tails(j)) for j in m},
            "strict_positive_curvature":True,"finite_negative_control":exterior_completed_curvature()}

if __name__=='__main__':
    import sys
    mesh=int(sys.argv[1]) if len(sys.argv)>1 else 1024
    print(json.dumps(certificate(mesh),indent=2,sort_keys=True))
