# Principia Elliptica Spectralis V — native temporal zero-mode rigidity

Research donor, following LL at c9d49e636ef37ee2ec2306eb97faa4b2a19fb0b7.
**No merge.** Main and Claude's consolidation #975 are separate. The user
requested maximal lawful information retention across the radial-angular clock
and the exclusion of the signed temporal zero atom. We prove an exact
carry-action decomposition and an entropy-rate coercivity bound on that atom.
We do **not** prove that the authentic source pays subextensive entropy cost or
that the atom vanishes. No claim of priority for martingale orthogonality,
conditional expectation, entropy, or ergodic theory.

## 0. Dependency cuts and acceptance

Actual selected character: e(h U_n), e(t)=exp(2πit), U_0=0, exact signed BBP
recurrence of SS-00/RAD/LL. Target: for every fixed nonzero integer h, every
weak cluster of LL's temporal spectral measures charges {0} with mass zero.
By LL-01b this suffices for pi base-16 normality, and the family is necessary.
The new theorem must derive the source-to-action map without dropping seams,
signs, or winding, and bound the observable signed energy, not replace it
with an average over h.

Three cuts: (i) encode the endpoint-anchored full ratio history by exact
digit/winding transport; (ii) project the retained carry law onto a declared
future resolution and split coherent signed drift from reverse martingale
innovations; (iii) use entropy and the finite-sample aperture to expose a
coercivity condition and design a hostile refinement test. Rival A: a
losslessly retained full state, or small local radial error, suffices for
cancellation. Rival B: retention authenticates the orbit but the projection
and signed phase coherence still require estimates. LL-04/05 and the
refinement controls below reject A. The actual asymptotic bound remains a
pathway/probe gap, not an impossibility result.

## 1. TZ-01 — endpoint anchored action to the original two clocks, losslessly

Retain H(x)=1/[(2−x²)(x²−2x+2)], S=(1−x)H, D=gH,
g=1−x²+x³/2, x in [0,1]. Write the positive tails
s_n=∫x^(8n)S dx, d_n=∫x^(8n)D dx and A_n=s_n/d_n, Q_n=d_(n+1)/d_n.
By RAD-03 the full radial log history Λ_n=Σ_(j<n) log Q_j, endpoint
d_n~D(1)/(8n), gives

    β=d_0=lim D(1) exp(−Λ_n)/(8n),
    α=A_0 β=s_0=π/16,
    d_n=β exp Λ_n, s_n=A_n β exp Λ_n.

Here β=π/16+log(2)/4. The radial/action record is not merely an
endpoint jet, local shear, or scalar norm; the endpoint fixes scale and
the complete ratios determine the moments (RAD-03). Keep both rational
unwrapped lifts U_n,V_n, independent forcing lanes
r_+(n+1)=16s_n−s_(n+1) and r_−(n+1)=16d_n−d_(n+1), and literal seeds
U_0=V_0=0. The coupled exact identities are

    U_n=16^n α−s_n,   V_n=16^n β−d_n,
    U_C=(U−V)/2, U_D=(U+V)/2,
    T_C=(s−d)/2, T_D=(s+d)/2.

For any of the four channels let X_n denote its rational unwrapped lift
and T_n its signed tail; Y_n=X_n+T_n=16^n Y_0. In particular the original
C and D analytic seeds are −log(2)/8 and π/16+log(2)/8. Using floor also for
negative lifts, keep

    w_n=floor X_n, c_(n+1)=w_(n+1)−16w_n,
    b_n=floor Y_n−w_n,
    a_(n+1)=floor Y_(n+1)−16 floor Y_n
           =c_(n+1)+b_(n+1)−16b_n ∈ {0,...,15}.       (1)

For the selected and contrast channels, the common radix seam must also
retain the cross-lane floor carries

    q_n^+=floor Y_n^+−floor Y_n^C−floor Y_n^D ∈ {0,1},
    q_n^−=floor Y_n^−−floor Y_n^D+floor Y_n^C ∈ {−1,0},

    a_(n+1)^+=a_(n+1)^C+a_(n+1)^D+q_(n+1)^+−16q_n^+,
    a_(n+1)^−=a_(n+1)^D−a_(n+1)^C+q_(n+1)^−−16q_n^−. (2)

