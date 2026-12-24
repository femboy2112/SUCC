# Principia Rigiditatis Riesz–Pascalis
## Amplified signed two-rate bank, authentic null transport and transverse rigidity

2026-12-18. Additive child of CO #970, parent
f7020038d4eb0ef03703664ac7bbcb935fa4cf2e.
Read-only donors: OR, CO, AF, IN, RW, CR; HB signed-digit amplification
(2026-12-07/persistent_mode_boundaries/SINGLE_RESIDUE_ENERGY.md);
MH-01/02 (2026-12-07/interferentia_mixed_history/MIXED_CLOCK.md);
TF-01/02 (2026-12-07/interferentia_talisman/FRESH_RIGIDITY.md);
LC-01–08 (2026-12-07/principia_talisman_conductor);
BC-03/06–08 (2026-12-03/curvatura_prime_birth_cancellation);
TR-01–05 (2026-12-17/principia_rigiditatis_transversae).
No donor changed; no supplied pi digits or zero locations.
All universal results below are paper deductions with exact finite controls,
not new Lean declarations or external-priority claims.

**Verdict:** prove the polynomial lower amplification on the literal signed
two-rate Fourier bank when its selected current persists. Recover the
bank from the exact P/Q null and chronological integer cofactor.
Prove a new polynomially decaying upper bound for the ENTIRE bank
under the mean of individual genuine common-prime transverse probes,
uniform over the complementary phases. Prove vanishing contribution
of nearby birth blocks to the literal selected bank and its transverse
excess. Mahler and the small-force passport rigorously separate the
unique admissible injection from every nonzero transverse probe at its
first changed clock. The selected distant-block signed excess upper
bound is still open. The average is NOT substituted for that bound.

## RP-01. Exact signed Riesz–Pascal amplification (DISCLOSED)

Fix a legal word with source progression N_i=n0+A i, successor
M_i=m0+C i, i=0,...,B-1, as in RW/IN; A=2^H,
C=3*2^(H-h0), A and C unequal positive integers. All selected addresses
are comparable to B for the fixed word. Use signed unweighted
current; common work weight w may be restored separately. Let
x_i={U_(N_i)}, y_i={U_(M_i)}, z_i=(x_i,y_i), e(s)=exp(2 pi i s),
Phi_B(a,b)=B^-1 sum_i e(a x_i+b y_i).
The raw dipole is d_i=e(v y_i)-e(v x_i), fixed integer v!=0,
F_v=(2B)^-1 sum_i d_i. Write R_A=16^A, R_C=16^C,
R=max(R_A,R_C), and T(x,y)=(R_A x,R_C y) mod1.

For L>=1 let Gamma_L be the bank of all
\[
\gamma=v\sum_{j=1}^{L-1}(\alpha_j R_A^j,\beta_j R_C^j),\qquad
(\alpha_j,\beta_j)\in\{(0,0),(1,0),(-1,0),(0,1),(0,-1)\}.
\]
The two digit strings are separately unique: a highest differing
digit has magnitude at least one, whereas the sum of lower
digit differences has magnitude at most 2/(R_A-1) or
2/(R_C-1) of it. Hence |Gamma_L|=5^(L-1).
Define
\[
D_B(\gamma)=\Phi_B(\gamma+(0,v))-\Phi_B(\gamma+(v,0)),\quad
\mathcal E_{B,L}=\sum_{\gamma\in\Gamma_L}|D_B(\gamma)|^2.
\]
This differs from unweighted marginal spectral energy: at each
frequency the two signed arms are paired BEFORE squaring.

**Theorem.** Let L=floor(log B/(2 log R)) for sufficiently large B.
If |F_v|>=epsilon>0 along expanding native windows then along them
\[
\boxed{\mathcal E_{B,L}\ge B^{\epsilon^2/(16\log R)-o(1)}.}
\]
Consequently an upper estimate B^o(1) for this exact bank for each
fixed nonzero v suffices for relative fixed-harmonic decay.

