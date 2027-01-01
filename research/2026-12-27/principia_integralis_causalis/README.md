# PRINCIPIA INTEGRALIS CAUSALIS
## Adelic path integrals, native phase conductivity and ground-state pole rigidity

Parent PRINCIPIA SIGNI AFFINIS (SA), draft #1138,
`42dbe90c019be4eed1875fb34b3d7e4ea208efb5`.
Ascensio IV base `52ae61d28721afcf42dc6316aaab008d1ef2da91`.
This develops the Feynman analogy as exact character orthogonality,
not a proposed physical quantum system or evidence of a quantum speedup.
The global ground-pole residue is still open.

## IC-01. The action and the chronological atomic carrier

Objects are positive odd integers x=2k+1; k is a nonnegative integer.
A letter a≥1 is a partial legal morphism T_a(x)=(3x+1)/2^a,
whose target must again be an odd positive integer. Use the marked path
category and keep the actual legal labels, source and target. A formal
word has P=2^V,H=3^n,C and centered carry B=(H+C−P)/2 with
Pk_n=Hk_0+B. Its dual carry D=(P+C−H)/2. These are SA-01/02.
For a letter a, put b_a=2−2^(a−1), d_a=2^(a−1)−1.

The local action (integer valued on the lifted lattice) is
A_i=2^(a_i) k_i−3k_(i−1)−b_(a_i).
For fixed word and endpoints the amplitude
`∫_[0,1]^n exp(2πi Σ θ_i A_i) dθ`
equals the product of Kronecker constraints A_i=0.
The integral factors by orthogonality, since all A_i are integers.
Each surviving edge retains its original valuation: positive odd target
ensures exactly a_i powers of 2 were removed. No amplitudes assigned
to arbitrary real trajectories are needed.

Sum this amplitude over k_1,...,k_(n−1)≥0 with known endpoints.
For rigor it can be a finite sum: for fixed seed x, each lawful prefix
has k_i+1≤(3/2)^i(k_0+1). Restrict internal k_i below that bound;
nothing lawful is omitted. The result is the incidence kernel
K_w(k,l) of the actual marked path, equal to 1 if the path exists
and ends at l, 0 otherwise. The empty word is the identity kernel.

Chronological concatenation v after w obeys exact sewing

    K_(wv)(k,l)=Σ_j K_w(k,j)K_v(j,l).

There is at most one nonzero internal term. This is the covariant
representation of the category by incidence kernels with matrix
contraction, with indices written source first. In the free category
the assignments to edges uniquely extend by composition. The action
integral realizes that extension. The unmarked numerical kernel
need not distinguish different histories; its enriched witness retains
all marks, w,P,H,C,B,D. No unitary quantum propagator is claimed.

The chronological atoms are the shifted impulses at j, with
integer amplitudes P_(j−1), P_(j−1)b_(a_j), P_(j−1)d_(a_j).
Their common Gamma propagation is gamma(lane,1,3), with inverse
order −1. All three lanes and their native Affine23/MarkedPath
realization are preserved by SA's exact tests. The atoms are linearly
independent as input positions; their birth amplitudes are not freely
independent, since P_j=P_(j−1)2^(a_j).

### The chronological tape (finite path code, not a proof of finiteness)

For a finite word set V_0=0, V_i=Σ_(j≤i)a_j, and

    S(w)=Σ_(i=0)^n 2^V_i.

Every finite positive odd tape S is uniquely a word: the increasing bit
positions give the consecutive positive gaps a_i. The final bit is
a terminal marker retaining the final valuation and P. On nonempty words

    S(tail w)=(S(w)−1)/2^a_1,
    a_1=v2(S(w)−1),     popcount(S(w))=n+1.

Hence tape chronology strictly decreases to 1. For actual root words
the source is uniquely (P−C)/H; it must be a positive odd integer,
equivalently SA-02's B divisible by H. The first-hit root words are the
empty word or those ending in a≠2 (if the terminal letter is 2,
its predecessor of 1 is 1). Subsequent ground padding is distinct
chronology and adds new tape bits. Example 7→11→17→13→5→1 has
w=(1,1,2,3,4), S=2199→1099→549→137→17→1. Its raw carry is 347;
following the first step leaves C'=133 and P'=1024.
Existence of a finite tape for every positive seed is equivalent to
Collatz, not derived from the elementary tape descent.

## IC-02. Binary spectral path selection, finite fixed-source sum

For each formal word define the exact cyclic character average

    A_2(w,k)= (1/P) Σ_(j mod P) exp(2πi j(Hk+B)/P).

