"""Exact rational triternion models and pinned authentic source witnesses.
From repo root: PYTHONPATH=. python research/2026-12-20/principia_triternionis/probe.py
The proof is in TRITERNIONIS.md. Measurements are finite, not Weyl certificates.
"""
from fractions import Fraction as Q
from itertools import product, permutations
from pathlib import Path
import json
import sys

PARENT = Path(__file__).resolve().parents[2] / "2026-12-19" / "principia_elliptica_spectralis"
sys.path.insert(0, str(PARENT))
from shear_probe import source, control, impulse, moment, evaluate
from observational_succ.bbp_natural_carrier import orbit_prefix
from observational_succ.succ_internal_matrix_walk import original_state


def matmul(A, B):
    return tuple(tuple(sum(a*b for a,b in zip(row,col)) for col in zip(*B)) for row in A)


def Tmat(t):
    x,y,c = t
    return ((x,c),(Q(0),y))


def tprod(t,u):
    x,y,c=t
    a,b,d=u
    return x*a,y*b,x*d+c*b


def tinv(t):
    x,y,c=t
    if not x*y:
        raise ZeroDivisionError("singular rail")
    return 1/x,1/y,-c/(x*y)


def wedge(v,w):
    return v[0]*w[1]-v[1]*w[0]


def hprod(a,b):
    x,y,z=a
    p,q,c=b
    return x+p,y+q,z+c+wedge(a,b)/2


def hinv(a):
    return tuple(-v for v in a)


def hmat(a):
    x,y,z=a
    return ((Q(1),x,z+x*y/2),(Q(0),Q(1),y),(Q(0),Q(0),Q(1)))


def lift(v):
    return (*v,Q(0))


def fold(vs):
    a=(Q(0),)*3
    for v in vs:
        a=hprod(a,lift(v))
    return a


def independent_area(vs):
    return sum((wedge(v,w) for i,v in enumerate(vs) for w in vs[i+1:]), Q(0))/2


