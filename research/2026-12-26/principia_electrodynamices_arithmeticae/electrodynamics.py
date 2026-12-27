"""Exact carry-native background connection; discrete matter/rotor extension."""
from pathlib import Path
from itertools import combinations, product
from fractions import Fraction as F
from math import gcd, floor, ceil
import json, sys
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'principia_gradationis_fermionicae'))
import fermionica as gf
cc=gf.cc

def carry(A,S,k=None):
    w=gf.word(A,S)
    if k is not None:
        n=sum(j<=k for j in S+(A,));w=w[:n]
    return cc.mark(w)[2]

def toggle(S,j):
    return tuple(sorted(set(S)^{j}))

def edge(A,S,j,R,d,weights,k=None):
    T=toggle(S,j)
    c=carry(A,T,k)-carry(A,S,k)
    return weights[j]*cc.masked_report(R,c,d)%1

def square(A,S,i,j,R,d,weights,k=None):
    U=toggle(S,i);V=toggle(S,j)
    return (edge(A,S,i,R,d,weights,k)+edge(A,U,j,R,d,weights,k)
          -edge(A,V,i,R,d,weights,k)-edge(A,S,j,R,d,weights,k))%1

def direct_carry(A,S):
    return sum(2**s*3**(len(S)-i) for i,s in enumerate((0,)+S))

def hop(A,S,i,j,R,d,w,k=None):
    """Remove j then insert i; returned phase excludes CAR orientation sign."""
    if i==j or j not in S or i in S:return None
    a,T=gf.op(j,False,S);b,V=gf.op(i,True,T)
    return V,a*b,(edge(A,S,j,R,d,w,k)+edge(A,T,i,R,d,w,k))%1

def birth(m):
    # lane 8j-7 has valuation m+1; numerator 60 removes one.
    mod=3**(m+1);j=7*pow(8,-1,mod)%mod or mod
    if cc.valuation(8*j-7,3)>m+1:j+=mod
    g=sum(cc.poles(j));assert cc.valuation(g.denominator,3)==m
    return j

