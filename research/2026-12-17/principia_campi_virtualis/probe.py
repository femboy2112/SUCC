"""Exact finite receipts for CVF-01--06; no floating phase/trace certificates."""
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from math import lcm
from collections import Counter
import json

def frac(x):
    return x%1

def g(x):
    return F(1,2)-frac(x)

def r(x):
    x=frac(x)
    return F(1,12)-x*(1-x)/2

def u(L,a):
    return F(L-1-2*(a%L),2*L)

def var(L):
    return F(L*L-1,12*L*L)

def f(L,theta,x):
    return g(L*(x-theta))/L

def grid(L,theta):
    return {frac(theta+F(a,L)) for a in range(L)}

def inner(f1,f2,breaks,slope_product=0):
    # Piecewise affine product integration. All interval interiors avoid
    # discontinuities. slope_product is the product of the two true slopes.
    cuts=sorted({F(0),F(1)}|set(breaks))
    ans=F(0)
    for a,b in zip(cuts,cuts[1:]):
        m=(a+b)/2
        ans+=(b-a)*f1(m)*f2(m)+F(slope_product,12)*(b-a)**3
    return ans

def finite_checks():
    source=0; auto=0; midpoint=0; orientation_mutants=0; alias=0
    for L in range(1,77):
        xs=[u(L,a) for a in range(L)]
        assert sum(xs)==0
        assert sum(z*z for z in xs)/L==var(L)
        for a in range(L):
            assert xs[a]-xs[(a-1)%L]==int(a==0)-F(1,L)
            if L>1 and xs[a]-xs[(a+1)%L]!=int(a==0)-F(1,L):
                orientation_mutants+=1
            assert xs[a]==g(F(2*a+1,2*L))
            source+=1; midpoint+=1
        for t in range(L):
            ac=sum(xs[a]*xs[(a+t)%L] for a in range(L))/L
            assert ac==r(F(t,L))-F(1,12*L*L)
            assert ac+F(1,12*L*L)==r(F(t,L))
            auto+=1; alias+=1
    return {"source_cases":source,"autocorr_cases":auto,"midpoint_cases":midpoint,
            "wrong_orientation_mismatches":orientation_mutants,"zero_bucket_transform_cases":alias}

def fixed_checks():
    points=sorted(set(F(a,d) for d in range(1,23) for a in range(d)))
    transfers=0; projections=0; autocorr=0; digit=0; grid_mutants=0
    for b,x in product(range(1,14),points):
        # transfer on all inverse sheets, not sampled interpolation
        assert sum(g((x+j)/b) for j in range(b))/b==g(x)/b
        assert sum(r((x+j)/b) for j in range(b))/b==r(x)/b**2
        transfers+=2
        assert sum(g(x+F(j,b)) for j in range(b))/b==g(b*x)/b
        assert sum(r(x+F(j,b)) for j in range(b))/b==r(b*x)/b**2
        projections+=2
        d=g(x)-g(b*x)/b
        assert d==u(b,(b*x).__floor__())
        digit+=1
    for x in points:
        exact=inner(g,lambda t:g(t+x),{frac(-x)},1)
        assert exact==r(x)
        autocorr+=1
    # Omit the inverse branch (incorrect renormalization) mutation.
    for b,x in product(range(2,10),points):
        if g(x/b)!=g(x)/b: grid_mutants+=1
    return {"transfer_cases":transfers,"projection_cases":projections,
            "ramp_green_autocorr_cases":autocorr,"digit_cases":digit,
            "single_branch_transfer_mutant_mismatches":grid_mutants}

