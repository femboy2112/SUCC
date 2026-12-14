# Boundary amendment for XB-05(b) at the NON-COLLAPSE layer.
# (i) uniformly bounded P=1 lock depth => digit change in every window of length C+1 => (CH) => non-collapse (TM: t16(0)=0).
# (ii) for ANY unbounded g, a collapsing control with k_n^(1) <= g(n)+1 exists; here g(n)=ceil(log2 n) (far below W1's 2 sqrt n).
import math
N=1<<20
s=bytearray(N+40); a=4
while a<N+40:
    s[a-1]=1; a+=math.ceil(math.log2(a))+1
def z(n,prec=12):  # z_n from digits n+1..n+prec
    v=0
    for i in range(n,n+prec): v=16*v+s[i]
    return v/16**prec
for B in [1<<10,1<<13,1<<16,1<<19]:
    t0=sum(max(0,1-16*min(z(n),1-z(n))) for n in range(B,2*B))/B
    # max P=1 lock depth in shell vs log2 n
    best=0; run=0
    for i in range(2*B+30,B,-1):
        run = run+1 if s[i]==s[i-1] else 0   # crude
    print("B=%7d  t_{B,16}(0)=%.4f   gap at B ~ %d (= ceil log2 B)+1"%(B,t0,math.ceil(math.log2(B))+1))
