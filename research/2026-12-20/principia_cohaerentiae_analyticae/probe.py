"""Exact source clock-conditioned Gram and dense spectral control."""
from fractions import Fraction as F
from functools import lru_cache
from math import gcd,lcm,isqrt
from itertools import combinations_with_replacement
from collections import Counter
from pathlib import Path
import json
import sys

BASE=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(BASE/"2026-12-19/principia_elliptica_spectralis"))
from radial_probe import forcing,tails
from shear_probe import source
from lag_probe import phasor,DISPLAY
sys.path.insert(0,str(BASE/"2026-12-20/principia_bilancis_analyticae"))
# Avoid importing the identically named module 'probe.py' as self.
import importlib.util
sp=importlib.util.spec_from_file_location("ab_binary",BASE/"2026-12-20/principia_bilancis_analyticae"/"probe.py")
ab=importlib.util.module_from_spec(sp); sp.loader.exec_module(ab)
sp2=importlib.util.spec_from_file_location("pb_prime",BASE/"2026-12-20/principia_coercivitatis_invariantis_prime_binary"/"probe.py")
pb=importlib.util.module_from_spec(sp2); sp2.loader.exec_module(pb)
S=10**8
TOL=F(1,10**5)


def ceil(x):
    return -((-x.numerator)//x.denominator)


def box(x):
    return [int(x*S//1),ceil(x*S)]


def norm_bounds(boxes,weights=None):
    if weights is None: weights=[1]*len(boxes)
    m=len(boxes)
    bounds=[]
    for k in range(2):
        lo=sum((v[k][0] if w>=0 else v[k][1])*w for v,w in zip(boxes,weights))
        hi=sum((v[k][1] if w>=0 else v[k][0])*w for v,w in zip(boxes,weights))
        lo,hi=F(lo,m*DISPLAY),F(hi,m*DISPLAY)
        bounds.append((F(0) if lo<=0<=hi else min(lo*lo,hi*hi),max(lo*lo,hi*hi)))
    return sum(v[0] for v in bounds),sum(v[1] for v in bounds)


@lru_cache(None)
def slip(p,n,a):
    out=F(0)
    for j in range(1,a+1):
        out=16*out+forcing(n+j)[0 if p==2 else 1]
    return out


def subspace_gram(N,p,h,M,A,offset,m):
    B=max(A); bank=[0]+A
    start=N+offset; end=start+m
    assert end<=2*N
    cells={r:list(range(start+(r-start)%M,end,M)) for r in range(M)}
    cells={r:v for r,v in cells.items() if v}
    paths={a:{n:slip(p,n+B-a,a) for n in range(start,end+M)} for a in bank}
    # Use signed actual relative forecasts. Their homogeneous term cancels.
    pair_rows=[]
    row_caps={a:F(0) for a in bank}
    phases={}
    for i,a in enumerate(bank):
        for b in bank[:i]:
            cell_rows=[]
            caps=[]
            for r,ns in cells.items():
                vs=[h*(paths[a][n]-paths[b][n]) for n in ns]
                nxt=ns[-1]+M
                vals=vs+[h*(paths[a][nxt]-paths[b][nxt])]
                inc=[abs(x-y) for x,y in zip(vals,vals[1:])]
                assert all(x>0 for x in inc)
                assert all(x>y for x,y in zip(inc,inc[1:]))
                assert all((x-y)*h>0 for x,y in zip(vals,vals[1:]))
                bmin,bmax=inc[-1],inc[0]
                valid=bmax<=F(1,2)
                cap=min(F(1),1/(bmin*len(ns))) if valid else F(1)
                ps=[phasor((-v)%1) for v in vs]
                phases[a,b,r]=ps
                lo,hi=norm_bounds(ps)
                assert hi<=(cap+TOL)**2
                caps.append(cap)
                cell_rows.append(dict(r=r,m=len(ns),valid=valid,
                                      min_step=box(bmin),max_step=box(bmax),
                                      mean_square_upper=ceil(hi*S),norm_cap=ceil(cap*S)))
            cap=max(caps)
            row_caps[a]+=cap;row_caps[b]+=cap
            pair_rows.append(dict(a=a,b=b,max_cell_cap=ceil(cap*S),cells=cell_rows))
    # Independent actual signed payload f=V_0 times a non-clock periodic sign.
    # This cannot simply be absorbed into the residue projection in general.
    energy=F(0); norms=F(0)
    for r,ns in cells.items():
        weights=[(-1)**((n//M)%3==0) for n in ns]
        wt=F(len(ns),m)
        norms+=wt
        energy+=wt*F(sum(weights),len(ns))**2
        for a in A:
            lo,hi=norm_bounds(phases[a,0,r],weights)
            energy+=wt*hi
    bound=1+max(row_caps.values())
    assert norms==1 and energy<=bound+TOL
    return dict(N=N,p=p,h=h,M=M,bank=bank,m=m,offset=offset,occupied=len(cells),
                min_occupancy=min(map(len,cells.values())),
                max_occupancy=max(map(len,cells.values())),
                gram_upper=ceil(bound*S),weighted_projection_upper=ceil(energy*S),
                pairs=pair_rows)


def history(M):
    U=[F(0)]
    for i in range(1,M+1):
        r,d=forcing(i); assert (r,d)==source(i)
        U.append(16*U[-1]+r)
    return U


def primary_at(x,p):
    D=x.denominator
    v=1
    while D%(v*p)==0: v*=p
    return F(0) if v==1 else F(x.numerator*pow(D//v,-1,v)%v,v)


def order(D):
    return lcm(*(pb.order_prime_power(p,v) for p,v in pb.factors(D).items()))


def prefix_bank(U):
    out=[]
    for j,q in ((1,16),(2,16),(3,32),(5,64)):
        D=lcm(*(u.denominator for u in U[:j+1]))
        period=order(D)
        M=lcm(q,period)
        assert pow(16,period,D)==1
        # Signed exact primary angles in EVERY prefix, not full-current marks.
        checks=0
        for i in range(1,j+1):
            u=U[i]
            marks=pb.primary(u)
            for n in (j,j+1,j+17,j+53):
                e=n-i
                a=(u.numerator*pow(16,e,u.denominator))%u.denominator
                z=F(a,u.denominator)
                v=F(u.numerator*pow(16,e+M,u.denominator)%u.denominator,u.denominator)
                assert z==v
                s=F(0)
                for p,t in marks.items():
                    z0=F(t.numerator*pow(16,e,t.denominator)%t.denominator,t.denominator)
                    z1=F(t.numerator*pow(16,e+M,t.denominator)%t.denominator,t.denominator)
                    assert z0==z1==primary_at(z,p)
                    s+=z0;checks+=1
                assert s%1==z
                # full state equals frozen prefix plus actual innovations
                innovation=F(0)
                for l in range(i+1,n+1): innovation=16*innovation+forcing(l)[0]
                assert U[n]==16**(n-i)*u+innovation
        out.append(dict(j=j,q=q,D=str(D),order=str(period),M=str(M),primary_checks=checks))
    # Hostile mutation: full time-current p-primary component is not
    # periodic with the frozen prefix/binary period.
    q=16
    failures=[]
    for n in range(1,45):
        for p in (3,5,7,11,13):
            if primary_at(U[n],p)!=primary_at(U[n+q],p):
                failures.append((n,p))
    assert failures
    return out,len(failures)


def aligned_root(U):
    count=0
    for d,h,n0 in ((1,1,17),(2,4,37),(3,64,51)):
        Q=16**d
        for n in range(n0,n0+8):
            x=U[n+d]
            b=pb.res(x,Q)
            root=pb.root(x,d)
            assert (h*root+h*F(b,Q))%1==(h*x/Q)%1
            delta=x/Q-U[n]
            s0=tails(n,24)[0];s1=tails(n+d,24)[0]
            assert (s0-s1/Q).contains(delta)
            assert 0<delta<=F(1,(8*n+1)*(8*n+2))
            count+=1
    # Same-forcing changed seed control; anchor cancels in forecast ratios.
    seed=F(1,7); count_seed=0
    for n in (17,37,63):
        for a,b in ((1,0),(3,1),(5,2)):
            ua=16**a*U[n-a];ub=16**b*U[n-b]
            va=16**a*(U[n-a]+16**(n-a)*seed)
            vb=16**b*(U[n-b]+16**(n-b)*seed)
            assert va-vb==ua-ub
            count_seed+=1
    return count,count_seed


def dense_control(q):
    # Actual F2 carrier, evaluated on a formal two-frequency unit payload.
    # z = 1 on even time; i on odd time. Input frequencies 0,1/2.
    f=ab.clock(q)
    base=[phasor(F(k,q)) for k in range(q)]
    exps=[(-f[n]+(q//4 if n%2 else 0))%q for n in range(q)]
    energies=[]
    for k in range(q):
        vals=[base[(a-k*n)%q] for n,a in enumerate(exps)]
        energies.append(norm_bounds(vals))
    lo=sum(a for a,b in energies);hi=sum(b for a,b in energies)
    assert lo<=1<=hi
    # M=2 in CA4: each observed output atom <=32/q.
    assert max(b for a,b in energies)<=F(32,q)+TOL
    top=sorted((b for a,b in energies),reverse=True)
    half=F(0); min_possible=0
    for b in top:
        half+=b;min_possible+=1
        if half>=F(1,2): break
    assert min_possible>=q//64
    # Shift the complete output to the disjoint coset 1/3+D.
    # Same coefficients; no dyadic spectral measure remains.
    assert all((F(1,3)+F(k,q))%1 not in {F(j,q) for j in range(q)}
               for k in (0,1,q//2,q-1))
    return dict(q=q,input_lines=2,output_mass_interval=[int(lo*S//1),ceil(hi*S)],
                maximum_line_upper=ceil(top[0]*S),
                minimum_lines_for_half_lower=min_possible,
                coset_shift="1/3")


def moving_bank(N,U):
    # Independent literal rational mark check, then greedy partition
    # refinement on unordered pair sums. No fitted phase values.
    P=[p for p in range(4*N+1,16*N-10) if p%4==1
       and all(p%d for d in range(2,isqrt(p)+1))]
    marks={}
    for p in P:
        j,c=((p+7)//8,4) if p%8==1 else ((p+3)//8,-1)
        row=[]
        for n in range(N,2*N):
            v=c*pow(16,n-j,p)%p if n>=j else 0
            x=p*U[n]
            assert x.denominator%p and v==x.numerator*pow(x.denominator,-1,p)%p
            row.append(v)
        marks[p]=row
    pairs=list(combinations_with_replacement(range(N),2))
    pairvals={p:[(row[i]+row[j])%p for i,j in pairs] for p,row in marks.items()}
    label=[()] * len(pairs)
    selected=[]; refinements=[]
    while len(set(label))<len(pairs):
        best=None
        for p in P:
            if p in selected: continue
            trial=list(zip(label,pairvals[p]))
            counts=Counter(trial)
            collisions=sum(v*(v-1)//2 for v in counts.values())
            if best is None or (collisions,p)<best[:2]:
                best=(collisions,p,trial)
        assert best is not None
        col,p,label=best
        selected.append(p);refinements.append(col)
    assert refinements[-1]==0
    single=list(zip(*(marks[p] for p in selected)))
    assert len(set(single))==N
    # Actual arbitrary readout saturates: a lookup realizes any selected
    # real payload, not just the particular time labels.
    payload=[(-1)**i*(i+1) for i in range(N)]
    lookup=dict(zip(single,payload))
    assert [lookup[x] for x in single]==payload
    return dict(N=N,bank=len(P),selected=selected,remaining_pair_collisions=refinements,
                raw_mark_checks=N*len(P),time_classes=len(set(single)),pair_classes=len(set(label)),
                arbitrary_readout_dimension=N)


def main():
    # Finite derivative-valid and intentionally aliased cells, growing M.
    # The asymptotic theorem is NOT inferred from these finite choices.
    grams=[
        subspace_gram(1024,2,1,4,[7,8],0,1024),
        subspace_gram(1537,2,-1,8,[7,8],173,611),
        subspace_gram(513,1,1,16,[4,5],117,271),
        subspace_gram(193,2,1,32,[5,6],13,131),
        # Fresh mixed bank: q=16, prefix J0=2 has exact odd order 3.
        subspace_gram(8193,2,1,48,[8,9],129,3071),
    ]
    cells=[c for g in grams for p in g["pairs"] for c in p["cells"]]
    assert any(c["valid"] and c["norm_cap"]<S for c in cells)
    assert any(not c["valid"] for c in cells)
    assert any(g["max_occupancy"]>g["min_occupancy"] for g in grams)
    U=history(184)
    prefix,failures=prefix_bank(U)
    root_check,seed_check=aligned_root(U)
    dense=[dense_control(q) for q in (32,128,512)]
    moving=[moving_bank(N,U) for N in (23,47,89)]
    # Mutation: tiny single-step phase but stride M aliases exactly.
    M=64
    assert F(1,M)<F(1,2)
    assert all((F(n+M,M)-F(n,M))%1==0 for n in range(M))
    return dict(status="PASS",gram_cases=grams,
                dense_controls=dense,prefix_banks=prefix,moving_cover=moving,
                current_prime_periodicity_failures=failures,
                aligned_root_checks=root_check,changed_seed_checks=seed_check,
                alias_mutation_rejected=True,asymptotic_zero_atom_proved=False)


if __name__=="__main__":
    print(json.dumps(main(),sort_keys=True,separators=(",",":")))
