"""Finite arithmetic cross-checks for Ascensio V. Python 3.10+.
Run python docs/integration/ascensio_v/probes.py. Optional --native
compares the 1024 census and selected live events with the published modules.
No network or writes. Counts are finite, not estimates of limiting probabilities.
"""
import argparse
from collections import Counter, defaultdict
from math import gcd, isqrt, lcm, prod
from fractions import Fraction
import json
import sys
from pathlib import Path

if not __debug__:
    raise RuntimeError("Run with assertions enabled")


def v(n,p):
    assert n > 0
    k=0
    while n%p==0:
        k+=1
        n//=p
    return k


def bank(X):
    # For these fixtures prove the full selector with elementary log bounds.
    # Since 2/3 < log 2 < 1, order*log p lies between the following bounds.
    ans=[]
    for p in range(X,5*X//4+1):
        if p%8!=1 or any(p%d==0 for d in range(2,isqrt(p)+1)):
            continue
        order,a=1,16%p
        while a!=1:
            order,a=order+1,16*a%p
        b=p.bit_length()
        if (2*order*(b-1))**2>9*p:
            ans.append((p,order))
        else:
            assert (order*b)**2<=p, "log interval too coarse for this fixture"
    assert ans
    return ans


def census(X,seed=0,native=False):
    ports=bank(X)
    low=max((p-1)//8+1 for p,_ in ports)
    high=min((p-1)//2 for p,_ in ports)
    B=X//8
    M=1
    while (16*M)**5<=X**2:
        M*=16
    mode,H=3,1
    while mode*16**H<B**2:
        H+=1
    # One integral rail, including the full winding, with q=1 based taps.
    D=lcm(*range(1,8*(high+H)+1))
    U=[int(seed*D)]
    assert Fraction(U[0],D)==seed
    for q in range(1,high+H+1):
        force=sum(c*(D//(8*q-k)) for c,k in [(4,7),(-2,4),(-1,3),(-1,2)])
        U.append(16*U[-1]+force)
    def label(t):
        return (U[t]%D)*M//D
    def close(d):
        return M*min(d%D,(-d)%D)<=D
    groups=defaultdict(list)
    counts=Counter(pairs=0,echo=0,cheap=0,residual=0,desc_bin=0,desc_arc=0,mode_arc=0)
    rows={}
    for j in range(low,high+1):
        for i in groups[label(j)]:
            counts["pairs"]+=1
            d0=U[j]-U[i]
            d1=U[j+H]-U[i+H]
            E=d1-16**H*d0
            price=D//gcd(D,mode*d0,mode*d1)
            kind="echo" if close(mode*E) else ("cheap" if price<=B**4 else "residual")
            counts[kind]+=1
            rows[i-low,j-low]=kind
            if kind=="residual":
                counts["desc_bin"]+=label(j+H)==label(i+H)
                counts["desc_arc"]+=close(d1)
                counts["mode_arc"]+=close(mode*d1)
                if X==1024 and seed==0 and (i,j)==(157,285):
                    assert (label(i),label(j),label(i+H),label(j+H))==(11,11,2,7)
                    assert not close(mode*d1)
        groups[label(j)].append(j)
    if X == 1024 and seed == 0:
        assert rows[157-low, 285-low] == "residual"
    # Exponentiate the raw log-occupancy inequalities. All comparisons are exact.
    # This check does not replace the log-prime weights of OT-08.
    N=high-low+1
    def exp_sum(sizes,scale):
        return prod((N+scale*c)**c for c in sizes)
    parent=exp_sum([len(g) for g in groups.values()],M)
    refinement=[]
    for Q in (1,3,4,M):
        bins=Counter((label(t),Q*((mode*U[t+H])%D)//D) for t in range(low,high+1))
        joint=exp_sum(bins.values(),M)
        assert joint<=parent<=Q**N*joint
        assert parent<=exp_sum(bins.values(),M*Q)
        refinement.append([Q,len(bins)])
    if native:
        from observational_succ.defect_realization import common_bank_probe
        ref=common_bank_probe(X,mode=mode,D=4)
        assert rows=={(r["i"],r["j"]):r["classification"] for r in ref["pairs"]}
        assert tuple(label(t) for t in range(low,high+1))==ref["raw"]
        assert tuple(label(t+H) for t in range(low,high+1))==ref["desc"]
    return dict(X=X,seed=str(seed),ports=ports,window=[low,high],H=H,M=M,
                tested_Q_and_joint_cells=refinement,**counts)


def scan(limit,native=False):
    counts=Counter()
    checked=0
    witnesses={}
    for seed in range(1,limit+1,2):
        counts["origins"]+=1
        X,k=seed,0
        live=[]
        while X>1 and k<10000:
            H=v(X+1,2)
            U=(X+1)>>H
            g=v(3**H*U-1,2)
            x=X
            for j in range(H):
                a=v(3*x+1,2)
                y=(3*x+1)>>a
                assert a==(1 if j<H-1 else g+1)
                if j<H-1:
                    x=y
            assert y==(3**H*U-1)>>g
            k+=H
            counts["returns"]+=1
            clock=k-1
            paid=False
            # Reconstruct reserve directly from the accelerated odd states.
            if x%3 and y>1:
                eta=1 if x%3==2 else -1
                lam=1 if eta==1 else 2
                d=v(x+eta,3)
                sig=1 if a%2 else -1
                if a>lam and v(a-lam,3)==d and v(y+sig,3)>=d+2:
                    paid=clock>d
                    if x == 293 and y == 55 and seed in (195, 1041):
                        witnesses[seed] = (X, clock, d, paid, Fraction(2**(H+g), 3**H))
                    if paid:
                        live.append(clock)
                        counts["paid"]+=1
                        assert 3*2**(H+g)>=16*3**H
                        assert 16*(y-1)<=3*(X-1)
                        counts["ties"]+=3*2**(H+g)==16*3**H
                        assert 2**(H+g)+2**H>=2*3**H
                    elif 3*2**(H+g)<16*3**H:
                        counts["guard_mutation_violations"]+=1
            if not paid and 2**(H+g)+2**H>=2*3**H:
                counts["other_compensated"]+=1
            X=y
        assert X==1, ("right-censored",seed,k)
        counts["arrows"]+=k
        if native and seed in (3,27,195,871,1041,4017):
            from observational_succ.talisman_primitive_conductance import conductance_trace
            from observational_succ.talisman_mantissa_transport import return_step
            t=conductance_trace(seed,k)
            assert [r["clock"] for r in t["events"]]==live
            x=seed
            pos=0
            while x>1:
                r=return_step(x)
                pos+=v(x+1,2)
                if pos-1 in live:
                    assert r["theta"]>=Fraction(16,3) and r["compensates"]
                x=r["target"]
            assert pos==k
            checked+=1
    if limit >= 1041:
        assert witnesses == {
            195: (195, 1, 1, False, Fraction(32, 9)),
            1041: (293, 2, 1, True, Fraction(16, 3)),
        }
    return dict(counts,native_seeds=checked)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--native", action="store_true",
                        help="also compare the imported draft modules in the current checkout")
    use_native = parser.parse_args().native
    if use_native:
        package = Path.cwd() / "observational_succ"
        for module in ("defect_realization", "talisman_primitive_conductance",
                       "talisman_mantissa_transport"):
            if not (package / (module + ".py")).is_file():
                parser.error(f"missing {module}.py, use --native from the integrated repository root")
        sys.path.insert(0,str(Path.cwd()))
    base=census(1024,native=use_native)
    assert [base[a] for a in ("pairs","echo","cheap","residual","desc_bin","desc_arc","mode_arc")]==[3964,3448,0,516,33,67,66]
    assert base["window"]==[157,516] and len(base["ports"])==9
    result=dict(native=use_native,bbp=[base,census(1177),census(1024,Fraction(1,3))],collatz=scan(65535,use_native))
    assert result["collatz"] == dict(
        origins=32768, arrows=1195565, returns=597887, paid=3089, ties=1790,
        other_compensated=386633, guard_mutation_violations=341,
        native_seeds=6 if use_native else 0)
    keys = ("pairs", "echo", "cheap", "residual", "desc_bin", "desc_arc", "mode_arc")
    assert tuple(result["bbp"][1][a] for a in keys) == (5424, 5111, 0, 313, 26, 49, 45)
    assert tuple(result["bbp"][2][a] for a in keys) == (3984, 3455, 0, 529, 35, 67, 74)
    # Each two-coordinate projection of a parity triple misses a constraint.
    even = {(a, b, a ^ b) for a in (0, 1) for b in (0, 1)}
    odd = {(a, b, 1-c) for a, b, c in even}
    for i in range(3):
        def observe(rows):
            return Counter(row[:i]+row[i+1:] for row in rows)
        assert observe(even) == observe(odd)
    assert even.isdisjoint(odd)
    result["observer"] = {"equal_pair_marginals": 3, "shared_triples": 0}
    # A zero energy on ker q alone does not certify quadratic descent.
    # q(a,b)=b, W(a,b)=2ab+b². Its matrix has leading zero and Schur scalar 1.
    W=lambda a,b:2*a*b+b*b
    assert W(1,0)==0 and W(0,1)==1 and W(-1,1)==-1
    result["weil"] = {"same_report_values": [W(0, 1), W(-1, 1)], "blind_axis": W(1, 0)}
    print(json.dumps(result,indent=2,sort_keys=True))

if __name__=="__main__":
    main()
