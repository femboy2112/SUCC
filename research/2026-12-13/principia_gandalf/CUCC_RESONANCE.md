# PRINCIPIA GANDALF IV — multi-prime whitening and the irreducible selected CUCC resonance

2026-12-13. Additive continuation of [GA-14–18](CUCC_PRIMITIVE_COUPLING.md), [GA-08–13](OILY_MACARONI_ACTION.md) and [GA-01–07](README.md). Parent observed 6f57168c20afa867bef65b9002f6dd6468a67b04; main observed 4f36fefefd779962d8dd1f76a36e103bd8972408; PR #921 open draft. Author asks to prove cancellation in the selected cyclic diagonals, with CUCC load-bearing. The strongest faithful result here pays for the *transverse* mixed modes and all proper marginals of arbitrary fixed-order multi-prime couplings. The common resonant diagonal remains OPEN. No claim of pi normality, R0/R1, Collatz or physical gravity.

Read-only donors: [PE-04–07](../../2026-12-11/principia_periodorum/README.md), [Main XXIX normality frontier](../../../docs/PI_NORMALITY_FRONTIER.md), [source passport](../../../docs/principia/SOURCE_PASSPORT.md), [proof spine](../../../docs/principia/PROOF_SPINE.md), [PIN1–5](../../2026-12-11/principia_strepitus/PIN.md), [LC-09/10](../../2026-12-07/principia_talisman_conductor/SELECTION.md). PIN and LC already distinguish arbitrary-source decorrelation from the pinned selected character; SO-08 supplies synthetic high-order false friends. This packet proves a new selected multi-prime localization by using composite-modulus short sums, not a new proof of the external sum-product theorem. AGENTS.md and METHOD.md govern. No imports or canonical ledger modified. Classical ingredients and donor results receive their own credit.

## External instrument: incomplete powers, NOT complete-period averaging

