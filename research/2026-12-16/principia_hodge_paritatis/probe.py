#!/usr/bin/env python3
"""Exact affine holonomy, parity-gated graph Hodge, and Hurwitz controls."""
from fractions import Fraction as Q
from itertools import product, combinations
from math import gcd, lcm
from functools import reduce
from pathlib import Path
import json
HERE=Path(__file__).resolve().parent

ID=(Q(1),Q(0))
T=((Q(1,2),Q(0)),(Q(3,2),Q(1,2)))

def mul(g,h): # g o h, rightmost applied first
    return g[0]*h[0],g[0]*h[1]+g[1]
def inv(g): return 1/g[0],-g[1]/g[0]
def apply(g,x): return g[0]*x+g[1]
def comm(g,h): return mul(mul(g,h),inv(mul(h,g)))
def compose(seq): return reduce(mul,seq,ID)
def word_map(w): return compose(reversed([T[b] for b in w]))
def ledger(w):
    n=len(w);k=sum(w)
    ell=[2**i*3**sum(w[i+1:]) for i in range(n)]
    c=sum(x*b for x,b in zip(ell,w))
    return (2**n-3**k,c,ell)
def v_p(x,p):
    assert x
    x=Q(x); n,d=abs(x.numerator),x.denominator
    v=0
    while n%p==0:n//=p;v+=1
    while d%p==0:d//=p;v-=1
    return v
def parity(x):
    x=Q(x); assert x.denominator%2
    return x.numerator%2
def orbit(w):
    D,c,_=ledger(w); x=Q(c,D); xs=[x]
    for b in w:
        assert parity(x)==b
        x=apply(T[b],x);xs.append(x)
    assert x==xs[0]
    return xs[:-1]
def hurwitz(g,h): return h,mul(mul(inv(h),g),h)
def h_inv(g,h): return mul(mul(g,h),inv(g)),g
def move(seq,i):
    seq=list(seq);seq[i:i+2]=hurwitz(*seq[i:i+2]);return tuple(seq)
def full_twist(seq):
    for _ in range(len(seq)):
        for i in range(len(seq)-1):seq=move(seq,i)
    return seq
def iterate_factors(seq,x):
    xs=[x]
    for g in reversed(seq):
        x=apply(g,x);xs.append(x)
    return xs[:-1],x
def denom_lcm(xs): return lcm(*(x.denominator for x in xs))

