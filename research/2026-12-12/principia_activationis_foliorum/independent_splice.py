# Independent literal-step comparison for AF-07, with no affine path formulas.
def odd_step(x):
    y=3*x+1
    return y >> ((y & -y).bit_length()-1)

def prefix(x,L):
    z={x}
    for _ in range(L):
        x=odd_step(x)
        z.add(x)
    return z

count=0
for L in range(1,257):
    n=11*(1<<(2*L+3))-1
    assert n%12==3
    assert prefix(n,L).isdisjoint(prefix(n+12,L))
    count+=1
for L in range(1,4):
    K=2*L+3
    e=5*3**(K-1)
    q,r=divmod((1<<e)+1,3**K)
    assert r==0
    n=(q<<K)-1
    assert n%12==3
    assert prefix(n,L).isdisjoint(prefix(n+12,L))
    x=n
    for _ in range(K):x=odd_step(x)
    assert x==1
    count+=1
print('PASS independent splice prefixes',count)
