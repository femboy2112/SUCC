"""Exact finite-state calibration and a numerical check of the smooth tilt."""
import itertools
import json
import math
from fractions import Fraction as F

BASE = 16
SYMBOLS = range(BASE)


def stationary(matrix):
    """Solve rho P = rho with normalization, using rational elimination."""
    rows = [[F(matrix[col][row]) - int(row == col) for col in SYMBOLS] + [F(0)]
            for row in range(BASE - 1)]
    rows.append([F(1)] * (BASE + 1))
    for col in SYMBOLS:
        pivot = next(i for i in range(col, BASE) if rows[i][col])
        rows[col], rows[pivot] = rows[pivot], rows[col]
        scale = rows[col][col]
        rows[col] = [v / scale for v in rows[col]]
        for i in SYMBOLS:
            if i != col:
                mult = rows[i][col]
                rows[i] = [v - mult*w for v, w in zip(rows[i],rows[col])]
    return [r[-1] for r in rows]


def phase(j, u):
    return F(j, BASE) + F(2*u+1, 2*BASE**2)


def rational_reverse():
    # Rational square-wave tilt at a transported, predeclared angle.
    rows = []
    for u in SYMBOLS:
        turns = [(3*phase(j,u)-F(1,19)) % 1 for j in SYMBOLS]
        weights = [F(1,2) if F(1,4) < t < F(3,4) else F(2) for t in turns]
        assert weights.count(F(2)) == 8
        rows.append([w/sum(weights) for w in weights])
    return rows


def smooth_check():
    h, theta, lam = 3, 2*math.pi/19, 0.6
    reverse = []
    for u in SYMBOLS:
        ff = [math.cos(2*math.pi*h*float(phase(j,u))-theta) for j in SYMBOLS]
        assert abs(sum(ff)) < 1e-12
        ww = [math.exp(lam*z) for z in ff]
        assert sum(ww)/BASE <= math.cosh(lam)
        reverse.append([w/sum(ww) for w in ww])
    rho = [1/BASE]*BASE
    for _ in range(80):
        rho = [sum(rho[u]*reverse[u][j] for u in SYMBOLS) for j in SYMBOLS]
    success = 0
    for word in [(0,), (0,1,0,2,1,3), (2,4,15,3,2), (0,4,12,15,2,1,7,14)]:
        length = len(word)
        for start in range(length):
            digits = word[start:]+word[:start]
            numerator = sum(d*BASE**(length-1-i) for i,d in enumerate(digits))
            x = F(numerator, BASE**length-1)
            scores, projected = [], []
            for i in range(length):
                j, u = digits[i], digits[(i+1)%length]
                q = rho[u]*reverse[u][j]/rho[j]
                scores.append(math.log(BASE*q))
                projected.append(math.cos(2*math.pi*h*float(x)-theta))
                x = BASE*x % 1
            # Cyclic windows have exactly cancelling endpoints.
            rhs = lam*(sum(projected)/length-math.pi*abs(h)/BASE**2)-math.log(math.cosh(lam))
            assert sum(scores)/length >= rhs-1e-13
            success += 1
    return success


def raw_check():
    def kick(k):
        return sum(F(c,8*k+j) for j,c in zip((1,4,5,6),(4,-2,-1,-1)))
    for n in range(64):
        partial_tail = sum(kick(n+l)/BASE**l for l in range(1,17))
        remaining = F(1,64*BASE**16*(n+17)**2)
        assert 0 < partial_tail <= partial_tail+remaining <= F(1,64*(n+1)**2)
    return 64


def run():
    reverse = rational_reverse()
    rho = stationary(reverse)
    assert sum(rho) == 1 and min(rho)>0
    forward = [[rho[u]*reverse[u][j]/rho[j] for u in SYMBOLS] for j in SYMBOLS]
    assert all(sum(r)==1 for r in forward)
    boundaries = misoriented = 0
    for j,k,u in itertools.product(SYMBOLS, repeat=3):
        lhs = forward[j][k]*forward[k][u]
        rhs = reverse[k][j]*reverse[u][k]
        assert lhs*rho[j] == rhs*rho[u]
        boundaries += int(lhs != rhs)
        misoriented += int(reverse[j][k]*reverse[k][u] != lhs)
    assert boundaries and misoriented
    cyclic = 0
    for word in [(0,), (0,1,3,0), tuple(SYMBOLS), (13, 0, 15, 2)]:
        pairs = zip(word,word[1:]+word[:1])
        qplus = qminus = 1
        for j,u in pairs:
            qplus *= BASE*forward[j][u]
            qminus *= BASE*reverse[u][j]
        assert qplus == qminus
        if word==(0,):
            assert qplus > 1
        cyclic += 1
    mixture_controls = 0
    for w in itertools.product((0,1,15),repeat=4):
        likelihoods = []
        for a in (F(1,3),F(3,5)):
            likelihoods.append(math.prod((1-a)/BASE + a*(j==0) for j in w))
        mixed = sum(likelihoods)/2
        assert all(mixed >= z/2 for z in likelihoods)
        mixture_controls += 1
    return {"exact_open_window_bridges":BASE**3, "nontrivial_endpoint_terms":boundaries,
            "wrong_time_direction_detected":misoriented, "cyclic_bridges":cyclic,
            "one_bit_mixture_guarantees":mixture_controls,
            "smooth_cyclic_score_bounds_float":smooth_check(), "exact_raw_tail_enclosures":raw_check()}


if __name__ == "__main__":
    print(json.dumps(run(),indent=2))