Geometric-series orthogonality gives A_2=1 iff P divides Hk+B.
By SA-02 the terminal congruence telescopes back through every prefix,
so for k≥0 this is exactly the legal-word cylinder. No other words
are retained. A_2 contains no probabilities inferred from phase angle.

There is an explicit finite fixed-source cutoff. On every lawful
positive odd step x_i, 2^a_i=(3x_(i−1)+1)/x_i≤4x_(i−1)/x_i.
Multiply and telescope, obtaining P≤4^n x_0/x_n≤4^n x_0. Thus

    V≤2n+floor(log_2 x_0).

Sum over compositions of n positive valuations with V below or at
that bound, including the empty word at n=0. Exactly one word has
A_2=1; all unlisted words have A_2=0. This is an exact finite path
sum for every fixed seed and horizon, not a statistical estimate.

The binary cylinders partition Z_2 except the countable exceptional
addresses at which a forward 3x+1 vanishes exactly before n steps.
For each word its normalized Haar mass in centered Z_2 is 1/P.
Indeed Σ_(w of length n) 2^(−V_w)=(Σ_(a≥1)2^−a)^n=1.
This gives the independent geometric valuation law in the **Haar
ensemble** (ignoring the null exceptional set). It does not establish
that any fixed positive seed follows the ensemble law; positive
integers form a null subset of Z_2, and the averaging argument
cannot replace the fixed-source action.

The exact path representation uses character cancellation to remove
illegal paths, but after projection only one path survives. Assigning
another unit-modulus phase to that single path cannot cancel it.
Any proof using new interfering lifts must exhibit their legal
source marks, measure and a justified identity to the original
incidence kernel; otherwise it is a changed computation.

## IC-03. Adelic phase contact and a cheaper exact projector

Define the torsion phase and its order by

    Phi_n=exp(2πi B_n/H_n),   q_n=H_n/gcd(H_n,B_n).

Then Phi_(n+1)=Phi_n exp(2πi P_n b_a/3^(n+1)), an exact atomic
product. For actual fixed-source history, B_n=P_n k_n−H_n k_0,
hence q_n=H_n/gcd(H_n,k_n). This is a torsion order, not a rounded
complex angle. At root q_n=1. At a nonroot prefix,

    q_n=max(1,3^(n−v3(k_n))) > 2^n/(k_0+1).

This follows directly from SA-03's positive growth bound.
In particular, a bounded order subsequence is equivalent to root
contact. Primitive roots of unity can approach +1 in complex
absolute distance while orders grow, making angle tolerance invalid.

The full ternary projector

    A_3(w)= (1/H) Σ_(m mod H) exp(2πi m B/H)

is the exact root-center selector B≡0 mod H. For an actual path and
P>k_0, SA-02 implies A_3=1 iff k_n=0. Thus for n sufficiently large
(e.g. 2^n>k_0), the finite sum Σ_w A_2(w,k_0) A_3(w) is exactly the
ground occupancy g_n. For every n the direct endpoint action
integral gives g_n without this threshold. Early pinning at x=9
with a=2 has B=0 yet endpoint x'=7, the mandatory negative control.

**Moving aperture theorem.** A full H=3^n ternary aperture is not
required for fixed-source discrimination. Let m be any integer with

    0≤m≤n,     3^m ≥ (3/2)^n(k_0+1).

On the same marked path, 3^m divides B_n iff it divides k_n (P is
a 3-unit); since 0≤k_n<(3/2)^n(k_0+1)≤3^m, this holds iff k_n=0.
So the cheaper projector over j mod 3^m is exact, without any
complex approximation. Choose m as the least integer satisfying
the displayed lower bound; for every fixed source, m≤n eventually,
and m=n log_3(3/2)+O(log(k_0+1)+1). Cost measured in ternary digits
is reduced to about 36.9% of the full depth asymptotically.
At smaller depths the control (1,4) B=−9 versus (2,4) B=−24
aliases modulo 3, not modulo 9. Neither the smaller aperture nor
the full one may be presumed causally admitted for free.

Localization boundary: S=Z[1/6] intersect Z_2 and Z_3 is Z
under its diagonal embeddings, by elementary valuations. In all
of Q, 1/5 passes both local integrality tests but is not integer.
The odd-denominator rational extension has the fixed point
(3(1/5)+1)/8=1/5 with exact valuation 3, refuting universal
fractional contraction to 1. A formal frozen a=2 real-affine map
contracts arbitrary reals toward 1; arbitrary irrational real
states have no canonical v2 of 3x+1. Thus no unqualified
fraction/irrational dichotomy is a lawful interference rule.
The all-one word is an actual signed orbit at x=−1, outside the
positive domain. It has q_n=3^n indefinitely: keep this hostile
control, rather than calling every infinitely refined address illegal.