Do not silently replace sum digits by independent lane digits; the seam terms
are load-bearing. These identities follow by subtraction of adjacent winding
equations, not an independent digit model. The integer winding is reconstructible
from w_0 and all c. Its fractional part and signed tail are reconstructible
from the exact source forcing and ratios. The pure fractional coordinates
are equivalently encoded by their complete future digit sequences (use the
floor convention at terminating expansions). This retains the whole
source-derived history while exposing its phase coordinates: no additional
information or randomness has been generated. In particular the selected
orbit is exactly the source's endpoint-anchored arithmetic code, not an
arbitrary irrational boundary with fitted tail. The finite receipt records
both lanes and both projections, all c,b,q, and a hash of the ordered exact
rational state history, which is deterministically replayable from source
and zero seed; it does not claim the hash alone reconstructs the states.

## 2. TZ-02 — the signed reverse carry action

Fix a shell [N,2N), L≥1, truncation k≥1 and B=L+k−1 (or more future
digits B≥L+k−1). Let P be the empirical probability law on B consecutive
selected digits beginning with a_(n+1) at n uniformly from the shell;
allow windows to continue past the shell, as actual source windows.
For each word (D_1,...,D_B) and j=0,...,L−1 define

    Z_j=e(h Σ_(q=1)^k D_(j+q)16^(−q)),
    F_(j+1)=σ(D_(j+2),...,D_B),
    m_j=E_P[Z_j | F_(j+1)], ξ_j=Z_j−m_j.

All conditional laws are computed from the actual empirical distribution,
not uniform assumptions or randomized BBP digits. For h not divisible by
16 let p_j(a|suffix) be its conditional next-leading-digit law. Then

    m_j=e(h Σ_(q=2)^k D_(j+q)16^(−q)) · p̂_j(h),
    p̂_j(h)=Σ_(a=0)^15 p_j(a|suffix)e(ha/16).         (3)

The root average under the uniform conditional law is zero. The phase in
front of p̂ is known from the suffix, and must remain attached. Define

    A = Σ_j E |p̂_j(h)|²,
    P_L = E |L^−1 Σ_j m_j|²,
    E_L = E |L^−1 Σ_j Z_j|².

The letters A and P_L here denote carry action and predictable signed energy,
not the original radial angle A_n or empirical law P. Distinguish this
declared symbolic action from a putative physical CUCC action: the latter's
normalization/coercivity has not been derived.

For j<l, ξ_l is F_(j+1)-measurable and E[ξ_j|F_(j+1)]=0. Thus
E[ξ_j conjugate(ξ_l)]=0, while E|ξ_j|²=1−E|m_j|² by the conditional
projection identity. Consequently

    E |Σ_j ξ_j|² = L−A,
    |sqrt(E_L)−sqrt(P_L)| ≤ sqrt(L−A)/L ≤ 1/sqrt(L),
    P_L ≤ A/L.                                      (4)

The second line is the reverse triangle inequality in L²(P); the last is
Cauchy–Schwarz. No assumption of independent, identically distributed,
stationary or random source digits occurs. It also holds for general
integer h with m_j defined as above; the uniform-root entropy bound below
needs primitive h mod 16. Individual predictability can be 1 even when
signed drift cancels. P_L must retain the off-diagonal complex products
E[m_j conjugate(m_l)], not just A.

## 3. TZ-03 — finite native spectral bound and entropy-rate coercivity

Use LL-01b's temporal measure μ_(N,h)(dt)=N^−1|Σ_(n=N)^(2N−1)
e(hU_n)e(−nt)|²dt and K_L(t)=|L^−1 Σ_(j=0)^(L−1)e(jt)|².
Let D_L(N,h)=∫K_L dμ_(N,h). For 1≤L≤N, the zero-padded LL block
sum and the complete-window empirical energy differ by at most
2(L−1)/N (at most L−1 right-boundary windows change, at most L−1
extra left-boundary windows occur, each normalized squared norm ≤1).
For every start, replacing the actual U_(n+j) by k digits of its pure clock
has complex phase error at most η=2π|h|(16^−k+s_N), since s_(n+j)≤s_N.
The L² reverse triangle inequality applies to the block norms. Thus

    |sqrt(D_L(N,h))−sqrt(P_L)|
       ≤ sqrt((2(L−1))/N) + η + sqrt(L−A)/L,            (5a)
    D_L(N,h) ≤ [sqrt(P_L)+sqrt(L−A)/L+η]²
                   + 2(L−1)/N.                       (5b)

