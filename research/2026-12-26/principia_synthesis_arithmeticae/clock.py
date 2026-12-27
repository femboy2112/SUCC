"""One positive minimum-clock candidate per inverse depth. See CLOCK.md."""
from functools import lru_cache
from fractions import Fraction as F
from pathlib import Path
import importlib.util
import json

spec = importlib.util.spec_from_file_location(
    "clock_merge",Path(__file__).resolve().parent.parent/"principia_mergeris_causalis/merger.py")
M = importlib.util.module_from_spec(spec)
spec.loader.exec_module(M)
FLOOR = 1 << 70


@lru_cache(maxsize=200000)
def _winner(residue, n, budget):
    """Fixed target mod 3^n. Minimize A, then maximize C."""
    if not n:
        return 0,0,()
    if not residue%3 or budget<n:
        return None
    first = 1 if residue%3 == 2 else 2
    h = 3**(n-1)
    best = None
    for v in range(first,budget-n+2,2):
        if best is not None and v+n-1 > best[0]:
            break
        r = (((residue << v)-1)//3) % h
        cap = min(budget,best[0] if best else budget)-v
        earlier = _winner(r,n-1,min(cap,max(0,4*(n-1)-2)))
        if earlier is not None:
            a,c,w = earlier
            row = (a+v,3*c+(1<<a),w+(v,))
            if best is None or (row[0],-row[1]) < (best[0],-best[1]):
                best = row
    return best


def candidate(y,n):
    M._odd(y)
    M._natural(n)
    if n and not y%3:
        return None
    h = 3**n
    for budget in range(n,max(0,4*n-2)+1):
        best = _winner(y%h,n,budget)
        if best is not None:
            break
    else:
        raise ArithmeticError("constructive inverse cap exhausted")
    a,c,w = best
    z,rem = divmod((y<<a)-c,h)
    assert not rem and M.replay(z,w)==y and M.mark(w)[:3]==(1<<a,h,c)
    return dict(depth=n,A=a,C=c,H=h,P=1<<a,source=z,word=w)


def decide(x,y,N):
    """Decide existence, not minimum magnitude. Use II below the theorem floor."""
    M._odd(x)
    M._odd(y)
    M._natural(N)
    if x<FLOOR:
        return M.inverse_search(x,y,N)
    for n in range(N+1):
        row = candidate(y,n)
        if row and row["source"] < x:
            return row["source"],row["word"]
    return None


def report():
    y = 251
    w = ()
    for _ in range(22):
        y,v = M.step(y)
        w += (v,)
    assert y==1 and sum(w)==43
    winner = candidate(1,22)
    assert winner["A"]<=43 and winner["source"]>1
    assert M.replay(1,(2,)*22)==1
    # Disjoint high positive lifts, with a mix of clocks and lags.
    cases = []
    for k in (71,83,103,137):
        for c in (1,5,7,13,37):
            x = (c<<k)-1
            for y in (x+2,(3*x+1)//2,2*x-1,3*x+2):
                for n in (2,5,9,12):
                    a,b = decide(x,y,n), M.inverse_search(x,y,n)
                    assert bool(a)==bool(b)
                    if a:
                        assert a[0]<x and len(a[1])<=n and M.replay(*a)==y
                    cases.append(bool(a))
    return dict(count=len(cases),wins=sum(cases),fixed_depth_loser=winner,
                true_minimum=1,root_clock=44,boundary_word=w)


if __name__=="__main__":
    print(json.dumps(report(),indent=2,sort_keys=True))