def word_and_braid():
    # Compare the independently composed affine maps against explicit offsets,
    # 2-adic gate paths and denominator twists.
    pairs=0;comm_tests=0;full_tests=0;gate_cases=0
    positive_words=0;integral_positive=0;max_den=0
    words=[]
    for n in range(1,11):
        for w in product((0,1),repeat=n):
            D,c,ell=ledger(w);g=word_map(w);xs=orbit(w);x=xs[0]
            assert g==(Q(3**sum(w),2**n),Q(c,2**n))
            assert x==Q(c,D) and denom_lcm(xs)==x.denominator
            assert gcd(abs(D),2)==1
            if sum(w):assert gcd(abs(D),6)==1
            if n<=5:words.append(w)
            gate_cases+=n
            if x>0:
                positive_words+=1;integral_positive+=int(x.denominator==1)
                q=x.denominator;max_den=max(q,max_den)
                assert 0<sum(w)<n # any positive cycle has both branches
                assert {parity(y) for y in xs}=={0,1}
                assert len({y.numerator*pow(y.denominator,-1,3)%3 for y in xs})>1
                fs=tuple(T[b] for b in reversed(w))
                # Actual Hurwitz moves, not simply the predicted conjugation.
                if n<=7:
                    twist=full_twist(fs)
                    assert twist==tuple(mul(mul(inv(g),h),g) for h in fs)
                    xnew,last=iterate_factors(twist,x)
                    assert last==x and denom_lcm(xnew)==q*3**sum(w)
                    full_tests+=1
                # Test arbitrary full-twist exponents via conjugation formula
                # and direct transport of all actual intermediate anchors.
                for m in [-3,-1,1,3]:
                    a=g[0]**(-m);gp=(a,(1-a)*x)
                    twisted=[mul(mul(gp,h),inv(gp)) for h in fs]
                    yy,last=iterate_factors(twisted,x)
                    expected=[x+a*(y-x) for y in xs]
                    assert yy==expected and last==x
                    fac=3**(sum(w)*m) if m>0 else 2**(n*(-m))
                    assert denom_lcm(yy)==q*fac
                    full_tests+=1
    for w in words:
        D,c,_=ledger(w); g=word_map(w); x=Q(c,D)
        for v in words:
            E,d,_=ledger(v); h=word_map(v); y=Q(d,E)
            same=w+v==v+w
            assert (x==y)==same
            a,b=comm(g,h)
            assert a==1 and b==(g[0]-1)*(h[0]-1)*(x-y)
            assert (b==0)==same
            pairs+=1
            if not same:
                j=next(i for i in range(len(w)+len(v)) if w[i%len(w)]!=v[i%len(v)])
                assert v_p(c*E-d*D,2)==j
                assert v_p(b,2)==j-len(w)-len(v)
                comm_tests+=1
    # Actual nonabelian affine group, independent triple relation and inverse.
    samples=[ID,T[0],T[1],inv(T[0]),inv(T[1]),comm(T[0],T[1]),
             word_map((1,0,1)),(Q(9,4),Q(7,12))]
    braid_cases=0
    for g,h in product(samples,repeat=2):
        assert h_inv(*hurwitz(g,h))==(g,h)
        assert compose(hurwitz(g,h))==mul(g,h)
    for triple in product(samples,repeat=3):
        u=move(move(move(triple,0),1),0)
        v=move(move(move(triple,1),0),1)
        assert u==v and compose(u)==compose(triple)
        braid_cases+=1
    raw=hurwitz(*T)
    assert raw[1]==(Q(1,2),-Q(1,6))
    assert all(apply(raw[1],Q(x)).denominator!=1 for x in range(-100,101))
    assert compose((T[0],T[1],T[0]))!=compose((T[1],T[0],T[1]))
    trivial=orbit((1,0))
    assert trivial==[1,2]
    return {"words_through":10,"words":sum(2**n for n in range(1,11)),
            "gate_steps":gate_cases,"pair_words_through":5,"pairs":pairs,
            "noncommuting_valuations":comm_tests,
            "positive_rational_words":positive_words,
            "integral_positive_words":integral_positive,
            "max_positive_denominator":max_den,
            "full_twist_tests":full_tests,"braid_triples":braid_cases,
            "native_hurwitz_counterexample":[str(x) for x in raw[1]],
            "trivial_twist_forward":["1","7/3"],"trivial_twist_reverse":["1","7/4"]}

def incidence(n,edges):
    D=[];b=[]
    for u,v,p in edges:
        row=[0]*n;row[v]+=2;row[u]-=3**p
        D.append(row);b.append(p)
    return D,b

def rank(M):
    if not M:return 0
    A=[list(map(Q,row)) for row in M];j=0
    for k in range(len(A[0])):
        pivot=next((i for i in range(j,len(A)) if A[i][k]),None)
        if pivot is None:continue
        A[j],A[pivot]=A[pivot],A[j]
        u=A[j][k];A[j]=[v/u for v in A[j]]
        for i in range(j+1,len(A)):
            t=A[i][k]
            A[i]=[x-t*y for x,y in zip(A[i],A[j])]
        j+=1
        if j==len(A):return j
    return j

def solve(A,b):
    n=len(A);G=[list(map(Q,row))+[Q(z)] for row,z in zip(A,b)]
    for j in range(n):
        k=next(i for i in range(j,n) if G[i][j])
        G[j],G[k]=G[k],G[j]
        s=G[j][j];G[j]=[x/s for x in G[j]]
        for i in range(n):
            if i==j:continue
            t=G[i][j];G[i]=[x-t*y for x,y in zip(G[i],G[j])]
    return [row[-1] for row in G]
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def hodge(D,b):
    cols=list(zip(*D));M=[[dot(x,y) for y in cols] for x in cols]
    x=solve(M,[dot(c,b) for c in cols]);r=[dot(row,x)-z for row,z in zip(D,b)]
    assert all(dot(c,r)==0 for c in cols)
    return dot(r,r),x

def bouquet(words):
    n=1;edges=[]
    for w in words:
        v=[0]+list(range(n,n+len(w)-1))+[0];n+=len(w)-1
        edges.extend((v[i],v[i+1],b) for i,b in enumerate(w))
    return n,edges
def cycle_weights(w):
    D,c,ell=ledger(w);m=dot(ell,ell)
    return D,c,m

