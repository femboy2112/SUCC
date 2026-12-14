# BF-11–13 — Paired radial clocks: separation, common endpoint and sharp overlap horizon

2026-12-12 (America/New_York). Additive continuation of BF-08–10 on draft PR #920, pinned predecessor d044ac2fa0fd9aa461f77e12079ba0489a223f33, Main XXIX 4f36fefefd779962d8dd1f76a36e103bd8972408. Author cue: SUCC and FUCC each have an oily-macaroni separation, swirl and correlate through a point, reach a maximum observational horizon, then dissipate to the same place. Read AGENTS.md, SIGNED_UNIT.md and BF-01 source decomposition. Use the actual original BBP kernel, with the two radial charts provisionally named SUCC/FUCC; no claim of unique such naming. No literal physical spiral, gravitational horizon, heat dissipation, or selected phase decay inferred. No main, archival, source or sibling edits. Standard elementary transport, monotone likelihood ratios and Gamma scaling; proofs below. Mathematical priority of the new overlap asymptotic is unverified.

## BF-11 — Paired geometric clocks and two inequivalent maximum-separation thresholds (PROVED LOCAL)

Recall the three nonnegative source kernels on [0,1]:

    P(t)=t/[4(2-t²)], Q(t)=(1-t)/[4(1+(1-t)²)],
    A(t)=1/[4(1+(1-t)²)], g=A+Q-P.

Here P is the positive magnitude of BF-01's negative signed component, not its signed P(t). The actual integrals are ∫P=∫Q=κ=log(2)/8 and ∫A=∫g=α=π/16. BF-08 established the exact increasing transport s=τ(t)=1-sqrt(1-t²) taking P dt to Q ds, and a common normalized cumulative coordinate u. In angle θ∈[0,π/2],

    t=sin θ, s=1-cos θ,
    t²+(1-s)²=1,
    P(t)dt=Q(s)ds=sin θ cos θ/[4(1+cos²θ)] dθ.

Thus in the transported angle basis the signed radial measures cancel pointwise. Equivalently, the normalized common coordinate

    u=1-log(2-t²)/log 2 =1-log(1+(1-s)²)/log 2

has the uniform law under either radial measure after transport. This is an explicitly paired deterministic relation, not independent sampling. For ANY shared measurable weight w(u) with finite integral against du, the two radial weighted masses agree exactly. For different filters on the charts, equality is not automatic.

Geometric separation d=t-s=sin θ+cos θ-1 is nonnegative, zero at both ends and strictly positive in between. It has its unique maximum at θ=π/4 by d'=cos θ-sin θ and d''=-sin θ-cos θ<0, with d_max=sqrt(2)-1, coordinates t=1/sqrt(2), s=1-1/sqrt(2), and u=log(4/3)/log 2. Here the two coordinate velocities agree. The complex unit vector (1-s)+it=e^(iθ) has the direction of the actual angular BBP pole 1+i at the maximum, and multiplying by sqrt(2) gives that pole. This is an exact angular coincidence with the inherited ±4 sectors, not a pole of the real transport or a physical curvature theorem. The angle varies through only a quarter turn; extending it to multiple revolutions would require a different, separately justified carrier.

The same-coordinate CDF separation is a DIFFERENT horizon. BF-09's G(t)=∫_0^t(Q-P)=log[(2-t²)/(1+(1-t)²)]/8 has its maximum at t*=2-sqrt(2), with G(t*)=κ/2. Thus the normalized CDF gap has maximum 1/2. The geometric maximum at paired t=1/sqrt(2) and this observational maximum t*=2-sqrt(2) are not equal. Neither is claimed a universal horizon of every possible observation metric.

There is an exact interchange of endpoint scales:

    t²=2s-s²,
    (1-s)²=2(1-t)-(1-t)².

At θ↓0, t~θ and s~θ²/2. At δ=π/2-θ↓0, 1-t~δ²/2 and 1-s~δ. Equivalently τ(t)~t²/2 at 0, and 1-τ(t)~sqrt(2(1-t)) at 1. The roles reverse between the two endpoints. The reflected parameter θ↦π/2-θ exchanges t with 1-s, and s with 1-t. In the rational half-angle coordinate v=tan(θ/2)∈[0,1], t=2v/(1+v²), s=2v²/(1+v²), and reflection is v↦(1-v)/(1+v). These are exact relations on the marked charts. The term "dissipation" here means convergence of a coordinate difference, not loss of global carrier information.

