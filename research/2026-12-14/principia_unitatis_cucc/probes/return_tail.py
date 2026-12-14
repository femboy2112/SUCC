"""NS-06/07 rational controls. Synthetic kernels test linear identities only."""
from fractions import Fraction as F
import json


def uncentered(q, degree, n):
    """Integrate x**degree where x=exp(-t), then regroup by j."""
    factor = F(1, degree+1)
    direct = factor*(1-q**(n*(degree+1)))
    by_clock = sum(q**j*q**(degree*j) for j in range(n))
    by_clock *= factor*(1-q**(degree+1))
    assert direct == by_clock
    return direct


def intervals(q, n):
    lengths = [(1-q)*q**j for j in range(n)] + [q**n]
    assert sum(lengths) == 1
    return lengths


def endpoint_test(widths, kernel):
    # Direct centered Gram on interval endpoint vectors, then group jumps.
    edges = [F(0)]
    for h in widths:
        edges.append(edges[-1]+h)
    assert edges[-1] == 1

    def form(jumps):
        return sum(p*q*kernel(abs(x-y)) for x, p in jumps for y, q in jumps)

    centered = F(0)
    uncentered = F(0)
    for i, h in enumerate(widths):
        jumps = [(edges[i], 1), (edges[i+1], -1)]
        centered += form(jumps + [(0, -h), (1, h)])
        uncentered += form(jumps)
    changes = [widths[0]] + [v-u for u, v in zip(widths, widths[1:])] + [-widths[-1]]
    share = sum(b*(kernel(x)-kernel(1-x)) for b, x in zip(changes, edges))
    predicted = sum(h*h for h in widths)*(1-kernel(F(1)))-share
    assert (centered-uncentered)/2 == predicted
    return predicted


def regimes():
    count = 0
    for log_l in range(1, 33):
        for k in range(101):
            c = F(k, 2)
            m = min(c, log_l)
            lost = max(0, m-max(log_l-c, 0))
            if 2*c <= log_l:
                explicit = log_l
            elif c < log_l:
                explicit = 2*(log_l-c)
            else:
                explicit = 0
            assert log_l-lost == explicit == min(log_l, 2*max(0, log_l-c))
            count += 1
    return count


def run():
    moments, grams, interior, outer = 0, 0, 0, 0
    for q in (F(1, 5), F(1, 2), F(2, 3), F(3, 4)):
        for n in (4, 6, 9):
            for degree in range(11):
                uncentered(q, degree, n)
                moments += 1
            widths = intervals(q, n)
            for scale in (F(0), F(3, 2), F(10), F(100)):
                endpoint_test(widths, lambda d: 1/(1+(d*scale)**2))
                grams += 1

            def shared(d):
                return F(int(d == 0))

            base = endpoint_test(widths, shared)
            assert base == sum(h*h for h in widths)-widths[0]-widths[-1]
            # Finite partition closes its final cell at 1. Check tail compensation.
            infinite = (1-q)/(1+q)-(1-q)
            assert base-infinite == q**(2*n)*(1-(1-q)/(1+q))-q**n
            wi = widths.copy()
            wi[1], wi[2] = wi[2], wi[1]
            assert endpoint_test(wi, shared) == base
            interior += 1
            wo = widths.copy()
            wo[0], wo[1] = wo[1], wo[0]
            assert endpoint_test(wo, shared)-base == widths[0]-widths[1] > 0
            outer += 1
    return {"clock_moments": moments, "endpoint_gram_checks": grams,
            "interior_aliases": interior, "distinguished_outer_swaps": outer,
            "transition_checks": regimes(),
            "infinite_centering_bracket_at_q_half": str(F(1, 3)-F(1, 2))}


if __name__ == "__main__":
    print(json.dumps(run(), sort_keys=True, indent=2))
