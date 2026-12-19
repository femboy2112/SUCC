"""OB-32--39 exact arithmetic controls; no selected asymptotic inference."""
from fractions import Fraction as Q
from itertools import product
from math import prod
from collections import defaultdict
import json
from material_probe import poles, tape, primary, prime_factors, lock_origin, solve, energy, floor, K

REF = (Q(1,2), Q(1,4), Q(1,8), Q(1,8))
SPLITS = (((0,), (1,2,3)), ((1,), (2,3)), ((2,), (3,)))

def probs(n):
    a=(Q(4,8*n-7),Q(2,8*n-4),Q(1,8*n-3),Q(1,8*n-2))
    s=sum(a)
    return tuple(x/s for x in a)

def haar(n,v):
    p=probs(n)
    mean=sum(x*y for x,y in zip(p,v))
    var=sum(x*(y-mean)**2 for x,y in zip(p,v))
    def mass(I): return sum(p[i] for i in I)
    def avg(I): return sum(p[i]*v[i] for i in I)/mass(I)
    parts=[mass(L)*mass(R)/(mass(L)+mass(R))*(avg(L)-avg(R))**2
           for L,R in SPLITS]
    assert sum(parts)==var
    return parts

def shell(B):
    R=Q(1)
    for n in range(B,2*B):
        ratios=[p/r for p,r in zip(probs(n),REF)]
        assert max(ratios)/min(ratios)==Q(8*n-2,8*n-7)
        R*=max(ratios)/min(ratios)
    assert R<=Q(2*B-1,B-1)<=3
    return dict(B=B,contrast_display=float(R),bound_display=float(Q(2*B-1,B-1)))

def tree(B,depth,scale):
    # Four-mark generation is a compressed binary prefix tree;
    # each edge carries cut mass, not bare per-branch stiffness.
    p=[probs(n) for n in range(B,B+depth)]
    G=[scale(n) for n in range(B,B+depth)]
    layers=[[()]]
    mass={():Q(1)}
    edges=[]
    for j in range(depth):
        nodes=[]
        for parent in layers[-1]:
            for k in range(4):
                child=parent+(k,)
                mass[child]=mass[parent]*p[j][k]
                edges.append((parent,child,G[j]*mass[child]))
                nodes.append(child)
        layers.append(nodes)
    R=sum(1/g for g in G)
    # Independently solve for interior voltages by rational elimination.
    nodes=[a for layer in layers[1:-1] for a in layer]
    idx={a:i for i,a in enumerate(nodes)}
    A=[[Q(0) for _ in nodes] for _ in nodes]; f=[Q(0) for _ in nodes]
    for a,b,c in edges:
        for v,w in ((a,b),(b,a)):
            if v not in idx: continue
            i=idx[v];A[i][i]+=c
            if w in idx:A[i][idx[w]]-=c
            elif w==():f[i]+=c
    v=dict(zip(nodes,solve(A,f))) if nodes else {}
    v[()]=Q(1)
    v.update({a:Q(0) for a in layers[-1]})
    for j,layer in enumerate(layers):
        theoretical=1-sum(1/g for g in G[:j])/R
        assert all(v[a]==theoretical for a in layer)
    assert sum(c*(v[a]-v[b])**2 for a,b,c in edges)==1/R
    assert sum(c*(1-v[b]) for a,b,c in edges if not a)==1/R
    return dict(B=B,depth=depth,edge_count=len(edges),R_display=float(R))

def actual_edges(u, B, N):
    ps=sorted({p for n in range(1,B+N) for d in (8*n-7,8*n-4,8*n-3,8*n-2)
               for p in prime_factors(d) if p>2})
    edges=[]
    for p in ps:
        x=[(i,primary(u[B+i],p)) for i in range(N) if primary(u[B+i],p)]
        for (i,a),(j,b) in zip(x,x[1:]):
            sign=(1 if a<Q(1,2) else -1)*(1 if b<Q(1,2) else -1)
            edges.append((i,j,Q(1,p),sign))
    return edges

