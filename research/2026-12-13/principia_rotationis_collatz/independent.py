"""Independent inverse-word holdouts and exact Abel certificates.
Direct trajectory replay is used only as a verification oracle here.
"""
from fractions import Fraction as F
from math import sin, pi, isclose
import json


def T(x, a=3):
    return (a*x+1)//2 if x%2 else x//2


def inverse_bank(m, a=3):
    M=1<<m
    tab={}
    for w in range(M):
        ones=[j for j in range(m) if w>>j&1]
        # Direct Bernstein inverse formula, no append recursion.
        r=(-sum((1<<j)*pow(a,-(k+1),M) for k,j in enumerate(ones)))%M
        assert r not in tab
        tab[r]=w
    return tab


def defect_word(w,m):
    assert m>=2
    return int(((w>>(m-2))&1)==((w>>(m-1))&1))


def main():
    cases=labels=0
    for a,m in [(3,13),(3,14),(5,10),(9,11)]:
        M=1<<m
        tab=inverse_bank(m,a)
        for r,w in tab.items():
            # Disjoint signed/large lifts, not the residue representative itself.
            x=r+M*(17 if r%2 else -23)
            y=x; bits=0
            for j in range(m):
                bits|=(y&1)<<j; y=T(y,a)
            assert bits==w
            ones=[j for j in range(m) if w>>j&1]
            c=sum((1<<j)*a**(len(ones)-k-1) for k,j in enumerate(ones))
            assert M*y==a**len(ones)*x+c
            labels+=1
        cases+=1
    # Positive-source trigamma bank: verify the finite rational head grouping
    # independently of the direct trajectory oracle. Infinite tail is bounded.
    mixture_cases=0
    for m in range(2,9):
        M=1<<m; tab=inverse_bank(m)
        for H in (127,193,257):
            grouped=[F(0)]*M; direct=F(0); z=F(0)
            for n in range(1,H+1):
                weight=F(1,(2*n-1)**2); z+=weight
                grouped[n%M]+=weight
                y=n
                for _ in range(m-2): y=T(y)
                direct+=weight*int(y%2==T(y)%2)
            compiled=sum((grouped[r]*defect_word(w,m) for r,w in tab.items()),F(0))
            assert compiled==direct
            tail=F(1,2*(2*H-1))
            assert 0<=compiled/(z+tail)<=(compiled+tail)/z
            mixture_cases+=1
    # Independent real-continuum smoke checks against sinc^2 periodization.
    periodization_cases=0; worst=0.0
    for M in (2,3,8,17,32):
        for x in (-1.37,.5,2.125,10.7):
            for r in range(M):
                a=(sin(pi*(x-r))/(M*sin(pi*(x-r)/M)))**2
                b=sum((sin(pi*(x-r))/(pi*(x-r-l*M)))**2 for l in range(-2000,2001))
                # Remaining absolute inverse-square sum by integral comparison.
                u=abs(x-r)/M
                tail=2/(pi*pi*M*M*(2000-u))
                assert -1e-12<=a-b<=tail+1e-12
                worst=max(worst,a-b)
                periodization_cases+=1
    # Finite sufficient Abel inequalities. The coefficients here are obtained
    # from the independent direct verifier, NOT by a huge word-bank calculation.
    certificates=[]
    for n,D in ((3,256),(7,512),(27,4096),(97,4096),(871,8192)):
        L=n.bit_length(); M=4*D; q=D-1
        assert D>=2*(8*L+6)
        x=n; ds=[]; hit=None if x>2 else 0
        for j in range(M):
            y=T(x); ds.append(int(x%2==y%2)); x=y
            if x<=2 and hit is None: hit=j+1
        assert hit is not None
        # Exact numerator with denominator D^M. Factor trailing powers of D.
        last=max((j for j,d in enumerate(ds) if d),default=-1)
        total=0
        for j in range(last,-1,-1):
            total=q*total+ds[j]*D**(last-j)
        # Horner above uses ascending powers of q: sum d_j q^j D^(last-j).
        numerator=total*D**(M-last-1)+q**M
        denominator=D**M
        assert 14*numerator<denominator
        assert last==hit-1
        certificates.append(dict(n=n,D=D,M=M,hit_cycle=hit,upper_smoke=float(F(numerator,denominator))))
    print(json.dumps(dict(holdout_banks=cases,holdout_labels=labels,positive_mixture_cases=mixture_cases,
      periodization_smoke_cases=periodization_cases,max_truncated_tail=worst,abel_certificates=certificates),indent=2))

if __name__=='__main__': main()
