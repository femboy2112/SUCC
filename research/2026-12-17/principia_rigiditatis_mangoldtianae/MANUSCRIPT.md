# Principia Rigiditatis Mangoldtianae
## Native Pascal–von Mangoldt conductors, damped reconstructed phases, and cyclotomic work cancellation

2026-12-18. Additive child of relative work rigidity (RW #965),
6b8f5506968f76cc65df3b7b61aae71491eb90b6.
Direct donors: RW/AR/VC/CR/OC/DU, and the classical integer identity
recorded at OEIS A003418, A059794. All parent code and archived sources
read-only. We prove a native conductor theorem, a genuine shrinking
phase-error envelope and absolute cancellation of a particular
cyclotomic projection of unweighted work. We do **not** replace the
literal embedding with a Galois average or certify its cancellation.

## 1. Pascal conductor and prime births (disclosed)

For \(n\ge1\), \(L_n=\operatorname{lcm}(1,\ldots,n)\). Then
\[
\boxed{L_n=n\,\operatorname{lcm}_{0\le j<n}{n-1\choose j}}.
\]
Proof: at prime \(p\), let \(e=\lfloor\log_p n\rfloor\) and \(a=v_p(n)\).
The valuation of \({n-1\choose j}\) counts multiples of \(p^b\)
in \(n-j,\ldots,n-1\) minus the corresponding count in \(1,\ldots,j\),
summed over \(b\le e\). When \(p^b\mid n\) the two counts agree;
otherwise their difference is 0 or 1. Thus the valuation is at most
\(e-a\). Taking \(j=p^e-1\) gives difference 1 for each
\(a<b\le e\), and zero otherwise, so the maximum equals \(e-a\).
Multiplication by \(n\) restores valuation \(e=v_p(L_n)\).
This holds also for \(p>n\) and \(n=1\). QED.
The largest coefficient of row \(n-1\) is at least \(2^{n-1}/n\);
therefore \(L_n\ge 2^{n-1}\), without using the prime number theorem.

The authentic DU lattice is
\[
H_N=\operatorname{lcm}(3,1,3,5,\ldots,2N-1)
=\operatorname{lcm}(3,\operatorname{odd}(L_{2N-1})).
\]
Here \(\operatorname{odd}(m)=m/2^{v_2(m)}\).
Hence, for \(N\ge2\),
\[
H_N=\operatorname{odd}\left((2N-1)
\operatorname{lcm}_j{2N-2\choose j}\right),\qquad
\log H_N=\psi(2N-1)-\lfloor\log_2(2N-1)\rfloor\log2.
\]
The logarithmic derivative for \(N\ge3\) is precisely
\[
\log(H_N/H_{N-1})=\Lambda(2N-1)
\]
with \(\Lambda(p^a)=\log p\) and zero otherwise. At \(N=2\)
the innovation is zero because the 3-clock was preloaded at \(N=1\).
At every later new odd prime-power address the ratio is exactly \(p\).
No stochastic birth assumption or zeta-zero input is involved.

There is also a different, larger, **raw** common conductor
\[
K_N=\operatorname{odd}(L_{8N-3}).
\]
It contains \(H_N\) and the reduced denominator of the exact
zero-seeded BBP clock \(U_N=16U_{N-1}+r_N\), \(U_0=0\).
Indeed the middle and last BBP poles combine to
\(-(3N-1)/[(2N-1)(4N-1)]\) with the two factors coprime. The other
two poles are \(4/(8N-7)\) and \(-1/(8N-3)\).
Every reduced denominator of each force through N divides \(K_N\),
so the same holds for \(U_N\). This is a sufficient common lattice,
not a claim that the literal reduced denominator always equals \(K_N\).
Its increments are exactly the sum of odd prime-power births over
the corresponding eight-integer block. All real roots of unity
from the raw clock therefore lie in a Pascal-derived cyclotomic carrier.

## 2. Discrete prime-birth damping: what is actually contracting

Let \(C_N=\lfloor H_NU_N\rfloor/H_N\) be the DU projection
(not the Collatz map), \(a_N=U_N-C_N\), and
\(c_N=H_Na_N\in[0,1)\). Then for \(N\ge2\) the exact normalized
carry recursion is
\[
c_N=\{16(H_N/H_{N-1})c_{N-1}+H_Nr_N\}.
\]
Proof: \(H_N C_{N-1}\) is integer, since \(H_{N-1}\mid H_N\).
There is an expanding sawtooth, plus source forcing and wrap.
It is **not** an autonomous damped linear oscillator of the
actual carry. But the physical-width envelope \(D_N=1/H_N\)
obeys
\[
D_N=e^{-\Lambda(2N-1)}D_{N-1}\quad(N\ge3),
\qquad 0\le a_N<D_N
\le (2N-1)2^{-(2N-2)}.
\]
The final bound follows by the Pascal identity and
\(2^{v_2(L_{2N-1})}\le2N-1\). The defect is repeatedly
renormalized into a shrinking arithmetic cell. It need not
decrease monotonically step by step.

With the native fold \(z_N=C_{N+1}/16\bmod1\) and ideal radial
lift \(x_N=16^{N-1}\pi\bmod1\), RW proved
\[
x_N-z_N=\sum_{j\ge2}16^{-j}r_{N+j}+a_{N+1}/16
\]
on the canonical lifts. Thus the *analytic comparison* phase
\(\widehat z_N=z_N+\sum_{j\ge2}16^{-j}r_{N+j}\bmod1\)
has a strictly native damped envelope
\[
d_{\mathbb T}(\widehat z_N,x_N)
<\frac1{16H_{N+1}}\le\frac{2N+1}{16\,2^{2N}}.
\]
The correction uses the literal future BBP tail; it is not an
observer-accessible finite measurement or a replacement for the
actual payload. For the actual z the deterministic source tail
is still O(N^-2); one must not claim exponential decay for it.
For any harmonic \(v\), the difference of corresponding chord
vectors has norm at most \(2\pi|v|/(16H_{N+1})\).
In a Collatz cohort the relative compensated angle error
(in circle turns) is at most
\(1/(16H_{N+1})+1/(16H_{M+1})\), where \(M=C(N)\).
This is genuine prime-birth damping of reconstruction error,
not a theorem driving the two ideal phase vectors together.

## 3. The authentic 3-primary subgroup and exact selection rule

Use the active conductor \(d_N\ge1,b_N\) of AR:
\[
U_N\equiv b_N/3^{d_N}+\gamma_N\pmod1,\quad
3\nmid b_N,\quad \mathrm{den}(\gamma_N)\perp6.
\]
Take any finite collection of literal addresses, max \(n\);
the common odd conductor \(K_n\) from section 1 has
\(E=v_3(K_n)\ge d_N\). The principal unit subgroup
\[
G_E=\{a\bmod K_n:\ a\equiv1\bmod K_n/3^E,\quad
a\equiv1\bmod3\}
\]
has the parameterization
\(a\equiv1+3t\bmod3^E,\ 0\le t<3^{E-1}\);
This indexing is a bijection, not an additive-coordinate
homomorphism for its multiplicative law. Each character at U_N transforms under multiplication a as
\[
e^{2\pi iv aU_N}
=e^{2\pi iv U_N}e^{2\pi i vb_Nt/3^{d_N-1}}.
\]
This action preserves the prime-to-3 phase, active depth and
leading ternary unit; it need not preserve the full active unit
or literal zero-seeded recurrence. It is an exact Galois-orbit
operator on the character probes, not a legal resampling of pi.

Let \(T_E\) denote the normalized subgroup average on functions
of this common action. For integer v,
\[
\boxed{T_E e^{2\pi iv U_N}
=\mathbf1_{3^{d_N-1}\mid v}\,e^{2\pi iv U_N}}.
\]
Proof: the parameter t covers a full cyclic set of phases;
the geometric sum is zero unless the multiplier is trivial.
This is an exact spectral selection rule, even at the real
embedding, *after taking the stated average*. It is compatible
with all four actual conductor window types. An independent
rational proof below avoids floating phase tests.

For an edge N to M the corresponding relative angle phase
has the same rule with \(D_{NM}=v_3(\mathrm{den}(U_M-U_N))\):
\[
T_E e^{2\pi iv(U_M-U_N)}
=\mathbf1_{3^{\max(D_{NM}-1,0)}\mid v}
e^{2\pi iv(U_M-U_N)}.
\]
If \(d_N\ne d_M\), this relative depth is their maximum.
If both have depth d, it is
\(\max(0,d-v_3(b_M-b_N))\), interpreted as zero when the
two b's agree. This follows directly from the CRT difference.
In particular leading-unit disagreement at equal depth forces
\(D_{NM}=d\); leading-unit agreement need not force anything
stronger. Cohort trace of the bra-ket overlap
\(B^{-1}\sum_j e^{2\pi iv(U_{M_j}-U_{N_j})}\) is bounded in
magnitude by the fraction whose relative depths are at most
\(1+v_3(v)\) for nonzero v. Marginal trace cancellation is not
equivalent to pair-angle cancellation.

**Corollary M0 (disclosed, genuine long gaps).** If \(h_N\ge6\),
then \(d_{C(N)}<d_N\) on the literal clock. From the AR windows
\(3^{d_N}\ge(4N-1)/9\). At any M the historical birth formula
gives \(3^{d_M}\le8M-5\): for even historical a use
\(3^a\le8M-7\), for odd historical a use \(3^a\le4M-1\).
Since \(M=(3N-1)/2^{h_N}+1/2\), we have
\[
3^{d_M}\le8M-5\le (3/8)N-1 < (4N-1)/9\le3^{d_N}.
\]
Consequently for each fixed nonzero v, on every sufficiently
deep native cohort with fixed first gap \(h_0\ge6\), the common
group trace of the relative spectral phasor is exactly zero
at every cohort member. The depth threshold is
\(d_N>1+v_3(v)\). This is a source-geometric angular
selection result for the projected observer, not a contraction
of the literal angle.

## 4. Exact damped Pascal payload after cyclotomic filtering

The genuine DU norm observable from RW is
\(P(z)=4-2\sum_{j\in D}d_{\mathbb T}(jz,0)\),
\(D=\{1,2,3,4,6,7\}\), with Haar mean 1.
For raw rational U, set \(q=3^{\max(0,d-1)}\),
\(m_j=q/\gcd(q,j)\). The selection rule proves the exact formula
\[
\boxed{T_EP(U)=1+\sum_{j\in D}
\frac{1/2-2d_{\mathbb T}(m_jjU,0)}{m_j^2}}.
\]
Indeed the triangle-wave Fourier series in RW contains
only odd n with coefficients proportional to 1/n^2. Retaining
those n for which \(q\mid nj\) means \(m_j\mid n\). Since
\(m_j\) is odd the surviving series is precisely the rescaled
triangle wave at \(m_jjU\). Equivalently average the rational
piecewise linear P at \(U+t/q\) for all \(0\le t<q\).
The two independent paths are checked exactly in the tests.

**Theorem M1 (disclosed).** For every actual positive N,
\[
|T_EP(U_N)-1|
\le\frac12\sum_{j\in D}m_j^{-2}
\le\frac{11}{3^{2(d_N-1)}}\le\frac{891}{N^2}.
\]
For d>=2 the first coefficient sum is exactly
\(11/3^{2(d-1)}\), since two j's are divisible by 3 once
and the other four are prime to 3; for d=1 its value is 3.
AR's active genealogy gives \(d=a\) or \(a-1\), with the
endpoint bound \(N\le(3\cdot3^a+1)/4\) (the odd window
is bounded by this ceiling as well for all a>=1).
Thus \(N\le(9\cdot3^d+1)/4\), implying
\(3^{d-1}\ge(4N-1)/27\ge N/9\). QED.

The formula is a damped collection of exact triangle-wave
oscillators: each carrier phase \(m_jjU_N\) is genuinely from
the raw BBP clock, while amplitude \(m_j^{-2}\) comes from
the prime-power filter. At an increase of active depth by one,
amplitudes with \(m_j>1\) shrink by a factor 9 once above their
activation thresholds; a decrease of depth can temporarily
undo that step. Historical depth is nondecreasing, active
depth is within one of it, so the envelope decays geometrically
in historical birth index. This resembles damped motion with
discrete renormalization, but only for the filtered observable.

## 5. Selected legal Collatz transport: absolute trace-work decay

The parent gap word \(\mathbf h\) and weight
\(w=2^{\sum_{i>0}h_i}-1\) are unchanged. For each fixed-word
cohort of legitimate addresses N in an actual AR segment,
let M=C(N), K=C^ell(N). Evaluate the same native raw work
\[
\mathcal W_{\rm raw}=\sum_i w(P(U_{M_i})-P(U_{N_i})).
\]
Twirl the whole finite list with ONE common group G_E from
its largest address. There is no independently randomized
phase on each edge.

**Theorem M2 (disclosed).**
\[
\boxed{
|T_E\mathcal W_{\rm raw}|
\le891w\sum_i(N_i^{-2}+M_i^{-2}).
}
\]
For a fixed word and expanding native conductor windows with
lower endpoint L, \(M\ge3N/2^{h_0+1}\) by the positive integer
affine relation, and the number of cohort points is O(L).
Hence the absolute *total*, not merely the mean, traced work
is O_word(1/L) and tends to zero. Here O_word constants
depend only on the fixed gap word; the four AR segment types
have finite fixed width-to-lower-endpoint ratios.
For a variable-gap list at fixed lookahead, writing odd addresses
\(k_i,l_i,m_i\) as in RW, the same estimate and
\(w_i\le4^{\ell-1}l_i/m_i,\ l_i\le2k_i\) yield
\[
|T_E\mathcal W_{\rm raw}|
\le3564\,4^{\ell-1}
\sum_i(2/(k_i m_i)+1/(l_i m_i)).
\]
For separately injective lists, the RHS is at most
\(16038\,4^{\ell-1}\) by the elementary reciprocal-square
bound 3/2 and Cauchy–Schwarz. Tails along a nonrepeating
infinite path vanish by absolute convergence of that bound.
No existence of such an orbit is asserted; the fixed point
has zero work. The absolute bound is uniform even if
large individual gaps occur. QED.

This is a new arithmetic cancellation theorem for the
*Galois-projected genuine raw BBP source*. RW supplies a bounded
unweighted raw-to-folded transfer for the literal embedding,
not a bound on its discrepancy from the group projection.
One could apply P and the exact corrected folds to each
conjugate consistently only after defining a new lifted
transport; we make no such identification.

## 6. Why this does not yet solve literal spectral cancellation

For a cohort let \(\theta_j=x_{N_j}\), \(\phi_j=x_{M_j}\) in turns.
The exact two-speed ideal recurrence from RW is
\[
\theta_{j+1}=A\theta_j\bmod1,\quad
\phi_{j+1}=B\phi_j\bmod1,
\quad A=16^{2^H},\ B=16^{3\cdot2^s}.
\]
The relative angle in turns obeys
\[
\delta_{j+1}=B\delta_j+(B-A)\theta_j\bmod1,\qquad
\delta_j=\phi_j-\theta_j\bmod1.
\]
This is a driven expanding circle system, not a contracting
autonomous oscillator. Exact alien rational initial phases near
zero grow on the first step. The cosine of the Hilbert angle
between normalized complex phasor vectors is governed by their
overlap, while cancellation of work depends on the difference
of their projections against the constant reference vector.
For example, two orthogonal normalized vectors with both sums
zero have equal projections despite maximal Hilbert angle.
One cannot identify angle contraction with work decay.

Our new exact projection has a kernel:
for \(f(a)=\sum_iw(P(aU_{M_i})-P(aU_{N_i}))\),
\[
f(1)=T_E f+(I-T_E)f(1).
\]
The calculated trace term decays by M2. The residual at the
identity embedding is the missing inverse arrow.

More explicitly, index the common group by
\(a_t\equiv1+3t\bmod3^E,\ t\in\mathbb Z/3^{E-1}\mathbb Z\).
For the positive-frequency edge current at harmonic v, its
exact additive-parameter discrete Fourier coefficient at
\(m\bmod3^{E-1}\) is
\[
\widehat J_v(m)=\sum_i w_i\left[
e^{2\pi iv U_{M_i}}
\mathbf1_{m\equiv v b_{M_i}3^{E-d_{M_i}}}
-e^{2\pi iv U_{N_i}}
\mathbf1_{m\equiv v b_{N_i}3^{E-d_{N_i}}}\right].
\]
Congruences here are modulo \(3^{E-1}\). This follows
from the exact character transformation in section 3.
Frequency zero is the trace; summing all frequencies
recovers the literal current at t=0, exactly. The
negative-frequency coefficients are complex conjugates
after reversing m, as usual. In particular it is the
signed, phase-sensitive cancellation *within and between*
native active-unit frequency classes that must be controlled.
The frequency assignment is not a probabilistic replacement
for the BBP source. An exact
hostile control is \(U=1/3^d\): the leading unit and active
depth remain well-defined, traced P tends to 1 by the first two inequalities of M1 (which hold for every rational of this depth), while selected \(P(U)\to4\). This changes the
literal recurrence and is **not** a counterexample to native
cancellation. It decisively refutes inference from the
conductor selection rule alone. Similarly two phases
\(U=1/3^d,V=U+1/3\) have deep identical marginal conductors
but relative depth only one, so their relative character
survives the filter. The actual relative depth distributions
on fixed native cohorts are archived; neither universal
rotation alignment nor universal angle decay is inferred.

## 7. Claim ledger and next lamp

- Disclosed: Pascal identity and exact odd Mangoldt birth law,
  raw Pascal cyclotomic carrier, exponential projection-error
  envelope and compatible carry recurrence; shared subgroup
  selection rule including relative depth; exact filtered
  payload formula; M1/M2, absolute cohort trace-work decay.
- Observed: finite exact native cohort trace values, selected
  values and relative-depth counts in receipt. The finite
  group and direct grid controls are rational, not estimates
  based on sampled oscillations.
- Refuted: conductor damping automatically contracts the ideal
  relative spectral angle; trace decay implies selected decay;
  deep marginal conductors imply deep relative conductor.
- Dark/conjectured: control of the identity-evaluation residual
  in the native common-group orbit. The next discriminating
  lamp is a source-sensitive bound on the nontrivial group
  Fourier coefficients and their signed sum at identity,
  jointly with the authentic binary prefix and active unit
  history. One must preserve the literal embedding, not choose
  a favorable conjugate or new observation protocol.
  A bound \((I-T_E)f(1)=o(B)\) for cohort size B would give
  the desired macroscopic selected cancellation by RW.
  Stronger absolute decay would need a stronger bound.
  No unconditional selected decay, Collatz convergence,
  pi normality or RH claim is made.

External reference for the classical integer identity:
https://oeis.org/A003418 and https://oeis.org/A059794;
a self-contained proof is included in section 1.
