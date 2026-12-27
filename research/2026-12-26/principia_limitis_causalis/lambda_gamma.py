"""Pure untyped lambda terms (de Bruijn), bounded normal-order beta interpreter.
This is a finite normalization experiment, not an unbounded Collatz oracle."""
def V(i):return ('v',i)
def L(t):return ('l',t)
def A(f,x):return ('a',f,x)
def call(f,*xs):
    for x in xs:f=A(f,x)
    return f
def shift(t,d,c=0):
    k=t[0]
    if k=='v':return V(t[1]+d) if t[1]>=c else t
    if k=='l':return L(shift(t[1],d,c+1))
    return A(shift(t[1],d,c),shift(t[2],d,c))
def subst(t,j,s,c=0):
    k=t[0]
    if k=='v':return shift(s,c) if t[1]==j+c else t
    if k=='l':return L(subst(t[1],j,s,c+1))
    return A(subst(t[1],j,s,c),subst(t[2],j,s,c))
def step(t):
    k=t[0]
    if k=='a':
        f,x=t[1:]
        if f[0]=='l':return shift(subst(f[1],0,shift(x,1)),-1)
        p=step(f)
        if p is not None:return A(p,x)
        p=step(x)
        if p is not None:return A(f,p)
    if k=='l':
        p=step(t[1])
        if p is not None:return L(p)
    return None
def norm(t,cap=200000):
    for j in range(cap+1):
        p=step(t)
        if p is None:return t,j
        if j==cap:break
        t=p
    return None,cap
def C(n):
    if type(n) is not int or n<0:raise ValueError("Church natural")
    t=V(0)
    for _ in range(n):t=A(V(1),t)
    return L(L(t))
ADD=L(L(L(L(call(V(3),V(1),call(V(2),V(1),V(0)))))))
MUL=L(L(L(call(V(2),call(V(1),V(0))))))
def triple(a,b,c):return L(call(V(0),shift(a,1),shift(b,1),shift(c,1)))
def gamma_step(q):
    a,b,c=V(3),V(2),V(1)
    B=call(ADD,b,call(MUL,C(q),a))
    D=call(ADD,c,call(MUL,C(q),B))
    return L(A(V(0),L(L(L(L(call(V(0),a,B,D)))))))
def decode_nat(t):
    assert t[0]=='l' and t[1][0]=='l'
    t=t[1][1];n=0
    while t[0]=='a':
        assert t[1]==V(1);n+=1;t=t[2]
    assert t==V(0);return n
def decode_triple(t):
    assert t[0]=='l';a=t[1];xs=[]
    while a[0]=='a':xs.append(a[2]);a=a[1]
    assert a==V(0);return [decode_nat(v) for v in xs[::-1]]
def gamma(s,q,history):
    term=call(C(s),gamma_step(q),triple(*(C(n) for n in history)))
    nf,n=norm(term)
    if nf is None:return None,n
    return decode_triple(nf),n
OMEGA=A(L(A(V(0),V(0))),L(A(V(0),V(0))))