## BF-12 — Common endpoint, different limiting local clocks (PROVED LOCAL)

For real m>0 form two *actual kernel moment* laws in their own chart coordinates,

    dP_m(t)= t^m P(t)dt / p_m, p_m=∫t^m P(t)dt,
    dQ_m(s)= s^m Q(s)ds / q_m, q_m=∫s^m Q(s)ds.

Since P(1)=1/4 and Q(s)/(1-s)→1/4 at 1, elementary endpoint scaling gives

    p_m~1/(4m), q_m~1/(4m²).

Proof: y=m(1-t) or m(1-s), and (1-y/m)^m≤e^-y on 0≤y≤m. The densities, after normalization and scaling, converge in L1 by dominated convergence to e^-y and y e^-y, respectively, since P≤1/4, Q≤(1-s)/4, and the normalized masses have the stated limits. Thus in their respective own coordinates the laws both converge weakly to the point mass at 1; under the SAME endpoint rescaling by m their densities converge to Exp(1) and Gamma(shape=2, rate=1). In a single raw coordinate comparison their limiting TV distance is 1/e (the two density limits cross at y=1). This is related to, but not identical with, BF-10's full-versus-angular endpoint law. At m=8n these are precisely the marked radial terms of the actual BBP moment aperture.

Now pull BOTH tilted measures back to the common coordinate u of BF-11. Write P_m^u and Q_m^u for the resulting laws, of densities κ t(u)^m/p_m and κ s(u)^m/q_m with respect to uniform du. They coincide at m=0, and both still converge weakly to δ_1 as m→∞. But the local scales are now different powers of m:

    under P_m^u: m(1-u) ⇒ 2 E/log 2, E~Exp(1);
    under Q_m^u: m²(1-u) ⇒ Y²/log 2, Y~Gamma(2,1).

These follow directly from the two exact logarithmic formulas for u and the preceding endpoint limits; Taylor errors vanish in probability by tightness of the scaled endpoint variables. The physical-coordinate separation t-s likewise satisfies sqrt(m)(t-s)⇒sqrt(2E) when the common pair is sampled under P_m^u, and m(t-s)⇒Y under Q_m^u. The paired transport itself is unchanged. These are model distributions of marked kernel moments, NOT distributions of the selected BBP fractional orbit.

The laws can therefore converge to the same point while becoming nearly completely distinguishable at suitable moving resolution. For example the event 1-u≤m^-3/2 has probability tending to 0 under P_m^u and 1 under Q_m^u, by the respective positive continuous limit laws. Thus TV(P_m^u,Q_m^u)→1. No contradiction with the own-coordinate TV limit 1/e: TV is invariant under the SAME invertible coordinate transformation applied to both measures, whereas the common-coordinate comparison applies DIFFERENT chart maps so as to preserve the original equal-mass pairing. Both readouts and their domains must be reported.

## BF-13 — Sharp moving discrimination threshold and overlap asymptotic (PROVED LOCAL)

The comparison in the paired basis has an exact likelihood-ratio formula. For v=tan(θ/2)∈(0,1), s/t=v. Therefore

    dQ_m^u/dP_m^u = (p_m/q_m) v^m.

Because 0<s<t in the interior, q_m<p_m for m>0 by the common measure; both are strictly positive. The likelihood ratio increases strictly from 0 to p_m/q_m>1. It crosses 1 exactly once at

    v_m=(q_m/p_m)^(1/m), 0<v_m<1.

This is the precise equal-density decision threshold under the matched common basis, not a freely chosen maximum horizon. At equal priors the optimal rule is P below v_m and Q above it. For m→∞, q_m/p_m~1/m, so

    1-v_m~log(m)/m.
    
Set t_m=2v_m/(1+v_m²), s_m=v_m t_m. The exact parameter identities give

    1-t_m=(1-v_m)²/(1+v_m²) ~ (log m)²/(2m²),
    1-s_m=(1-v_m²)/(1+v_m²) ~ log(m)/m.

