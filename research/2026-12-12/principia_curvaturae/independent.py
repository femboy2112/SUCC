"""Independent exact checks: graph normal equations and integer residual bounds."""
from fractions import Fraction as F
from itertools import product
from math import prod
import json


def solve(mat, rhs):
    n = len(rhs)
    a = [[F(x) for x in row] + [F(y)] for row, y in zip(mat, rhs)]
    for j in range(n):
        k = next(i for i in range(j, n) if a[i][j])
        a[j], a[k] = a[k], a[j]
        pivot = a[j][j]
        a[j] = [v/pivot for v in a[j]]
        for i in range(n):
            if i != j and a[i][j]:
                t = a[i][j]
                a[i] = [u-t*v for u,v in zip(a[i],a[j])]
    return [row[-1] for row in a]


def network(vertices, edges, boundary):
    # e_j = x_head - a*x_tail - c. Solve in vertex coordinates,
    # unlike the edge/curl and direct Cauchy--Schwarz approach.
    free = [v for v in vertices if v not in boundary]
    M, b, w = [], [], []
    for u,v,a,c,weight in edges:
        row = [F(int(t==v)-a*int(t==u)) for t in free]
        off = F(boundary.get(v,0)-a*boundary.get(u,0)-c)
        M.append(row); b.append(off); w.append(F(weight))
    n = len(free)
    H = [[sum(w[k]*M[k][i]*M[k][j] for k in range(len(edges))) for j in range(n)] for i in range(n)]
    rhs = [-sum(w[k]*M[k][i]*b[k] for k in range(len(edges))) for i in range(n)]
    z = solve(H,rhs)
    e = [sum(a*x for a,x in zip(row,z))+off for row,off in zip(M,b)]
    j = [a*x for a,x in zip(w,e)]
    assert all(sum(row[i]*v for row,v in zip(M,j))==0 for i in range(n))
    S = sum(a*x*x for a,x in zip(w,e))/2
    dual = sum(a*x for a,x in zip(j,b))-sum(a*a/v for a,v in zip(j,w))/2
    assert S==dual
    return S, dict(boundary, **{}) | dict(zip(free,z)), len(free)


def grid(p,q,m,n,anchor):
    v = list(product(range(m+1),range(n+1)))
    e = [((i,j),(i+1,j),p,0,1) for i in range(m) for j in range(n+1)]
    e += [((i,j),(i,j+1),q,1,1) for i in range(m+1) for j in range(n)]
    return network(v,e,{(0,0):anchor})


def main():
    grid_cases=equations=0
    for p,q in ((2,3),(2,5),(3,4),(4,7),(7,9)):
        for m,n in product(range(1,5), repeat=2):
            S,x,k=grid(p,q,m,n,F(3,2))
            A=m*n; den=(q-1)**2+(p-1)**2
            r=F((p-1)*(q-1),den); s=F(-(p-1)**2,den)
            lo=F((p-1)**2*A*A,2*(den*A+2*q*m+2*p*n))
            hi=(m*(n+1)*r*r+(m+1)*n*s*s)/2
            assert lo<=S<=hi
            if m==n==1:
                assert S==F((p-1)**2,2*(q*q+p*p+2))
            grid_cases+=1; equations+=k
    # Compare arbitrary multi-branch series/parallel reduction to solving all vertices.
    parallel_cases=0
    for n in (2,3,4):
        for mode in range(12):
            root='s'; end='t'; edges=[]; vs=[root,end]; predictions=[]; G=[]
            for i in range(n):
                path=[root]+[(i,k) for k in range(1,2+(i+mode)%3)]+[end]
                vs+=path[1:-1]
                pred=F(7,3); g=F(0)
                for j,(u,v) in enumerate(zip(path,path[1:])):
                    a=F((-1 if (i+j+mode)%4==0 else 1)*(i+j+2),j+1)
                    c=F(mode-i+j,j+2); w=F(j+2,i+1)
                    edges.append((u,v,a,c,w))
                    pred=a*pred+c; g=a*a*g+1/w
                predictions.append(pred); G.append(g)
            S,x,k=network(vs,edges,{root:F(7,3)})
            z=sum(a/g for a,g in zip(predictions,G))/sum(1/g for g in G)
            expected=sum((z-a)**2/(2*g) for a,g in zip(predictions,G))
            assert x[end]==z and S==expected
            parallel_cases+=1; equations+=k
    # Exhaust all small native grids with vertex offsets from the unforced
    # multiplicative baseline. Root is fixed, positive states retained.
    integer_assignments=0; minima={}
    for m,n in ((1,1),(1,2),(2,1),(2,2)):
        vs=list(product(range(m+1),range(n+1)))
        best=None
        for offsets in product((-1,0,1), repeat=len(vs)-1):
            x={v:2**v[0]*3**v[1]*2+d for v,d in zip(vs,(0,)+offsets)}
            R=[x[i+1,j]-2*x[i,j] for i in range(m) for j in range(n+1)]
            V=[x[i,j+1]-3*x[i,j]-1 for i in range(m+1) for j in range(n)]
            cost=sum(t*t for t in R+V)
            assert cost>=m*n
            best=cost if best is None else min(best,cost)
            integer_assignments+=1
        minima[f'{m}x{n}']=best
    # Flat affine mutation: choose common fixed point -1; no action needed.
    flat_cases=0
    for p,q in product(range(2,7), repeat=2):
        x0=F(8,5); vs=[0,1,2,3]
        es=[(0,1,p,p-1,1),(0,2,q,q-1,1),(1,3,q,q-1,1),(2,3,p,p-1,1)]
        S,_,k=network(vs,es,{0:x0}); assert S==0
        flat_cases+=1; equations+=k
    print(json.dumps(dict(grid_exact_minima=grid_cases,parallel_networks=parallel_cases,
          stationary_equations=equations,integer_assignments=integer_assignments,
          restricted_integer_minima_doubled=minima,flat_controls=flat_cases),sort_keys=True))

if __name__=='__main__': main()
