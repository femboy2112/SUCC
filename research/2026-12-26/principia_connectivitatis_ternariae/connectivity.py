"""21-vacuum ternary addresses, marked anchor transport and grounded causal matrix."""
from fractions import Fraction as F
from pathlib import Path
import importlib.util

HERE = Path(__file__).resolve().parent

def load(name, path):
    sp = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(sp)
    sp.loader.exec_module(m)
    return m

SK = load("connectivity_skeleton", HERE.parent / "principia_sceleti_arithmetici/skeleton.py")
GC = load("connectivity_gamma", HERE.parents[1] / "2026-12-25/principia_gammae_computationalis/computational.py")
CC = SK.CC
ROOT = 21

def anchor(x):
    if type(x) is not int or x <= 0 or x % 6 != 3:
        raise ValueError("positive odd multiple of three")

def representative(y):
    """Unique minimal positive odd ternary-zero source over odd ternary unit y."""
    if type(y) is not int or y <= 0 or y % 2 != 1 or y % 3 == 0:
        raise ValueError("positive odd ternary unit")
    a = next(a for a in range(1,7) if (2**a*y-1)%9 == 0)
    x = (2**a*y-1)//3
    assert CC.step(x)==(y,a)
    return x,a

def fold(x):
    anchor(x)
    y,a = CC.step(x)
    c,b = representative(y)
    k = (a-b)//6
    assert k>=0 and a==b+6*k and 3*x+1==64**k*(3*c+1)
    return dict(x=x,successor=y,valuation=a,core=c,core_valuation=b,winding=k)

def unfold(c,k):
    anchor(c)
    if type(k) is not int or k<0 or fold(c)["core"]!=c:
        raise ValueError("canonical core and nonnegative winding")
    return (64**k*(3*c+1)-1)//3

def hops(a):
    if type(a) is not int or a < 1:
        raise ValueError("positive valuation")
    return 1 if a%2 else 2

def project(y):
    if type(y) is not int or y<=0 or y%2!=1:
        raise ValueError("positive odd input")
    h=(-y)%3
    return SK.S(y,h),h