def reshape_checks():
    count=0; phase=0; mixed=0; mutants=0
    for L,b in product(range(1,13),range(2,10)):
        M=L*b
        angular=[]; low=[]; chrono=[]; high=[]
        for a in range(M):
            q,t=divmod(a,b); q2,t2=divmod(a,L)
            A=u(L,q); B=u(b,t)/L
            C=u(L,t2)/b; D=u(b,q2)
            assert A+B==C+D==u(M,a)
            angular.append(A); low.append(B); chrono.append(C); high.append(D)
            count+=1
            if q!=t2 and L>1: mutants+=1
        dot=lambda x,y:sum(a*c for a,c in zip(x,y))/M
        assert dot(angular,low)==0 and dot(chrono,high)==0
        assert dot(angular,angular)==var(L) and dot(low,low)==var(b)/L**2
        assert dot(chrono,chrono)==var(L)/b**2 and dot(high,high)==var(b)
        for t in range(M):
            # All chronological cross correlations must vanish, not just t=0
            assert sum(chrono[a]*high[(a+t)%M] for a in range(M))==0
            assert sum(high[a]*chrono[(a+t)%M] for a in range(M))==0
            ac=sum(high[a]*high[(a+t)%M] for a in range(M))/M
            assert ac==r(F(t,M))-r(F(t%L,L))/b**2
            if t%L==0: assert ac==r(F(t//L,b))-F(1,12*b*b)
            phase+=1
            mixed+=2
    return {"two_reshape_cases":count,"chronological_phase_cases":phase,
            "cross_correlation_cases":mixed,"wrong_old_index_cases":mutants}

def resolution_checks():
    chains=((2,3,2,5),(3,2,3,7),(2,2,2,2),(5,3,2),(3,5,7),(2,3,5,7))
    points=[F(a,181) for a in range(181)]+[F(0),F(1,2),F(1,3)]
    resolution=0; norm=0; cross=0; taper=0
    for chain in chains:
        Ls=[1]
        for b in chain: Ls.append(Ls[-1]*b)
        # include every ambiguous cell endpoint in each chain
        pts=set(points)|{F(a,Ls[-1]) for a in range(Ls[-1])}
        for x in pts:
            amp=F(0); ker=F(0)
            for L,M in zip(Ls,Ls[1:]):
                b=M//L
                detail=f(L,0,x)-f(M,0,x)
                assert detail==u(b,(b*frac(L*x)).__floor__())/L
                amp+=detail
                ker+=r(L*x)/L**2-r(M*x)/M**2
                assert amp==g(x)-f(M,0,x)==u(M,(M*x).__floor__())
                assert abs(g(x)-amp)<=F(1,2*M)
                assert ker+r(M*x)/M**2==r(x)
                assert abs(r(x)-ker)<=F(1,12*M*M)
                resolution+=1
        for L,M in zip(Ls,Ls[1:]):
            h=lambda x:f(L,0,x)-f(M,0,x)
            cuts=grid(M,F(0))
            assert inner(h,h,cuts)==F(1,12*L*L)-F(1,12*M*M)
            assert inner(h,lambda x:f(M,0,x),cuts)==0
            norm+=1
            for A,B in zip(Ls,Ls[1:]):
                if B<=L:
                    prev=lambda x:f(A,0,x)-f(B,0,x)
                    assert inner(h,prev,cuts)==0
                    cross+=1
            for t in (F(0),F(1,7),F(1,13)):
                others=grid(M,-t)
                assert inner(h,lambda x:h(x+t),cuts|others)==r(L*t)/L**2-r(M*t)/M**2
                taper+=1
    return {"successive_resolution_cases":resolution,"norm_cases":norm,
            "orthogonal_band_cases":cross,"detail_kernel_cases":taper}

def mismatch_checks():
    count=0; leak_control=0; locked=0; shifted=0; cross=0
    for L,b in product(range(1,9),range(1,7)):
        M=L*b
        for theta in (F(0),F(2,7)):
            for v in (F(0),F(1,8),F(1,3),F(1,2),F(2,3),F(7,8),F(1),F(5,2)):
                phi=theta+v/M
                t=frac(M*(phi-theta))
                cuts=grid(L,theta)|grid(M,phi)
                h=lambda x:f(L,theta,x)-f(M,phi,x)
                expected=F(1,12*L*L)-F(1,12*M*M)+t*(1-t)/M**2
                assert inner(h,h,cuts)==expected
                # independent projection across the fine fiber: average coarse
                # source using the actual P_M operator, not the shortcut.
                tail=lru_cache(maxsize=None)(lambda x:sum(h(x+F(a,M)) for a in range(M))/M)
                pcuts=grid(M,theta)|grid(M,phi)
                for q in sorted(pcuts)[:min(4,len(pcuts))]:
                    x=frac(q+F(1,97*M))
                    assert tail(x)==f(M,theta,x)-f(M,phi,x)
                    leak_control+=1
                assert inner(tail,tail,pcuts)==t*(1-t)/M**2
                assert inner(lambda x:h(x)-tail(x),tail,cuts|pcuts)==0
                cross+=1
                nesting=grid(L,theta)<=grid(M,phi)
                assert nesting==(t==0)==(inner(tail,tail,pcuts)==0)
                if nesting: locked+=1
                else: shifted+=1
                d=min(t,1-t)
                assert t*(1-t)>=d/2
                count+=1
    # A middle displaced grid gets restored: same terminal response, larger
    # cumulative action. L=1->2->6; theta_1=1/4, theta_2=0.
    Ls=[1,2,6]; locked_thetas=[F(0)]*3; shifted_thetas=[F(0),F(1,4),F(0)]
    def action(ts):
        val=F(0)
        for L,M,theta,phi in zip(Ls,Ls[1:],ts,ts[1:]):
            h=lambda x:f(L,theta,x)-f(M,phi,x)
            val+=inner(h,h,grid(L,theta)|grid(M,phi))
        return val
    base=action(locked_thetas); alt=action(shifted_thetas)
    assert alt-base==F(1,16)+F(1,144)==F(5,72)
    for x in (F(0),F(1,8),F(3,7),F(9,10)):
        sums=[]
        for ts in (locked_thetas,shifted_thetas):
            sums.append(sum(f(L,theta,x)-f(M,phi,x) for L,M,theta,phi in zip(Ls,Ls[1:],ts,ts[1:])))
        assert sums[0]==sums[1]
    return {"exact_mismatch_cases":count,"tail_projection_cases":leak_control,
            "orthogonal_leakage_cases":cross,"locked_cases":locked,"shifted_cases":shifted,
            "restored_endpoint_excess_action":str(alt-base)}

def finite_phase_checks():
    cases=0; difference=0; midpoint=0; projection=0; wrong_assumption=0
    for L,b,c in product(range(1,8),range(1,6),range(1,8)):
        M=L*b; K=M*c
        for s,t in ((0,0),(0,1%K),(1%K,(K//2)%K),(K//3,K-1)):
            xs=[u(K//L,a-s)/L for a in range(K)]
            ys=[u(K//M,a-t)/M for a in range(K)]
            h=[x-y for x,y in zip(xs,ys)]
            assert sum(h)==0
            for a in range(K):
                assert K*(xs[a]-xs[(a-1)%K])==(K//L)*int((a-s)%(K//L)==0)-1
                assert K*(ys[a]-ys[(a-1)%K])==(K//M)*int((a-t)%(K//M)==0)-1
                difference+=2
                assert h[a]==f(L,F(s,K),F(2*a+1,2*K))-f(M,F(t,K),F(2*a+1,2*K))
                midpoint+=1
            # mean over each residue modulo K/M computes P_M^K in O(K)
            stride=K//M
            v=[sum(h[aa] for aa in range(a,K,stride))/M for a in range(stride)]
            tail=[v[a%stride] for a in range(K)]
            z=frac(F(M*(t-s),K))
            assert sum(a*a for a in tail)/K==z*(1-z)/M**2
            assert sum(a*a for a in h)/K==F(1,12*L*L)-F(1,12*M*M)+z*(1-z)/M**2
            assert sum((a-bb)*bb for a,bb in zip(h,tail))==0
            projection+=1
            if z!=0: wrong_assumption+=1
            cases+=1
    return {"finite_compiler_cases":cases,"exact_source_difference_cases":difference,
            "midpoint_equivalence_cases":midpoint,"finite_leakage_projections":projection,
            "false_lock_mutant_failures":wrong_assumption}

def alias_checks():
    count=0; zero=0; mutants=0
    # Projective spectral marginals by finite subgroup restriction: on
    # coordinate kernels check the exact difference induced by deleting
    # the zero bucket. This is dual to label reduction, NOT chronological J.
    for L,b in product(range(1,21),range(2,11)):
        M=b*L
        for a in range(L):
            x=F(a,L)
            fullM=r(F(b*a,M))
            fullL=r(x)
            assert fullM==fullL
            finiteM=fullM-F(1,12*M*M)
            finiteL=fullL-F(1,12*L*L)
            assert finiteM-finiteL==F(1,12*L*L)-F(1,12*M*M)
            if finiteM!=finiteL: mutants+=1
            count+=1
        # all residue-zero labels of the finite M spectrum on reduction:
        # the corresponding coefficient of the restriction is the mean
        # of the M kernel over angular points a/L, not a float DFT.
        zero_bucket=sum(r(F(a,L)) for a in range(L))/L
        fine_zero=sum((r(F(b*a,M))-F(1,12*M*M)) for a in range(L))/L
        assert zero_bucket==F(1,12*L*L)
        assert fine_zero==F(1,12*L*L)-F(1,12*M*M)
        zero+=1
    return {"restriction_kernel_cases":count,"zero_bucket_cases":zero,
            "drop_null_bucket_mutant_mismatches":mutants}

def report():
    return {"status":"exact finite probes, not universal computation proof",
            "finite":finite_checks(),"fixed":fixed_checks(),"reshape":reshape_checks(),
            "resolution":resolution_checks(),"mismatch":mismatch_checks(),"finite_phase":finite_phase_checks(),"alias":alias_checks()}

if __name__=="__main__":
    print(json.dumps(report(),indent=2,sort_keys=True))