def cover(B,N,q):
    u=tape(B+N-1)
    shift=lock_origin(u,B,B+N-1)
    v=[x+16**n*shift for n,x in enumerate(u)]
    es=actual_edges(u,B,N)
    assert es==actual_edges(v,B,N)
    D=[n*poles(n)[2] for n in range(B,B+N)]
    def mat(t):
        h=[floor(t[n]) for n in range(B,B+N)]
        m=[[D[i//q] if i==j else Q(0) for j in range(N*q)] for i in range(N*q)]
        for i,j,w,s in es:
            for k in range(q):
                a=i*q+k;b=j*q+(k+h[j]-h[i])%q
                m[a][a]+=w;m[b][b]+=w;m[a][b]-=s*w;m[b][a]-=s*w
                # Coordinate transport by the actual unwrapped source difference.
                xa=(t[B+i]%1+k)/q
                xb=(t[B+j]%1+(k+h[j]-h[i])%q)/q
                assert (xb-xa-(t[B+j]-t[B+i])/q)%1==0
        return h,m
    h,A=mat(u);g,C=mat(v)
    perm=[i*q+(k+g[i]-h[i])%q for i in range(N) for k in range(q)]
    assert all(A[i][j]==C[perm[i]][perm[j]] for i in range(N*q) for j in range(N*q))
    # Equal-branch common-mode invariance, including signed edges.
    base=[[sum(A[i*q][j*q+k] for k in range(q)) for j in range(N)] for i in range(N)]
    for i,j in product(range(N),repeat=2):
        assert all(sum(A[i*q+l][j*q+k] for k in range(q))==base[i][j] for l in range(q))
    f=[Q(i+1) for i in range(N)]
    z=solve(base,f);z2=solve(A,[f[i//q] for i in range(N*q)])
    assert z2==[z[i//q] for i in range(N*q)]
    # One independent inverse-column check per fiber; all clock bounds exact.
    diag=[solve(A,[Q(int(j==i*q)) for j in range(N*q)])[i*q] for i in range(N)]
    bound=2+4*sum(Q(1,j) for j in range(1,16*B+1))
    assert min(diag)>=1/bound and max(diag)<=1
    eu=energy(u[B:B+N]);ev=energy(v[B:B+N])
    return dict(B=B,N=N,q=q,edges=len(es),lifted_edges=len(es)*q,
                conjugate=True,common_mode_exact=True,diagonal_ratio_display=float(max(diag)/min(diag)),
                genuine_J_display=float(eu/N**2),locked_J_display=float(ev/N**2))

def green_innovation(B,q,mode):
    mu=[(x%1,Q(1,5)) for x in tape(B+4)[B:]]
    uniform=[(Q(1,q),)*q for _ in mu]
    if mode=="pole-root":
        p=[(probs(n)[0],1-probs(n)[0]) for n in range(B,B+5)]
        assert q==2
    elif mode=="pole-four":
        p=[probs(n) for n in range(B,B+5)]
        assert q==4
    else:
        p=[(Q(1),)+(Q(0),)*(q-1) for _ in mu]
    def lift(ps):
        return [((x+i)/q,w*ps[j][i]) for j,(x,w) in enumerate(mu) for i in range(q)]
    def norm(lst):
        return sum(w*v*K(x-y) for x,w in lst for y,v in lst)
    def inner(A,B):
        return sum(w*v*K(x-y) for x,w in A for y,v in B)
    R=lift(uniform);S=lift(p)
    D=S+[(x,-w) for x,w in R]
    eps=max(sum(abs(v-Q(1,q)) for v in row) for row in p)
    assert norm(R)==norm(mu)/q**2 and inner(R,D)==0
    assert norm(S)==norm(R)+norm(D)
    assert 0<=norm(D)<=eps**2/6
    if mode=="deterministic":assert norm(D)>0
    return dict(B=B,q=q,mode=mode,epsilon_display=float(eps),
                innovation_display=float(norm(D)))

def flux_partition(xs):
    xs=sorted(x%1 for x in xs);N=len(xs)
    mu=Q(N,2)-sum(xs)
    mids=[i+Q(1,2)-N*x-mu for i,x in enumerate(xs)]
    lo=min(mids)-Q(1,2);hi=max(mids)+Q(1,2)
    assert hi-lo>=1
    # OB-31 density >=1/N a.e. on its full support; scan unit cell endpoints.
    cuts=sorted(set(z+s*Q(1,2) for z in mids for s in (-1,1)))
    assert all(any(abs((a+b)/2-z)<Q(1,2) for z in mids)
               for a,b in zip(cuts,cuts[1:]))
    for center in (lo,hi,(lo+hi)/2,*mids):
        mass=sum(max(Q(0),min(z+Q(1,2),center+Q(1,2))-
                          max(z-Q(1,2),center-Q(1,2))) for z in mids)/N
        assert mass>=Q(1,2*N)
    return N

def main():
    for n in range(1,1025):
        P,Qm,s,r,k=poles(n)
        p=probs(n)
        for L,R in SPLITS:
            l,h=sum(p[i] for i in L),sum(p[i] for i in R)
            assert abs(l-h)/(l+h)<=Q(5,16*n-9)
        v=haar(n,(1,-1,-1,-1))
        assert v[1:]==[0,0] and s*v[0]==k
        haar(n,(n%7, -3, 5, n%5))
    # Independent exhaustive path ratio calculation on a small shell.
    B=2
    ratios=[prod(probs(n)[i]/REF[i] for n,i in zip(range(B,2*B),seq))
            for seq in product(range(4),repeat=B)]
    assert max(ratios)/min(ratios)==prod(Q(8*n-2,8*n-7) for n in range(B,2*B))
    # Mutate the normalization to uniform four-mark counting: limiting
    # path contrast 4 per generation. It must fail the bounded-shell criterion.
    bad=prod(max(probs(n))/min(probs(n)) for n in range(16,32))
    assert bad>3
    # Symmetric local weights cannot control absolute scale.
    # Binary tree cut masses G_j=2^j, 1, 2^-j respectively.
    d=12
    radial=[sum(Q(1)/(Q(2)**(a*j)) for j in range(1,d+1)) for a in (1,0,-1)]
    assert radial==[1-Q(1,2**d),Q(d),Q(2**(d+1)-2)]
    return dict(status="EXACT_FINITE_MODEL_NOT_SELECTED_PROOF",haar_clocks=1024,
                shells=[shell(B) for B in (2,4,8,16,64,256,1024,4096)],
                uniform_four_mutant_contrast_display=float(bad),
                trees=[tree(B,3,scale) for B in (2,33,129) for scale in
                       (lambda n:n*poles(n)[4],lambda n:poles(n)[2],lambda n:1/poles(n)[4])],
                covers=[cover(B,N,q) for B,N,q in ((8,5,2),(16,5,4),(64,6,8),(257,5,4))],
                radial_compliance=[str(x) for x in radial],
                green_innovations=[green_innovation(B,q,mode) for B in (8,257)
                    for q,mode in ((2,"pole-root"),(4,"pole-four"),(4,"deterministic"))],
                flux_partition_cloud_sizes=[flux_partition(xs) for xs in
                    ([Q(0)]*12,[Q(i,12) for i in range(12)],
                     [Q(0),Q(1,4),Q(1,4),Q(9,10)],
                     tape(35)[17:],tape(73)[37:])],
                normality_proved=False)
if __name__=='__main__':
    print(json.dumps(main(),indent=2,sort_keys=True))