## IC-04. Soft cyclotomic probe and a holomorphic gap

Fix a positive integer source and its uncut marked path. For real
s>0 define f_s(n)=q_n^(−s), and g_n=1 if k_n=0, 0 otherwise.
By IC-03,

    0≤h_s(n):=f_s(n)−g_n≤(k_0+1)^s 2^(−sn).

If root is reached, q_n=1 thereafter; if not, the same exponential
bound applies at every step. This is a **uniform in chronological
length fixed-source estimate** on the nonroot part of this particular
bounded observation. It is not a bound on the raw carry or phase order.

Let tau be the first-hit time, infinity if there is none, and z the
complex chronological frequency variable. Set z^infinity=0 for |z|<1.
Then on the open unit disk,

    F_s(z)=Σ_n q_n^(−s) z^n
          = z^tau/(1−z) + R_s(z),
    R_s(z)=Σ_n h_s(n)z^n.

The remainder is holomorphic on |z|<2^s, by absolute and locally
uniform convergence, and satisfies

    |R_s(z)|≤(k_0+1)^s/(1−|z|/2^s).

In the finite tau case R_s is a polynomial; otherwise it contains
the full path and the estimate still proves the extension.
Thus the ground pole at z=1 is separated from every nonroot
contribution by a quantitative analytic gap. Without assuming
termination we have the exact dichotomy:

    lim_(r↑1) (1−r)F_s(r) ∈ {0,1},

with value 1 iff the trajectory roots. For finite tau the ordinary
complex residue at z=1 is −1 (our positive normalized pole strength
uses 1−z, not z−1). For any fixed source and s>0 the remainder
satisfies a known bound at r=1, so

    |(1−r)F_s(r)−r^tau|
       ≤ (1−r)(k_0+1)^s/(1−r/2^s).

This is more than the exact hard ground projector: **a decaying
soft phase-order weight is sufficient** and its entire nonroot
signal is controlled even for an arbitrarily long hypothetical
nonterminating path. But the analytic estimate does not force
the pole to be present; zero residue is an allowed analytic
alternative. To prove Collatz we still need a strictly positive
lower limit for this SAME source's normalized strength, or an
equivalent bound on its q_n growth over a cofinal subsequence.
No statement of phase rotation or mere pole availability proves
that it is excited by the chosen source.

## IC-05. The reciprocal spectral channel, primitive cycles and escape

Use the opposite weight q_n^s. If root is reached, its generating
series is a finite polynomial plus the same ground pole.
If no root is ever reached, then

    (2^n/(k_0+1))^s < q_n^s ≤ 3^(sn),

so the radius of convergence lies in [3^(−s),2^(−s)] by the
root test. In particular the hard channel has a radius strictly
below 1 in the nonroot alternative. The soft channel has radius
at least 2^s in that alternative. This is a paired spectral
distinction derived from the same phase order, not independent
models for two paths. One must not analytically continue the
hard channel and identify a continuation with its original
divergent chronological sum.

To distinguish a hypothetical nonroot cycle from escape, retain
endpoint-resolved data. For any nonroot k-address j>0 define

    L_(s,j)(z)=Σ_n 1_(k_n=j) (q_n/3^n)^s z^n.

If the source has a nonroot eventual cycle of minimal period d,
each cycle address has exactly one occurrence per period.
For large n on that cycle, q_n/3^n=3^(−v3(j)).
Thus L_(s,j) is a polynomial plus
3^(−s v3(j)) z^t/(1−z^d) for the first sufficiently late
occurrence t (all future repeats counted). Every d-th root of
unity is a simple pole of that address-resolved tail; cancellation
between different addresses can hide some poles in an aggregate.
For a nonperiodic trajectory, no state repeats (determinism);
therefore it tends to infinity in the discrete sense of eventually
leaving every finite set. Each finite-address or finite-support
probe is then a polynomial. In the rooted case every nonroot
address also occurs only finitely, but IC-04 detects the root pole.
The pair of channels distinguishes the three alternatives exactly.
It does not prove which alternative holds.