def recover_delta(phase,d,i,j,value):
    a=2*(j-i);g=gcd(a,d);m=d//g
    r=int(phase*d);assert F(r,d)==phase and r%g==0
    residue=(r//g)*pow(a//g,-1,m)%m if m>1 else 0
    L=max(1,abs(value));b=2**(2*L).bit_length()
    z=value%b+b*((residue-value%b)*pow(b,-1,m)%m) if m>1 else value%b
    assert cc.signed_decode(z,b*m,L)==value
    return [m,residue,b,value%b]

def edge_tape(A,S,j,q,R,D,d,w):
    T=toggle(S,j)
    a=gf.masks(A,S,q,R,D);b=gf.masks(A,T,q,R,D)
    B=gf.matrices(A,S);BT=gf.matrices(A,T)
    V=[gf.action(z,(q,1)) for z in B]
    c=gf.fib_coeff(F(1,2),F(1,3),A+1)
    G=gf.gamma_cov(B,c,V)
    U=[gf.transport(t,z,v) for t,z,v in zip(BT,B,V)]
    GU=gf.gamma_cov(BT,c,U)
    assert GU==[gf.transport(t,z,v) for t,z,v in zip(BT,B,G)]
    # Exact phase coefficient of the off-diagonal Gamma commutator at each (i,k).
    # Each entry is g_(i-k)*(zeta^phase_k - zeta^phase_i), transported by B.
    turns=[edge(A,S,j,R,d,w,k) for k in range(A+1)]
    nonzero=[[i,k,str(c[i-k]),str(turns[k]),str(turns[i])] for i in range(A+1) for k in range(i) if c[i-k] and turns[k]!=turns[i]]
    return dict(A=A,S=S,T=T,q=q,j=j,turns=list(map(str,turns)),gamma_commutator_nonzero=nonzero,source=a,target=b,static_phase=str(edge(A,S,j,R,d,w)))

def incidence(vs,edges,m):
    out=[0]*vs
    for (i,j),a in zip(edges,m):out[i]+=a;out[j]-=a
    return out

def solve(M,b):
    a=[list(map(F,row))+[F(v)] for row,v in zip(M,b)]
    for k in range(len(a)):
        i=next(i for i in range(k,len(a)) if a[i][k])
        a[k],a[i]=a[i],a[k]
        q=a[k][k];a[k]=[z/q for z in a[k]]
        for i in range(len(a)):
            if i!=k:
                q=a[i][k];a[i]=[z-q*t for z,t in zip(a[i],a[k])]
    return [r[-1] for r in a]

def green(vs,edges,rho):
    if sum(rho):raise ValueError('charge must be neutral')
    L=[[0]*vs for _ in range(vs)]
    for i,j in edges:L[i][i]+=1;L[j][j]+=1;L[i][j]-=1;L[j][i]-=1
    if vs==1:return [],F(0),[F(0)]
    p=solve([r[:-1] for r in L[:-1]],rho[:-1])+[F(0)]
    f=[p[i]-p[j] for i,j in edges]
    assert incidence(vs,edges,f)==rho
    energy=sum((z*z for z in f),F())/2
    assert energy==sum((a*b for a,b in zip(p,rho)),F())/2
    return f,energy,p

def tree_solution(vs,edges,rho):
    if sum(rho):raise ValueError('charge must be neutral')
    # spanning tree by traversal; root 0, edge stored (+head,-tail).
    parents={0:None};queue=[0]
    for u in queue:
        for t,(i,j) in enumerate(edges):
            if u==i:v=j
            elif u==j:v=i
            else:continue
            if v not in parents:parents[v]=(u,t);queue.append(v)
    if len(queue)!=vs:raise ValueError('disconnected')
    r=list(rho);m=[0]*len(edges)
    for v in reversed(queue[1:]):
        u,t=parents[v];i,j=edges[t];m[t]=r[v] if v==i else -r[v]
        r[u]+=r[v]
    assert incidence(vs,edges,m)==rho
    return m,{t for u,t in (parents[v] for v in queue[1:])}

def integer_green(vs,edges,rho):
    f,E,p=green(vs,edges,rho);m,tree=tree_solution(vs,edges,rho)
    basis=[];coords=[]
    for k,(i,j) in enumerate(edges):
        if k in tree:continue
        r=[0]*vs;r[i]=-1;r[j]=1
        sub=[edges[t] for t in sorted(tree)]
        z,_=tree_solution(vs,sub,r);cycle=[0]*len(edges);cycle[k]=1
        for t,a in zip(sorted(tree),z):cycle[t]=a
        assert incidence(vs,edges,cycle)==[0]*vs
        basis.append(cycle);coords.append(f[k]-m[k])
    def norm(v):return sum((x*x for x in v),F())
    assert [m[k]+sum(c*z[k] for c,z in zip(coords,basis)) for k in range(len(edges))]==f
    candidate=[]
    for cs in product(*[{floor(c),ceil(c)} for c in coords]):
        x=[m[k]+sum(c*z[k] for c,z in zip(cs,basis)) for k in range(len(edges))]
        assert incidence(vs,edges,x)==rho
        Q=norm(x)/2
        assert Q==E+norm([a-b for a,b in zip(x,f)])/2
        candidate.append((Q,x))
    best=min(candidate)
    upper=sum((norm(z) for z in basis),F())/8
    assert E<=best[0]<=E+upper
    return dict(rho=rho,real_flux=list(map(str,f)),green=str(E),rounded_flux=best[1],rounded_energy=str(best[0]),correction_bound=str(upper),tree_flux=m,cycle_basis=basis,coordinates=list(map(str,coords)))

def run():
    _,R,D,_,_=list(cc.talisman_rows(100))[-1]
    d=243;assert D%d==0
    counts=dict(squares=0,nonflat=0,flat_controls=0,curvature_decodes=0,hops=0,gauss_hops=0,cycle_shifts=0,green_cases=0,phase_mutations=0)
    witnesses=[]
    for A in range(1,9):
        weights={j:j for j in range(1,A)}
        same={j:1 for j in weights}
        for S in gf.cube(A):
            assert direct_carry(A,S)==carry(A,S)
            absent=set(weights)-set(S)
            for i,j in combinations(sorted(absent),2):
                z=square(A,S,i,j,R,d,weights)
                delta=gf.insert_delta(A,S,i)
                diff=direct_carry(A,toggle(toggle(S,i),j))-direct_carry(A,toggle(S,i))-direct_carry(A,toggle(S,j))+direct_carry(A,S)
                assert diff==2*delta and z==F((j-i)*diff,d)%1
                assert square(A,S,i,j,R,d,same)==0
                # Gauge coboundary telescopes; mutate exactly one oriented edge.
                g=lambda V:F(sum((s*s+3 for s in V)),d)
                U=toggle(S,i);V=toggle(S,j);W=toggle(U,j)
                steps=[(S,U,i),(U,W,j),(W,V,i),(V,S,j)]
                assert sum((edge(A,a,k,R,d,weights)+g(b)-g(a) for a,b,k in steps),F())%1==z
                raw=[edge(A,a,k,R,d,weights) for a,b,k in steps]
                raw[0]=(raw[0]+F(1,d))%1
                assert sum(raw,F())%1!=F((j-i)*diff,d)%1
                dec=recover_delta(z,d,i,j,delta)
                counts['squares']+=1;counts['nonflat']+=bool(z);counts['flat_controls']+=1;counts['curvature_decodes']+=1;counts['phase_mutations']+=1
                if len(witnesses)<8:witnesses.append(dict(A=A,S=S,i=i,j=j,delta=delta,turn=str(z),decode=dec))
            for j in S:
                for i in sorted(absent):
                    T,a,p=hop(A,S,i,j,R,d,weights)
                    assert hop(A,T,j,i,R,d,weights)==(S,a,-p%1)
                    assert gf.debt(A,S)==gf.debt(A,T)
                    counts['hops']+=1
    # Single-particle via empty face is phase-flat; two-particle hexagon can carry flux.
    w={1:1,2:2,3:3}
    loop=[(1,2),(2,3),(1,3),(1,2)];ps=[];sign=1
    for S,T in zip(loop,loop[1:]):
        i=next(iter(set(T)-set(S)));j=next(iter(set(S)-set(T)))
        V,a,p=hop(4,S,i,j,R,d,w);assert V==T;ps.append(p);sign*=a
    hol=sum(ps,F())%1;assert hol!=0
    # Test Gauss sectors exactly on a mode complete graph. Edge i<j carries positive flux to i.
    greens=[]
    for v in range(1,5):
        edges=list(combinations(range(v),2))
        A=v+1;w={i:i for i in range(1,A)}
        for S in gf.cube(A):
            N=len(S);nu=[int(k<N) for k in range(v)];rho=[int(k+1 in S)-nu[k] for k in range(v)]
            m,_=tree_solution(v,edges,rho)
            if v>=2:
                greens.append(integer_green(v,edges,rho));counts['green_cases']+=1
            G=[a-b for a,b in zip(incidence(v,edges,m),rho)];assert not any(G)
            for j in S:
                for i in set(w)-set(S):
                    T,a,p=hop(A,S,i,j,R,d,w)
                    e=tuple(sorted((i-1,j-1)));k=edges.index(e);mm=m[:];mm[k]+=1 if i<j else -1
                    rr=[int(k+1 in T)-nu[k] for k in range(v)]
                    assert incidence(v,edges,mm)==rr
                    counts['gauss_hops']+=1
            for i,j,k in combinations(range(v),3):
                mm=m[:]
                for e,a in [((i,j),1),((j,k),1),((i,k),-1)]:mm[edges.index(e)]+=a
                assert incidence(v,edges,mm)==rho;counts['cycle_shifts']+=1
    triangle=integer_green(3,[(0,1),(0,2),(1,2)],[1,-1,0])
    assert triangle['green']=='1/3' and triangle['rounded_energy']=='1/2'
    tree=integer_green(3,[(0,1),(1,2)],[1,-1,0])
    assert tree['green']==tree['rounded_energy']=='1/2'
    # Independent exhaustive one-cycle integer optimum in hostile charge range.
    for a,b in product(range(-4,5),repeat=2):
        rho=[a,b,-a-b];r=integer_green(3,[(0,1),(0,2),(1,2)],rho)
        truth=min(F(k*k+(a-k)**2+(b+k)**2,2) for k in range(-20,21))
        assert F(r['rounded_energy'])==truth
    try:green(2,[(0,1)],[1,0]);raise AssertionError('nonneutral admitted')
    except ValueError:pass
    # Direct real phase variation provides noncommuting time-lag counterexample.
    fixtures=[(3,(),1,0),(4,(2,),1,-1),(6,(1,4),3,2**40),(7,(2,6),5,-2**40)]
    tapes=[edge_tape(A,S,j,q,R,D,d,{i:i for i in range(1,A)}) for A,S,j,q in fixtures]
    assert tapes[0]['gamma_commutator_nonzero'] and tapes[0]['turns'][0]=='0'
    return dict(counts=counts,births=[[m,birth(m)] for m in range(1,13)],square_witnesses=witnesses,triangle=triangle,tree=tree,green=greens,integer_triangle_cases=81,hop_loop=dict(loop=loop,phase=str(hol),car_sign=sign,steps=list(map(str,ps))),tapes=tapes,source_row=100,source_D=str(D))

if __name__=='__main__':
    result=run()
    Path(__file__).with_name('receipt.json').write_text(json.dumps(result,indent=2,default=str)+'\n')
    print(result['counts']);print('hop loop',result['hop_loop']);print('triangle',result['triangle'])
