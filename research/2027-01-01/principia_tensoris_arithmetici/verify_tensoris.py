"""Exact independent rank/transport controls for TENSORIS ARITHMETICI.
Standard library only. All random trials deterministic, no arithmetic proof input.
"""
from fractions import Fraction as F
from itertools import combinations, permutations
from random import Random
from math import prod

R = Random(20270101)

def shape(a):
    return len(a), len(a[0]) if a else 0

def trans(a):
    return [list(x) for x in zip(*a)]

def zero(m,n):
    return [[0]*n for _ in range(m)]

def eye(n):
    return [[int(i==j) for j in range(n)] for i in range(n)]

def add(a,b):
    assert shape(a)==shape(b)
    return [[x+y for x,y in zip(u,v)] for u,v in zip(a,b)]

def scale(a,k):
    return [[k*x for x in u] for u in a]

def mul(a,b):
    assert shape(a)[1]==shape(b)[0], (shape(a),shape(b))
    return [[sum(x*y for x,y in zip(row,col)) for col in zip(*b)] for row in a]

def mm(*args):
    a=args[0]
    for b in args[1:]:
        a=mul(a,b)
    return a

def block(e,s,d):
    return [row+[0]*shape(d)[1] for row in e]+[a+b for a,b in zip(s,d)]

def norm(x,p):
    x=F(x)
    return x if p is None else x.numerator*pow(x.denominator,-1,p)%p

def inv(x,p):
    return 1/F(x) if p is None else pow(int(x),-1,p)

def rref(a,p=None):
    a=[[norm(x,p) for x in row] for row in a]
    rank=0
    piv=[]
    if not a:
        return a,piv
    for col in range(len(a[0])):
        k=next((i for i in range(rank,len(a)) if a[i][col]),None)
        if k is None:
            continue
        a[k],a[rank]=a[rank],a[k]
        v=inv(a[rank][col],p)
        a[rank]=[norm(x*v,p) for x in a[rank]]
        for i,row in enumerate(a):
            if i!=rank:
                v=row[col]
                a[i]=[norm(x-v*y,p) for x,y in zip(row,a[rank])]
        piv.append(col)
        rank+=1
        if rank==len(a):
            break
    return a,piv

def rk(a,p=None):
    return len(rref(a,p)[1])

def null_vectors(a,p=None):
    m,n=shape(a)
    assert m>0
    b,piv=rref(a,p)
    out=[]
    for j in range(n):
        if j not in piv:
            v=[0]*n
            v[j]=1
            for i,k in enumerate(piv):
                v[k]=norm(-b[i][j],p)
            out.append(v)
    return out

def quotient_defect(e,s,d,p=None):
    # Independent construction using the left annihilator of the boundary.
    # Q: Z -> Z/im d, K: ker E -> V. No Gram used in finite fields.
    k=null_vectors(e,p)
    q=null_vectors(trans(d),p)
    if not k or not q:
        return 0
    return rk(mm(q,s,trans(k)),p)

def det(a):
    n,m=shape(a)
    assert n==m
    return sum((-1)**sum(t[i]>t[j] for i in range(n) for j in range(i+1,n))
               *prod(a[i][t[i]] for i in range(n))
               for t in permutations(range(n)))

def exterior(a,k):
    m,n=shape(a)
    return [[det([[a[i][j] for j in cc] for i in rr])
             for cc in combinations(range(n),k)]
            for rr in combinations(range(m),k)]

def minor_witness(a):
    r=rk(a)
    if r==0:
        return 1,(),()
    for rr in combinations(range(shape(a)[0]),r):
        for cc in combinations(range(shape(a)[1]),r):
            d=det([[a[i][j] for j in cc] for i in rr])
            if d:
                return d,rr,cc
    raise AssertionError("missing rank witness")

def rand(m,n):
    return [[R.randint(-3,3) for _ in range(n)] for __ in range(m)]

def frame(n):
    a,b=eye(n),eye(n)
    for _ in range(5):
        i,j=R.sample(range(n),2)
        f,g=eye(n),eye(n)
        f[i][j]=R.randint(-3,3)
        g[i][j]=-f[i][j]
        a,b=mul(f,a),mul(b,g)
    assert mul(a,b)==eye(n) and mul(b,a)==eye(n)
    return a,b

def test_rank_and_primes():
    count=good=0
    for _ in range(300):
        e,s,d=rand(2,3),rand(3,3),rand(3,2)
        # Include deliberate rank-deficient operand/boundary rows.
        if R.randrange(3)==0: e[1]=e[0][:]
        if R.randrange(3)==0:
            for row in d: row[1]=row[0]
        b=block(e,s,d)
        w=[minor_witness(u) for u in (e,d,b)]
        for p in (None,2,3,5,7,11,13):
            r=quotient_defect(e,s,d,p)
            assert rk(b,p)==rk(e,p)+rk(d,p)+r
            if p:
                er,jr,br=rk(e,p),rk(d,p),rk(b,p)
                ec,jc,bc=rk(e),rk(d),rk(b)
                assert br<=bc and er<=ec and jr<=jc
                assert r<=bc-ec-jc+(ec-er)+(jc-jr)
                if all(dv%p for dv,_,_ in w):
                    assert (er,jr,br)==(ec,jc,bc)
                    assert r==quotient_defect(e,s,d)
                    good+=1
            count+=1
    print(f"block rank vs independent kernel/annihilator: {count} exact fields; {good} good-prime certificates PASS")