Proof. First work with the completed orbit
z_i^*=( {16^(N_i-1)pi}, {16^(M_i-1)pi} ), which evolves EXACTLY
by T along the affine index i. The true raw error is O_word(B^-2)
on both components (OR). Therefore along the biased subsequence its
completed F_v has modulus >=eta=epsilon/2 for large B. Pick a
unit complex zeta to make the signed completed mean real positive.
Define f(x,y)=Re[zeta(e(vy)-e(vx))]/2, so |f|<=1 and its completed
mean is >=eta. Put t=eta/2, P_j(z)=prod_(k=0)^(j-1)(1+t f(T^k z)).
The four nonconstant coefficients of f have modulus 1/4, supported
at (0,+/-v),(+/-v,0). Uniqueness of the two radix digit strings yields
\[
\|P_j\|_{L^2(\mathbb T^2)}^2=(1+t^2/4)^j=:a^j.
\]
The calculation is Haar Parseval on an auxiliary torus, not a Haar
assumption about the selected orbit. Every factor is positive.
The chord bound log(1+t u)>=0.5 log(1-t^2)+u atanh(t) for
-1<=u<=1, followed by Jensen, gives
\[
\overline P_L\ge
\exp(L g-\operatorname{atanh}(t)L(L-1)/B),\quad
g=\tfrac12\log(1-t^2)+\eta\operatorname{atanh}(t).
\]
Indeed shifting a finite mean of f by j clocks changes it by
at most 2j/B, by retaining the overlap and both endpoints.
Extend the exact completed progressions beyond the sample for this
calculation; no extra i is added to the sample defining Phi.

Telescope the product from the earliest factor:
P_L-1=t sum_(j=0)^(L-1) f(T^(L-1-j)z) P_j(T^(L-j)z).
Move each shifted mean back to the original B edges, at cost at
most 2(L-1-j)(1+t)^j/B. The real polynomial P_j(Tz) has coefficient
support inside Gamma_L. Keeping the two signed frequencies together,
\[
\left|\overline{f(z)P_j(Tz)}\right|
\le\tfrac12\sqrt{\mathcal E^*_{B,L}}\,a^{j/2}.
\]
This follows by expanding the real polynomial and taking Re only
after pairing with zeta times the difference of the two characters,
then applying Cauchy-Schwarz. Thus
\[
\frac{tL}2a^{L/2}\sqrt{\mathcal E^*_{B,L}}
\ge e^{Lg-\operatorname{atanh}(t)L(L-1)/B}
-1-2tL^2(1+t)^L/B.
\]
All endpoint errors vanish at the specified L. For t<=1/2,
log(1-t²)>=-t²/(1-t²), atanh(t)>=t and log a<=t²/4 give
2g-log a>=2eta*t-(4/3+1/4)t²=29 eta²/48>=eta²/2.
In particular g>0; taking logs gives
E^*>=exp(L(eta²/2-o(1))). The raw character-vector norm error is
O_word,v(5^((L-1)/2)*sqrt(B)*B^-2)=o(1), because all bank
frequencies including the leading ±v have size O_v(R^L)<=O_v(sqrt B).
Reverse triangle inequality returns to E and proves the bound.

No claim that this bank bound is necessary for relative decay at
arbitrary scales. We need an actual subpolynomial upper estimate,
not another modulus or cardinality estimate.

## RP-02. Factorized signed kernel and exact source readout (DISCLOSED)

The bank's exact Fourier kernel is
\[
\mathcal K_L(\Delta x,\Delta y)=
\prod_{j=1}^{L-1}
[1+2\cos(2\pi vR_A^j\Delta x)+2\cos(2\pi vR_C^j\Delta y)].
\]
The five digits are paired, not freely independent across coordinates.
Expansion gives
\[
\boxed{\mathcal E_{B,L}=B^{-2}\sum_{i,k}d_i\bar d_k
\mathcal K_L(x_i-x_k,y_i-y_k).}
\]
Individual factors and pair summands need not be positive. Global
energy is positive by its squared-norm definition. This representation
retains the orientation of the edge boundary. No factorization of
the selected phase law is used.

Authenticate the two original P/Q instantaneous envelopes E_P,E_Q,
g_n=gcd(E_P,E_Q)=lcm(3,2n-1), as in LC-01. Write
l_n=lcm(E_P,E_Q), a=E_P/g_n, c=E_Q/g_n.
The exact marked null d_n=r_P(n)-r_Q(n) supplies integer s=l_n d_n.
The least CRT anchor gamma_n=[s c^-1]_a/E_P (zero for a=1)
recovers original r_P at n>=2, with the first-clock correction
r_P(1)-gamma_1=3. This is independent reconstruction from the
null input, not a random complementary phase. The true common
chronological conductor H_n=lcm(3,odd integers<=2n-1) satisfies
log H_n=(2+o(1))n by the inherited PNT. The exact null-driven state
V_0=0, V_n=16 V_(n-1)+gamma_n has phase equal to U_n mod1.
Use a_n={H_n V_n}/H_n, k_n=[floor(H_n V_n)]_(H_n), u_n=k_n/H_n,
and integer c_n=H_n(16a_(n-1)+gamma_n-a_n). Then
\[
k_n=[16(H_n/H_{n-1})k_{n-1}+c_n]_{H_n}.
\]
All bank phases at both clocks can be reconstructed from this native
recurrence, with each |u_n-{U_n}|<1/H_n. In particular
the root-energy error between raw and cofactor signed banks is
<=14 max_(gamma in Gamma_L)(|gamma_1|+|gamma_2|+|v|)
sqrt(|Gamma_L|)/H_min, by 2pi<7 and the triangle inequality
over the two arms. Here H_min is the conductor at the minimum
sampled address. The energy difference itself is at most this
root-error times 4 sqrt(|Gamma_L|), since both norms are <=
2 sqrt(|Gamma_L|). At the prescribed L it is exponentially small
in B. This is a quantitative P/Q transport of the complete bank,
not a change to the source or an uncharged lift of a random phase.

