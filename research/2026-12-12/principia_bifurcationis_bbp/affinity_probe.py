"""High precision smoke checks of paired kernel affinity, not interval certificates."""
import json
import mpmath as mp


def main():
    mp.mp.dps = 55
    rows = []
    for m in (4, 16, 64, 256, 1024, 4096, 16384, 65536):
        # x=m(1-chart coordinate). All three integrals are evaluated
        # with exponentially decaying weights on the endpoint scale.
        M = mp.mpf(m)
        top = min(M, mp.mpf(300))
        cuts = sorted(set([mp.mpf(0), top] + [mp.mpf(k) for k in (1, 4, 16, 64, 128) if k < top]))
        def P(t): return t/(4*(2-t*t))
        def Q(s): return (1-s)/(4*(1+(1-s)**2))
        p = mp.quad(lambda x: (1-x/M)**m*P(1-x/M), cuts)/M
        q = mp.quad(lambda x: (1-x/M)**m*Q(1-x/M), cuts)/M
        # Common transported measure in y=1-s, t=sqrt(1-y*y).
        # In x=m*y the product of the two depth weights is exact.
        def cross(x):
            y = x/M
            return (1-y*y)**(M/4)*(1-y)**(M/2)*y/(4*(1+y*y))
        I = mp.quad(cross, cuts)/M
        affinity = I/mp.sqrt(p*q)
        fidelity = affinity**2
        error = fidelity/(2*(1+mp.sqrt(1-fidelity)))
        assert 0 < affinity <= 1 and 0 < error <= mp.mpf('.5')
        # Independent angular-coordinate comparison for the small depths.
        if m <= 64:
            L = mp.pi/2
            B = mp.quad(lambda a: (mp.sin(a)*(1-mp.cos(a)))**(M/2)*mp.sin(a)*mp.cos(a)/(4*(1+mp.cos(a)**2)), [0, L/2, L])
            assert abs(B-I) < mp.mpf('1e-48')
        rows.append(dict(m=m, affinity=mp.nstr(affinity, 16), scaled_affinity=mp.nstr(mp.sqrt(M)*affinity/4, 16), squared_overlap=mp.nstr(fidelity, 16), equal_prior_error=mp.nstr(error, 16), scaled_error=mp.nstr(M*error/4, 16)))
    print(json.dumps(dict(scope='55-digit quadrature smoke checks; large-m integrals truncated at x=300; no interval certification', rows=rows), indent=2))


if __name__ == '__main__':
    main()