def test_reversible_block():
    count=0
    for _ in range(180):
        e,s,d=rand(2,3),rand(3,3),rand(3,2)
        a,ai=frame(3); p,pi=frame(2); c,ci=frame(3); f,fi=frame(2)
        l,h=rand(3,2),rand(2,3)
        ep=mm(p,e,ai); dp=mm(c,d,fi); sp=add(add(mm(c,s,ai),mul(l,ep)),mul(dp,h))
        # full block equivalence, all source/carry and output witness maps explicit
        row_frame=[x+[0]*3 for x in p]+[x+y for x,y in zip(mul(l,p),c)]
        col_frame=[x+[0]*2 for x in ai]+[x+y for x,y in zip(mul(fi,h),fi)]
        assert block(ep,sp,dp)==mm(row_frame,block(e,s,d),col_frame)
        v,b=rand(3,1),rand(2,1)
        vp=mul(a,v); bp=add(mul(f,b),scale(mul(h,vp),-1))
        assert mul(ai,vp)==v and mul(fi,add(bp,mul(h,vp)))==b
        assert mul(ep,vp)==mm(p,e,v)
        assert add(mul(sp,vp),mul(dp,bp))==add(mul(c,add(mul(s,v),mul(d,b))),mm(l,p,e,v))
        for prime in (None,2,3,5,7,11):
            assert quotient_defect(ep,sp,dp,prime)==quotient_defect(e,s,d,prime)
            count+=1
    print(f"reversible operand/boundary shear, exact full payload: {count} field cases PASS")

def test_tensor_exterior():
    for _ in range(100):
        d=rand(3,3)
        a,ai=frame(3); c,ci=frame(3)
        # Coefficient metric is positive definite, not implicit identity after shear.
        u,ui=frame(3); g=mul(u,trans(u))
        dp=mm(c,d,ai); gp=mm(a,g,trans(a))
        tensor=mm(d,g,trans(d)); tp=mm(dp,gp,trans(dp))
        assert tp==mm(c,tensor,trans(c))
        assert rk(tensor)==rk(d)
        for k in (1,2,3):
            assert exterior(dp,k)==mm(exterior(c,k),exterior(d,k),exterior(ai,k))
    print("metric-transport covariance and uncontracted exterior minors: 100 frames, 300 exterior identities PASS")

def test_guard():
    # Independent E and zero-condition check: guard splitting may be trivial
    # for complete coordinates, but dropping a guard leaves a live direction.
    e=[[1,0,0]]; d=[[0,0,0],[0,0,1]]
    fs=[[[1,0,0],[0,1,0],[0,0,0]],[[0,0,0],[0,0,0],[0,0,1]]]
    assert add(*fs)==eye(3)
    ker=null_vectors(e)
    # A nonzero hidden residual is detected by exactly one of the guards.
    for v in ker:
        col=trans([v])
        assert add(mul(fs[0],col),mul(fs[1],col))==col
        assert mul(e,mul(fs[0],col))==[[0]] and mul(e,mul(fs[1],col))==[[0]]
    assert mul(d,fs[0])==zero(2,3)
    assert mul(d,fs[1])!=zero(2,3)
    # Dropping the second guard would wrongly conclude zero.
    assert rk(d)==1
    print("same-kernel guard and missing-color mutation PASS")

def test_hostile():
    # Rank can reappear because the primary row loses rank, even if total
    # block rank stays unchanged. Boundary rank loss has same effect.
    for p in (2,3,5,7,11,13):
        e,s,d=[[p]],[[1]],[[0]]
        assert rk(block(e,s,d))==rk(block(e,s,d),p)==1
        assert quotient_defect(e,s,d)==0 and quotient_defect(e,s,d,p)==1
        e,s,d=[[0]],[[1]],[[p]]
        assert quotient_defect(e,s,d)==0 and quotient_defect(e,s,d,p)==1
    # No common good prime implied by pointwise good-prime witnesses:
    # E_n=[product of first n primes]; over a fixed prime rank eventually drops.
    primes=(2,3,5,7,11,13,17,19)
    for i,p in enumerate(primes):
        for n in range(i+1,len(primes)+1):
            assert quotient_defect([[prod(primes[:n])]],[[1]],[[0]],p)==1
    # Isotropic Gram even though D is nonzero; keep factor/exterior ledger.
    col=[[1],[2]]
    assert rk(col,5)==1 and rk(mm(trans(col),col),5)==0
    # Losing input metric under a shear gives wrong stress.
    d=eye(2); a=[[1,1],[0,1]]; ai=[[1,-1],[0,1]]
    assert mm(ai,trans(ai))!=eye(2)
    assert mm(ai,a,trans(a),trans(ai))==eye(2)
    # Trace + reflected rows & exact sum/difference.
    r=[[1,-1,1],[-1,1,1]]
    h=[[1,1],[1,-1]]
    assert mul(h,r)==[[0,0,2],[2,-2,0]]
    assert mm(h,r,trans(r),trans(h))==[[4,0],[0,8]]
    assert rk(r)==2 and rk([row[:2] for row in r])==1
    assert rk(r,2)==1 # preserve the unnormalized raw row and integer lattice
    print("rank-loss, varying bad primes, isotropic Gram, metric deletion, trace deletion and char-2 controls PASS")

if __name__=="__main__":
    test_rank_and_primes()
    test_reversible_block()
    test_tensor_exterior()
    test_guard()
    test_hostile()
    print("5 exact groups PASS; no arithmetic localization, period or transcendence theorem assumed.")
