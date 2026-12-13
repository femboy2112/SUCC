"""Independent exact integer replay of factor swaps and inverse-fiber quotient."""
def accelerated(n):
    m=3*n+1
    k=(m&-m).bit_length()-1
    return m>>k,k

def q_direct(n):
    y,k=accelerated(n)
    return ((2 if k%2 else 4)*y-1)//3

def peel_string(n):
    s=""
    c=n
    while c:
        s=str(c%4)+s
        c//=4
    a=len(s)-len(s.rstrip("1"))
    core=int(s[:-a] or "0",4) if a else n
    return core,a

counts={"suffix":0,"quotient":0,"high_exit":0,"extra":0,"path":0}
for n in range(1,65536,2):
    c,a=peel_string(n)
    y,k=accelerated(n)
    assert n==4**a*c+(4**a-1)//3
    assert k==2*a+(c%2)
    assert y==(3*c+1)//(1+c%2)
    counts["suffix"]+=1
    q=q_direct(n)
    assert q<=n and q_direct(q)==q and accelerated(q)[0]==y
    qnext=q_direct(y)
    if q>1:
        assert (qnext>q)==(accelerated(q)[1]==1 and qnext==y)
    counts["quotient"]+=1
    z=n;r=0
    while accelerated(z)[1]==1:
        z=accelerated(z)[0];r+=1
    Y,K=accelerated(z)
    if r and K>2:
        small=(n-1)//2
        large=n
        for j in range(r+1):
            small=accelerated(small)[0]
            large=accelerated(large)[0]
        assert small==large
        counts["high_exit"]+=1
    if 1<=r<=4 and K==2 and Y%8==5:
        assert q_direct(Y)<n
        counts["extra"]+=1
for n in range(1,2048,2):
    x=n;q=q_direct(n)
    for _ in range(2048):
        if q==1:
            break
        x=accelerated(x)[0];q=q_direct(accelerated(q)[0])
        assert q_direct(x)==q
        counts["path"]+=1
    else:
        raise AssertionError("finite replay cap")
    assert accelerated(x)[0]==1
print(counts)