def bouquet_formula(words):
    z=[cycle_weights(w) for w in words]
    ks=[Q(D*D,m) for D,c,m in z];roots=[Q(c,D) for D,c,m in z]
    mu=dot(ks,roots)/sum(ks)
    e=sum(k*(x-mu)**2 for k,x in zip(ks,roots))
    e2=sum(ks[i]*ks[j]*(roots[i]-roots[j])**2
           for i,j in combinations(range(len(z)),2))/sum(ks)
    assert e==e2
    if len(z)==2:
        (D,c,m),(E,d,h)=z
        assert e==Q((c*E-d*D)**2,D*D*h+E*E*m)
    return e,mu

def tree_reduce(n,edges):
    # Algebraic elimination over Z[1/6] using signed tree edge orientations.
    charts={0:ID};used=set()
    while len(charts)<n:
        for i,(u,v,p) in enumerate(edges):
            if u in charts and v not in charts:
                charts[v]=mul(T[p],charts[u]);used.add(i);break
            if v in charts and u not in charts:
                charts[u]=mul(inv(T[p]),charts[v]);used.add(i);break
        else:raise AssertionError("not connected")
    ds=[];cs=[]
    for i,(u,v,p) in enumerate(edges):
        if i in used:continue
        a,b=charts[u];e,f=charts[v]
        ds.append(2*e-3**p*a);cs.append(p-2*f+3**p*b)
    return charts,ds,cs

def strip6(n):
    n=abs(n)
    if not n:return 0
    while n%2==0:n//=2
    while n%3==0:n//=3
    return n
def local_gcd(ds):
    return reduce(gcd,(strip6(x.numerator) for x in ds),0)

def directed_words(n,edges,root=0):
    """Short closed-word witnesses via a directed out-tree and return paths."""
    def path(src,dst):
        seen={src:()};q=[src]
        for u in q:
            if u==dst:return seen[u]
            for a,v,p in edges:
                if a==u and v not in seen:
                    seen[v]=seen[u]+(p,);q.append(v)
        raise AssertionError("not strongly connected")
    P=[path(root,v) for v in range(n)]
    R=[path(v,root) for v in range(n)]
    words=[P[v]+R[v] for v in range(n)]
    words.extend(P[u]+(b,)+R[v] for u,v,b in edges)
    words=[w for w in words if w]
    assert max(map(len,words))<=2*n-1
    return words

def rank_mod(D,p):
    A=[[x%p for x in row] for row in D];j=0
    for k in range(len(A[0])):
        i=next((i for i in range(j,len(A)) if A[i][k]),None)
        if i is None:continue
        A[i],A[j]=A[j],A[i];u=pow(A[j][k],-1,p)
        A[j]=[x*u%p for x in A[j]]
        for i in range(j+1,len(A)):
            t=A[i][k];A[i]=[(x-t*y)%p for x,y in zip(A[i],A[j])]
        j+=1
        if j==len(A):break
    return j

def strong_graph_scan():
    from sympy import Matrix, ZZ
    from sympy.matrices.normalforms import smith_normal_form
    counts={"graphs":0,"consistent":0,"inconsistent":0,"odd_edge_graphs":0}
    witness_count=0
    for bits in product((0,1),repeat=3):
        for extras in product((-1,0,1),repeat=3):
            edges=[(i,(i+1)%3,b) for i,b in enumerate(bits)]
            edges += [(i,(i+2)%3,b) for i,b in enumerate(extras) if b>=0]
            D,b=incidence(3,edges);words=directed_words(3,edges)
            roots=[Q(ledger(w)[1],ledger(w)[0]) for w in words]
            gd=reduce(gcd,(abs(ledger(w)[0]) for w in words))
            charts,ds,cs=tree_reduce(3,edges)
            g=local_gcd(ds)
            assert strip6(gd)==g and rank_mod(D,2)==3
            consistent=rank(D)==rank([row+[z] for row,z in zip(D,b)])
            assert consistent==(len(set(roots))==1)
            d=smith_normal_form(Matrix(D),domain=ZZ)
            diag=[abs(int(d[i,i])) for i in range(3)]
            if any(b):
                assert rank_mod(D,3)==3 and gd==g and diag==[1,1,g]
                counts["odd_edge_graphs"]+=1
            if consistent:
                stress,x=hodge(D,b);assert stress==0
                assert all(z.denominator%2 for z in x)
                assert all(parity(x[u])==p and apply(T[p],x[u])==x[v] for u,v,p in edges)
                if any(b):assert all(gcd(z.denominator,6)==1 for z in x)
            counts["graphs"]+=1
            counts["consistent" if consistent else "inconsistent"]+=1
            witness_count+=len(words)
    counts["short_closed_words"]=witness_count
    return counts

