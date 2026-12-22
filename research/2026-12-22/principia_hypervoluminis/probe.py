"""Exact finite CUCC ranks, oriented closure, and authentic BBP birth witnesses."""
from fractions import Fraction as Q
from itertools import product, combinations
from math import gcd, lcm, prod
from pathlib import Path
from importlib.util import spec_from_file_location, module_from_spec
import json

ROOT=Path(__file__).resolve().parents[3]
spec=spec_from_file_location("frontis_donor",ROOT/"research/2026-12-21/principia_frontis/probe.py")
front=module_from_spec(spec);spec.loader.exec_module(front)


def rank(rows):
    """Rational elimination, independent of predicted rank formulas."""
    piv={}
    for row in rows:
        a=list(map(Q,row))
        for j,b in sorted(piv.items()):
            if a[j]:
                t=a[j];a=[x-t*y for x,y in zip(a,b)]
        for j,x in enumerate(a):
            if x:
                piv[j]=[y/x for y in a]
                break
    return len(piv)


def determinant(A):
    A=[list(map(Q,r)) for r in A]
    out=Q(1)
    for j in range(len(A)):
        k=next((i for i in range(j,len(A)) if A[i][j]),None)
        if k is None:return Q()
        if k!=j:
            A[j],A[k]=A[k],A[j];out=-out
        pivot=A[j][j];out*=pivot
        for i in range(j+1,len(A)):
            c=A[i][j]/pivot
            A[i]=[x-c*y for x,y in zip(A[i],A[j])]
    return out


def gram(rows):
    return [[sum(Q(x)*Q(y) for x,y in zip(a,b)) for b in rows] for a in rows]


def schur_receipt():
    # Orthogonal basis of old span, deliberately neither normalized nor a coordinate basis.
    B=[(1,1,0,0),(1,-1,0,0)]
    W=[(1,2,1,0),(2,-1,1,2)]
    dot=lambda a,b:sum(Q(x)*Q(y) for x,y in zip(a,b))
    R=[]
    for w in W:
        r=list(map(Q,w))
        for b in B:
            c=dot(w,b)/dot(b,b)
            r=[x-c*y for x,y in zip(r,b)]
        R.append(r)
    S=gram(R)
    assert all(dot(r,b)==0 for r in R for b in B)
    assert rank(B+W)-rank(B)==rank(S)==2
    d0=determinant(gram(B));d1=determinant(S);d2=determinant(gram(B+W))
    assert d0*d1==d2
    # Duplicate one innovation: volume vanishes while the rank stays nonzero.
    assert determinant(gram(R+[R[0]]))==0 and rank(R+[R[0]])==2
    V=[[(1,1),(2,0)],[(1,0),(0,1)]]
    G=complex_gram(V)
    complex_det=G[0][0][0]*G[1][1][0]-(G[0][1][0]**2+G[0][1][1]**2)
    assert determinant(gram_realification(G))==complex_det**2
    return {"previous_volume_squared":str(d0),"new_volume_squared":str(d1),
            "joint_volume_squared":str(d2),"redundant_rank":2,
            "complex_gram_det":complex_det,"realified_det":complex_det**2}


def subset_ranks(support, sizes):
    """Indicator products restricted to the actual marked support."""
    out=[]
    k=len(sizes)
    for r in range(k+1):
        basis=[]
        for s in range(r+1):
            for J in combinations(range(k),s):
                for v in product(*(range(sizes[j]) for j in J)):
                    basis.append([int(all(x[j]==z for j,z in zip(J,v))) for x in support])
        out.append(rank(basis))
    return out


def components(a,b,edges):
    graph={i:set() for i in range(a+b)}
    for x,y in edges:
        graph[x].add(a+y);graph[a+y].add(x)
    seen=set();count=0
    for x in graph:
        if x not in seen:
            count+=1; todo=[x];seen.add(x)
            while todo:
                for y in graph[todo.pop()]-seen:
                    seen.add(y);todo.append(y)
    return count


