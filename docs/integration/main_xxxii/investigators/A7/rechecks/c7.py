from fractions import Fraction as F
def units(m,k):
    a=[];x=m
    while len(a)<k:
        if x%2 and x%3: a.append(x)
        x+=1
    return a
def passes(m,n,k):
    a=units(m,k); L=1;R=1
    for x in a: L*=3*x+1; R*=x
    return L>=2**n*R
def U(n,k):
    hi=1
    if not passes(1,n,k): return 0
    while passes(hi*2,n,k): hi*=2
    lo,hi=hi,hi*2
    while hi-lo>1:
        mid=(lo+hi)//2
        if passes(mid,n,k): lo=mid
        else: hi=mid
    return lo
for n,k in [(5,3),(8,5),(16,10),(27,17),(46,29),(65,41)]:
    D=2**n-3**k; Lb=-(-(3**k-2**k)//D)
    print(n,k,D,Lb,U(n,k))