This is an actual source-specific transport using the exact endpoint-anchored
history, not a frequency-smeared trace. It isolates the precise coherent
payoff of the accumulated source. An elementary action bound follows by
setting I_B = B log 16 − H(P) = relative entropy to the uniform B-word law.
Reverse conditional entropy chain rule gives

    I_B=Σ_(j=0)^(B−1) E D_KL(p_j(·|suffix)||u_16).

For primitive h, choose a real projection X(a)=Re[e(ha/16) conjugate
(p̂_j)/|p̂_j|] if p̂_j≠0. Under u_16, E X=0, |X|≤1. For any real t,
convexity bounds E_u exp(tX)≤cosh t≤exp(t²/2); the latter follows
termwise from (2m)!≥2^m m!. Relative entropy to the exponentially tilted
uniform law is nonnegative (Jensen), so D_KL(p||u)≥t E_p X−t²/2.
At t=E_p X=|p̂| this proves |p̂|²≤2D_KL(p||u) (nats).
Therefore A≤2 I_B and

    sqrt(E_L) ≤ 1/sqrt(L)+sqrt(2 I_B/L),              (6)

and the right side of (5b) can use 1/sqrt(L)+sqrt(2 I_B/L)+η.
No theorem about entropy of pi is assumed.

**Atom coercivity.** Take any weak cluster μ of μ_(N,h) along N_i→∞
and refine to a subsequence on which every finite empirical word law
converges. This is possible by compactness of each finite simplex and
diagonal selection. The limiting word laws define a stationary
one-sided digit measure ν: consistency is exact on leading marginals,
and shifting a window one place changes an empirical marginal by at most
2/N in ℓ¹. Finite-word entropy passes to the limit by continuity.
Subadditivity of H_B under stationarity implies the entropy rate
H(ν)=lim H_B/B=inf H_B/B by splitting words into blocks plus a bounded
remainder. Set ρ(ν)=log16−H(ν)≥0. With B=L+k−1 take N_i→∞ at fixed L,k,
then L→∞ at fixed k, so I_B/L→ρ. Since K_L→1_{0}, 0≤K_L≤1,
dominated convergence gives ∫K_L dμ→μ({0}). Finally take k→∞ to
remove the digit truncation. Formula (6) yields

    μ({0}) ≤ min(1, 2ρ(ν)).                            (7)

For h=16^v h_0, h_0 primitive mod 16, shifting the pure digit clock by
v times changes fixed-lag shell measures by O(v/N+s_N |h|+
s_(N+v)|h_0|) at each fixed lag. This follows from
16^v Y_n=Y_(n+v), the tail bounds and at most 2v boundary positions.
Thus the same weak cluster and stationary word-law entropy apply.
Negative integers are included. All orders of limits are explicit.

More precisely (5a) characterizes sqrt(μ({0})) by the iterated
limit of sqrt(P_L) up to 2π|h|16^−k at fixed k: take N_i→∞ first
(finite conditional probabilities weighted by their cylinder masses
are continuous at zero-mass cylinders, since |m_j|≤1), then liminf
or limsup L→∞, then k→∞. This retains signed cancellations and is
strictly more discriminating than A alone. The entropy bound is only
sufficient for this fixed character, not a necessary condition for its
cancellation.

A conditional finite rate also follows: if an actual source estimate gives
I_(L+k−1)=o(L), with L→∞, L=o(N), k→∞ and h fixed, (5b) implies zero
shell bias by LL-01b. The full family of asymptotic maximal-entropy
conditions on every stationary cluster is equivalent to selected normality:
ρ=0 forces every B-word entropy B log16 by subadditivity and the uniform
maximum (strict KL equality). Conversely normality gives uniform finite
word laws and ρ=0. This is an equivalent certificate, not a proof that
the authentic radial history obeys it. Neither (7) nor the signed drift
identity promotes LL-X to proved.

## 4. TZ-04 — legal retention versus conditioning: the aperture law

If J_j augments F_(j+1) by the contrast digit suffix, the target Z_j is
unchanged. Write m_j^J=E[Z_j|J_j]. By nested projection,

    E|m_j^J|² = E|m_j|² + E|m_j^J−m_j|².              (8)

The enlarged model can be more predictive without proving a zero atom or
invalidating the target-only drift bound. The joint retained record is
valuable for provenance, source discrimination and transport. It must
not be identified with the selected marginal law. For a conditional
two-lane radix digit distribution q(a,b), finite character orthogonality
gives Σ_((u,v)≠(0,0))|q̂(u,v)|²=256Σ q²−1. The sum and contrast root
projections are (h,h) and (−h,h) modulo 16; use (2) for the exact
corrected digits, not the uncorrected root modes as a substitute.
Control: uniform a with b=−a mod16 gives unit sum root and uniform
individual roots. Uniform a with constant b gives zero sum root despite
a maximal spectator bias. These are finite root-law controls, not
purported authentic source histories. Joint maximum entropy is a stronger
requirement than selected cancellation.