J. Bourgain and M.-C. Chang, [Sum-product theorem and exponential sum estimates in residue classes with modulus involving few prime factors](https://doi.org/10.1016/j.crma.2004.08.007), C. R. Math. 339 (2004), 463–466, Theorem 2.5, page 466; [primary PDF](https://comptes-rendus.academie-sciences.fr/mathematique/item/10.1016/j.crma.2004.08.007.pdf). Checked the primary theorem and its standing modulus conditions on pp. 464, 466. Also [full proof paper, Corollary 4.5 and the following incomplete-sum warning](https://math.ucr.edu/~mcc/paper/122%20NewExp.pdf), pp. 42–43 of the authors' manuscript; its Theorem 4.1 supplies the multilinear estimate. These are imported analytic theorems, not locally reproved. The relevant consequence: if Q has a bounded number of prime factors, each large relative to Q, and the order of g mod each prime divisor exceeds Q^epsilon, then for a unit a mod Q and L>Q^epsilon the incomplete sum of e_Q(a g^s), 1<=s<=L, is bounded by C L Q^(-delta) for some delta>0. Constants depend on the fixed hypotheses. For one prime one may use PE-06, with its uniformity in the nonzero residue coefficient. The starting clock can be absorbed into the unit a. We do not substitute the order modulo Q for the individual order conditions; that substitution is not generally valid for incomplete sums.

Alternate derivation of the needed short interval consequence from Theorem 2.2 / full Theorem 4.1: take X={g^j:1<=j<=H}, H=floor(B^1/8), for a fixed number of good primes p~B. Each projection is injective because ord_p(g)>=p^1/3, so its maximum fiber is 1. With Q~B^r for fixed r, choose a sufficiently small fixed gamma, e.g. gamma<1/(1000r), to meet the full Theorem 4.1 size/fiber conditions. Average the original interval sum over shifts j_1+...+j_k for a fixed k supplied by that theorem. Shift endpoints cost at most 2kH unnormalized. The average inner phase is the multilinear product sum on X, divided by H^k, uniformly O(Q^-delta) for unit coefficient a g^n. Thus for intervals of length at least B^1/4 the relative boundary cost is O(B^-1/8); shorter pieces have total normalized cost O(B^-3/4) for a bounded number of pieces. This is a second application route to the same imported theorem, not independent provenance.

## GA-19 — simultaneous selected prime-rail equidistribution [PROVED LOCAL with external theorem]

Use the zero-seeded Gaussian logarithm source of PE-04/GA-17:

$$
V_0=0,\quad V_j=(1-i)V_{j-1}+1/j,\quad y_N=\operatorname{Im} V_{8N},\quad
Y_N=\{4y_N\}.
$$

Its error |y_N-16^N pi/4|<=3/(8N+1) and the one-clock transport to the literal four-pole BBP source are inherited from PE-04 and GA-17. All shell averages use actual N in I_B=[B,2B) and weight 1/B. Define the good set P_B={p prime:4B<p<=8B, ord_p(16)>=p^(1/3)} and P=|P_B|. PE-06/PNT imply P~4B/log B; the excluded small-order primes are O(B^(2/3)/log B). Define the scaled primary rail

$$
A_{p,N}=\frac{[4\,16^N(-1)^{(p-1)/2}a_{\lfloor8N/p\rfloor}]_p}{p},
\qquad (a_1,a_2,a_3)=(1/2,3/4,5/6).
$$

It is the unique p-primary part of 4y_N modulo one, with denominator p for sufficiently large B. The fractions are evaluated in the prime field before taking the residue. Retain all other components and clocks; no fresh prime randomization.

For each fixed r>=1 there are constants c_r,C_r>0 such that, for all distinct good p_1,...,p_r, any vector of integers h_i whose active entries are nonzero modulo their respective primes (omit entries h_i=0), and every subinterval J of I_B,

$$
\left|\frac1B\sum_{N\in J} e\left(\sum_{i=1}^r h_i A_{p_i,N}\right)\right|\le C_r B^{-c_r},
$$

provided at least one entry is active. If a nonzero integer coefficient is divisible by its prime, that rail can also be omitted; do not apply the bound if all coefficients vanish mod their primes.

Proof: split J at the at most 2r changes of floor(8N/p_i). On each piece, each active prime has a fixed unit coefficient d_i=4(-1)^((p_i-1)/2)a_k h_i in F_{p_i}. Put Q equal to the product of the active primes, and a=sum_i d_i Q/p_i mod Q. This a is a unit since its reduction at p_i is d_i Q/p_i, nonzero. The mixed phase equals e_Q(a 16^N). For Q~B^s, 1<=s<=r, every p_i~B and ord_p_i(16)>=p_i^(1/3); choose epsilon=1/(16r). Then p_i and its order exceed Q^epsilon for large B. Pieces of length <B^1/4 cost at most (2r+1)B^1/4. On each longer piece use the imported incomplete sum theorem with L>Q^epsilon and starting clock absorbed into a. Summing proves the power bound with constants depending on fixed r; no assumption of complete-period coverage. Equivalently use the multilinear shift argument above. If s=1 use the single-prime theorem in PE-06 (uniform in the unit coefficient), or the prime case of the same method.

In particular every fixed number of distinct good prime rails jointly equidistributes on T^r uniformly in the chosen primes, by Weyl/trigonometric approximation. This is an unconditional *selected* result for the marked rails, under the classical external theorem and PE-05's arithmetic formula. It does not say that a growing number r(B) of primes is jointly Haar, or that their entire sum plus the unobserved complement is Haar. There is no uniformity in r. A bounded number of primes is essential to this invocation.

## GA-20 — Gram/Bessel suppression of arbitrary common-tape correlations [PROVED LOCAL with GA-19]

On the shell Hilbert space use <f|g>=B^(-1) sum_N conjugate(f_N) g_N. Fix k!=0, |k|<4B. The unit vectors |v_p>=e(-k A_p) have pairwise inner products O(B^-c_2) for distinct good primes, by GA-19, with constants independent of k in this range. The norm of their Gram matrix is <=1+(P-1) C B^-c_2 (row absolute sum bound). Thus for **any** common tape f in the shell Hilbert space,

$$
\frac1P\sum_{p\in P_B}|\langle v_p|f\rangle|^2
\le [P^{-1}+C B^{-c_2}]\|f\|^2.
$$

This is a bound for actual correlated records, not a claim that f is independent of the prime rails. It holds even for an adversarial f that depends on the whole common source, provided the *same* f is used for all tested primes. It is false for the choice f_p=v_p made separately for each p. Both the original and shifted-source controls below respect the common-tape premise.

Generalization: take ordered distinct r-tuples of good primes, uniformly weighted, and any fixed vector k=(k_1,...,k_r) not identically zero, |k_i|<4B. Use v_tuple=e(-sum_i k_i A_{p_i}). Two tuples that are disjoint have cross Gram entries O_r(B^-c_{2r}) by GA-19 (zero coefficients omitted); a fraction at most r^2/(P-r+1) of the tuples overlap any given tuple, and their entries have absolute value <=1. Consequently

$$
\operatorname{Avg}_{\mathbf p}
|\langle v_{\mathbf p}|f\rangle|^2
\le \eta_{B,r}\|f\|^2,\quad
\eta_{B,r}=O_r(P^{-1}+B^{-c_{2r}}).
$$

Here and below r is fixed and P>=r. This follows by applying the Gram norm bound divided by the tuple count. It gives an actual collective cancellation estimate in every nonzero prime-frequency direction, uniformly for coefficients up to the stated range, against arbitrary common-tape f. It does not cover the zero vector. In particular taking f=e(lY) exposes the resonant obstruction rather than paying it.

## GA-21 — all transverse mixed harmonics vanish; Haar-on-fibers is the exact residual law [PROVED LOCAL]

For r=1 define C_{p,N}=Y_N-A_{p,N} mod1. For a tuple define C_{\mathbf p,N}=Y_N-sum_i A_{p_i,N} mod1. This is the actual retained complement after removing the specified prime components. Let lambda_{\mathbf p} be the actual empirical law of (A_1,...,A_r,C) in T^{r+1}, and mu_B the actual law of Y. Define the *reference*, not a substituted source,

$$
\lambda_B^* = (a_1,...,a_r,y)\mapsto(a_1,...,a_r,y-\sum_i a_i)_*
 [\mathrm{Haar}^{\otimes r}\otimes\mu_B].
$$

In other words draw independent Haar prime coordinates at fixed common sum y, then set the complement so the sum remains exactly y. Its Fourier coefficients are zero unless h_i=l for all i, in which case they are muhat_B(l). The actual joint obeys the exact same resonance identity

$$
\widehat\lambda_{\mathbf p}(\mathbf h,l)
=\mathbb E_N e\big(\sum_i(h_i-l)A_{p_i,N}+lY_N\big),\quad
\widehat\lambda_{\mathbf p}(l,...,l,l)=\widehat\mu_B(l).
$$

For every nonresonant fixed index GA-20 with f=e(lY) bounds its average squared magnitude by eta_{B,r}; for resonant indices actual minus reference is exactly zero. More quantitatively, with weights w(h,l)=(1+l^2)^-1 product_i(1+h_i^2)^-1,

$$
\operatorname{Avg}_{\mathbf p}\sum_{\mathbf h,l}w(\mathbf h,l)
|\widehat\lambda_{\mathbf p}-\widehat\lambda_B^*|^2
=O_r(\eta_{B,r}+B^{-1}).
$$

Proof: on |h_i|,|l|<=B the differences h_i-l have modulus <=2B<min p, so the uniform Gram estimate applies. Outside this box the summable-weight tail is O_r(B^-1) and the difference of probability characteristic functions is bounded by 2. Thus the average weighted Fourier distance tends to zero, even if mu_B has no limit. For every fixed finite list of mixed modes the exceptional fraction with a prescribed nonzero error tends to zero by Markov. A diagonal selection can enforce any fixed list eventually, but no uniform control on all unweighted frequencies is asserted.

Every proper marginal of lambda_B^* is product Haar for r>=1: if omit C, the claim is by construction; if omit one prime coordinate, integrate over that Haar coordinate, which makes C Haar independently of the rest even conditional on y. Equivalently any proper-marginal nonzero harmonic has at least one coefficient zero and hence is nonresonant. This proves **average selected whitening of all proper marginals of any fixed-order coupling** on the authentic arithmetic clocks. It also gives whitening of the complement alone for density-one good primes, regardless of the unknown selected normality. It does not give joint product Haar. The resonance can carry an arbitrarily non-Haar sum law.

In bra-ket terms the actual joint law is approximately a lifted common-sum distribution, with its entire unresolved low-frequency discrepancy on the line h_1=...=h_r=l. The orthogonal transverse budget is paid by an actual arithmetic theorem, unlike an assumed random-phase argument. For r=1 this is exactly the missing distinction between isolated marginal cancellation and the signed selected addition covariance of GA-17.

## GA-22 — finite cyclic-diagonal table reduction with vanishing transverse error [PROVED LOCAL]

Fix q>=2 and use half-open equal bins on each circle. Write P_{\mathbf p,q} for the joint table of lambda_{\mathbf p} and P^*_{B,q} for the reference table. Then for each fixed r,q,

$$
\operatorname{Avg}_{\mathbf p}\|P_{\mathbf p,q}-P^*_{B,q}\|_1\to0.
$$

Here ||.||_1 sums absolute table entries, not half-TV. We give the boundary payment because mu_B may have atoms, and weak convergence alone is not a uniform hard-bin proof. For each bin use nonnegative piecewise-linear lower/upper brackets f^-,f^+ of its indicator, with transition width delta<1/(2q) at the two endpoints and values in [0,1]. Use products of these brackets for a rectangle. Every reference marginal is Haar, so its upper/lower expectation difference is at most O_r(delta) by the union bound. For a single bracket its nonzero Fourier coefficient is O(min(1/|n|,1/(delta n^2))) by integration by parts and the total variation of its derivative; its constant coefficient is <=1. The coefficient l1 sum is O(log(2/delta)); its |n|>B tail is O(1/(delta B)). Product coefficients factor. Apply GA-20 to each nonresonant coefficient in the box and Cauchy-Schwarz to pass from average squared to average absolute error; resonant coefficients match exactly. The tail uses only the bound 2. For each rectangle the averaged absolute difference is thus bounded by

$$
O_r\left(\delta+\sqrt{\eta_{B,r}}\log^{r+1}(2/\delta)
+\frac{\log^r(2/\delta)}{\delta B}\right).
$$

Choose delta=B^-1/4 for large B. Sum over q^(r+1) cells. This proves the assertion and an explicit bound up to the fixed-r constants. The proof can accommodate some slowly growing q if the displayed product still tends to zero, but fixed q is sufficient here; do not trade r against B.

For r=1 the reference table has a particularly simple exact formula. Define the circular tent interpolation of the **actual** sum law

$$
t_{B,q}(k)=\int (1-q\|y-k/q\|_{\mathbb T})_+\,d\mu_B(y),\quad k=0,...,q-1.
$$

Then P^*_{ij}=t_{B,q}(i+j+1 mod q)/q. Proof: condition on y=(k+t)/q, 0<=t<1. A=(i+s)/q has i uniform and s Haar on [0,1). The complement index makes i+j+1 equal k+1 if s<=t and k if s>t (mod q). This also holds at boundaries up to Haar-null endpoints. Integrate over y. All rows and columns are uniform. The two nonzero possible weights are 1-t,t and sum to one.

Let M_{ij}=P_{ij}-P_i P'_j be GA-18's actual mixed table, and d_{p,q}(k)=sum_(i+j+1=k mod q) M_{ij}. With D_p=||P-P^*||_1, marginal contraction and the product triangle inequality give

$$
\|M-(P^*-\tfrac1{q^2}\mathbf1)\|_1\le3D_p,\qquad
\|d_{p,q}-(t_{B,q}-\tfrac1q\mathbf1)\|_1\le3D_p.
$$

Thus actual within-diagonal heterogeneity and differences between primes cancel on average; the selected cyclic diagonals themselves converge toward a **common unknown resonance**, not toward zero by this argument. The limiting table is constant along cyclic addition diagonals. This directly identifies the obstruction in GA-18 rather than claiming that all correlations disappear.

The remaining target is ||t_{B,q}-u_q||_1->0 for every fixed q, with u_q uniform. This is equivalent to selected equidistribution: one direction by continuity of tents, the other by comparing the tent-interpolated grid law to mu_B under a coupling that moves every point by <=1/q. For fixed nonzero h<q, the difference of their characters is <=2pi |h|/q, while the uniform q-grid character is zero. First take B->infinity at fixed q, then q->infinity. Completed-source shift/transport, Weyl and all-shell subdivision are inherited from the proof spine. No assertion that this remaining bound has been proved.

## GA-23 — genuine high-order interaction obstruction and quantization firewall [PROVED LOCAL]

For r>=1 condition the reference on y and the first r bin indices i_j. Write the fractional parts of q a_j as U_j, independent uniform in [0,1). The last bin index is floor(q y-sum_j U_j)-sum_j i_j mod q. Thus the reference table in (Z/q)^(r+1) is constant on each label-sum fiber:

$$
P^*(i_1,...,i_{r+1})=q^{-r}\theta_{B,q}^{(r)}(\sum_j i_j\bmod q)
$$

where theta is the distribution of floor(qY-sum_{j=1}^r U_j) mod q. For r=1 it is the preceding tent with a one-label shift. Every proper marginal is uniform, and

$$
D(P^*\|u_q^{\otimes(r+1)})=D(\theta_{B,q}^{(r)}\|u_q)
$$

by counting q^r points in each fiber. D is KL in nats. In particular the remaining coupling is genuinely (r+1)-way: all lower-order marginals are already product Haar, while the sum may still be non-Haar. GA-22 transfers this at each fixed q and r to the actual tables in averaged L1.

A conditional route which would exclude persistent high-order interaction: suppose the actual fixed-r,q table P admits a positive probability model Q whose log density relative to U=u_q^(r+1) is a sum of proper-subset potentials g_S(x_S) minus a constant, with sum_S ||g_S||_infty<=M (uniform in B, tuple; may depend on fixed r,q). Then

$$
D(P\|U)\le D(P\|Q)+
\sum_{S\subsetneq[ r+1]} \|g_S\|_\infty\|P_S-U_S\|_1 .
$$

Proof: D(P||U)=D(P||Q)+E_P log(Q/U), and E_U log(Q/U)=-D(U||Q)<=0. Subtract the expectation under U termwise; constants cancel. Thus an independently derived bounded proper-order Gibbs closure with vanishing KL approximation error would suffice to pay the missing full interaction. If available for all fixed q at any fixed r, GA-22 pays the marginal term, and the actual phase is within (r+1)/(2q) of the sum of bin midpoints, proving normality via Weyl in the limit q->infinity. A candidate Q chosen separately for the source is not a proof of that structural premise; no such native approximation is supplied.

Conversely, if along a subsequence |muhat_B(h)|>=epsilon>0 for fixed h!=0, choose q>|h| with pi |h|(r+1)/q<=epsilon/2. The midpoint-sum character of the actual table has amplitude >=epsilon/2, while the uniform product expectation is zero. Hence ||P-U||_1>=epsilon/2 and Pinsker gives D(P||U)>=epsilon^2/8 **for every tuple on that subsequence**. For most tuples all proper marginals tend to uniform, so every bounded-proper-order model of the stated kind has D(P||Q)>=epsilon^2/8-o(1). The claim is for each fixed r and sufficiently fine fixed q, not an assertion of high-order interaction on the actual source without the persistent-mode hypothesis. This identifies a potential source-specific next theorem: derive or refute uniform low-order closure from the literal recurrence, rather than asserting that the arithmetic sum was randomized.

**Do not manufacture whitening by coarse-graining many rails.** With fixed q and h not divisible by q, let g_h(x)=e(h floor(q{x})/q). Its Fourier coefficient c_n vanishes unless n=h mod q, and |c_n|=|sinc(pi n/q)| on that congruence class. Parseval gives sum |c_n|^2=1 and gamma=max_{n=h mod q}|c_n|<1. The sum-label character of the reference law is

$$
\widehat\theta_{B,q}^{(r)}(h)=\sum_{n=h\bmod q}c_n^{r+1}\widehat\mu_B(n),
\qquad
|\widehat\theta_{B,q}^{(r)}(h)|\le\gamma^{r-1}.
$$

Indeed integrate g_h(A_1)...g_h(A_r)g_h(C) conditional on Y, enforcing equality of all continuous Fourier indices. Justify expansion by bounded Fejer approximants (each coordinate marginal Haar, so error in each factor is L1-small uniformly in Y) and absolute summability for r+1>=2. The last inequality follows by extracting gamma^{r-1} and Parseval. For fixed q, growing r therefore whites out even the *locked* sum reference's label distribution. This is a quantization-induced loss, not selected source normality. Our arithmetic theorem only takes r fixed as B grows. To recover actual sum, pay the midpoint error O(r/q) and never exchange these limits for free. This is a precise oily-macaroni observer aperture effect.

## GA-24 — hostile rational source-shift control [PROVED LOCAL]

The usual exact locked seed -pi/4 is irrational on the Gaussian clock. We strengthen it to a *rational per-shell control preserving every moving-band prime rail* and the original forcing. Let d_B be a power of 3 at least 16^(2B) B^2, and choose

$$
s_B=-d_B^{-1}\operatorname{round}(d_B\, y_{2B}/16^{2B}).
$$

Set V_0'=i s_B and run exactly the same Gaussian rational recurrence. At time 8N the imaginary register is y_N'=y_N+16^N s_B. Since denominator(s_B) divides d_B, the primary part at **every** p in (4B,8B] is unchanged for large B, including all good primes. Moreover the published completion bound implies

$$
\sup_{B\le N<2B}\|4y_N'\|_{\mathbb T}
\le\frac{12}{8B+1}+\frac{12}{16B+1}+\frac2{B^2}\to0.
$$

Indeed compare y_N with 16^N pi/4, approximate the opposite seed using y_{2B}/16^{2B}, and propagate the rounding error. All calculations of s_B use exact rational arithmetic from the zero-source finite endpoint, not a supplied pi digit. The shifted source thus satisfies the entire simultaneous prime-rail whitening theorem and the entire transverse/joint proper-marginal whitening theorem, yet its selected sum tends uniformly to zero. At every fixed q its t_{B,q} tends to delta_0, so the common diagonal defect tends to delta_0-u_q, of L1 norm 2(1-1/q), not zero. GA-17's primitive energy tends to K_16(0)=255/1536.

This is a triangular, shell-dependent family of wrong rational seeds, NOT one fixed alternative zero-seeded source. It has exponentially high seed denominator and violates the literal U_0/V_0 passport. It is enough to refute a proof using only the properties just established, the rationality of complementary rails, coprime denominators and the unchanged local forcing, without an actual zero-origin estimate. It does not refute normality of pi or a theorem with quantitative seed-height/initial-state restrictions. The fixed irrational seed control remains conceptually separate. Source-specific next target must split the literal seed from this rational mutation in the resonant line.

## Exact executed validation and receipts

[verify_resonance.py](verify_resonance.py) was executed locally in Python 3.13.5 using only Fraction/integer arithmetic. Git blob hash 85324cd632d1b1fd30e19a107d604b9e3d272935 verified equal to the remote blob committed at 49107c12eed059f5452df18032051622751d82a8. Script independently integrates 30 Haar-fiber reference tables by exact boundary events (q=2,3,4,7,16), checks the CRT recombination for two/three primes on predetermined first/middle/last good primes, verifies each primary phase by extracting it independently from the exact rational Gaussian register, repeats that check after the 3-power seed mutation, checks same-coefficient shifts, and computes actual/locked tables for all good primes at predetermined disjoint B=32,80,192, q=4,8. It checks the analytic finite bound on the locked phase and finite L1 inequalities from GA-22. It also checks nine exact high-order proper-marginal/locked-sum finite-group controls. Finite tests are calibration, not blind holdouts or validation of the imported asymptotic theorem. No fake digit oracle.

| B | good primes | primary and locked-seed cases (both checked per case) | same-coefficient shifts | multi-prime CRT cases |
|---:|---:|---:|---:|---:|
|32|22|704|652|256|
|80|49|3920|3806|640|
|192|107|20544|20293|1536|
|total|178|25168|24751|2432|

Below q=4, average over all good primes. Values are exact outward-rounded enclosures of L1 norms, in units 10^-6; write a for [a,a+1]. Marginal error is the sum of the row and column L1 errors, not a TV. Common resonance is ||t-u||_1.

| B | source | table vs fiber reference | marginal error | diagonal vs common resonance | common resonance |
|---:|---|---:|---:|---:|---:|
|32|actual|525099|480113|168905|140959|
|32|locked|319039|491477|131262|1412742|
|80|actual|328777|296938|101659|171470|
|80|locked|194362|326530|51886|1465247|
|192|actual|214364|205802|67296|70076|
|192|locked|125441|219431|25338|1485542|

q=8 corresponding common resonance actual: [345134,345135], [193461,193462], [108036,108037]; locked: [1575485,1575486], [1680494,1680495], [1721085,1721086]. Full exact rounded output is generated by the script. These are OBSERVED finite results, not an extrapolated rate or a certificate for all shells. The shifted source approaches the expected limiting L1 value 1.5 at q=4 and 1.75 at q=8; this limiting conclusion is analytic GA-24, not fitted from the data. The actual sequence's nonmonotone q=4 values are retained.

## Claim ledger and next attack

| Claim | Verdict | Boundary |
|---|---|---|
| GA-19 | PROVED LOCAL with imported BC/PE | any fixed number of selected good primes jointly Haar |
| GA-20 | PROVED LOCAL | average squared nonzero-prime-direction projection against an arbitrary common tape; not prime-dependent tape |
| GA-21 | PROVED LOCAL | transverse suppression, proper marginal whitening, actual shared resonance remains |
| GA-22 | PROVED LOCAL | fixed-resolution table localization; hard bins paid |
| GA-23 | PROVED LOCAL conditional on stated modeling premise for closure | high-order residue lower bound if selected mode persists; quantization no-go |
| GA-24 | PROVED LOCAL | rational per-shell wrong-seed control preserves prime marginals and breaks zero-origin passport |
| Native bounded-order KL closure / common selected diagonal cancellation | OPEN | needs source-specific zero-origin theorem |
| pi normality / R0/R1 | OPEN | no status promotion |

Steelman: joint arithmetic geometry should identify precisely the unresolved mixed correlation. SURVIVES, with new unconditional multi-prime transverse estimate. Stronger claim "all finite proper marginals whitening suffices" FAILS by GA-24. PRODUCTIVE FAILURE: the missing diagonal is shared across *all* good-prime choices and can be isolated in arbitrarily high interaction order. No average over p or over proper subsets can remove that exact common line; neither a complete period replacement nor a bounded number of primes covers the full conductor. No phase claim without declared CRT/addition transport.

Next discriminating probe: for an actual fixed q,r, predeclare independent zero-origin structural predicates for the conditional complement, and derive a bounded proper-order approximation (or an alternative direct signed-diagonal bound) using the authentic small rational injections and winding, with calibrated residual error; hold out shells and compare against GA-24's exact same-forcing rational mutations. Failure on the locked mutation is expected; a model that gives vanishing error for both has erased the load-bearing origin. Reject fitting the conditional law to the observed selected sum as a proof. Treat absence of source-faithful cost/model as a probe/pathway gap, not impossibility. Investigate source-aware arithmetic estimates on the resonant diagonal rather than strengthen the already-paid transverse theorem. TLICA: probe availability, source-map adequacy and mixed discrimination distinct; the positive Green energy is not a truth probability.

Full repository provenance/unittest/observer-foundations/ordinal-report commands not run: no full local checkout was available, connector writes plus standalone local execution. No hosted CI asserted. Main untouched; draft PR remains unmerged.