def marginal_graph(a,b,edges):
    rows=[[int(x==i) for x,y in edges] for i in range(a)]
    rows += [[int(y==j) for x,y in edges] for j in range(b)]
    r=rank(rows)
    assert r==a+b-components(a,b,edges)
    return {"support":len(edges),"marginal_rank":r,"invisible_cycle_rank":len(edges)-r}


def transform_rows(r):
    """Walsh SUCC x FUCC operator basis (signed permutation matrices)."""
    d=2**r
    chars=lambda h,x: (-1)**((h&x).bit_count()%2)
    W=[[chars(h,x)*int(y==(x^t)) for x in range(d) for y in range(d)]
       for h in range(d) for t in range(d)]
    assert all(sum(x*y for x,y in zip(a,b))==(d if i==j else 0)
               for i,a in enumerate(W) for j,b in enumerate(W))
    return {"d":d,"orthogonal_operator_rank":rank(W),
            "axis_rank":rank([W[h*d] for h in range(d)]+[W[t] for t in range(d)]),
            "mixed_rank":(d-1)**2}


def shifted(x,t):
    return [x[i^t] for i in range(len(x))]


def walsh(x):
    return [sum(a*(-1)**((h&i).bit_count()%2) for i,a in enumerate(x))
            for h in range(len(x))]


def orbit_ranks(a,b):
    d=len(a)
    A={i for i,x in enumerate(walsh(a)) if x}
    B={i for i,x in enumerate(walsh(b)) if x}
    outer=lambda a,b:[x*y for x in b for y in a]
    diag=rank([outer(shifted(a,t),shifted(b,t)) for t in range(d)])
    independent=rank([outer(shifted(a,s),shifted(b,t)) for s,t in product(range(d),repeat=2)])
    assert independent==len(A)*len(B)
    assert diag==len({x^y for x in A for y in B})
    return {"d":d,"rA":len(A),"rB":len(B),"two_sided_rank":independent,"common_shift_rank":diag}


def real_rank_complex(vectors):
    return rank([[z for xy in v for z in xy] for v in vectors])


def complex_gram(vectors):
    return [[(sum(a*c+b*d for (a,b),(c,d) in zip(u,v)),
              sum(a*d-b*c for (a,b),(c,d) in zip(u,v))) for v in vectors] for u in vectors]


def gram_realification(G):
    n=len(G)
    return [[G[i][j][0] for j in range(n)]+[-G[i][j][1] for j in range(n)] for i in range(n)]+[
        [G[i][j][1] for j in range(n)]+[G[i][j][0] for j in range(n)] for i in range(n)]


def gram_receipt():
    # The second vector is pure quadrature of the first, not a new complex direction.
    cases=[([(1,0)],[(0,1)]), ([(1,0),(0,0)],[(0,0),(1,0)],[(0,1),(0,1)]),
           ([(1,0),(0,1)],[(1,0),(1,0)],[(2,1),(1,-1)])]
    out=[]
    for V in cases:
        G=complex_gram(V)
        rr=rank(gram_realification(G))
        VJ=[[( -b,a) for a,b in v] for v in V]
        assert rr==real_rank_complex(list(V)+VJ)
        out.append({"real_span":real_rank_complex(V),"complex_span":rr//2,
                    "realification_rank":rr,"gram":G})
    return out


def pauli_receipt():
    # Exact Gaussian-integer matrix multiplication (Python complex integers
    # below stay in {-1,0,1}, no rounding or inferred numerical rank).
    I=((1,0),(0,1));X=((0,1),(1,0));Z=((1,0),(0,-1));Y=((0,-1j),(1j,0))
    mul=lambda A,B:tuple(tuple(sum(A[i][k]*B[k][j] for k in range(2)) for j in range(2)) for i in range(2))
    zx=mul(Z,X);xz=mul(X,Z)
    assert zx==tuple(tuple(1j*y for y in row) for row in Y)
    assert zx==tuple(tuple(-y for y in row) for row in xz)
    rows=lambda A:[int(z.real) for row in A for z in row]+[int(z.imag) for row in A for z in row]
    assert rank([rows(A) for A in (I,Z,X)])==3
    assert rank([rows(A) for A in (I,Z,X,Y)])==4
    return {"axial_rank":3,"jordan_lie_rank":4,"imaginary_commutator":"Y"}


