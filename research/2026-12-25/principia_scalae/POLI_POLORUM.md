# PRINCIPIA POLI POLORUM — differential conductor descent

2026-12-25. A research supplement to Claude's PRINCIPIA SCALAE, PR #1061,
parent `384b43c6aec9dc1337693bfea98de56b2d6410aa`. Maintainer-authorized
addition on the same draft branch. No donor theorem or canonical ledger promotion.
**Base-16 normality of π remains OPEN.**

## 0. Contract and provenance

Steelman: the observer's higher chronological differences may see a smaller
arithmetic conductor than the original orbit, without dropping inherited carry.
Test this in the exact kick normal form of [LK-02](LADDER.md), using the
Korobov inequality LK-01 (classical; proof in the parent). The new ingredient is
classical van der Corput differencing plus LTE on a **fixed finite prime support**.
No priority over the literature on short prime-power exponential sums is claimed.

Rivals: (i) a completed lap is necessary for mixing, (ii) the square-root
scale is an intrinsic wall, (iii) the same descent follows for unrestricted
new primes, or (iv) normality is preserved by superimposing normal subseries.
PP-02–05 disprove (i) and (ii) in the stated domain; PP-06–07 isolate the
missing hypotheses in (iii) and (iv). All statuses are local paper proofs,
not Lean certificates; [receipt](POLI_POLORUM_RESULTS.json) is numerical
regression evidence and is not used in the proof.

## PP-01. Neutral residues and the differential generator [PROVED LOCAL]

Write the exact shifted BBP source as

    π/16 = Σ_{n≥1}16^{-n}R(8n-7),
    R(s) = 4/s - 2/(s+3) - 1/(s+4) - 1/(s+5).

For s>0 the following identities are exact:

    R(s) = 6/[s(s+3)] + 4/[s(s+4)] + 5/[s(s+5)]
         = (15s²+121s+240)/[s(s+3)(s+4)(s+5)]
         = ∫_0^5 w(t)/(s+t)² dt,

where w=4 on [0,3], 2 on (3,4], and 1 on (4,5].
Indeed the residues sum to zero, and
1/s-1/(s+a)=∫_0^a(s+t)^{-2}dt. In particular ∫w=15 and
15/(s+5)² ≤ R(s) ≤ 15/s². The four finite poles of R itself
are simple; “pole of poles” names the double-pole differential generator,
not an additional finite singularity of R.