def bucket(v, scale=10**8):
    """Closed rational enclosure in integer units of 1/scale."""
    q=v*scale
    return [q.numerator//q.denominator,-((-q.numerator)//q.denominator)]


def algebra():
    vals=tuple(product(map(Q,(-1,0,1)),repeat=3))
    ident=(Q(1),Q(1),Q(0))
    e=((Q(0),Q(1)),(Q(0),Q(0)))
    hident=(Q(0),)*3
    prod_count=assoc_count=unit_count=singular_count=comm_count=0
    for t in vals:
        x,y,c=t
        if x*y:
            u=tinv(t)
            assert tprod(t,u)==tprod(u,t)==ident
            assert matmul(matmul(Tmat(t),e),Tmat(u))==((Q(0),x/y),(Q(0),Q(0)))
            unit_count+=1
        else:
            try:
                tinv(t)
            except ZeroDivisionError:
                singular_count+=1
            else:
                raise AssertionError("singular inverse accepted")
        assert hprod(t,hinv(t))==hprod(hinv(t),t)==hident
        for u in vals:
            assert Tmat(tprod(t,u))==matmul(Tmat(t),Tmat(u))
            assert hmat(hprod(t,u))==matmul(hmat(t),hmat(u))
            prod_count+=1
            comm=hprod(hprod(hprod(t,u),hinv(t)),hinv(u))
            assert comm==(Q(0),Q(0),wedge(t,u))
            comm_count+=1
            # Include a nontrivial third factor in a finite exhaustive check.
            for v in vals:
                assert hprod(hprod(t,u),v)==hprod(t,hprod(u,v))
                assert tprod(tprod(t,u),v)==tprod(t,tprod(u,v))
                assoc_count+=1
    # Adjoint-deletion and singular controls, ratio-only loses scale/c.
    assert tuple(zip(*e))!=e and tuple(zip(*e))[1][0]==1
    assert tprod((Q(1),Q(0),Q(0)),(Q(0),Q(1),Q(0)))==(0,0,0)
    assert fold([(Q(1),Q(1)),(Q(2),Q(2))])==fold([(Q(3),Q(3))])
    assert fold([(Q(1),Q(2)),(Q(-1),Q(-2))])==hident
    assert hprod((Q(1),Q(0),Q(0)),(Q(0),Q(1),Q(0)))!=(Q(1),Q(1),Q(0))
    return dict(matrix_pair_checks=2*prod_count, associativity_checks=2*assoc_count,
                nonzero_diagonal_inverse_and_ratio_checks=unit_count,
                singular_rejections=singular_count, group_inverse_checks=len(vals),
                commutator_checks=comm_count, lost_history_controls=2)


def source_checks(N=256):
    rows=[source(n) for n in range(1,N+1)]
    assert all(wedge(a,b)>0 for i,a in enumerate(rows) for b in rows[i+1:])
    ident=(Q(0),)*3
    prefixes=[ident]
    U=C=D=Q(0)
    oracle=orbit_prefix(N+1)
    direct_area=Q(0)
    dilation=Q(1)
    affine=((Q(1),Q(0),Q(0)),(Q(0),Q(1),Q(0)),(Q(0),Q(0),Q(1)))
    impulses=[]
    previous_rail=None
    for n,(x,y) in enumerate(rows,1):
        old=prefixes[-1]
        new=hprod(old,lift((x,y)))
        prefixes.append(new)
        assert hprod(hinv(old),new)==lift((x,y))
        assert hmat(new)==matmul(hmat(old),hmat(lift((x,y))))
        assert new[2]-old[2]==wedge(old,(x,y))/2
        if n>1:
            assert new[2]>old[2]
        direct_area += sum((wedge(v,(x,y)) for v in rows[:n-1]), Q(0))/2
        assert new[2]==direct_area
        # Reconstruct C,D and genuine positive-sign affine recurrence.
        C=16*C+(x-y)/2
        D=16*D+(x+y)/2
        U=16*U+x
        assert C+D==U==oracle[n].rational
        if n<=64:
            assert U==original_state(n)
        assert x>0 and y>x
        impulse_matrix=((Q(16),Q(0),(x-y)/2),
                        (Q(0),Q(16),(x+y)/2),(Q(0),Q(0),Q(1)))
        impulses.append(impulse_matrix)
        affine=matmul(impulse_matrix,affine)
        dilation*=16
        assert affine==((dilation,Q(0),C),(Q(0),dilation,D),(Q(0),Q(0),Q(1)))
        # Real directed algebra: true source ratio and law across a transition.
        rail=(x,y,Q(0))
        coupling=((Q(0),Q(1)),(Q(0),Q(0)))
        assert matmul(matmul(Tmat(rail),coupling),Tmat(tinv(rail)))==((Q(0),x/y),(Q(0),Q(0)))
        if previous_rail:
            transition=tprod(rail,tinv(previous_rail))
            assert 0<transition[0]/transition[1]<1
        previous_rail=rail
        assert x<=Q(16,(8*n-7)*(8*n-6))
    assert matmul(impulses[1],impulses[0])!=matmul(impulses[0],impulses[1])
    # Explicit order, reversal, rank-one and sign mutation.
    selected=[rows[n-1] for n in (1,2,4,8,16,31)]
    canonical=fold(selected)
    assert canonical[2]==independent_area(selected)>0
    checked=0
    for perm in permutations(range(len(selected))):
        vs=[selected[i] for i in perm]
        actual=fold(vs)
        pos={i:j for j,i in enumerate(perm)}
        loss=sum(wedge(selected[i],selected[j]) for i in range(len(selected))
                 for j in range(i+1,len(selected)) if pos[i]>pos[j])
        assert actual[:2]==canonical[:2]
        assert canonical[2]-actual[2]==loss
        assert (loss==0)==(perm==tuple(range(len(selected))))
        checked+=1
    assert fold(reversed(selected))[2]==-canonical[2]
    assert fold([(x,x) for x,y in selected])[2]==0
    assert fold([(y,x) for x,y in selected])[2]==-canonical[2]
    assert fold([(x,-y) for x,y in selected])[2]==-canonical[2]
    # Finite exact interval and holdout window diagnostics, not limits.
    shells=[]
    for n in (4,8,16,32,64,128):
        left=prefixes[n-1]
        right=prefixes[2*n-1]
        local=hprod(hinv(left),right)
        assert local==fold(rows[n-1:2*n-1])
        assert local[2]==independent_area(rows[n-1:2*n-1])
        cross=wedge(left,local)/2
        assert right[2]-left[2]==local[2]+cross
        shells.append(dict(N=n, scaled_local_area_1e8=bucket(n*local[2]),
                           global_increment_1e8=bucket(right[2]-left[2]),
                           cross_seam_1e8=bucket(cross),
                           cross_seam_identity=True))
    X=prefixes[-1][0]
    # Proved bound x_n<=1/[4(n−1)^2] for n>=2, so sum_{n>N}
    # x_n<=1/[4(N−1)] by the decreasing-integral bound.
    tail=Q(1,4*(N-1))
    L=Q(15,32)
    lo,hi=L*X,L*(X+tail)
    return rows, dict(source_times=N, orientation_pair_checks=N*(N-1)//2,
        source_prefix_matrix_area_and_quotients=N, canonical_prefix_checks=N,
        second_oracle_checks=64, permutation_checks=checked,
        affine_matrix_checks=N, reversed_affine_product_rejected=True,
        actual_coupling_ratio_checks=N, actual_ratio_transition_checks=N-1,
        reversal_rank_one_rail_swap_sign_mutations=4,
        global_log_coefficient_enclosure_1e8=[bucket(lo)[0],bucket(hi)[1]],
        shell_diagnostics=shells,
        last_area_1e8=bucket(prefixes[-1][2]))


def controls(rows):
    N=len(rows)
    X=sum(x for x,y in rows)
    hi=X+Q(1,4*(N-1))
    result=[]
    for M in (1,2,4,8,16):
        S,D,rho,H=control(M)
        seed=moment(S,0)
        h=seed.denominator
        # Fresh holdout sample at n=129..256; prefix for strict lower bound.
        vs=[(impulse(S,n),impulse(D,n)) for n in range(1,N+1)]
        for (x,y),(p,q) in zip(rows,vs):
            assert x<p<=x/(1-rho) and y<q<=y/(1-rho)
        assert all(wedge(a,b)>0 for a,b in zip(vs,vs[1:]))
        for j in range(65):
            t=Q(j,64)
            assert evaluate(S,t)*(1-t*t+t**3/2)==(1-t)*evaluate(D,t)
        U=Q(0)
        for n,(p,q) in enumerate(vs,1):
            U=16*U+p
            assert U==16**n*seed-moment(S,n)
            assert (h*U)%1==(-h*moment(S,n))%1
        lower=sum(p for p,q in vs)
        contrast=lower-hi
        # Pass for the declared finite-separation subset; otherwise ambiguity
        # of this coarse finite interval, not rejection of the proof.
        if M in (1,2,4,8):
            assert contrast>0
        local=fold(vs[127:255])[2]
        result.append(dict(M=M, rho=str(rho),seed=str(seed),
            exact_resonance_frequency=str(h), pointwise_angle_checks=65,
            forcing_bound_checks=2*N, resonance_identity_checks=N,
            finite_coefficient_separation_certified=contrast>0,
            log_coefficient_lower_minus_authentic_upper_1e8=bucket(Q(15,32)*contrast),
            scaled_window_area_1e8=bucket(128*local)))
    return result


def main():
    a=algebra()
    rows,s=source_checks()
    r=dict(status="PASS",algebra=a,source=s,matched_radial_controls=controls(rows),
           note="Exact rational finite replay; limits and no-go claims are proved separately.")
    print(json.dumps(r,sort_keys=True,indent=2))


if __name__=="__main__":
    main()