def valuation(n,p):
    a=0
    while n%p==0:
        n//=p;a+=1
    return a


def coherent_native(qs,M,p,a,h=1):
    """Full Fourier rank witness from a unique authentic p-depth terminal.
    The field degree proof is in the manuscript; no approximate DFT.
    """
    q=p**a
    tau=front.birth(q)
    periods=[front.order16(s)//gcd(front.order16(s),M) for s in qs]
    L=prod(periods);b=tau%M;K=tau-b-M*(L-1)
    assert K>=max(map(front.birth,qs)) and b%2==0 and b<M-1
    assert tau+1<front.second_hit(q) and a-valuation(abs(h),p)>valuation(L,p)
    A,B,steps=front.folded_bank(qs,M,K,b)
    assert max(A.values())==tau and max(B.values())==tau+1
    # Independent reduced polynomial force, not donor's partial-fraction summation.
    U=Q(); carries={}
    times=set(A.values())|set(B.values())
    for n in range(1,tau+2):
        r=Q(120*n*n-89*n+16,(2*n-1)*(4*n-1)*(8*n-7)*(8*n-3))
        U=16*U+r
        if n in times:
            assert front.mod(U,16)==front.z(n)
            carries[n]=((U-front.z(n))/16)%1
    leading=[]
    for C in (A,B):
        terminal=max(C.values())
        exps=[valuation((h*carries[n]).denominator,p) for n in C.values()]
        assert exps.count(a-valuation(abs(h),p))==1 and max(exps)==a-valuation(abs(h),p)
        assert valuation(carries[terminal].denominator,p)==a
        leading.append(front.mod(q*carries[terminal],p))
    # Exact carry-matching requires the unique top-depth entries to pair.
    # Their leading units differ whenever p does not divide 15.
    if p not in (3,5):
        assert leading[1]==16*leading[0]%p and leading[0]!=leading[1]
    # The folded translations are the ACTUAL chart permutations. Compare all,
    # but do not claim this finite diagnostic supplies a cofinal selector.
    u0=next(iter(A));v0=next(iter(B))
    costs=[]
    for t in product(*(range(period) for period in periods)):
        v=[(y-x+s*j)%q0 for x,y,s,j,q0 in zip(u0,v0,steps,t,qs)]
        pairs=[(n,B[tuple((x+y)%q0 for x,y,q0 in zip(key,v,qs))]) for key,n in A.items()]
        assert len({m for n,m in pairs})==L
        cost=sum((front.dist(carries[m]-carries[n]) for n,m in pairs),Q())/L
        costs.append(cost)
    return {"qs":qs,"M":M,"fresh_q":q,"h":h,"start":K,"residue":b,
            "terminal_times":[tau,tau+1],"L":L,"leading_carry_units":leading,
            "full_fourier_rank_each":L,"two_sided_CUCC_dimension":L**2,
            "common_shift_dimension":L,"hidden_axis_dimension":(L-1)**2,
            "best_translation_circle_distance_diagnostic":format(float(min(costs)),".10g"),
            "exact_carry_match_obstructed":p not in (3,5)}


def shared_clock_algebra(signals):
    """Walsh model: independently close actual Weyl monomials under products."""
    d=len(signals[0])
    K={0}
    for f in signals:
        support={i for i,x in enumerate(walsh(f)) if x}
        for h in support:
            K |= {x^h for x in K}
    # Independent closure using indistinguishability of all translated reports.
    tuples=[tuple(f[x^t] for f in signals for t in range(d)) for x in range(d)]
    H=[t for t in range(d) if all(f[x^t]==f[x] for f in signals for x in range(d))]
    assert len(set(tuples))==len(K) and len(H)*len(K)==d
    monomials=[[(-1)**((h&x).bit_count()%2)*int(y==x^t)
                for x in range(d) for y in range(d)]
               for h in K for t in range(d)]
    assert rank(monomials)==d*len(K)
    return {"L":d,"dual_subgroup_order":len(K),"algebra_dimension":len(monomials),
            "center_commutant_dimension":len(H)}


def relative_loop_receipt():
    # Use rational phases modulo 1 to compare unitary phases exactly.
    a=[Q(0),Q(1,3),Q(2,5),Q(3,7)]
    b=[Q(1,5),Q(4,7),Q(7,9),Q(2,3)]
    c=[Q(9,11),Q(1,7),Q(5,13),Q(2,5)]
    ell=lambda u,v,t,x:(v[(x+t)%len(u)]-u[x])%1
    checks=0
    for x,t,s in product(range(4),repeat=3):
        assert (ell(a,b,t,x)+ell(b,c,s,(x+t)%4))%1==ell(a,c,(t+s)%4,x)
        assert (ell(a,b,t,x)+ell(b,a,-t,(x+t)%4))%1==0
        checks+=2
    return {"phase_cocycle_and_reverse_checks":checks}


def phase_holonomy_control():
    # Reflection preserves autocorrelation/power spectrum, but needn't be translate.
    A=[1 if x in {0,1,3} else -1 for x in range(7)]
    B=[A[-i%7] for i in range(7)]
    corr=lambda v:[sum(v[x]*v[(x+t)%7] for x in range(7)) for t in range(7)]
    assert corr(A)==corr(B) and sorted(A)==sorted(B)
    cross=[sum(A[x]*B[(x+t)%7] for x in range(7)) for t in range(7)]
    assert max(cross)<7
    return {"equal_power_spectra":True,"equal_histograms":True,"cross":cross,
            "min_chord_squared":str(Q(14-2*max(cross),7))}


def replay():
    sizes=(2,3,4); full=list(product(*(range(s) for s in sizes)))
    rr=subset_ranks(full,sizes);assert rr==[1,7,18,24]
    parity=[]
    for k in (3,4,5):
        allbits=list(product((0,1),repeat=k));even=[x for x in allbits if sum(x)%2==0]
        odd=[x for x in allbits if sum(x)%2==1]
        for J in combinations(range(k),k-1):
            assert sorted(tuple(x[j] for j in J) for x in even)==sorted(tuple(x[j] for j in J) for x in odd)
        ranks=subset_ranks(even,(2,)*k)
        assert ranks[-1]==2**(k-1)
        parity.append({"k":k,"ranks":ranks,"full_product_rank":2**k})
    return {"full_product_observer_rank_ladder":rr,"parity":parity,
            "marginal_graphs":[marginal_graph(2,3,edges) for edges in (
                list(product(range(2),range(3))),[(0,0),(0,1),(1,1),(1,2)],[(0,0),(1,1),(1,2)])],
            "operator_axes":[transform_rows(r) for r in (1,2,3)],
            "complex_gram":gram_receipt(),"schur_volume":schur_receipt(),"pauli":pauli_receipt(),
            "orbit_ranks":[orbit_ranks(a,b) for a,b in (
                ([1,1,1,1],[1,-1,1,-1]),([1,2,3,4],[3,0,1,2]),
                ([1,2,3,4,5,6,7,8],[0,1,0,3,0,2,0,4]))],
            "phase_holonomy_control":phase_holonomy_control(),
            "relative_phase_loop":relative_loop_receipt(),
            "shared_clock_rank_progression":[shared_clock_algebra([ [(-1)**((h&x).bit_count()%2) for x in range(8)] for h in hs]) for hs in ((0,),(1,),(1,2),(1,2,4))],
            "native":[coherent_native(qs,16,p,2,h) for qs,p,h in (
                ((9,),29,1),((9,),37,1),((9,25),53,1),((9,25),59,7))]}


if __name__=="__main__":
    print(json.dumps(replay(),indent=2,sort_keys=True))