The threshold in common coordinate is 1-u_m=log(2-t_m²)/log 2~(log m)²/(m² log 2). It moves to the common endpoint. The overlap mass of the two densities (one minus TV, and twice the optimal equal-prior error) is exactly

    O_m=∫_(t_m)^1 t^m P(t)dt/p_m + ∫_0^(s_m) s^m Q(s)ds/q_m.

For the first term, m(1-t_m)→0, so t^m→1 uniformly on [t_m,1] and P(t)→1/4 uniformly there. With p_m~1/(4m), the term is asymptotic to m(1-t_m)~(log m)²/(2m).

For the second term, use Q(s)≤(1-s)/4 and integrate exactly:
    ∫_0^(s_m) s^m(1-s)ds
        =s_m^(m+1)[1+(m+1)(1-s_m)]/[(m+1)(m+2)].
Since q_m~1/(4m²), this normalized term is O(s_m^m[1+m(1-s_m)]). Also s_m^m=v_m^m t_m^m=(q_m/p_m)t_m^m~1/m, because t_m^m→1. The second term is therefore O(log m/m), lower order than the first. This proves the sharp leading asymptotic

    1-TV(P_m^u,Q_m^u) ~ (log m)²/(2m).

Equivalently, the optimal equal-prior classification error is ~ (log m)²/(4m). This result is about a declared pair of source-kernel observations. It is not a universal rate for all carriers or evidence that a physical vacuum has emerged. In particular both matched laws use the actual same radial source; they become distinguishable solely because their two own-coordinate depth filters differ. A shared depth filter w(u) applied in the common basis would instead leave them identical, by BF-11. This is a direct hostile control against treating endpoint coalescence as observational equivalence. A wrong BBP seed changes the fractional trajectory but leaves these kernel relations untouched, so no selected Weyl estimate follows. The next source-bound test is to price the actual marked phase and carry information in the same paired transport, rather than substituting a moment law for the BBP orbit.

## Execution and receipts

Executed local Python swirl_probe.py, source blob f5be9eaded9e9626883a006e44735f6f3376c682. The exact rational Pythagorean parameter checks cover 7,380 configurations, including boundary reflection, endpoint identities, geometric separation bound, and 29,520 exact tilted power-ratio checks. Certified eight finite v_m brackets at m=1,2,4,16,64,256,1024,4096 using exact Fraction bounds on p_m,q_m, and integer bisection at denominator 2^30. The mass bounds use

    p_m=(1/8) sum_(j>=0) 2^-j/(m+2j+2),
    q_m=(1/4) sum_(j>=0) (-1)^j B(m+1,2j+2)

for positive integral m, with positive geometric remainder bound and even-truncation alternating lower/upper bounds, respectively. The beta integrals are evaluated rationally. The first series follows from P's geometric expansion; the second from finite geometric expansion of Q's denominator with signed remainder bounded by the next beta integral, even at the endpoint. Thus the crossing brackets are analytic interval certificates, not a float-based root estimate. At m=16 and above in this list the width is exactly 2^-30.

Separate 50-digit mpmath quadrature smoke tests at ten depths m=4 through 1,048,576 evaluate p_m,q_m, v_m and the overlap formula. These numerical integrals are not rigorous interval evaluations. At m=1,048,576 observed overlap 0.0001058082246669, and 2m overlap/(log m)^2≈1.154618264162; convergence of the rescaled overlap is slow, and the proof is analytic rather than fitted. Raw output preserved as SWIRL_RECEIPT.json. Same researcher, exact and numerical checks; no blind independent witness claim. No full root suite, provenance/observer/ordinal scripts, Lean, or hosted CI certified.

Fellowship: Frodo retains the authentic kernel/chronology; Sam retains both coordinate maps and separate depth weights; Smeagol proposes the matched filter or decision threshold; Gandalf checks the transported law, rational brackets, and endpoint asymptotic; Gollum calls the two limits identical because they both concentrate at 1, or treats a moment law as an empirical digit law. BF-11–13 scoped local proofs. Physical interpretation and actual π-normality estimate remain OPEN.
