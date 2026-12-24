"""Exact prime-front compiler and conditional seam diagnostics.

All phases are Fraction or integer residues. No pi digit table, floating
Weyl proxy, independence hypothesis, or claim of asymptotic cancellation.
"""
from fractions import Fraction as Q
from math import gcd, lcm, prod
from collections import Counter
from itertools import product
from hashlib import sha256
import json

B = 16


def force(n):
    return Q(4, 8*n-7)-Q(2, 8*n-4)-Q(1, 8*n-3)-Q(1, 8*n-2)


def factor(n):
    out = {}
    p = 2
    while p*p <= n:
        while n % p == 0:
            out[p] = out.get(p, 0)+1
            n //= p
        p = 3 if p == 2 else p+2
    if n > 1:
        out[n] = out.get(n, 0)+1
    return out


def birth(q):
    """First clock at which a pole is a multiple of odd prime power q."""
    if q < 3 or q % 2 == 0:
        raise ValueError(q)
    return ((q+7)//8 if q % 8 == 1 else
            (q+3)//8 if q % 8 == 5 else (q+1)//4)


def second_hit(q):
    return ((q+1)//2 if q % 8 in (1, 5) else
            (3*q+7)//8 if q % 8 == 3 else (3*q+3)//8)


def birth_unit(q):
    return Q(4) if q % 8 == 1 else Q(-1) if q % 8 == 5 else Q(-1, 2)


def mod(x, q):
    x = Q(x)
    return x.numerator * pow(x.denominator, -1, q) % q


def z(n):
    return (2*(n % 2)-n) % B


def primary(x, q):
    """p-primary phase with q=p^a a sufficiently large historical depth."""
    x = Q(x)
    g = gcd(x.denominator, q)
    return Q(mod(x*g, g), g) if g > 1 else Q()


def native(nmax):
    """Independent reduced-rational source and historical conductor."""
    U = [Q()]
    D = [1]
    for n in range(1, nmax+1):
        f = force(n)
        U.append(B*U[-1]+f)
        D.append(lcm(D[-1], f.denominator))
    return U, D


def compile_front(nmax):
    """Local modular arithmetic in moving prime-power rails.

    For each new conductorial level, embed the old residue by multiplying
    by the conductor ratio before applying the actual affine forcing.
    Each row carries a time label and retains zero rails too.
    """
    depths = {}
    labels = {}
    rows = [(0, {}, {})]
    for n in range(1, nmax+1):
        f = force(n)
        # Factor the four literal odd poles, not the exponentially large D.
        candidates = {}
        for pole in (8*n-7, 8*n-3, 4*n-1, 2*n-1):
            for p, a in factor(pole).items():
                candidates[p] = max(candidates.get(p, 0), a)
        for p, a in candidates.items():
            q = p**a
            if q > depths.get(p, 1):
                assert birth(q) == n
                labels[p] = labels.get(p, 0)*(q//depths.get(p, 1))
                depths[p] = q
        for p, q in depths.items():
            g = gcd(f.denominator, q)
            j = (q//g)*mod(f*g, q)
            labels[p] = (B*labels[p]+j) % q
        rows.append((n, dict(depths), dict(labels)))
    return rows


def carry_vector(row):
    _, depths, labels = row
    return {p: Q(labels[p]*pow(B, -1, q) % q, q) for p,q in depths.items()}


def carry(row):
    return sum(carry_vector(row).values(), Q()) % 1


def B2(x):
    x = Q(x) % 1
    return x*x-x+Q(1, 6)


def green(A, B):
    """Exact signed Green energy sum B2(x-y); normalized equal cohorts."""
    if not A or not B:
        raise ValueError("empty cohort")
    signed = Counter()
    for x in A:
        signed[x % 1] += Q(1, len(A))
    for x in B:
        signed[x % 1] -= Q(1, len(B))
    items = [(x,w) for x,w in signed.items() if w]
    # B2 = sum_{h!=0} e(hx)/(2*pi^2*h^2).
    return sum((w*v*B2(x-y) for x,w in items for y,v in items), Q())


def green_cdf(A, B):
    """Independent piecewise-constant primitive / mean-zero L2 oracle."""
    d = Counter()
    for x in A:
        d[x % 1] += Q(1,len(A))
    for x in B:
        d[x % 1] -= Q(1,len(B))
    prev = Q()
    val = Q()
    I = Q()
    I2 = Q()
    for x in sorted(set(d) | {Q(1)}):
        I += (x-prev)*val
        I2 += (x-prev)*val*val
        val += d[x]
        prev = x
    assert val == 0
    return 2*(I2-I*I)


def dist(x):
    x %= 1
    return min(x, 1-x)


def sorted_seam(A, B):
    """Diagnostic only: best circular sorted cyclic matching, using phases.

    This is NOT a source-native construction of the correspondence.
    """
    if len(A) != len(B) or not A:
        raise ValueError("need equal nonempty fibers")
    A = sorted(A, key=lambda x:x[1])
    B = sorted(B, key=lambda x:x[1])
    choices = []
    for shift in range(len(B)):
        pairs = [(x, B[(i+shift)%len(B)]) for i,x in enumerate(A)]
        cost = sum((dist(y[1]-x[1]) for x,y in pairs), Q())/len(A)
        choices.append((cost, shift))
    cost, shift = min(choices)
    return cost, [(x[0], B[(i+shift)%len(B)][0]) for i,x in enumerate(A)]


def rectangle(primes):
    """All proper marginals equal, full CRT sums different (parity contrast)."""
    A, B = [], []
    for bits in product((0,1), repeat=len(primes)):
        v = tuple(Q(t,p) for t,p in zip(bits,primes))
        (B if sum(bits)%2 else A).append(v)
    return A,B


def projected(bank, omit):
    return Counter(v[:omit]+v[omit+1:] for v in bank)


def digest(x):
    if isinstance(x,Q):
        x = (hex(x.numerator),hex(x.denominator))
    return sha256(str(x).encode()).hexdigest()


def birth_wave(n,q):
    j=birth(q)
    if n<j or len(factor(q))!=1 or next(iter(factor(q).values()))%2:
        raise ValueError("requires an even-depth odd-prime birth already active")
    return Q(4*pow(16,n-j,q)*pow(16,-1,q)%q,q)


def rotor_fibers(q,M,start,a):
    """Native time-coordinate torsors; no real or joint phase lookup."""
    if M%16 or gcd(M,3)!=1 or start%M or start<birth(q) or not (0<=a<M-1 and a%2==0):
        raise ValueError("invalid complete marked window")
    L=q//3
    A=list(range(start+a,start+M*L,M))
    B=list(range(start+a+1,start+M*L,M))
    xa={int(q*birth_wave(n,q)):n for n in A}
    xb={int(q*birth_wave(n,q)):n for n in B}
    assert set(xa)==set(xb)==set(range(1,q,3))
    return xa,xb


def rotor_seam(q,xa,xb,t):
    return [(n,xb[(u+3*t)%q]) for u,n in sorted(xa.items())]


def rotor_diagnostics(U,phases):
    records=[]
    for q,M in ((9,16),(81,16),(81,80),(729,16)):
        start=((birth(q)+M-1)//M)*M
        xa,xb=rotor_fibers(q,M,start,0)
        L=q//3
        # Exhaust smaller Latin banks; for held-out q use fixed t probes.
        ts=range(L) if q<=81 else (0,1,17,L-1)
        edges=set()
        costs=[]
        for t in ts:
            pairs=rotor_seam(q,xa,xb,t)
            assert len(set(n for n,m in pairs))==len(set(m for n,m in pairs))==L
            for n,m in pairs:
                assert (z(m)-z(n))%16==1
                assert (birth_wave(m,q)-birth_wave(n,q))%1==Q(3*t,q)%1
                assert (n,m) not in edges
                edges.add((n,m))
                if max(n,m)<len(U):
                    restn=phases[n]-birth_wave(n,q)
                    restm=phases[m]-birth_wave(m,q)
                    assert ((U[m]-U[n]-1)/16)%1==(restm-restn+Q(3*t,q))%1
            if max(max(n,m) for n,m in pairs)<len(U):
                costs.append((sum((dist(phases[m]-phases[n]) for n,m in pairs),Q())/L,t))
        if q<=81:
            assert len(edges)==L*L
        obs={"q":q,"M":M,"start":start,"size":L,"native_edges":len(edges),
             "complete_latin_bank":q<=81}
        if costs:
            best,t=min(costs)
            obs.update({"best_constant_t_diagnostic":t,
                        "best_joint_error_approx":format(float(best),".12g"),
                        "best_exact_sha256":digest(best)})
        records.append(obs)
    return records


def impulse_label(n,q):
    """Each literal first-birth pulse at every depth, including odd depths."""
    if n<birth(q) or len(factor(q))!=1:
        raise ValueError("birth not active")
    return mod(birth_unit(q),q)*pow(16,n-birth(q)-1,q)%q


def fold_coefficient(q):
    p,a=next(iter(factor(q).items()))
    top=birth(q)
    topunit=mod(birth_unit(q),q)
    K=0
    for d in range(1,a+1):
        v=p**d
        coeff=mod(birth_unit(v),v)*pow(topunit,-1,v)*pow(16,top-birth(v),v)%v
        K+=(q//v)*coeff
    K%=q
    assert K%p==1
    return K


def folded_label(n,q):
    return fold_coefficient(q)*impulse_label(n,q)%q


def folded_bank(qs,M,start,a):
    """The full first-birth bank folded invertibly into actual labels."""
    A,B,steps=prime_bank(qs,M,start,a)
    coeffs=[fold_coefficient(q) for q in qs]
    def fold(rows):
        return {tuple(c*u%q for c,u,q in zip(coeffs,us,qs)):n
                for us,n in rows.items()}
    return fold(A),fold(B),steps


def folded_diagnostics(U,phases):
    folds=0
    for p in (3,5,7,11,13,17,19):
        for a in range(1,7):
            q=p**a
            for n in (birth(q),birth(q)+1,birth(q)+201):
                label=folded_label(n,q)
                full=sum((Q(impulse_label(n,p**d),p**d)
                          for d in range(1,a+1)),Q())%1
                assert Q(label,q)==full
                assert label*pow(fold_coefficient(q),-1,q)%q==impulse_label(n,q)
                folds+=1
    # Tile ALL even-to-odd residue pairs, not only one row of a growing clock.
    qs=(9,25); M=16; start=16
    seenA=set();seenB=set()
    N=start+M*15
    checks=0
    for a in range(0,M,2):
        A,B,steps=folded_bank(qs,M,start,a)
        shifts,pairs=joint_translation(qs,A,B,steps,[Q(2,11),Q(-1,9)])
        for n,m in pairs:
            assert n not in seenA and m not in seenB
            seenA.add(n);seenB.add(m)
            assert n%2==0 and m%2==1 and (z(m)-z(n))%16==1
            wn=sum((Q(folded_label(n,q),q) for q in qs),Q())
            wm=sum((Q(folded_label(m,q),q) for q in qs),Q())
            assert (wm-wn)%1==sum((Q(v,q) for v,q in zip(shifts,qs)),Q())%1
            assert ((U[m]-U[n]-1)/16)%1==(phases[m]-wm-phases[n]+wn+sum((Q(v,q) for v,q in zip(shifts,qs)),Q()))%1
            checks+=1
    assert seenA==set(range(start,N,2)) and seenB==set(range(start+1,N,2))
    return {"fold_checks":folds,"tiled_all_even_odd_pairs":checks,
            "window":[start,N],"folded_conductors":qs,"clock_period":M}


def order16(q):
    x=16%q
    k=1
    while x!=1:
        x=x*16%q
        k+=1
    return k


def prime_bank(qs,M,start,a):
    """Chronology -> product of principal birth-unit cosets, exact."""
    if M%16 or start%M or start<max(map(birth,qs)) or not (a%2==0 and 0<=a<M-1):
        raise ValueError("invalid clock")
    ps=[next(iter(factor(q))) for q in qs]
    if len(set(ps))!=len(ps) or any(pow(16,M,p)!=1 for p in ps):
        raise ValueError("unpaid prime base periods")
    periods=[order16(q)//gcd(order16(q),M) for q in qs]
    L=lcm(*periods)
    assert L==prod(periods)
    A={tuple(int(q*birth_wave(n,q)) for q in qs):n
       for n in range(start+a,start+M*L,M)}
    B={tuple(int(q*birth_wave(n,q)) for q in qs):n
       for n in range(start+a+1,start+M*L,M)}
    assert len(A)==len(B)==L
    steps=[q//ell for q,ell in zip(qs,periods)]
    for h,q in enumerate(qs):
        assert len({u[h] for u in A})==periods[h]
        assert len({u[h]%steps[h] for u in A})==1
        assert len({u[h]%steps[h] for u in B})==1
    return A,B,steps


def joint_translation(qs,A,B,steps,targets):
    """Translate each actual principal birth-unit coset; invert jointly."""
    u0=next(iter(A)); v0=next(iter(B))
    shifts=[]
    for q,s,u,v,t in zip(qs,steps,u0,v0,targets):
        residue=(v-u)%s
        nearest=round((Q(t)*q-residue)/s)
        shifts.append((residue+s*nearest)%q)
    pairs=[(n,B[tuple((u+v)%q for u,v,q in zip(key,shifts,qs))])
           for key,n in A.items()]
    return shifts,pairs


def joint_bank_diagnostics(U,phases):
    coherent=0
    for p in (3,5,7,11,13,17,19,31):
        for a in (1,2,3):
            q=p**(2*a); Qq=p*p*q
            for n in (birth(Qq),birth(Qq)+1,birth(Qq)+123):
                assert int(Qq*birth_wave(n,Qq))%q==int(q*birth_wave(n,q))
                coherent+=1
    records=[]
    for qs,M,start in (((9,25),16,16),((81,25),16,16),
                        ((9,25,49),48,48),((81,49,289),48,48)):
        A,B,steps=prime_bank(qs,M,start,0)
        results=[]
        for i in (0,1,2):
            targets=[Q((-1)**k*(i+2),7+k) for k in range(len(qs))]
            shifts,pairs=joint_translation(qs,A,B,steps,targets)
            assert len(set(n for n,m in pairs))==len(set(m for n,m in pairs))==len(A)
            predicted=sum((Q(v,q) for q,v in zip(qs,shifts)),Q())%1
            for q,s,v,t in zip(qs,steps,shifts,targets):
                assert dist(Q(v,q)-t)<=Q(s,2*q)
            for n,m in pairs:
                assert (z(m)-z(n))%16==1
                for q,v in zip(qs,shifts):
                    assert (birth_wave(m,q)-birth_wave(n,q))%1==Q(v,q)
                if max(n,m)<len(U):
                    rn=phases[n]-sum((birth_wave(n,q) for q in qs),Q())
                    rm=phases[m]-sum((birth_wave(m,q) for q in qs),Q())
                    assert ((U[m]-U[n]-1)/16)%1==(rm-rn+predicted)%1
            results.append({"shifts":shifts,"pair_sha256":digest(pairs)})
        records.append({"qs":qs,"M":M,"start":start,"size":len(A),
                        "principal_steps":steps,"translations":results})
    return {"tower_checks":coherent,"banks":records}


def tail_bounds(n,precision):
    """Exact enclosure via positive decreasing force, no external digits."""
    t=Q()
    j=0
    while True:
        j+=1
        t+=force(n+j)/16**j
        gap=force(n+j+1)/(15*16**j)
        if gap<=precision:
            return t,t+gap


def old_grid_counterfeit(prefix,horizon):
    """Construct a rational-endpoint rival changing only old-depth forcing."""
    U,D=native(horizon)
    grid=lambda n: Q(2**n,D[n-1])
    lo,hi=tail_bounds(prefix,grid(prefix+1)/64)
    beta=(U[prefix]+(lo+hi)/2)/16**prefix
    V=U[prefix]
    oldD=D[prefix]
    last=force(prefix)
    changed=0
    for n in range(prefix+1,horizon+1):
        g=grid(n)
        lo,hi=tail_bounds(n,g/4)
        target=16**n*beta-(lo+hi)/2
        eps=g*round((target-16*V-force(n))/g)
        f=force(n)+eps
        assert eps.denominator and D[n-1]%eps.denominator==0
        assert mod(eps,2**n)==0
        V=16*V+f
        oldD=lcm(oldD,f.denominator)
        assert oldD==D[n]
        assert mod(V-U[n],2**n)==0
        assert max(abs(V-16**n*beta+lo),abs(V-16**n*beta+hi))<=3*g/4
        assert 0<f<last
        last=f
        if eps:
            changed+=1
    assert changed
    return {"prefix":prefix,"horizon":horizon,"old_grid_changes":changed,
            "rational_endpoint_sha256":digest(beta),"same_historical_conductor":True,
            "positive_decreasing_on_tested_tail":True}


def replay():
    N = 1024
    U,D = native(N)
    rows = compile_front(N)
    phases = []
    primary_checks = 0
    for n, qs, ls in rows:
        assert mod(U[n],16) == z(n)
        assert lcm(*qs.values()) == D[n]
        cv = carry_vector(rows[n])
        for p,q in qs.items():
            assert cv[p] == primary((U[n]-z(n))/16,q)
            primary_checks += 1
        phase = sum(cv.values(),Q())%1
        assert phase == ((U[n]-z(n))/16)%1
        phases.append(phase)
    stripes = 0
    births = []
    for q in sorted({p**a for p in rows[-1][1]
                     for a in range(1, factor(rows[-1][1][p])[p]+1)}):
        p = next(iter(factor(q)))
        j = birth(q)
        k = second_hit(q)
        assert j <= N
        assert all(q > rows[n][1].get(p,1) for n in (j-1,))
        assert rows[j][1][p] == q
        for n in range(j, min(k,N+1)):
            assert mod(q*U[n],p) == mod(birth_unit(q)*B**(n-j),p)
            stripes += 1
        births.append([q,j,k])
    seams = []
    for M,a,N0 in ((16,0,256),(16,10,512),(16,0,1024),(48,16,1008),(80,32,960)):
        assert M%16==0 and a%2==0 and N0%M==0
        A=[(n,phases[n]) for n in range(a,N0,M)]
        B0=[(n,phases[n]) for n in range(a+1,N0,M)]
        av=[x for _,x in A]; bv=[x for _,x in B0]
        E=green(av,bv)
        assert E==green_cdf(av,bv) and E>=0
        cost,pairs=sorted_seam(A,B0)
        for n,m in pairs:
            assert (z(m)-z(n))%16==1
            e=((U[m]-U[n]-1)/16)%1
            assert e==(phases[m]-phases[n])%1
            qs=rows[max(n,m)][1]
            assert sum((primary((U[m]-U[n]-1)/16,q)
                        for q in qs.values()),Q())%1==e
        seams.append({"modulus":M,"a":a,"horizon":N0,"size":len(A),
                      "green_approx":format(float(E),".12g"),
                      "green_exact_sha256":digest(E),
                      "diagnostic_circular_sorted_cost_approx":format(float(cost),".12g"),
                      "cost_exact_sha256":digest(cost),
                      "pair_sha256":digest(pairs)})
    controls=[]
    for ps in ((3,5),(3,5,7),(3,5,7,11,13)):
        ar,br=rectangle(ps)
        assert all(projected(ar,i)==projected(br,i) for i in range(len(ps)))
        av=[sum(v,Q())%1 for v in ar]
        bv=[sum(v,Q())%1 for v in br]
        assert set(av).isdisjoint(bv)
        E=green(av,bv)
        assert E==green_cdf(av,bv)>0
        controls.append({"primes":ps,"green":str(E)})
    # positive and negative exact null controls
    assert green([Q(1,7),Q(2,3)],[Q(2,3),Q(1,7)])==0
    assert green([Q(0)],[Q(1,16)])==Q(15,128)
    return {"horizon":N,"chronological_rows":len(rows),
            "primary_checks":primary_checks,"births":len(births),
            "birth_sha256":digest(births),"protected_stripe_checks":stripes,
            "seams":seams,"birth_rotor_seams":rotor_diagnostics(U,phases),
            "all_proper_marginal_controls":controls,
            "joint_birth_bank":joint_bank_diagnostics(U,phases),
            "folded_complete_birth_history":folded_diagnostics(U,phases),
            "old_grid_rational_endpoint_controls":[old_grid_counterfeit(12,80),old_grid_counterfeit(21,110)],
            "precision":"exact rational; displayed decimals diagnostic only"}


if __name__ == "__main__":
    print(json.dumps(replay(), indent=2, sort_keys=True))