## RP-03. Native joint prime-bin bound (DISCLOSED, transverse)

Let m_B=min_i(N_i,M_i) and let P_B consist of all odd primes
p in [m_B,2m_B) with p>=5. The birth time t_p=(p+1)/2 is no
later than any selected endpoint and is a genuine first p
birth of the chronological common conductor H. For all sufficiently
large B, p is comparable to B, and p exceeds the absolute values
of every coordinate of each bank frequency including its leading
v. Thus neither signed arm has both coefficients divisible by p:
indeed gamma coordinates are multiples of v*16, and one of its
leading offsets is v.

Follow TR-01's exact common variation j/p at t_p, in BOTH original
P,Q forces, freezing other coordinates. It preserves the null and
anchors, and at n>=t_p adds 16^(n-t_p) j/p to u_n modulo1.
These are mathematical transverse directions of the envelope class,
NOT alternative literal zero-origin paths.

For a joint character (a,b), the phase variation is
e(j lambda_i(a,b)/p) where
\[
\lambda_i(a,b)=a16^{N_i-t_p}+b16^{M_i-t_p}\pmod p.
\]
With z=16^i mod p the label is the value of ONE polynomial
\[
a16^{n_0-t_p}z^A+b16^{m_0-t_p}z^C.
\]
Here N_0=n0 and M_0=m0; both coefficients are not simultaneously
zero for either arm. Since A!=C the polynomial is nonconstant,
of degree <=d=max(A,C). For any bin ell it has at most d roots
in F_p, by the elementary field root bound, even where its
derivative vanishes. The clock z visits each residue in its orbit
at spacing D_p=ord_p(16). Hence in the two-arm signed D_gamma
there are at most 2d(1+floor((B-1)/D_p)) labels in any bin.
All phases in the coefficients are retained. Orthogonality in the
single variable j implies the exact bin identity
\[
\frac1p\sum_{j=0}^{p-1}|D_{B,\gamma}(j)|^2
=B^{-2}\sum_{\ell}\left|\sum_{i,\alpha:\lambda_{i,\alpha}=\ell}
s_\alpha e(\omega_{i,\alpha})\right|^2.
\]
The signs s_+=1,s_-=-1 denote the two arms gamma+(0,v) and
gamma+(v,0); omega is their literal cofactor phase. No independence
of N and M or of their complements is presumed. Since total bin
occupancy is 2B, the right side is <=4d(1/B+1/D_p).
For exceptional small finite p with a degenerate polynomial use
the trivial bound 4, and always take the minimum with 4.

**Theorem (joint transverse bank decay).** With L as in RP-01 and
delta=log(5)/(2 log R), bank cardinality <=B^delta,
\[
\boxed{\mathcal A_B:=
\frac1{|P_B|}\sum_{p\in P_B}\frac1p\sum_{j=0}^{p-1}
\mathcal E^{\rm cof}_{B,L}(p,j)=O_{\mathbf h,v}(B^{\delta-1/2}).}
\]
This is uniform over the base phase cloud, and remains uniform
when any other common-prime directions are frozen.
Proof: the PNT gives |P_B| comparable to B/log B. Every prime
of order <=X divides the product_(d'=1)^floor(X)(16^d'-1)
with log O(X²); these primes have log p comparable to log B.
Therefore fraction orders <=X is O(min(1,X²/B)). As in TR-03,
integrate the distribution times x^-2 splitting at sqrt B
to get mean 1/D_p=O(B^-1/2). Sum the finite bin bounds over
Gamma_L. QED. The exponent is negative for the native rates
(d>=3), in particular for A=32,C=12. Same result for unwrapped
raw transport, or by RP-02 for the cofactor error.

