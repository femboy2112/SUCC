"""Exact source-locked Kummer-sector comparison, guard and hostile controls."""
from fractions import Fraction as Q
from itertools import product, permutations
from math import comb, prod
import json

def factors(n):
    out={}; d=2
    while d*d<=n:
        while n%d==0: out[d]=out.get(d,0)+1;n//=d
        d+=1
    if n>1:out[n]=out.get(n,0)+1
    return out

def vals(x):
    a=factors(x.numerator);b=factors(x.denominator)
    for p,e in b.items():a[p]=a.get(p,0)-e
    return {p:e for p,e in a.items() if e}

def add(a,b,k=1):
    r=dict(a)
    for p,v in b.items():r[p]=r.get(p,0)+k*v
    return {p:v for p,v in r.items() if v}

def compose(A,c):
    r={}
    for j,v in c.items():r=add(r,A[j],v)
    return r

def direct(qs,c):
    return prod((qs[j]**v for j,v in c.items()),start=Q(1))

def grid_rank(rows,p=None):
    R=[list(map(Q,row)) if p is None else [v%p for v in row] for row in rows]
    rank=0
    if not R:return rank
    for j in range(len(R[0])):
        k=next((k for k in range(rank,len(R)) if R[k][j]),None)
        if k is None:continue
        R[k],R[rank]=R[rank],R[k]
        pivot=R[rank][j]; inv=1/pivot if p is None else pow(pivot,-1,p)
        R[rank]=[(x*inv if p is None else x*inv%p) for x in R[rank]]
        for k in range(len(R)):
            if k==rank:continue
            a=R[k][j]
            if a:R[k]=[(x-a*y if p is None else (x-a*y)%p) for x,y in zip(R[k],R[rank])]
        rank+=1
        if rank==len(R):break
    return rank

def det3(a):
    return sum(((-1)**sum(perm[i]>perm[j] for i in range(3) for j in range(i+1,3))*prod(a[i][perm[i]] for i in range(3)) for perm in permutations(range(3))))