def branch(a, centered=True):
    """Homogeneous numerator matrix [[A,B],[0,D]], full affine carry."""
    h=hops(a);D=2**a;A=3*4**h
    B=4**h+D*((4**h-1)//3)
    if centered:
        B+=(A-D)*ROOT
    return A,B,D

def compose(left,right):
    """Apply left first, right second. No cancellation of common factors."""
    a,b,d=left; A,B,D=right
    return A*a,A*b+B*d,D*d

def step(x):
    anchor(x)
    y,a=CC.step(x);r,h=project(y);z,b=CC.step(y)
    v,c=CC.step(r)
    assert h==hops(a) and v==z and c==b+2*h
    A,B,D=branch(a)
    assert D*(r-ROOT)==A*(x-ROOT)+B
    return dict(x=x,y=y,a=a,h=h,image=r,common_target=z,
                forward_y_depth=b,inverse_r_depth=c,matrix=(A,B,D),
                fold=fold(r))

def fold_matrix(k):
    """Centered inverse S^(3k), with its full exact constant and scale."""
    if type(k) is not int or k<0:raise ValueError("nonnegative winding")
    d=64**k
    return 1,64*(1-d)//3,d

def core_step(x):
    anchor(x)
    f=fold(x)
    if f["core"]!=x:raise ValueError("canonical anchor required")
    r=step(x)
    y,b=representative(r["common_target"])
    assert r["fold"]["core"]==y
    k=r["fold"]["winding"];f=fold_matrix(k);matrix=compose(r["matrix"],f)
    A,B,D=matrix
    assert A*(x-ROOT)+B==D*(y-ROOT)
    return dict(r,core_image=y,core_image_valuation=b,fold_matrix=f,core_matrix=matrix)

def marked_core_word(x,labels,depth):
    """Exact quotient word, both valuation and OUTGOING fold winding are mandatory."""
    anchor(x);u=x;M=(1,0,1);rows=[]
    for a,k in labels:
        s=core_step(u)
        if (a,k)!=(s["a"],s["fold"]["winding"]):
            raise ValueError("illegal marked canonical word")
        u=s["core_image"];M=compose(M,s["core_matrix"]);rows.append(s)
    A,B,D=M
    assert A*(x-ROOT)+B==D*(u-ROOT)
    j=SK.CT.signed_journal((A*(x-ROOT),B),depth)
    assert j["value"]==D*(u-ROOT)
    return dict(start=x,end=u,labels=tuple(labels),matrix=M,rows=rows,signed_carry=j)

def chart(k,depth):
    """x mod 3^(depth+1) from a root-sibling index mod 3^depth."""
    if type(depth) is not int or depth<0 or type(k) is not int:
        raise ValueError("integer index and nonnegative depth")
    q=3**(depth+1)
    k%=3**depth
    return (pow(64,k+1,3*q)-1)//3

def address(x,depth):
    """Finite 3-adic logarithm lift, NOT finite full rooted inverse address."""
    if type(x) is not int or x%3 or type(depth) is not int or depth<0:
        raise ValueError("multiple of three and nonnegative depth")
    k=0;rows=[]
    for j in range(depth):
        q=3**(j+2)
        candidates=[k+t*3**j for t in range(3)]
        (new,)=tuple(p for p in candidates if chart(p,j+1)==x%q)
        rows.append((j,(new-k)//3**j,new,x%q,x//q))
        k=new
    return dict(x=x,index=k,depth=depth,rows=tuple(rows),
                residue=x%3**(depth+1),quotient=x//3**(depth+1))

def address_branch(k,depth,a):
    """Formal branch on Z_3, consumes a binary label and adds one ternary digit."""
    x=chart(k,depth);q=3**(depth+2);h=hops(a)
    r=(4**h*(3*x+1)*pow(2,-a,q)+(4**h-1)//3)%q
    return address(r,depth+1)["index"]

def marked_word(x,word,depth):
    anchor(x)
    u=x;M=(1,0,1);rows=[]
    for a in word:
        s=step(u)
        if s["a"]!=a:raise ValueError("word not legal at source")
        u=s["image"];M=compose(M,s["matrix"]);rows.append(s)
    A,B,D=M
    assert A*(x-ROOT)+B==D*(u-ROOT)
    j=SK.CT.signed_journal((A*(x-ROOT),B),depth)
    assert j["value"]==D*(u-ROOT)
    return dict(start=x,end=u,word=tuple(word),matrix=M,rows=rows,signed_carry=j)

def growth_episode(x):
    """First actual non-growing R step. Finite by the -3 pole, not net descent."""
    anchor(x)
    # after one step, low valuations 1 and 2 are impossible; a=3 run finite;
    # a=4 forces next a>=5. Generous exact upper bound including first low step.
    first=step(x);out=[first]
    if first["a"]>=5:return out
    u=first["image"]
    v=CC.valuation(u+3)
    cap=v+3
    for _ in range(cap):
        r=step(u);out.append(r);u=r["image"]
        if r["a"]>=5:return out
    raise AssertionError("growth escape theorem violated")

def rooted_bank(seeds,cap=10000):
    """Sparse canonical Q tree. Only witnessed finite paths enter; missing remain missing."""
    parent={ROOT:None};rank={ROOT:0};weight={ROOT:0};unresolved=[]
    for x in seeds:
        anchor(x);x=fold(x)["core"];u=x;path=[];seen=set()
        while u not in parent and u not in seen and len(path)<cap:
            seen.add(u);r=core_step(u);path.append((u,r));u=r["core_image"]
        if u not in parent:
            unresolved.append((x,u,len(path)));continue
        for u,r in reversed(path):
            p=r["core_image"];parent[u]=p;rank[u]=rank[p]+1
            # Actual ordinary weight of T on the *unit successor*, not the zigzag.
            weight[u]=weight[p]+1+r["forward_y_depth"]
    return dict(parent=parent,rank=rank,weight=weight,unresolved=unresolved)

def ray(bank,x):
    """Coordinates of the reduced ancestor incidence row; root column removed."""
    p=bank["parent"];out=[]
    if x not in p:raise ValueError("vertex not certified")
    while x!=ROOT:
        out.append(x);x=p[x]
    return tuple(out)

def geometry(bank,x,y):
    a,b=ray(bank,x),ray(bank,y);shared=set(a)&set(b)
    d=bank["rank"]
    m=max(shared,key=d.__getitem__) if shared else ROOT
    return dict(root_distances=(d[x],d[y]),common=m,gram=d[m],
                distance=d[x]+d[y]-2*d[m],weighted_odd_distance=
                bank["weight"][x]+bank["weight"][y]-2*bank["weight"][m])

def ordinary_distance(bank,x):
    f=fold(x)
    return 1+f["valuation"]+bank["weight"][f["core"]]

def gamma_grounded(bank,values,s,q):
    """Exact GC polynomial in killed root transport; nonzero root input rejected."""
    q=F(q);s=F(s);p=bank["parent"]
    if not 0<q<1 or values.get(ROOT,F())!=0 or set(values)-set(p):
        raise ValueError("grounded finite values and 0<q<1")
    H=max(bank["rank"].values());coeff=GC.coefficients(s,H+1)
    out={ROOT:F()}
    for x in p:
        if x==ROOT:continue
        out[x]=sum((coeff[j]*q**j*F(values.get(u,0)) for j,u in enumerate(ray(bank,x))),F())
    return out

def gamma_root(bank,values,s,q):
    """Root-stationary normalized Gamma, invertible for rational integer shape."""
    q=F(q);s=F(s)
    if s.denominator!=1 or not 0<q<1:raise ValueError("integer shape, contracting q")
    root=F(values.get(ROOT,0))
    delta={x:F(values.get(x,0))-root for x in bank["parent"]}
    g=gamma_grounded(bank,delta,s,q)
    return {x:root+(1-q)**int(s)*v for x,v in g.items()}

def talisman_address(source_row,x,depth):
    """Actual BBP same-source paired readout of a declared arithmetic displacement."""
    anchor(x);N,R,D,K,lanes=source_row;q=3**(depth+1)
    if D%q:raise ValueError("source aperture not born")
    residue=SK.CT.masked_ternary(R,x-ROOT,q)
    k=address(residue+ROOT,depth)["index"]
    return dict(N=N,R=R,D=D,K=K,lanes=lanes,displacement=x-ROOT,
                residue=residue,index=k,quotient=(x-ROOT)//q,fold=fold(x))

def primal_loop_scale(c,k,j):
    """Pullback on signed PQ impulse taps, one triple sibling stride per k."""
    anchor(c)
    if type(k) is not int or k<0 or not 0<=j<4:raise ValueError("marked impulse index")
    return SK.primal_rail_coefficient(c,3*k,j)

def ordinary_lift(bank,seeds=()):
    """Lift certified canonical tree to literal ordinary edges, not weighted approximation."""
    p={1:None};depth={1:0}
    def segment(x,y,a):
        assert (3*x+1)==2**a*y
        if x==1:
            assert y==1
            return # cut stopped root
        z=3*x+1
        assert p.setdefault(x,z)==z
        for _ in range(a):
            assert z%2==0
            assert p.setdefault(z,z//2)==z//2
            z//=2
        assert z==y
    for x,parent in bank["parent"].items():
        y,a=CC.step(x);segment(x,y,a)
        if parent is not None:
            z,b=CC.step(y)
            assert CC.step(parent)[0]==z
            segment(y,z,b)
    for x in seeds:
        f=fold(x)
        if f["core"] in bank["parent"]:
            segment(x,f["successor"],f["valuation"])
    for x in p:
        y=x;path=[]
        while y not in depth:
            path.append(y);y=p[y]
            if len(path)>len(p):raise AssertionError("not a rooted lift")
        for y in reversed(path):depth[y]=depth[p[y]]+1
    return dict(parent=p,rank=depth,root=1)

def ordinary_geometry(bank,x,y):
    """Exact ordinary-edge LCA: even merge points are permitted."""
    p,d=bank["parent"],bank["rank"]
    a,b=x,y
    while d[a]>d[b]:a=p[a]
    while d[b]>d[a]:b=p[b]
    while a!=b:a,b=p[a],p[b]
    return dict(common=a,gram=d[a],distance=d[x]+d[y]-2*d[a])
