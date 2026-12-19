"""Reconciler receipt for the A3/B2 disagreement on MH-01 (main research/2026-12-07/interferentia_mixed_history/MIXED_CLOCK.md:5-46).
Checks exactly: the Taylor coefficients of r(t)=4/(8t-7)-2/(8t-4)-1/(8t-3)-1/(8t-2) at t=0 equal 16/21 (i=0) and
a_i=2^(i-1)+2^(2i-1)+8^i(3^(-i-1)-4*7^(-i-1)) (i>=1), with v_2(a_i)=i-1, and the translate coefficient lemma for j=1..6."""
from fractions import Fraction as F
from math import comb
def v2(q):
    q=F(q); n,d=q.numerator,q.denominator; v=0
    while n%2==0: n//=2; v+=1
    while d%2==0: d//=2; v-=1
    return v
def coef(i):  # coefficient of t^i of sum c_k/(8t-d_k)= -sum c_k (8/d_k)^i / d_k
    return sum(-F(c)*F(8,d)**i/d for c,d in ((4,7),(-2,4),(-1,3),(-1,2)))
assert coef(0)==F(16,21)
I=60
for i in range(1,I):
    a=F(2)**(i-1)+F(2)**(2*i-1)+F(8)**i*(F(1,3**(i+1))-F(4,7**(i+1)))
    assert coef(i)==a and v2(a)==i-1, i
# translate r(t-j): degree-i coefficient = sum_l a_l binom(l,i)(-j)^(l-i); check valuation >= i-1 on truncation l<I (tail has val >= I-1)
for j in range(1,7):
    for i in range(1,30):
        s=sum(coef(l)*comb(l,i)*(-j)**(l-i) for l in range(i,I))
        assert v2(s)>=min(i-1,I-1), (j,i)
print(f"PASS: MH-01 coefficient lemma exact for i<{I}; v2(a_i)=i-1; translate lemma holds for j<=6, i<30 (truncated at degree {I}).")