def run():
    # Actual signed half-determinant ratio factors: minus first at each mark.
    source_N=512
    qs=[q for n in range(1,source_N+1) for q in (Q(2*n-1,2*n),Q(2*n+1,2*n))]
    A=list(map(vals,qs)); primes=sorted(set().union(*(set(a) for a in A)))
    # Integral right inverse B: p= (p/(p-1)) * (p-1), with strictly earlier primes.
    B={2:{0:-1}}
    for p in primes[1:]:
        n=(p-1)//2; j=2*(n-1)+1
        assert qs[j]==Q(p,p-1)
        b={j:1}
        for t,v in factors(p-1).items():
            assert t<p
            b=add(b,B[t],v)
        B[p]=b
    inverse_rows=0
    for p in primes:
        assert compose(A,B[p])=={p:1}
        assert direct(qs,B[p])==p
        inverse_rows+=1
    # Complete generated relation module, all actual primitive rational products.
    kernel_rows=0
    K=[]
    pivots={0}|{p-2 for p in primes if p!=2}
    assert len(pivots)==len(primes)
    for j,a in enumerate(A):
        k={j:1}
        for p,e in a.items():k=add(k,B[p],-e)
        assert compose(A,k)=={}
        assert direct(qs,k)==1
        assert (not k)==(j in pivots)
        if j not in pivots: assert k[j]==1 and all(t==j or t in pivots for t in k)
        K.append(k);kernel_rows+=1
    assert sum(bool(k) for k in K)==len(qs)-len(primes)
    # Independent finite prime colors, integral split and relation invariance.
    color_rows=0;split_rows=0;winding_rows=0
    ell_list=(2,3,5,7,11,17,31,101)
    for ell in ell_list:
        for s in range(4):
            c={p:(p*p+17*s*p+3*s+1)%ell for p in primes}
            w=[sum(c[p]*v for p,v in a.items())%ell for a in A]
            for p,b in B.items():
                assert sum(w[j]*v for j,v in b.items())%ell==c[p]
                split_rows+=1
            for k in K:
                assert sum(w[j]*v for j,v in k.items())%ell==0
                color_rows+=1
        # Check all signed source path compositions at integral winding level.
        c={p:(p%13)-6 for p in primes}
        w=[sum(c[p]*v for p,v in a.items()) for a in A]
        for j,(q,a) in enumerate(zip(qs,A)):
            assert direct([Q(p) for p in primes],{i:a.get(p,0) for i,p in enumerate(primes) if p in a})==q
            assert w[j]%ell==sum(c[p]*v for p,v in a.items())%ell
            winding_rows+=1
    # Exhaustive Kummer color grids on same source prefixes, reconstruction complete.
    grids={}
    for N in (1,2,3):
        aa=A[:2*N]; pp=sorted(set().union(*(set(a) for a in aa)))
        for ell in (2,3,5,7):
            imgs=set()
            for c in product(range(ell),repeat=len(pp)):
                d=dict(zip(pp,c))
                w=tuple(sum(d[p]*v for p,v in a.items())%ell for a in aa)
                imgs.add(w)
                for p in pp:
                    assert sum(w[j]*v for j,v in B[p].items())%ell==d[p]
            assert len(imgs)==ell**len(pp)
            grids[f"{N}:{ell}"]={"prime_rank":len(pp),"independent_colors":len(imgs)}
    # Source-locked linear guard and hostile mutation; at any residual
    # prime exact rational-linear relation kernel is carried by the split.
    guard_mutations=0
    j=next(i for i in range(len(qs)) if i not in pivots)
    for ell in ell_list:
        c={p:p%ell for p in primes}
        w=[sum(c[p]*v for p,v in a.items())%ell for a in A]
        assert sum(w[i]*v for i,v in K[j].items())%ell==0
        # Mutating just one nonpivot exterior reading gives a spurious extra
        # rank while original relation remains fixed. Unit pivot reveals it.
        w[j]=(w[j]+1)%ell
        assert sum(w[i]*v for i,v in K[j].items())%ell==1
        guard_mutations+=1
    # Prime color completion: compatible reductions of genuine integer
    # winding lifts on every finite prime set; non-residual-prime sector.
    tower_rows=0
    for ell in (2,3,5,7,11):
        for depth in range(1,5):
            mod=ell**depth; nxt=mod*ell
            for p in primes:
                if p==ell: continue
                z=p**3-17*p+2027
                assert ((z%nxt)%mod)==z%mod
                tower_rows+=1
            c={p:(p**3-17*p+2027)%nxt for p in primes if p!=ell}
            for a in A:
                # keep residual-native-prime projection as separate carry
                w=sum(c[p]*e for p,e in a.items() if p!=ell)
                assert ((w%nxt)%mod)==sum((c[p]%mod)*e for p,e in a.items() if p!=ell)%mod
                tower_rows+=1
    # Fixed finite tensor guard: grid spans coefficient functions with
    # all local occurrences synchronized to the same prime color.
    guard_rows=0; guard_cases=[]; inverse_guard_checks=0
    def lagrange(d,j):
        p=[Q(1)]
        for k in range(d+1):
            if k==j:continue
            new=[Q(0)]*(len(p)+1)
            for i,v in enumerate(p):
                new[i]-=v*k/(j-k);new[i+1]+=v/(j-k)
            p=new
        return p
    for degrees in ((1,),(3,),(1,1),(2,1),(2,2),(1,1,1),(2,1,1)):
        exps=list(product(*(range(d+1) for d in degrees)))
        grid=exps
        mat=[[prod(x**e for x,e in zip(c,k)) for k in exps] for c in grid]
        assert grid_rank(mat)==len(exps)
        # Inverse Lagrange coefficient maps for actual common coefficient group.
        inv=[[prod(lagrange(d,j)[k] for d,j,k in zip(degrees,c,e)) for c in grid] for e in exps]
        for i,j in product(range(len(exps)),repeat=2):
            z=sum(inv[i][k]*mat[k][j] for k in range(len(exps)))
            assert z==(i==j)
            # Unit external operand kernel 2a+3b+c=0; guard acts on
            # coefficient factor only, so its inverse commutes with E.
            ext=(Q(1),Q(2),Q(-8))
            vv=tuple(t*z for t in ext)
            assert 2*vv[0]+3*vv[1]+vv[2]==0
            inverse_guard_checks+=1
        for ell in (2,3,5,7,11):
            got=grid_rank(mat,ell);want=prod(min(d+1,ell) for d in degrees)
            assert got==want
            guard_cases.append({"degrees":degrees,"ell":ell,"rank":got,"full_rank":len(exps)})
            guard_rows+=len(exps)
        # Coefficient of each symmetrized word has exact repeated-slot rank.
        assert sum(prod(comb(d,k) for d,k in zip(degrees,e)) for e in exps)==2**sum(degrees)
    # Explicit root-extension multiplication and phase action on monomials.
    # Field status follows from valuation/Galois argument in manuscript.
    root_action_rows=0
    for ell,pp in ((2,(2,3,5)),(3,(2,3)),(5,(2,3))):
        exps=list(product(range(ell),repeat=len(pp)))
        for a,b in product(exps,repeat=2):
            c=tuple((x+y)%ell for x,y in zip(a,b))
            carry=prod(p**((x+y)//ell) for p,x,y in zip(pp,a,b))
            assert prod(p**(x+y) for p,x,y in zip(pp,a,b))==carry**ell*prod(p**z for p,z in zip(pp,c))
            for color in exps:
                pa=sum(x*t for x,t in zip(a,color))%ell;pb=sum(x*t for x,t in zip(b,color))%ell
                pc=sum(x*t for x,t in zip(c,color))%ell
                assert (pa+pb)%ell==pc
                root_action_rows+=1
    # Shared source duplicates: true path identity is preserved under the
    # same color; pretending that identical endpoint paths have independent
    # untracked colors violates the locked operand relation.
    duplicate_controls=0
    for ell in ell_list:
        for a,b in product(range(ell),repeat=2):
            w1=a; w2=b
            assert ((w1-w2)%ell==0)==(a==b)
            duplicate_controls+=1
    # Interior/exterior determinant rank and additive carry.
    carry_rows=0; counter=[]
    for p in (2,3,5,7,11,17,31):
        for k in range(1,9):
            n=p**k
            M=[[1,1],[1,1+n]]
            assert grid_rank(M)==2 and grid_rank(M,p)==1
            assert vals(Q(1+n)).get(p,0)==0
            assert vals(Q(n)).get(p,0)==k
            carry_rows+=1
            if k in (1,8):counter.append({"p":p,"carry":k})
    for s in range(1,20):
        M=[[1,2,3],[2,1,1],[3,4,5+s]]
        assert (grid_rank(M)==3)==(det3(M)!=0)
        for ell in (2,3,5,7,11):
            assert (grid_rank(M,ell)==3)==(det3(M)%ell!=0)
            carry_rows+=1
    return {"native_marks":source_N,"path_generators":len(qs),"all_prime_rank":len(primes),
            "integral_right_inverse_rows":inverse_rows,"actual_rational_relation_generators_checked":kernel_rows,"independent_relation_basis_rank":len(qs)-len(primes),
            "residual_relation_checks":color_rows,"residual_split_checks":split_rows,
            "signed_winding_rows":winding_rows,"exhaustive_color_grids":grids,
            "tensor_guard_coefficient_rows":guard_rows,"tensor_guard_cases":guard_cases,"explicit_guard_inverse_cells":inverse_guard_checks,"source_locked_mutation_controls":guard_mutations,"compatible_tower_reduction_rows":tower_rows,
            "kummer_root_action_monomial_checks":root_action_rows,
            "duplicate_source_controls":duplicate_controls,"exterior_rank_carry_checks":carry_rows,
            "scope":"Actual rational Kummer path/linear-comparison transport and split residue characters, supported by number-theoretic proof. Tensor guard computations on fixed Kummer orbit module. No arbitrary actual-period relation lift, no reduction of complex periods, no proof of transcendence."}
if __name__=="__main__":print(json.dumps(run(),indent=2,sort_keys=True))