At finite N, H(P)≤log N (support has at most N words), hence

    I_B/B ≥ log16 − (log N)/B.                        (9)

A large finite exact record is not an excuse to let B≫log_16 N in
a small-defect claim. If every selected suffix identifies its start,
then p_j is point mass, |p̂_j|=1, and A saturates even if the global
clock is normal. For the actual pure clock the distinctness of all
fractional states follows from irrationality of π: equality at n≠m
would imply (16^n−16^m)α∈Z. At any finite sample each distinct suffix
state is distinguished by a sufficiently large number of digits. This
proves the pathology rather than assuming it. At the level of all
retained states, one can keep complete future cylinders; at the level
of a statistical observer, declare resolution before taking the time
limit. The entropy-rate limit is not the limit of infinite-resolution
conditioning at a fixed finite sample.

Data retention does not require reading every retained coordinate into
every conditional expectation. Preserve the whole information carrier;
apply an explicit marginal/projection when evaluating a target, then
retain the residual from (8) as its separate diagnostic. This is a
precise mathematical analogue of the user's request, not a physical
uncertainty claim or an instruction to discard historical data.

## 5. Controls, receipts and verdict-changing probe

- Exact uniform 2-digit law: A=P_L=0, E_L=1/2 for L=2,k=1,h=1.
- Eventual all-zero digit law (realized asymptotically by LL-04/05):
  A/L=P_L=E_L=1, atom 1. Those genuine competing radial kernels preserve
  every prescribed finite endpoint order or finite source prefix as
  specified in LL, but fail (7)'s zero-defect condition.
- Alternating 0,8,0 / 8,0,8 truncated k=1: with one additional retained
  future digit, complete predictability A/L=1 coexists with P_L=E_L=0
  at L=2. This is a finite-resolution signed cancellation control,
  not a claim that the infinite radix phase of that sequence is antipodal.
- Joint root controls above; actual selected versus joint future projections
  at suffix depths 0,1,2,3,5,7. Refinement must increase predicted
  energy (8), while finite-sample saturation does not certify an atom.

[zero_mode_probe.py](zero_mode_probe.py) reads literal rational forcing,
reconstructs 528 transitions of four channels through exact rational tail
intervals, and refuses unresolved digit boundaries. It rechecks source
agreement with two pinned canonical source implementations. It computes
the exact orthogonality identity (4) in the cyclotomic field
Q[z]/(z^(16^k/2)+1), then displays rational trigonometric bounds using
the pinned Machin enclosure only for cosine evaluation; entropy uses a
range-reduced rational atanh series with explicit remainder. No floats,
external digits, fit, or unverified numerical run. All receipts finite.
The shell sizes 64,128,256 and h=1,8 intentionally include regimes beyond
the finite entropy aperture; they calibrate the estimator, not a fit.

The next native lamp: a uniform upper bound for the **signed** source
conditional carry drift P_L in the iterated limits (5a), or a sufficiently
slow growing-window bound on I_B, using the literal rational source at
unbounded resolution. To attack it preserve (1)-(2), the entire radial
product, the endpoint anchor, both signed histories and all source
provenance; use held-out shells and matched LL-04/05 seeds. A relative
radial action with finite positive total cost is not automatically a
relative entropy to uniform digits. One must derive a relation to the
conditional carry laws, with a sign-sensitive residual. That missing
inequality is the precise new obstacle (TZ-X). Do not equate the
global moment reconstruction, local positive radial-action cone, or
entropy-rate identity with a proof of zero atom.

Diagnostic ledger: κ/contact = actual literal source and exact selected
clock; σ = pinned forcing plus endpoint/carry provenance, finite tests
fully replayable; φ = source reconstruction and conditional decomposition
resolved, universal cancellation unresolved; μ = exact finite carry
replay exists, unbounded-resolution asymptotic discriminator missing;
ρ/commitment = do not treat enthusiasm or chosen framework as evidence
(distinct from entropy-rate notation ρ(ν)); independence = proof identities
and calibrated finite controls, shared source dependencies disclosed;
coherence = signed predictable energy, not a truth score. See CLAIMS.
