"""Independent small finite oracle: explicit words and annihilator cardinalities."""
from itertools import product
from collections import deque


def words(A, n):
    return [w for k in range(n+1) for w in product(range(A), repeat=k)]


def act(ts, s, w):
    for a in w:
        s = ts[a][s]
    return s


def classes(ts, q, n):
    ws = words(len(ts), n)
    return {tuple(q[act(ts, s, w)] for w in ws) for s in range(len(q))}


def separate(ts, q, x, y):
    todo = deque([(x,y,0)]); seen = {(x,y)}
    while todo:
        a,b,d = todo.popleft()
        if q[a] != q[b]: return d
        for t in ts:
            v = t[a],t[b]
            if v not in seen:
                seen.add(v); todo.append((*v,d+1))
    return None


n=3; maps=list(product(range(n), repeat=n)); models=pairs=0
for a,b in product(maps, repeat=2):
    for q in product(range(2), repeat=n):
        ts=(a,b); k=len(set(q)); bound=n-k
        for x,y in product(range(n), repeat=2):
            d=separate(ts,q,x,y)
            via_words=any(q[act(ts,x,w)]!=q[act(ts,y,w)] for w in words(2,bound))
            assert (d is not None)==via_words
            assert d is None or d<=bound
            pairs+=1
        assert len(classes(ts,q,bound))==len(classes(ts,q,bound+1))
        models+=1
print(f'finite automata models={models}, ordered pair checks={pairs}')

# F2 linear oracle uses explicit sets, not row reduction.
def dot(a,b): return (a&b).bit_count()%2
def apply_row(r,m): return (m[0] if r&1 else 0) ^ (m[1] if r&2 else 0)
def add_span(W,rows):
    for r in rows: W = W | {w^r for w in W}
    return W
mats=list(product(range(4),repeat=2)); count=0
for A,B,p in product(mats,mats,range(4)):
    W=add_span({0},[p]); N=[x for x in range(4) if all(dot(w,x)==0 for w in W)]
    c=apply_row(apply_row(p,A),B)^apply_row(apply_row(p,B),A)
    W2=add_span(W,[c]); sigs={dot(c,x) for x in N}
    assert len(W2)==len(W)*len(sigs)
    W1=add_span(W,[apply_row(w,a) for w in W for a in (A,B)])
    W3=add_span(W1,[apply_row(w,a) for w in W1 for a in (A,B)])
    W4=add_span(W3,[apply_row(w,a) for w in W3 for a in (A,B)])
    assert W3==W4
    count+=1
print(f'F2 linear models={count}')

# Signed loop, invisible curvature, scalar spectral orientation.
for k in range(-5,6):
    for x,y,z in product(range(-2,3),repeat=3):
        u=(x+1,y,z); v=(u[0],u[1]+1,u[2]+k*u[0]); w=(v[0]-1,v[1],v[2]); out=(w[0],w[1]-1,w[2]-k*w[0]); assert out==(x,y,z+k)
print('integer square loop checks=1375')