def graph_checks():
    from sympy import Matrix, ZZ
    from sympy.matrices.normalforms import smith_normal_form
    cases=0; bouquet_cases=0;smith_cases=0
    words=[w for n in range(1,4) for w in product((0,1),repeat=n)]
    for w,v in product(words,repeat=2):
        n,e=bouquet([w,v]);D,b=incidence(n,e)
        stress,x=hodge(D,b);exact,base=bouquet_formula([w,v])
        assert stress==exact and x[0]==base
        assert (stress==0)==(w+v==v+w)
        bouquet_cases+=1
    records={}
    controls={
        "single_rational_cycle":bouquet([(1,0,0)]),
        "trivial_cycle":bouquet([(1,0)]),
        "shared_root_compatible":bouquet([(1,0),(1,0,1,0)]),
        "shared_root_incompatible":bouquet([(1,0),(0,1)]),
        "tree_parity_clash":(3,[(0,1,0),(0,2,1)]),
        "reverse_tree":(3,[(1,0,1),(2,1,0)]),
        "three_cycle_bouquet":bouquet([(1,0,0),(0,1,0),(1,0,1,0)]),
        "parallel_same_mark":(2,[(0,1,1),(0,1,1),(1,0,0)]),
        "odd_self_loop":(1,[(0,0,1)]),
        "even_self_loop":(1,[(0,0,0)])
    }
    for name,(n,e) in controls.items():
        D,b=incidence(n,e);chart,ds,cs=tree_reduce(n,e);g=local_gcd(ds)
        real=rank(D)==rank([row+[z] for row,z in zip(D,b)])
        reduced=all(x==0 for x in cs) if not any(ds) else all(
            d1*c2==d2*c1 for d1,c1 in zip(ds,cs) for d2,c2 in zip(ds,cs))
        assert real==reduced
        smith=smith_normal_form(Matrix(D),domain=ZZ)
        diag=[abs(int(smith[i,i])) for i in range(min(smith.shape)) if smith[i,i]]
        assert rank(D)==n-1+int(bool(g))==len(diag)
        assert reduce(lambda x,y:x*y,(strip6(x) for x in diag),1)==(g if g else 1)
        rec={"rank":rank(D),"edges":len(e),"vertices":n,"real_solvable":real,
             "smith_nonzero":diag,"localized_chord_gcd":g,"localized_torsion_order":g if g else 1,
             "chord_coefficients":[[str(x),str(y)] for x,y in zip(ds,cs)]}
        if rank(D)==n:
            stress,x=hodge(D,b);rec["hodge_stress"]=str(stress);rec["minimizer"]=[str(z) for z in x]
            # Independent integer volume lower bound for inconsistent full rank.
            if not real:
                gram=Matrix(D).T*Matrix(D)
                assert stress>=Q(1,int(gram.det()))
            if real:rec["integer_solution"]=all(z.denominator==1 for z in x)
        records[name]=rec;cases+=1
    # Exhaustive directed cycle Smith check independent of the telescoping proof.
    for n in range(1,7):
        for w in product((0,1),repeat=n):
            N,e=bouquet([w]);D,b=incidence(N,e);d,c,ell=ledger(w)
            assert [dot(ell,col) for col in zip(*D)]==[d]+[0]*(n-1)
            assert dot(ell,b)==c
            z=smith_normal_form(Matrix(D),domain=ZZ)
            assert [abs(int(z[i,i])) for i in range(n)]==[1]*(n-1)+[abs(d)]
            smith_cases+=1
    no_gap=[]
    for n in [2,4,8,16,32]:
        w=(1,)+(0,)*(n-1);v=(0,1)+(0,)*(n-2)
        stress,_=bouquet_formula([w,v])
        assert stress==1/Q(2*((4**n-1)//3)+8)
        no_gap.append([n,str(stress)])
    return {"graph_controls":records,"tree_reductions":cases,
            "bouquet_least_squares_pairs":bouquet_cases,"cycle_smith_checks":smith_cases,
            "first_bit_clash_real_gap_decay":no_gap,"strong_graph_scan":strong_graph_scan()}

def main():
    data={"affine_braid":word_and_braid(),"graph_hodge":graph_checks()}
    (HERE/"probe.json").write_text(json.dumps(data,indent=2)+"\n")
    print(json.dumps(data,indent=2))
if __name__=="__main__":main()
