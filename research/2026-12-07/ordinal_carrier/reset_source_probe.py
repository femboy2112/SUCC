"""Exact endpoint resets on a refined grid for the zero-seeded BBP return."""
import json
from collections import Counter, deque

from clock_depth_probe import TAPS, envelope, largest_power

LAG, STRIDE, WIDTH, MESH = 16, 4, 127, 256
# Illustrative finite low-mantissa and fresh-denominator exponents.
PARAMETERS = {5:(2,4), 37:(1,2), 73:(1,2)}


def run(shell):
    end = 2*shell + LAG - 1
    common = envelope(8*end)
    native = {p:largest_power(p,8*end) for p in PARAMETERS}
    primary_unit = {p:pow(common//q,-1,q) for p,q in native.items()}
    original_cut = {p:largest_power(p,8*shell)//p**(ell-1)
                    for p,(ell,_) in PARAMETERS.items()}
    cuts = []
    history = deque(maxlen=LAG+1)
    total = 0
    prim = dict.fromkeys(PARAMETERS,0)
    other = prim.copy()
    old = prim.copy()
    fresh = prim.copy()
    source_at_cut = prim.copy()
    stats = {p:Counter() for p in PARAMETERS}
    carries = {p:Counter() for p in PARAMETERS}
    last_shell_cut = shell
    starts_at_cut = Counter()
    for n in range(1,end+1):
        scaled_force = 0
        addition = dict.fromkeys(PARAMETERS,0)
        other_force = addition.copy()
        for j,w in TAPS:
            address = 8*(n-1)+j
            scaled_force += w*(common//address)
            for p,q in native.items():
                unit,part = address,1
                while unit%p == 0:
                    unit //= p
                    part *= p
                if part>1:
                    addition[p] += w*pow(unit,-1,part)*(q//part)
                if unit>1:
                    other_force[p] += w*pow(part,-1,unit)*(common//unit)
        total = (16*total + scaled_force)%common
        if n>=shell:
            marked = n in (shell,2*shell) or (n-shell)%WIDTH==0
            for p,(_,j) in PARAMETERS.items():
                marked |= (8*n)//(p**j)!=(8*(n-1))//(p**j)
                marked |= (8*n)//original_cut[p]!=(8*(n-1))//original_cut[p]
                marked |= largest_power(p,8*n)!=largest_power(p,8*(n-1))
            if marked:
                cuts.append(n)
                if n<2*shell:
                    last_shell_cut = n
        for p,q in native.items():
            prim[p] = (16*prim[p]+addition[p])%q
            other[p] = (16*other[p]+other_force[p])%common
            if n<shell:
                continue
            assert (total*primary_unit[p])%q == prim[p]
            assert (other[p]+prim[p]*(common//q))%common == total
            if marked:
                old[p],fresh[p],source_at_cut[p] = prim[p],0,prim[p]
            else:
                old[p] = 16*old[p]%q
                fresh[p] = (16*fresh[p]+addition[p])%q
            age = n-cuts[-1]
            assert 0<=age<WIDTH and old[p] == pow(16,age,q)*source_at_cut[p]%q
            assert (old[p]+fresh[p])%q==prim[p]
            assert fresh[p]*p**(PARAMETERS[p][1]-1)%q==0
        if n<shell:
            continue
        history.append((n,cuts[-1],total,old.copy(),fresh.copy(),other.copy()))
        if len(history)<=LAG:
            continue
        start,t,prior,previous_old,previous_fresh,previous_other = history[0]
        if start%STRIDE or start>=2*shell:
            continue
        raw = (total-prior)%common
        raw_bin = MESH*raw//common
        same = t==cuts[-1]
        starts_at_cut[t] += 1
        for p,q in native.items():
            a = (old[p]-previous_old[p])%q
            f = (fresh[p]-previous_fresh[p])%q
            c = (other[p]-previous_other[p])%common
            true_primary_return = raw*primary_unit[p]%q
            assert (a+f)%q==true_primary_return
            assert (a*(common//q)+f*(common//q)+c)%common==raw
            assert f*p**(PARAMETERS[p][1]-1)%q==0
            naive = (pow(16,LAG,q)-1)*previous_old[p]%q
            if same:
                assert naive==a
            carry=(raw_bin-MESH*a//q-MESH*f//q-MESH*c//common)%MESH
            assert carry in (0,1,2)
            carries[p][carry]+=1
            s=stats[p]
            s["starts"]+=1
            s["same_reset"]+=same
            s["cross_reset"]+=not same
            s["cross_reset_single_origin_wrong"]+=not same and naive!=a
            s["zero_old_mutant_wrong"]+=a!=0
            s["drop_fresh_mutant_wrong"]+=f!=0
            s["drop_other_mutant_wrong"]+=c!=0
    # Count membership in the last in-shell interval independently of the rolling checks.
    active_count = len(range(shell+(-shell)%STRIDE,2*shell,STRIDE))
    last_starts = list(range(last_shell_cut+(-last_shell_cut)%STRIDE,2*shell,STRIDE))
    assert starts_at_cut[last_shell_cut] == len(last_starts)
    assert sum(starts_at_cut.values())==active_count
    for p,s in stats.items():
        assert s["starts"]==active_count
        assert s["zero_old_mutant_wrong"] and s["drop_fresh_mutant_wrong"]
        assert s["cross_reset_single_origin_wrong"] and s["same_reset"]
        assert set(carries[p])=={0,1,2}
        s["last_in_shell_cut_starts"] = len(last_starts)
    return dict(shell=shell,physical_starts=active_count,refined_cut_count=len(cuts),
                first_cut=cuts[0],last_in_shell_cut=last_shell_cut,last_processed_cut=cuts[-1],
                last_eligible_start=2*shell-1-(2*shell-1)%STRIDE,
                primes={str(p):dict(stats[p],three_bin_carry=dict(sorted(carries[p].items())))
                        for p in PARAMETERS})


if __name__=="__main__":
    print(json.dumps(dict(stride=STRIDE,lag=LAG,width=WIDTH,mesh=MESH,
                          low_and_fresh_exponents=PARAMETERS,
                          shells=[run(b) for b in (2039,4099)]),indent=2))
