"""Independent exact BBP half-clock arithmetic and finite-cell diagnostics."""
from fractions import Fraction as F
from math import isqrt
import json


def r(n):
    return F(4,8*n-7)-F(2,8*n-4)-F(1,8*n-3)-F(1,8*n-2)


def a(k):
    return F(1,4*k-3)-F(1,8*k) if k%2 else -F(1,4*k-3)-F(1,4*k-2)


def v2(q):
    def val(n):
        assert n
        n=abs(n)
        return (n & -n).bit_length()-1
    return val(q.numerator)-val(q.denominator)


def exact_source():
    U=W=P=M=A=F(0)
    carries=signatures=0
    for k in range(1,401):
        p=-F(1,2*(4*k-2))-F(1,16*k)
        m=-F(1,4*k-3)-F(1,2*(4*k-2))+F(1,16*k)
        ang=-F(1,2*(4*k-3))-F(1,2*(4*k-2))-F(1,4*(4*k-1))
        P=4*P+p; M=-4*M+m; A=-4*A+ang
        old=W; W=4*W+a(k)
        assert W==P+(-1)**k*M
        if k%2:
            assert v2(W)==-3
            w=8*W
            assert (w.numerator*pow(w.denominator,-1,8))%8==(-pow(k,-1,8))%8
            signatures+=1
        else:
            n=k//2
            assert 4*a(k-1)+a(k)==r(n)
            assert v2(W)>=0
            prev=U; U=16*U+r(n)
            assert W==U
            x=prev%1; y=4*x+a(k-1); j=y//1; l=(4*(y%1)+a(k))//1
            assert 4*j+l==(16*x+r(n))//1
            carries+=1
    return dict(exact_half_steps=400,exact_even_matches=200,exact_odd_signatures=signatures,actual_carry_checks=carries)


def green(xs,L):
    xs=sorted(xs); N=len(xs); S=sum(xs)
    Q=sum(x*x for x in xs); T=sum((2*i-N+1)*x for i,x in enumerate(xs))
    return F(1,6)+F(2*(N*Q-S*S-L*T),N*N*L*L)


def cells(B,digits=10):
    # Directed integer interval for the signed half-clock, including negative forces.
    K=4*B+2*digits+40
    L=0; half=[]; full=[]; parity_intervals=[]
    for k in range(1,K+1):
        f=a(k)
        L+=(f.numerator<<(2*(K-k)))//f.denominator
        if 2*B<=k<4*B:
            sh=2*(K-k)-4*digits
            lo,hi=L>>sh,(L+k)>>sh
            assert lo==hi, ('half raw cell',B,k)
            half.append(lo%(16**digits))
        if k%2==0:
            assert 4*a(k-1)+f==r(k//2)
    # Independent full radix-16 prefix, original signed poles.
    U=0; P=K//2
    for n in range(1,P+1):
        f=r(n)
        assert 0<f<4
        U+=(f.numerator<<(4*(P-n)))//f.denominator
        if B<=n<2*B:
            sh=4*(P-n)-4*digits
            lo,hi=U>>sh,(U+n)>>sh
            assert lo==hi, ('original raw cell',B,n)
            full.append(lo%(16**digits))
    assert half[::2]==full
    # Both are lower integer bounds for the same terminal source; use the tighter intersection.
    low=max(L,U); high=min(L+K+1,U+P+1)
    assert low<high
    complete=[]
    for k in range(2*B,4*B):
        sh=2*(K-k)-4*digits
        lo,hi=low>>sh,high>>sh
        assert lo==hi, ('complete cell',B,k)
        complete.append(lo%(16**digits))
    grid=16**digits
    raw_even=half[::2]; raw_odd=half[1::2]
    # Detect actual carry anomalies only from exact cell bounds at x_{n-1}.
    first=compensated=overflow=uncertain=0
    for n in range(B+1,2*B):
        x=F(raw_even[n-B-1],grid)
        l,u=x,x+F(1,grid)
        t1=1-a(2*n-1)/4; t2=1-r(n)/16
        if any(l<t<u for t in (t1,t2)):
            uncertain+=1; continue
        if l>=t1:
            first+=1
            if l>=t2: overflow+=1
            else: compensated+=1
    assert first==compensated+overflow
    # Compare exact rational Green energies of cell clouds; rounding error <=2/grid
    # per pair via the Lipschitz Bernoulli kernel.
    ce=complete[::2]; co=complete[1::2]
    neg=[(x if i%2==0 else (-x-1)%grid) for i,x in enumerate(complete)]
    J={name:green(x,grid) for name,x in [('raw16',raw_even),('raw4',half),('complete16',ce),('complete4_odd',co),('complete4_pooled',complete),('complete_neg4_pooled',neg)]}
    assert all(0<=v<=F(1,6) for v in J.values())
    # The pooled exact cell energy is convex in its empirical law.
    assert J['complete4_pooled'] <= (J['complete16']+J['complete4_odd'])/2
    return dict(B=B,half_raw_cells=len(half),original_raw_cells=len(full),completed_half_cells=len(complete),digits=digits,exact_green={k:str(v) for k,v in J.items()},green_decimal={k:float(v) for k,v in J.items()},carry_first_overflow=first,carry_compensated=compensated,carry_hex_overflow=overflow,carry_uncertain=uncertain,cell_green_abs_error=str(F(2,grid)))


def main():
    print(json.dumps(dict(**exact_source(),shells=[cells(B) for B in (256,1024,4096,16384)]),indent=2))

if __name__=='__main__': main()