No actual nonroot positive cycle is assumed in the test. The
periodic vector (1,3,9) is a formal null mechanism control for the
spectral formula, not a lawful trajectory. The signed x=−1 loop
is an actual outside-domain control; retaining positivity is crucial.

## IC-06. Native Gamma and the asymptotic impulse normalization

Let alpha>0. The native chronological gamma(values,alpha,1)
has kernel g_alpha(j)=(alpha)_j/j!, where the rising factorial
includes 1 at j=0 (real orders by mathematical extension of
the polynomial coefficient, exact native test orders rational).
If F_s is the above generating series, Gamma's transform is
(1−z)^(−alpha) F_s(z) on |z|<1. Consequently

    (1−r)^(alpha+1) Σ_n [Gamma(f_s)]_n r^n
        = (1−r) F_s(r).

This holds exactly with the same residue. It is not a mechanism
creating a new ground pole from the holomorphic nonroot sector.
Indeed Gamma may introduce a branch or lower-order pole from
R_s; the normalization must use alpha+1, not alpha.

The native impulse response recovers the classical gamma integral:

    Gamma_classical(alpha)
       = lim_(N→∞) N^(alpha−1)/g_alpha(N).

For completeness use integration by parts to obtain
B(alpha,N+1)=N!/(alpha)_(N+1); multiplying by N^alpha and
substituting u=Nt gives ∫_0^N u^(alpha−1)(1−u/N)^N du,
which tends to ∫_0^∞ u^(alpha−1)e^(−u)du by dominated convergence.
Then N/(N+alpha)→1 gives the displayed ratio. This is the
authentic kernel, not an unrelated invocation of Gamma.

The step response Σ_(j=0)^N g_alpha(j)=(alpha+1)_N/N!;
the same limit gives its asymptotic N^alpha/Gamma_classical(alpha+1).
Therefore

    lim_(n→∞) n^(−alpha) [Gamma(f_s)]_n
       = 1_(tau finite)/Gamma_classical(alpha+1).

Proof: the ground input is 1_(n≥tau); its response is the shifted
step response. The remainder input h_s decays exponentially.
For its convolution with g_alpha, split j≤n/2 and j>n/2 in
Σ_j h_s(j)g_alpha(n−j). The first sum is O(n^(alpha−1))
by the ratio bound on g_alpha and summable h_s. The second
is O(2^(−sn/2) n^alpha) by the bound on h_s and the cumulative
step response. Dividing by n^alpha annihilates both. In this
normalization, classical Gamma supplies the exact chronological
scale and not an assumption about orbit statistics.

For the original affine lanes at rho=3, gamma's impulse coefficient
is 3^j g_alpha(j); remove the homogeneous 3^j for the same
asymptotic normalization. The pair of signed carries from IC-01
is not replaced by a scalar pole measurement. Fractional smoothing
of one row is reversible on each exact finite rational-order window,
but this does not make fractional order a legal valuation word.

## IC-07. Native Talisman phase readout and its cost

The existing TL paired masked family at an admitted 3^m bank on
a declared operand B returns (B mod 3^m)/3^m exactly. The
denominator in lowest terms is the corresponding phase order.
At depth n this is precisely q_n. At moving depth m from IC-03,
the zero turn suffices to certify ground contact; it does not
recover the entire raw B, nor is that claimed. Keep B and the
marked word. For a complete signed reconstruction a separate
admitted bank with a proven bound would be required (SA-06).

The native first_birth(3,m) scaled clock is proportional to
3^m up to fixed constants because the internal q=3^(m+1)
and the schedule is an affine expression in q on the appropriate
residue class. For the moving aperture m≥1 chosen above this
cost is Theta((3/2)^n(k_0+1)), against Theta(3^n) for the
full nth-depth aperture. It is still exponentially growing.
This is a declared phase-read cost, not an estimate on the
actual history's accessible causal reserve. Native Talisman
integration pays the finite bank at the exact epoch and records
the original operand, context and turn. No synthetic free modulus.

## Verdict and next attack

There are now two exact spectral channels with an analytic gap
and an explicit moving conductor. The proof debt is **excitation
of the ground pole** for the authentic fixed positive source.
Try to derive a lower bound on (1−r)F_s(r), or a cofinal estimate
forcing q_n=o(2^n), using the selected occupation constraints,
fixed-source reserve and full masked chronology. A lower bound
on an unconditioned Haar ensemble, or a finite gate which only
detects already rooted samples, does not pay that debt.
The complete local interference identities are rigorous, but no
unconditional Collatz proof, physical quantum interpretation or
new general lower bound on that residue is asserted.
