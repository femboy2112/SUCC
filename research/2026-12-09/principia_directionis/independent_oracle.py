"""Independent Fraction replay and count-ratio checks of directional rail bounds.

Exact arithmetic assertions do not use pi digits. Entropy and complex sums
below use floating logarithms/trigonometry, only as finite diagnostics.
"""
from collections import Counter
from fractions import Fraction as Q
from math import gcd, lcm, log, pi, sqrt
import cmath
import json

B_VALUES = (16, 32, 64, 127, 256)
b = 16


def forcing(n):
    return 60*Q(1, 8*n-7)-30*Q(1, 8*n-4)-15*Q(1, 8*n-3)-15*Q(1, 8*n-2)


def e(x):
    return cmath.exp(2j*pi*float(x % 1))


def digits(x, m):
    return tuple((x//b**i) % b for i in range(m))


def pack(a):
    return sum(x*b**j for j, x in enumerate(a))


def entropy(xs):
    c = Counter(xs)
    n = sum(c.values())
    return sum((k/n)*log(n/k) for k in c.values()) if n else 0.0


def cond_entropy(rows, outcome, context):
    return entropy((context(r), outcome(r)) for r in rows)-entropy(context(r) for r in rows)


def check_directed(rows, length, width, reverse, phases, B, counters):
    # Rows store actual digits in increasing t. Partition into blocks and
    # choose reverse-native (low-to-high) or native-forward (high-to-low).
    # The second choice pays an incoming carry for every block.
    if not rows:
        return None
    K = length//width
    ordering = tuple(range(K)) if reverse else tuple(reversed(range(K)))
    records = []
    for t, a, f, z, c in rows:
        aa = tuple(pack(a[k*width:(k+1)*width]) for k in ordering)
        ff = tuple(pack(f[k*width:(k+1)*width]) for k in ordering)
        zz = tuple(pack(z[k*width:(k+1)*width]) for k in ordering)
        cc = (c[0],) if reverse else tuple(c[k*width] for k in ordering)
        records.append((t, aa, ff, zz, cc, a, f, z, c))
    # Conditional clock label: keep a small fixed residue, never full t.
    def L(r):
        return r[0] % 3

    def C(r):
        return L(r), r[4]

    # Direct likelihood-ratio evaluation of KL(p || q_strict), independent
    # of the entropy-difference implementation in the BigInt replay.
    n = len(records)
    directional = 0.0
    for i in range(K):
        def past(r):
            return C(r), r[1][:i], r[2][:i]
        def full(r):
            return C(r), r[1], r[2][:i]
        pc, fc = Counter(past(r) for r in records), Counter(full(r) for r in records)
        pcf = Counter((past(r), r[2][i]) for r in records)
        fcf = Counter((full(r), r[2][i]) for r in records)
        for r in records:
            numerator = fcf[full(r), r[2][i]]*pc[past(r)]
            denominator = fc[full(r)]*pcf[past(r), r[2][i]]
            assert numerator > 0 and denominator > 0
            directional += log(numerator/denominator)/n
        counters['kl_blocks'] += 1
    h_a = cond_entropy(records, lambda r:r[1], C)
    h_z = cond_entropy(records, lambda r:r[3], L)
    h_raw = cond_entropy(records, lambda r:r[1], L)
    assert h_raw-h_z <= h_raw-h_a+directional+1e-9
    counters['entropy'] += 1
    # Disclose a future-sensitive memory and verify its information cost.
    # The memory can reduce conditional directional KL but cannot lower the
    # paid total. Check both a primary and a complementary memory choice.
    for memory in (lambda r:r[1][-1], lambda r:r[2][-1]):
        def CM(r):
            return C(r), memory(r)
        hm = h_a-cond_entropy(records, lambda r:r[1], CM)
        dm = 0.0
        extra = 0.0
        for i in range(K):
            def past_a(r):
                return C(r), r[1][:i]
            def through_f(r):
                return past_a(r), r[2][:i+1]
            dm += cond_entropy(records, lambda r:r[1][i], lambda r:(CM(r),r[1][:i]))
            dm -= cond_entropy(records, lambda r:r[1][i], lambda r:(CM(r),r[1][:i],r[2][:i+1]))
            extra += cond_entropy(records, lambda r:r[1][i], through_f)
            extra -= cond_entropy(records, lambda r:r[1][i], lambda r:(through_f(r),memory(r)))
        assert abs(hm+dm-directional-extra)<1e-8 and extra>=-1e-8
        counters['memory_ledger'] += 1

    # Each conditional digit cost is KL to uniform. Sum it directly from
    # likelihood ratios. The signed phase factor uses only known lower digits.
    total_kl = 0.0
    means = {h:0j for h in (1, 3, 17)}
    errors = {h:0.0 for h in means}
    cond_powers = {h:0.0 for h in means}
    for i, k in enumerate(ordering):
        for j in range(width):
            j0 = k*width+j
            start = 0 if reverse else k*width
            depth = j0-start+1
            def context(r):
                # Include complete complement block but only earlier primary
                # digits within that block. Carries and labels are paid.
                return C(r), r[1][:i], r[2][:i+1], r[5][k*width:j0]
            cs = Counter(context(r) for r in records)
            ds = Counter((context(r), r[5][j0]) for r in records)
            weights = {}
            for r in records:
                t, _, _, _, _, a, f, z, c = r
                key = context(r)
                # Lower observed word is known at this context; reconstruct
                # exactly and verify a common phase factor for all its rows.
                prior = Q(pack(z[start:j0]), b**(depth-1))
                phase_weight = (Q(f[j0]+c[j0], b)+prior/b) % 1
                if key in weights:
                    assert weights[key] == phase_weight
                else:
                    weights[key] = phase_weight
                truncated = Q(pack(z[start:j0+1]), b**depth)
                assert (truncated-phase_weight-Q(a[j0], b)) % 1 == 0
                t0 = t-length+j0+1
                residual = phases[t0]-truncated
                assert residual == phases[t0-depth]/b**depth
                assert 0 <= residual < Q(1, b**depth)
                counters['phase_vertices'] += 1
                total_kl += log(b*ds[key, a[j0]]/cs[key])/n
                for h in means:
                    means[h] += e(h*truncated)/(n*length)
                    errors[h] += 2*pi*abs(h)*float(residual)/(n*length)
            for h in means:
                terms = {}
                for (key, a0), v in ds.items():
                    terms[key] = terms.get(key, 0j)+v*e(Q(h*a0,b))/cs[key]
                cond_powers[h] += sum(cs[key]/n*abs(v)**2 for key,v in terms.items())
            counters['digit_kl'] += 1
    assert abs(total_kl-(length*log(b)-h_a+directional)) < 1e-8
    assert total_kl >= -1e-9
    counters['kl_identity'] += 1
    # Every shifted sample lies inside [1,B], so its TV cost is precisely
    # the missing fraction (including discarded prefix). No extra shift loss.
    discarded = 1-len(rows)/B
    scale = length if reverse else width
    out = {}
    for h in means:
        raw_mean = sum(e(h*x) for x in phases[1:])/B
        # Exact formula is for raw grouped proxy Z; analytic completion
        # uses separately proved terminal-tail transport.
        bound = sqrt(max(0, 2*total_kl/length))+2*pi*abs(h)/((b-1)*scale)+2*discarded
        assert abs(raw_mean) <= bound+1e-9
        assert abs(means[h]) <= sqrt(max(0,cond_powers[h]/length))+1e-9
        assert cond_powers[h] <= 2*total_kl+1e-8
        assert abs(raw_mean-means[h]) <= errors[h]+2*discarded+1e-9
        counters['signed_bound'] += 1
        out[str(h)] = {'mean':abs(raw_mean), 'bound':bound, 'conditional_power':cond_powers[h]/length}
    return {'rows':len(rows), 'length':length, 'width':width, 'reverse':reverse,
            'directional':directional, 'digit_kl':total_kl, 'H_A_given_carry':h_a,
            'H_Z':h_z, 'signed':out}


def main():
    counters = dict(source=0, split=0, alias=0, exact_phase=0, digit_vertex=0,
                    phase_vertices=0, kl_blocks=0, entropy=0, digit_kl=0,
                    kl_identity=0, signed_bound=0, memory_ledger=0)
    R = Q(0)
    D = 1
    states = [R]
    envelopes = [D]
    for n in range(1, 2*max(B_VALUES)+2):
        g = forcing(n)
        D = lcm(D,g.denominator)
        R = b*R+g
        states.append(R)
        envelopes.append(D)
        counters['source'] += 1
    reports = []
    for B in B_VALUES:
        N = 2*B+1
        R = states[N]
        q = R.denominator
        a = R.numerator
        Q0 = 1
        tmp = q
        for p in (3,5):
            while tmp%p == 0:
                Q0 *= p
                tmp //= p
        E = q//Q0
        K = b**N
        S = b**B
        c = a*pow(E,-1,Q0)%Q0
        u = a*pow(Q0,-1,E)%E
        v = a*pow(q,-1,K)%K
        z = (a-c*E-u*Q0)//q
        assert R == z+Q(c,Q0)+Q(u,E)
        w = (z+c*pow(Q0,-1,S))%S
        assert w == (v-u*pow(E,-1,S))%S
        counters['split'] += 1
        w0 = c*pow(Q0,-1,S)%S
        u2 = E*(v-w0)%S
        while u2<E and gcd(u2,E)!=1:
            u2 += S
        assert u2<E
        ar = (c*E+u2*Q0)%q
        a2 = ar+q*((v-ar*pow(q,-1,K))%K)
        R2 = Q(a2,q)
        z2 = (a2-c*E-u2*Q0)//q
        assert R2.denominator==q and R2 != R
        assert (a2-a)%K==0 and a2*pow(E,-1,Q0)%Q0==c and z2%S==0
        counters['alias'] += 1
        shell = {'B':B,'Q':Q0,'cases':[]}
        for tag, R0, u0, z0, wv in (('actual',R,u,z,w),('lock',R2,u2,z2,w0)):
            P = [Q(c,Q0)]
            F = [Q(0)]
            Z = [Q(c,Q0)]
            carries = [0]
            aa=[]; ff=[]; zz=[]
            for t in range(1,B+1):
                d = b**t
                P.append(Q(c*pow(d,-1,Q0)%Q0,Q0))
                F.append(Q(wv%d,d))
                Z.append((P[-1]+F[-1])%1)
                assert (R0/d-Z[-1]-Q(u0,E*d))%1==0
                assert Z[-1]==(Q(z0,1)+Q(c,Q0))%d/d
                counters['exact_phase'] += 1
                carries.append(int(P[-1]+F[-1]))
                da=b*P[-1]-P[-2]; df=b*F[-1]-F[-2]; dz=b*Z[-1]-Z[-2]
                assert all(x.denominator==1 and 0<=x<b for x in (da,df,dz))
                assert da+df+carries[-2]==dz+b*carries[-1]
                if tag=='lock':
                    assert dz==0
                aa.append(int(da));ff.append(int(df));zz.append(int(dz))
                counters['digit_vertex'] += 1
            for length in (2,4):
                rows = [(t, tuple(aa[t-length:t]), tuple(ff[t-length:t]),
                         tuple(zz[t-length:t]), tuple(carries[t-length:t+1]))
                        for t in range(length,B+1)]
                free = [r for r in rows if envelopes[N-r[0]]==envelopes[N-r[0]+length]]
                for label, data in (('all',rows),('birthfree',free)):
                    for width, reverse in ((1,True),(2,False)):
                        v0=check_directed(data,length,width,reverse,Z,B,counters)
                        if v0 is not None:
                            shell['cases'].append({'tag':tag,'subset':label,**v0})
        reports.append(shell)
    return {'counts':counters,'shells':reports,
            'scope':'Exact rational source/phase/retained-carry and conditional character-factor checks; direct count likelihood ratios and trigonometric bounds are floating diagnostics.'}


if __name__=='__main__':
    print(json.dumps(main(),sort_keys=True))