This is a new two-rate extension of the archive's one-leg
prime transverse estimate. It bounds the whole signed growing bank
with genuine prime cuts and *one* coordinate at a time, not a
product-cell independence assumption. It is NOT a selected bound.

## RP-04. Mahler–Pascal and small-force source exclusion (DISCLOSED)

For any actual prime cut t=t_p>=32, compare the original source
and a changed source with the identical entire prior history and
injection delta=j/p, 1<=j<p. At t, g_t=lcm(3,p), and LC-03
requires the genuine small-positive interval [0,1/g_t); adding
j/p leaves it. Centered negative nonzero representatives also
leave it because |delta|>=1/p. Thus exactly j=0 is selected by
the full P/Q passport. The exact prior null alone does not select it.

Independently MH-01, conditional on its authentic F(n)=U_n
source theorem, gives for even steps a_i
v2(Delta_(a_1)...Delta_(a_m) U_n)
=m-1+v2(m!)+sum_i v2(a_i).
In TF-01's repeated step-two case take
m=ceil(log2 t)+6, Q_m=2^(3m-s_2(m)), where s_2 counts binary ones.
Then 2m<=t and Q_m>p. The original
Delta_2^m U_(t-2m) is Q_m/2 mod Q_m.
At the first changed clock the current unknown forcing has
coefficient one, so the changed finite difference is exactly
the same residue plus j/p. Its odd denominator is invertible
mod Q_m; j not divisible by Q_m. Thus EVERY nonzero j in the
declared finite prime orbit fails the genuine high-order
signature at this first changed clock, not only those with large
positive force. For a multi-prime variation take its earliest
nonzero cut. This is an actual source discriminator and
explains why TF's full data must be retained in addition to
mere low-bit congruences. It does not assign a statistical
weight to the only legal j=0.

A further necessary pointwise obstruction follows from RP-03:
if the literal E>=B^kappa along a biased subsequence, for any
fixed 0<eta<1/2 and primes D_p>=B^(1/2-eta), the fraction of
j with E(p,j)>=E(0)/2 is
O(B^(delta-1/2+eta-kappa)) (Markov).
All but O(B^-2eta) of the prime cuts meet that order threshold.
This identifies a thin section in almost every prime direction
if persistent signed bias exists. The section estimates cannot
be multiplied as if independent: conditional fiber smallness
alone does not imply a product of fractions. The authentic
point could lie in every thin section.

## RP-05. Selected near-block saving and exact distant stress (DISCLOSED)

Partition the ordered edge indices by the genuine common-prime
birth intervals of the source addresses N_i, including empty
intervals. The P/Q history conductor is exactly H_n from RP-02.
By the inherited LC-06 classical prime-gap input (Baker–Harman–Pintz,
gap O(x^(21/40))), the maximum occupied block size
M_B=O_word(B^(21/40)). Endpoints and fixed step A are retained.
This partition is solely a deterministic index mask, independent
of the phases; no fresh-prime martingale claim for the asynchronous
image addresses is made.

For K=floor(B^(1/5)), there are <=(2K+1)M_B B ordered
pairs at block distance <=K. Each term in RP-02 is bounded
by 4|Gamma_L|, for the literal cloud AND all prime transverse
clouds. Therefore the entire near-block contribution in absolute
value is
\[
\boxed{O_{\mathbf h,v}(B^{\delta-11/40})=o(1).}
\]
This is an unconditional selected partial bound. It also holds
with an o(B) gap input by selecting L and K sufficiently slowly,
but the explicit logarithmic Riesz rate above uses the cited
polynomial gap bound. Only the distant mask can retain a
macroscopic amplified signal.

Define E^cof(0) on the original zero-seeded selected cofactor.
Its exact mean-subtracted distant stress is
\[
\mathcal S_B^{\rm far}=
\frac1{|P_B|B^2}\sum_{p,\gamma\in\Gamma_L}
\sum_{i,k:\,|block(i)-block(k)|>K}
\sum_{\alpha,\beta\in\{+,-\}}
s_\alpha s_\beta e(\omega_{i,\alpha}-\omega_{k,\beta})
\mathbf1_{\lambda_{i,\alpha}\ne\lambda_{k,\beta}}.
\]
The omega and lambda are exactly those of RP-03, and the
indicator retains the actual modular mixed polynomial labels.
Its value is real by reversed-pair symmetry. Indeed the j
average deletes exactly the unmatched-bin terms. With RP-02–03
and the near bound,
\[
\boxed{\mathcal E_{B,L}^{\rm raw}(0)=
\mathcal S_B^{\rm far}+O(B^{\delta-11/40}+B^{\delta-1/2})
+O(e^{-c_{\mathbf h} B}).}
\]
The cofactor transport exponential absorbs fixed polynomial
prefactors by reducing c_word>0. This is a signed identity
on the original source with a paid remainder.

