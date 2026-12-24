"""Exact recurrent BBP pole-clock skew product; no digit samples or floats."""
from fractions import Fraction as Q
from math import gcd, lcm
from pathlib import Path
from functools import lru_cache
import importlib.util
import json

_path = Path(__file__).resolve().parents[2] / "2026-12-21/principia_frontis/probe.py"
_spec = importlib.util.spec_from_file_location("pole_front", _path)
front = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(front)

LANES = ((Q(4), 8, 7), (Q(-1, 2), 2, 1),
         (Q(-1), 8, 3), (Q(-1, 2), 4, 1))


def lane_pulse(p, s, n, lane):
    """Read the exact-depth hit and reciprocal unit from n mod p**(2*s)."""
    a, k, b = lane
    q = p**s
    delta = k*n-b
    if delta % q or delta//q % p == 0:
        return 0
    return front.mod(a/16, q)*pow(delta//q, -1, q) % q


def pulse(p, s, n):
    return sum(lane_pulse(p, s, n, lane) for lane in LANES) % (p**s)


def torsion_read(p, s, n, lane):
    """Independent cyclic coordinate of [k](n P_Q)-[b]P_Q in E[Q].

    First output is the projected lower clock; second is the fibre unit
    when present. None means this is not an exact-depth hit.
    """
    _, k, b = lane
    q = p**s
    Qq = q*q
    point = (k*(n % Qq)-b) % Qq
    unit = point//q if point % q == 0 and gcd(point, Qq) == q else None
    return point % q, unit


def monodromy(p, s, n=0):
    q = p**s
    c = 0
    for j in range(n+1, n+q*q+1):
        c = (16*c+pulse(p,s,j)) % q
    return pow(16,q*q,q), c


def return_period(p,s):
    return front.order16(p)*p**(2*s)


@lru_cache(maxsize=None)
def table(p,s):
    q = p**s
    x = 0
    values = []
    for n in range(1,return_period(p,s)+1):
        values.append(x)
        x = (16*x+pulse(p,s,n)) % q
    assert x == 0
    return tuple(values)


def state(p,s,n):
    T = table(p,s)
    return T[n % len(T)]


def shell_stream(N):
    """Factor the actual lanes and accumulate all exact-depth histories."""
    xs = {}
    yield {}
    for n in range(1,N+1):
        xs = {ps: (16*x) % ps[0]**ps[1] for ps,x in xs.items()}
        for a,k,b in LANES:
            d = k*n-b
            for p,s in front.factor(d).items():
                q = p**s
                v = front.mod(a/16, q)*pow(d//q,-1,q) % q
                xs[p,s] = (xs.get((p,s),0)+v) % q
        yield dict(xs)


def phase(xs):
    return sum((Q(x,p**s) for (p,s),x in xs.items()),Q()) % 1


def old_phase(bank,n):
    return sum((Q(state(p,s,n),p**s) for p,s in bank),Q()) % 1


def bank_period(bank):
    return lcm(16,*(return_period(p,s) for p,s in bank))


def compensate(bank, depth, start=None):
    """All parity fibres; choose translations by old history ONLY."""
    bank = tuple(bank)
    if depth % 2 or depth <= max((s for p,s in bank if p == 3),default=0):
        raise ValueError("need fresh even ternary depth")
    q = 3**depth
    M = bank_period(bank)
    K = ((front.birth(q)+M-1)//M)*M if start is None else start
    if K < front.birth(q) or K % M:
        raise ValueError("invalid start")
    edges = []
    L = None
    mesh = None
    for a in range(0,M,2):
        A,B,steps = front.prime_bank((q,),M,K,a)
        delta = old_phase(bank,a+1)-old_phase(bank,a)
        shifts,pairs = front.joint_translation((q,),A,B,steps,[-delta])
        defect = (delta+Q(shifts[0],q)) % 1
        assert front.dist(defect) <= Q(steps[0],2*q)
        L = len(A)
        mesh = Q(steps[0],q)
        edges.extend((n,m,defect) for n,m in pairs)
    return (K,K+M*L),mesh,edges


def diagnostic():
    rows = []
    for p,s in ((3,1),(3,2),(3,3),(5,1),(5,2),(7,1),(7,2),(11,1),(13,1),(17,1)):
        q = p**s
        A,C = monodromy(p,s)
        rows.append(dict(p=p,s=s,q=q,A=A,C=C,return_period=len(table(p,s))))
    native,_ = front.native(240)
    for n,xs in enumerate(shell_stream(240)):
        assert phase(xs)==((native[n]-front.z(n))/16)%1
    windows=[]
    for depth in (4,6,8):
        w,mesh,edges=compensate(((3,1),),depth)
        windows.append(dict(bank=[[3,1]],q=3**depth,window=w,edges=len(edges),
                            mesh=str(mesh),max_defect=str(max(front.dist(e) for _,_,e in edges))))
    return dict(monodromy=rows,exact_source_rows=241,windows=windows)


if __name__ == "__main__":
    print(json.dumps(diagnostic(),indent=2,sort_keys=True))