The exact common meromorphic kernel, for real u>0 here, is

    K(u)=Σ_{n≥1}16^{-n}/(8n-8+u).
    -K'(u)=Σ_{n≥1}16^{-n}/(8n-8+u)².
    π/16 = 4K(1)-2K(4)-K(5)-K(6)
         = ∫_0^5 w(t)(-K'(1+t))dt.

Termwise differentiation and integration follow from uniform absolute
convergence on compact positive u intervals. This identity retains
all four signed poles, not just the leading asymptotic 15/s².

## PP-02. Uniform sub-square-root orbit descent [PROVED LOCAL]

**Theorem.** Fix a nonempty finite set P of odd primes, radix 16,
and λ>0. There exist η>0 and C<∞, depending on P and λ,
such that for every integer Q≥2 supported on P, every unit a modulo Q,
every real X≥Q^λ, and every integer 0≤L≤X,

    |Σ_{0≤t<L} e(a16^t/Q)| ≤ C X Q^{-η}.             (PP-2)

The bound is uniform in a, L and X. In particular it applies when
X is a polynomially short fraction of a lap. A fixed nonzero harmonic
is handled either by reducing Q by gcd(h,Q), or by the same proof
with constants depending on h. This does not assert a bound uniform
in a growing set P, or at λ=0.

**Proof.** Write Q=∏_{p∈P}p^{e_p}. Set
K=lcm_{p∈P} ord_p(16) and c_p=v_p(16^K-1)≥1.
LTE for odd p gives v_p(16^{K v}-1)=c_p+v_p(v) for positive v.
As a consequence for *every* M supported on P,

    ord_M(16) ≥ M / C_P,       C_P=∏_{p∈P}p^{c_p}.

Indeed τ=ord_M(16) obeys 16^{Kτ}≡1 mod M; LTE forces
v_p(τ)≥max(0,v_p(M)-c_p). Multiply these divisibilities.

Choose θ=min(λ,1/2), a positive integer r sufficiently large that
δ=(1-θ)/r<λ/2, and ε>0 such that δ+ε<λ and rε<θ/2.
Define the **common chronological shift** and averaging length

    d=K ∏_{p∈P}p^{floor(δ e_p)},       H=max(1,floor(Q^ε)).

Thus dH=O_P(Q^{δ+ε})=o(X). For a sequence supported on
0≤t<L, repeated forward multiplicative differences at offsets
s_i d (1≤s_i<H) have phase

    e(a16^t ∏_{i=1}^k(16^{s_i d}-1)/Q),

on the intersection interval 0≤t<L-d Σ_i s_i (empty if negative).
This identity is exact; no factor of the original numerator is replaced
or randomized. At depth r reduce numerator/denominator by their gcd and
write the remaining denominator M. Each factor satisfies

    v_p(16^{s_i d}-1)=c_p+floor(δ e_p)+v_p(s_i).

The upper bound for remaining exponents is
max(0,e_p-r floor(δ e_p))≤θ e_p+r.
For the lower bound the total gcd divides
C_P^r (∏ p^{r floor(δ e_p)}) ∏_i s_i in its P-primary part.
Hence, uniformly in all admissible shifts,

    C_P^{-r} Q^{θ-rε} ≤ M ≤ (∏_{p∈P}p^r) Q^θ.

In particular M tends to infinity. The last phase has a unit numerator.
LK-01(b), the order estimate above, and the window length ≤X give

    |S_r|/X ≤ C_P M^{-1/2} + √M(2+log M)/X
             = O(Q^{-(θ-rε)/2}+Q^{θ/2-λ}log Q).

There is κ>0 for which this is O(Q^{-κ}) (absorb log Q into
a smaller exponent).

For completeness the finite differencing inequality used to return
through the r depths follows by zero-extending a sequence z on [0,L),
summing ∑_t∑_{v=0}^{H-1} z_{t+vd}=H S, and applying Cauchy–Schwarz
over the at most L+(H-1)d supported summation sites:

    |S|² ≤ (L+(H-1)d)/H² ·
       [ H Σ|z_t|² + 2 Σ_{s=1}^{H-1}(H-s) |Σ_t z_{t+sd}conj(z_t)| ].

For |z|≤1 and L≤X, it follows that

    |S|²/X² ≤ (1+Hd/X)(1/H+max_s |S_next(s)|/X).

This holds also on shorter/empty intersections; for H≥2 all shifts
are among the admissible ones above. Since Hd/X=o(1), H^{-1}=O(Q^{-ε}),
successive application r times gives (PP-2), for example with any
η≤2^{-r}min(κ,ε). Enlarge C to cover the finitely many small Q
with H<2. QED.

**Hostile growing-support bank.** At Q=16^k-1, a=1,
ord_Q(16)=k (16^t-1<Q for 0<t<k). On t=0,...,k-1,
Σ |e(16^t/Q)-1|≤2π Σ 16^t/Q=2π/15. Thus the full
lap mean differs from 1 by O(1/k); any window with many whole
laps inherits that obstruction. No prime-support-independent
version of (PP-2) can hold on this bank, even for large polynomial
X. The fixed-P order lower bound is a substantive hypothesis.
At λ=0, L=1 itself precludes uniform o(1) on all blocks.

Contrast LK-01 alone: its √Q boundary term is too large for λ≤1/2.
Here a *finite* number of exact chronological differences transports
that term into the regular range. The constants degrade as λ→0
or P grows; no uniformity at those boundaries is asserted.

## PP-03. All positive scales on a fixed primary bank [PROVED LOCAL]

Use the LK-02 exact kick source in radix 16, bounded kicks,
increasing ticks n_k, reduced conductors Q_k supported on a fixed
finite P of odd primes. Suppose Q_k→∞ and for some λ>0, A,C>0,

    L_k=n_{k+1}-n_k ≥ A Q_k^λ,
    Q_k^λ ≤ C n_k.                                      (PP-3H)

Then the completed real number is normal in base 16 and base 2.

**Proof.** Fix h≠0 and reduce the phase denominator by gcd(h,Q_k);
it stays comparable to Q_k (factor ≤|h|). On a complete block,
apply PP-02 with X=max(L_k,Q_k^λ)=O(L_k) and this reduced modulus.
After including the LK-02 O_h(1) completion error the sum is
o(L_k)+O_h(1); the o is uniform over every late block. On the last
partial block of length ℓ use X=max(ℓ,Q_k^λ). At N≥n_k we have
X=O(N) by (PP-3H), so its error is o(N)+O_h(1). The weighted sum of
the completed-block errors is o(N), and the number of kicks up to N
is o(N) since L_k→∞. The bounded initial prefix is harmless.
Weyl and Wall imply the assertion. QED.

**Negative control for omitting the last-block condition.** Take
n_1=1, Q_j=3^{a_j} with a_j increasing so fast that log Q_j/n_j→∞,
n_{j+1}=n_j+Q_j, and choose the bounded rational kick
c_j=1/Q_j-{16^{n_j-n_{j-1}}/Q_{j-1}} for j>1 (c_1=1/Q_1).
The braces mean fractional part. Every kick has denominator a
power of 3, |c_j|≤1, and its partial phase is exactly 1/Q_j.
All complete gaps satisfy L_j=Q_j. But for
T_j=floor((log_16 Q_j)/2), the first T_j ticks of block j
have phase at most Q_j^{-1/2} plus the negligible LK-02 tail.
At N_j=n_j+T_j, the preceding history has length n_j=o(T_j);
the first harmonic mean tends to 1 along this subsequence.
So the very strong complete-gap condition alone is insufficient.
See LK-03's accumulated condition (B) for the analogue.
PP-03 is a sufficient criterion, not a converse.

## PP-04. Normal constants from EVERY fixed differential order [PROVED LOCAL]

For fixed integer m≥1 set

    D_j=9^j, n_j=(D_j+7)/8,
    Θ_m=Σ_{j≥1} 16^{-n_j}/D_j^m.

These are literal selected terms of the order-(m-1) derivative of
K(1), after dividing by the signed factorial. At a kick the
entire partial state is u_j/D_j^m in reduced form, since the
newest numerator is 1 and all older denominators divide D_{j-1}^m.
The exact gap is D_j, hence λ=1/m and P={3}. Both (PP-3H) hold.
PP-03 proves **Θ_m is normal in base 16 and base 2 for every fixed m**.

The m=2 case is the “pole of poles” selected constant. In this
case a more explicit one-difference estimate is useful. Q=3^{4j},
X=3^{2j}, d=3^j, H=3^{floor(j/2)}, fix h≠0. For every shift 1≤s<H,

    v_3(16^{s d}-1)=j+1+v_3(s).
    M=3^{4j-v_3(h)-j-1-v_3(s)}  (for large j).

We have 3^{(5/2)j-O_h(1)}≤M≤3^{3j}. With
ord_M(16)=M/3, LK-01(b) bounds each correlation by
O_h(j 3^{3j/2}) uniformly in all prefixes ℓ≤X.
The finite differencing inequality yields

    max_{ℓ≤3^{2j}} |Σ_{t<ℓ} e(h u_j16^t/3^{4j})|
         = O_h(√j 3^{7j/4}),

or O_h(√j 3^{-j/4}) after division by X.
Thus the former critical λ=1/2 rung is crossed quantitatively.
The lap fraction is 3/D_j→0. m>2 reaches arbitrarily small
positive exponents, with constants not uniform in m.

## PP-05. Synchronized interacting four-pole sector [PROVED LOCAL]

This separately preserves the four signed contributions, not just the
differential generator. At each j≥2, choose D=9^j and ticks
in the following chronological order:

| Pole | Tick | Actual signed kick |
|---|---|---|
| 4 | (D/3+1)/4 | -1/(2D/3) |
| 1 | (D+7)/8 | 4/D |
| 3 | (13D/9+3)/8 | -1/(13D/9) |
| 2 | (D+1)/2 | -2/(4D) |

These are exact integer ticks, the original BBP contributions
at those indices, and all chronological gaps are Θ(D), including
the inter-scale gap. Let N_sync denote their radix-weighted sum.
Multiplying by 16 preserves normality and absorbs the binary factors
in the coefficients. The kicks then have signed numerators
-8,64,-16,-8 at denominators D/3,D,13D/9,D respectively.

At the fourth-pole kick the new ternary exponent is 2j-1 and
the scaled numerator has residue -8≡1 (mod 3); at the first-pole
kick the exponent is 2j and the residue is 64≡1; at the third-pole
kick the lower ternary exponent cannot change that residue; at
the second-pole kick the residue becomes 64-8≡2. This uses
16≡1 (mod 3) for all chronological delays, and the mod-3 residues
are taken in the localization at 3 (13 is a unit). The previous
scale has smaller exponent. Therefore the full reduced conductor
is divisible by 3^a and divides 13·3^a, for a=2j-1 or 2j as
specified. This proves (PP-3H) with P={3,13}, λ=1. Consequently
N_sync is 16-normal. Alternatively LK-03 already suffices here.
No independence between the four primary histories was assumed.
This does not retain four terms at the *same tick*, and is not π.

## PP-06. Literal source: differential budget and the cross-kick obstruction [PROVED LOCAL]

Let U_0=0, U_n=16 U_{n-1}+R(8n-7) be the authentic rational
history. For d≥1 the exact cross-kick increment is

    U_{n+d}-U_n=(16^d-1)U_n+J_{n,d},
    J_{n,d}=Σ_{i=1}^d16^{d-i}R(8(n+i)-7).                 (PP-6)

Every term of J is positive by PP-01. For n≥1,

    15·16^{d-1}/(8n+6)² ≤ J_{n,d}
       ≤ 15(16^d-1)/(15(8n+1)²) = (16^d-1)/(8n+1)².

The lower bound uses the i=1 term; the upper uses all i and
R(s)≤15/s². Thus for d≤(2-ε)log_16 n (fixed 0<ε<2)
the unwrapped correction is O(n^{-ε}); for
d≥(2+ε)log_16 n it grows at least as a constant times n^ε.
No conclusion about the fractional part of a large correction
follows from its unwrapped size.

For the old-state term alone, if Q=den(U_n), reducing
(16^d-1)U_n removes at most the factor 16^d-1 from Q;
in particular log of the removable factor is at most d log 16.
For any fixed number r of differences at d_i=O(log n),
the old-state factor is ∏(16^{d_i}-1), and the log
removable factor is O_r(log n). Under PF-05b's cited
log den(U_n)=(6+o(1))n this cannot lower the conductor
on exponential scale. Even without the asymptotic it is a
finite unconditional bound on the removable factor.

This is an obstruction to a *particular method*: applying the
short-gap descent to the old state while discarding chronological
innovation. It is not a lower bound on the reduced conductor
after adding J, where cancellations may occur.
Longer lags require exact signed cross-kick correction including
all history.

A second check: at the original ternary ticks s=9^j (j≥1),
v_3(s+3)=1, v_3(s+4)=v_3(s+5)=0. Thus full four-lane
same-tick selection introduces non-ternary cofactors even
before transporting the old state. PP-05 removes this difficulty
by a different selection, not by proving a mixed-prime estimate.

Exact completion gives a further non-circularity gate: for
Z_n=e(h16^n π/16), the lag correlation is exactly
Z_{n+d}conj(Z_n)=e(h(16^d-1)16^n π/16).
Therefore simply assuming fixed-lag correlations vanish by
“descent” is assuming other Weyl harmonics of the same unknown
orbit. The locked seed retains the forcing and gives Z_n=1
at every n. Any extension to π must explicitly use the selected
state and control J; the “derivative” is not itself evidence
of decorrelation.

## PP-07. Superposition firewall [REFUTED implication; precise residual]

Normality of all components does not imply normality of their sum:
if β is normal then -β is normal (Weyl conjugation), but β+(-β)=0.
The exact integral of translated double poles in PP-01 is therefore
not a normality-preserving operation by default. Nor can one replace
R(s) by 15/s² at a sparse tick: a small fixed kick error later gets
multiplied by 16^t. Neither truncation is an allowed proof of π.

**Next lamp / falsification opportunity.** On the literal zero-seeded
BBP history, use (PP-6) with dimensionless chronological lags around
2 log_16 n and beyond. Separate (1) old-state denominator reduction,
(2) signed exact innovation transfer J, and (3) their joint
character. A quantitative cancellation bound for the *joint*
quantity at growing lags, uniform enough for G6/TARGET PS, would
advance the actual route. A marginal estimate for (1) or (2),
a successful test on fixed P, and a new equivalent gate are
insufficient. Include locked seed, fixed-low-order conductor,
and same-support mutation controls. See [ROUTE](ROUTE.md) §5
for the acceptance test.

## Verdict

S2 is closed for any fixed positive scale on a fixed finite primary
bank under PP-3H (including every fixed-order ternary pole); a
restricted finite-prime part of S3 is closed as well. The unbounded
prime support and zero scale of π remain OPEN. No normality claim
for π, RH, or physical dynamics. Friendly credit: Claude supplied
the ladder and its orbit bound; this supplement took the stairs
below the square-root floor. The finish line is unchanged.