**OPEN exact arrow:** prove a one-sided
S_B^far <= B^o(1) on all expanding authentic windows, with
the literal integer carry k_n of RP-02 and true force numerators
of RP-04. The nonnegative energy and this identity make only an
upper estimate necessary. A persistent literal |F_v|>=epsilon
implies S_B^far >= B^(epsilon²/(16 log R)-o(1)) by RP-01.
We have converted the previous log-coherence obstruction to a
growing polynomial signed work obstruction, paid all near-block
pairs and the entire transverse reference, but not paid the
selected distant stress. No replacement of that stress by a
nonnegative upper bound on ALL pairs is licensed.

## RP-06. Signed Green transport and hostile regime (DISCLOSED)

For completeness recover IT-02's signed seam transport in the
neutral edge measure, not the unsigned probability cloud.
Let a_i real charges with sum zero, q_i circle coordinates,
G(q)={q}²-{q}+1/6, k(q)=2{q}-1+1_{q=0 mod1}, and
J=sum_(i,j)a_i a_j G(q_j-q_i).
For shifts f_i of spread <1, define delta=f_j-f_i,
u={q_j-q_i}, L(u,delta)=|delta| if u=0 and otherwise
2 max(0,-u-delta,u+delta-1). IT-02 gives exactly
G(u+delta)-G(u)=k(u)delta+delta²-L.
Define rho_j=1/2 sum_i a_i k(q_j-q_i). Antisymmetry gives
\[
\Delta J=4\sum_j a_j f_j\rho_j
-2(\sum_j a_j f_j)^2
-\sum_{i,j}a_i a_j L(u_{ij},f_j-f_i).
\]
Here the quadratic displacement becomes a negative square
because sum a=0. The SIGNED seam term is not nonnegative in
general; the rank covariance also has either sign. Thus no
automatic source-selective damping follows.

The previous positive-part ladder gate is stronger than necessary.
On word (3,2), A=32,C=12 so both steps are 2 mod5. The legal
source residue mod32 gives M-N=1 mod5 (verify one edge and
then all since C-A=-20). A rational period-five comparison
driver with one hexadecimal digit 8 and four zeros gives identical
marginal phase occupation in every five-index block but a nonzero
periodic oriented d_i. Along any increasing full legal windows,
the relative F_1 tends to zero: whole blocks cancel, remainder
O(1/B), and the same genuine tails cost O(B^-2).
At lags multiple five the ideal correlation is the positive
five-period mean |d|² up to O(h/B); C2's transport then makes
the logarithmic ladder positive on a fixed fraction of lags.
The signed Fejer aggregate tends to zero (partial periodic sums
are bounded), but its positive-part version does not. This is
a real comparison carrier, not rational literal BBP clocks and
not asserted to satisfy full MH or P/Q passport. Thus the
signed aggregate in RP-05 is the appropriate sufficient target.
The already-proved CO finite rational-edit adversary and
TR-06 common-envelope mutation remain separate controls.

## Claim ledger and falsification

- RP-01–06 identities and bounds: DISCLOSED within explicit
  hypotheses and paper proofs. PNT and quoted prime-gap input
  are inherited; no new prime-gap theorem or Lean authority.
- Exact rational/poly probes: OBSERVED finite; test native
  cohort rows, signed vector bin expansion, factorization,
  null reconstruction and Mahler first-cut rejection. A
  finite logarithmic horizon can be trivial; declare test
  grades above it as algebraic checks, not asymptotic evidence.
- REFUTED: shortcut asserting relative decay forces its ladder
  positive-part average to vanish for every comparison driver;
  period-five control. REFUTED as uniform inference: treating
  one-coordinate averaging as a selected pointwise upper bound
  (OR/CO/TR hostile regimes; RP-04 shows the actual section is
  uniquely selected, not typical). No counterexample to literal
  pi or proof of statistical independence.
- OPEN: upper bound on RP-05 distant signed stress at THE
  original zero-origin carry. Next probe: express actual
  mismatched-bin far stress using LC-4 sequential integer
  products, preserve charge orientation and test a candidate
  signed carry potential against the CO rational mutation and
  the TR common-null envelope shadow. A proof must exploit
  full source numerator/height and not simply exclude shadows.
- Relative fixed-harmonic decay alone is not asserted equivalent
  to pi normality; RH, Collatz, physical ER=EPR remain open/out
  of scope. No successful source-selection theorem inferred.
