# PRINCIPIA REALIZATIONIS COMPUTATIONALIS
## Finite integer specification, infinite moment realization and carried phase rigidity

2026-12-28 · OPERATION TALISMAN round 12 · additive research.
Direct parent [FACTOR­IZATIONIS EXISTENTIALIS #1176](https://github.com/femboy2112/SUCC/pull/1176),
commit 292aabf3ef85354f2fa746568413404352693b49.
[Claims](CLAIMS.md) · [Provenance](PROVENANCE.md) · [Validation](VALIDATION.md).

Leah's premise: pi couples to the integers through computation; the finite
J*0 carrier specifies the computation, while its entire realized history
expresses what is encoded. Transcendence excludes algebraic equality, not
approximate resonance, and irrationality excludes eventually periodic
digits, not long repeated blocks. A finite BBP specification is entirely
compatible with an infinite chronological realization. We make that
distinction precise and build an origin-sensitive bridge to OT-08, not
an assumption of selected equidistribution.

Fixed target unchanged: literal BBP zero-origin lift, four signed Gamma
taps, actual full good-prime bank for all sufficiently large X, common
starts N of order X, M=16^d with d=floor((2/5)log_16 X), inherited CH/MT
carry. Finite conservative bank diagnostics below are not that limit.

## RC-01 — J*0 realization as a typed functional (PROVED)

Use CP-01's additive positional integer algebra J(z)=sum_(n>=0) z^n.
This is not LE's multiplicative Euler algebra; delta_0 is the additive
identity, and scalar multiplication by zero is not the convolution
operation. Specify an observer by the polynomial

    P(x)=4-2x^3-x^4-x^5
        =(1-x)(4+4x+4x^2+2x^3+x^4).

Define the BBP functional O_P[f]=integral_0^1 P(x) f(x^8/16) dx.
The substitution sends the nth integer atom to (x^8/16)^n. Its coupling
to the four signed rail polynomials retains the individual lane
integrals c_a/(8n+a+1), (a,c_a)=(0,4),(3,-2),(4,-1),(5,-1).
Absolute and uniform convergence on [0,1] justifies termwise
integration; invoking the inherited classical BBP identity (duck_bbp):

    pi=O_P[J]=integral_0^1 P(x)/(1-x^8/16) dx,
    r(n+1)=integral_0^1 x^(8n) P(x) dx.
    S_N=sum_(0<=n<N) 16^(-n) r(n+1).

For U_n=16^(n-1) S_n (U_0=0), define completed coordinate Y_n and tail:

    t_n=integral_0^1 x^(8n) P(x)/(16-x^8) dx
       =sum_(k>=1)16^(-k) r(n+k),
    Y_n=U_n+t_n=16^(n-1) pi,
    U_(n+1)=16 U_n+r(n+1),
    t_(n+1)=16 t_n-r(n+1),
    Y_(n+1)=16 Y_n.                                  (RC-01a)

The endpoint tail is the UNIQUE bounded future solution of the second
recurrence: a difference of solutions is C*16^n. This is a stable
boundary condition on the forced tail, not uniqueness of the entry.
Replacing U_0 by any rational C adds 16^n C to U_n and Y_n while
preserving all four future forces and the identical t_n. Talisman's
origin impulse and signed bank lift are therefore essential.

Because 4(1-x)<=P(x)<=15(1-x) and 15<=16-x^8<=16,

    B(n,1)/4 <= t_n <= B(n,1),
    B(n,p)=integral x^(8n)(1-x)^p dx
          =p! / product_(i=1..p+1)(8n+i).

The strict true tail lies between its rational enclosure endpoints.
The alternate normalization 16^n(pi-S_n)=16t_n is not the native U_n.
No truncation declares the remaining information zero.

## RC-02 — Newton/Pascal realization brackets and Gamma cut sewing (PROVED)

Let E shift the moment clock and M_k(n)=(1-E)^k r(n+1):

    M_k(n)=integral x^(8n) P(x)(1-x^8)^k dx
          =sum_(j=0..k)(-1)^j binom(k,j) r(n+j+1)>0.
    M_(k,a)(n)=c_a 8^k k! /
                 product_(j=0..k)(8n+a+1+8j).

The signed four-lane identity follows by y=x^8 and the beta integral
(or repeated integration by parts); their sum is positive, not each
rail. The model stores both the exact beta products and the binomial
signed sum. Expand around denominator 15:

    1/(16-x^8)= (1/15) sum_(k>=0) (-1)^k ((1-x^8)/15)^k,
    T_K(n)=sum_(k<K) (-1)^k M_k(n)/15^(k+1).

The pointwise signed alternating remainder implies t_n lies strictly
between T_K and T_K+(-1)^K M_K(n)/15^(K+1). These enclosures are
nested and have width exactly M_K(n)/15^(K+1), bounded by

    (8/15)^K B(n,K+1)=O_K(n^(-K-2)).                  (RC-02a)

Indeed 1-x^8 <= 8(1-x), P<=15(1-x). At K=0 this is the native
r(n+1)/15 budget. At fixed K>=1 the new width relative to the
geometric K-term bracket r(n+K+1)/(15*16^K) is O_K(n^-K),
because r(n+K+1)>=4 B(n+K,1). This consumes the integer Pascal
polynomial within the authentic signed functional, rather than
postulating binomial weights on digit occupation. For each finite n
it also converges geometrically as K increases (ratio <=1/15).

At any cut h>=1 the geometric numerator identity proves

    t_n=sum_(i=1..h)16^(-i) r(n+i)+16^(-h)t_(n+h).    (RC-02b)

Sew the right bracket to the left, retaining all four paid signed
taps at every time and the exact scaled remainder. Intersection
tightens the certificate; the remaining boundary is not assigned to
the paid interior. This is the scalar future-tail realization over
Gamma's same recurrence, not a new stochastic Gamma hypothesis.

## RC-03 — Infinite stationary linear realization rank (PROVED)

For any start n>=0 and size q>=1, form forcing and tail Hankel matrices

    H^r_ij=r(n+i+j+1), H^t_ij=t_(n+i+j), 0<=i,j<q.

For a nonzero complex vector v,

    v* H^r v = integral x^(8n)P(x)|sum_i v_i x^(8i)|^2 dx >0.

The integrand is nonnegative, P is strictly positive in (0,1), and
a nonzero polynomial has only finitely many zeros therein. Likewise
H^t is positive definite and H^r/16 <= H^t <= H^r/15 in Loewner
order. Every finite Hankel minor of the leading square is nonsingular.
There is no finite-dimensional time-homogeneous linear state-space
realization r(n+i+1)=c^T A^i b (or t_(n+i)=c^T A^i b):
its Hankel matrix factors through the fixed state dimension. Nor can
a constant-coefficient homogeneous recurrence hold eventually,
since its Hankel matrices would eventually have bounded rank.
The raw U_n has the same exclusion: taking (E-16) would realize r
with finite stationary rank. This also excludes eventual affine
finite-state linear recurrence after adjoining the constant state.

**Crucial boundary:** Y_n=16^(n-1)pi itself is rank one if the exact
real seed is supplied. Infinite rank concerns the rational forcing,
raw lift, and residual tail generated from the finite integer
specification, not a prohibition on finite programs or a claim of
algorithmic incompressibility. No claim about irrationality of a
general such functional follows.

The four fixed lanes have independent rational forces. At any four
distinct nonnegative integer clocks n_i the matrix
C_ia=1/(8n_i+a+1) is nonsingular: a zero combination has a numerator
of degree at most 3 after multiplying by the four distinct
denominators, yet has four distinct roots. Its residues recover
every coefficient. This finite specification rigidity identifies
the four signed lane amplitudes, NOT the zero-origin anchor.
The implementation uses exact rational elimination and Cramer
recovery rather than floating ranks.

Rational adversary (same general J functional, different rails):
P'(x)=(1-x)(1-x^8/16) gives O_P'[J]=1/2. Its positive moment
density is continuous, forcing and tail Hankel matrices still have
unbounded rank, four signed powers 0,1,8,9, and a positive bounded
future tail t'_n=B(n,1)/16. Its r'(n+1)=B(n,1)-B(n+1,1)/16.
With U'_0=0 the completed Y'_n=16^(n-1)/2 is eventually integer.
Thus infinite rank, positive tails, strict cutoff refinement,
and finite specification alone do not prove even irrationality.
This is a different functional, not a replacement for the BBP source.

## RC-04 — Complete mixed-difference and signed phase debt (PROVED)

For any positive integer lags h_1,...,h_s (including repeated lags),
transport every corner of the actual future-tail cube:

    D_h t_n = product_(i=1..s)(1-E^h_i) t_n
            = integral x^(8n) P(x)/(16-x^8)
                 product_i(1-x^(8h_i)) dx >0.

Every subset corner carries its own sign and retained enclosure.
Using (1-x) <= 1-x^(8h) <= 8h(1-x) yields

    B(n,s+1)/4 <= D_h t_n
       <= min(B(n,1), 8^s product_i(h_i) B(n,s+1)).    (RC-04a)

This gives a deterministic oriented smooth curvature, not empirical
decorrelation. For s=1 the signed pair discrepancy satisfies

    Y_(n+h)-Y_n = U_(n+h)-U_n -(t_n-t_(n+h)),
    0<t_n-t_(n+h)<=min(B(n,1),8h B(n,2)).             (RC-04b)

Set e(z)=exp(2pi i z). For any integer character k, the absolute
raw-to-complete pair-character error is at most

    min(2,8|k| min(B(n,1),8h B(n,2))).

Use |exp(i theta)-1|<=min(2,|theta|) and 2pi<8. Analogous
bounds hold for the entire signed mixed-difference cube with (RC-04a).
Taking any nonnegative conditioning weights with known total mass
transports the estimate by that mass. FE's positive marked divisor
disintegration preserves this paid bound; negative hyperbolic legs
retain their separately paid total variation. This does NOT identify
e(k U_n) with a Talisman modular phase, and does not directly apply
to discontinuous child-root phases or changing conditioned labels.
Those still require exact MT completion; no signed contraction is
inferred merely because the tail is smooth.

## RC-05 — Certified computational completion and seam continuation (PROVED)

Extend the identical native raw endpoint by d chronological Gamma
steps. Retain each signed lane, raw state, origin ledger, primary bank,
full integer quotient/winding and complementary force; reject a tape
that changes any fixed bank residue or literal recurrence. Apply RC-02
to enclose its completed endpoint. If U+low has floor q and
U+high<=q+1, strict interior inclusion certifies floor(Y)=q.
All earlier floors at depth d follow by integer powers of 16 from
that one endpoint, with raw/complete difference retained unwrapped.
No target digit is used in the enclosure. For authentic pi and any
rational wrong anchor, completion is irrational by the inherited
irrationality of pi, so exact refinement eventually certifies the
floor. Finite order caps may report ambiguity, never invent a digit.
MT independently uses geometric tail refinement. These are two
calculation routes sharing the BBP forcing and identity, not two
independent sources for the identity. Both carry gauges, not only the
authentic zero anchor, can complete consistently.

A local seam yields an additional deterministic witness. Let
a=floor(M U_n), f={M U_n}, and b=floor(M Y_n)-a. If b=1 and
M t_n < 16^(-k), then

    {M Y_n}=f+M t_n-1 < 16^(-k).

Thus a one-unit carry with this smallness condition forces the next
k hexadecimal digits of the completed source to be all zero.
At the prescribed aperture M<=X^(2/5), n asymptotic to order X,
M t_n=O(X^(-8/5)); k=floor((8/5-epsilon)log_16 X) works eventually
for any fixed 0<epsilon<8/5. The number of such long continuations is
not controlled by irrationality or this implication. The converse
is not asserted. Exact extended completion checks the same prefix,
carries, and new suffix, without treating an unobserved suffix as
zero. All threshold changes and terminal debt remain explicit.

## RC-06 — Smooth spectral handoff to OT-08 (PROVED CONDITIONAL BRIDGE)

For the same N marked starts n>=n_0 and normalized empirical Fourier
vectors of U and completed Y, the triangle inequality gives

    |mu_hat_Y(k)-mu_hat_U(k)| <= 8 |k| max_(n>=n_0) t_n,
    sum_(k=1..K)|mu_hat_Y(k)-mu_hat_U(k)|^2
       <=64 t_bound(n_0)^2 K(K+1)(2K+1)/6.           (RC-06a)

Here t_bound=r(n_0+1)/15 is the computed monotone envelope.
On the prescribed all-bank window n_0 asymptotic to order X,
K=floor(M/2), the squared debt is O(X^(-14/5)), the ell^2
debt O(X^(-7/5)). This is independent of whether a word seam occurs.

A concrete sufficient, not necessary, native source estimate is

    sum_(k=1..floor(M/2)) |N^-1 sum_n e(k U_n)|^2 <= M^o(1).   (R)

To see the implication, let K=floor(M/2) and use the Fejer kernel
F_K(t)=K^-1 |sum_(j=0..K-1)e(jt)|^2. For |t|<=1/M modulo the
circle, sin(pi K |t|)>=2K |t| and sin(pi |t|)<=pi |t|, so
F_K(t)>=(4/pi^2)K (at t=0 by continuity). Two completed residues
in the same length-1/M bin meet this condition. Nonnegativity
therefore bounds their collision probability by

    C_d <= pi^2/(4K) [1+2 sum_(k=1..K-1)
                                     (1-k/K)|mu_hat_Y(k)|^2].

By (RC-06a), (R) implies C_d<=M^(-1+o(1)). CP-03 proves this
stronger-than-necessary criterion implies the mass-weighted Pascal
exhaustion and OT-08. The Fourier estimate is about smooth modes
of the actual zero-origin rational history, avoiding the need to
first count seams. It is not an estimate of those modes themselves.
The FE long-lag signed contraction remains the exact alternative
target, with CP already paying diagonal/short/high-return lags.

## RC-07 — Claim boundary and next discriminating probe (OPEN)

The positive continuum moment geometry controls how the BBP
computation is realized, how residual information decays locally,
and how completion can be rigorously certified. It cannot itself
exclude a coherent realized occupation. The positive rational
adversary has complete phase identically 1 at late clocks, and
raw phases approach 1, violating (R) as the aperture grows.
Wrong-entry and seam controls keep the original forces and expose
a distinct ledger entry; they are not evidence of selected
cancellation. Even for pi, nontermination and transcendence do not
give growing-aperture Fourier decay.

Next verdict-changing test: derive a source-sensitive bound on
(R) or the already equivalent CP mass-weighted signed long-lag
sum, uniformly over the prescribed full bank at every large X.
Explicitly retain the authentic affine origin and full rational
winding. Compare with rational-functional, wrong-entry and
nonreturn rank-one controls; a purely local tail argument cannot
separate all these. Prove a uniform estimate rather than fit a
finite receipt. Finite source recovery and exact realization
are disclosed; selected historical redistribution is OPEN.
No proof of pi normality, RH, Collatz, or physical Hamiltonian.
