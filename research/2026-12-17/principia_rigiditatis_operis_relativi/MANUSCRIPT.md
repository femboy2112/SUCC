# Principia Rigiditatis Operis Relativi
## Unweighted arithmetic work, three-place parallax and the common radial driver

**Parent:** acquisition rigidity, commit
`26cf42e162a8b552f0002d0c0908e4ef624e52c7` (AR).
The literal force, zero seed, DU lattice, gap marks, active windows and
observer aperture are unchanged. This is an additive research packet.
The following are mathematical transport statements, not claims about
physical energy, the Collatz conjecture or normality of pi.

### 1. The load-bearing quantity

Write \(k_N=2N-1\), \(h_N=v_2(3k_N+1)\),
\(k_{C(N)}=(3k_N+1)/2^{h_N}\). Set
\[
r_N=\frac4{8N-7}-\frac2{8N-4}-\frac1{8N-3}-\frac1{8N-2},\quad
U_N=16U_{N-1}+r_N,\quad U_0=0.
\]
The authentic DU lattice is \(H_N=\operatorname{lcm}(3,1,3,5,
\ldots,2N-1)\), \(C_N=\lfloor H_N U_N\rfloor/H_N\),
\(a_N=U_N-C_N\), \(z_N=C_{N+1}/16\pmod1\). The notation \(C_N\)
for a rational projection is distinct from the Collatz map (C(N)).
Let \(X(z)=\sum_{s\in\{1,2,4,8\}}(\mathbf1_{[0,1/2)}(\cdot-sz)-1/2\)).
Then
\[
P(z)=\langle X(z)|X(z)\rangle
=4-2\sum_{j\in D}d_{\mathbb T}(jz,0),\quad D=\{1,2,3,4,6,7\}.
\]
AR proves \(1/7\le P\le4\); (P) is 46-Lipschitz by the
triangle inequality on the circle. It is the actual payload norm,
not a substituted phase statistic.

Fix a positive integer lookahead \(\ell\). In a legal selected path
\(N_t\), set \(h_t=h_{N_t}\), \(b_t=\sum_{i=t}^{t+\ell-1}h_i\),
\(s_t=b_t-h_t\), \(w_t=2^{s_t}-1\).
AR's exact acquisition balance is
\[
E_{t+1}-E_t=A_t-D_t+W_t,\qquad
W_t=w_t(P(z_{N_{t+1}})-P(z_{N_t})).
\]
We seek *signed* cancellation without the factor \(16^{-t}\).
All statements below are for fixed lookahead; exponential dependence
on lookahead is explicit. A deterministic marked aperture is not
a claim of a uniquely forced physical observer.

### 2. First triangle: zero seed, DU projection, real radial phase

**Theorem R1 (disclosed).** For every positive (N), let
\(x_N=16^{N-1}\pi\pmod1\), \(u_N=U_N\pmod1\). The three
vertices have canonical real lifts \(16^{N-1}\pi,U_N,C_{N+1}/16\).
The zero seed implies exact directed legs
\[
16^{N-1}\pi-U_N=\sum_{j\ge1}16^{-j}r_{N+j},\quad
C_{N+1}/16-U_N=(r_{N+1}-a_{N+1})/16,
\]
\[
16^{N-1}\pi-C_{N+1}/16=
\sum_{j\ge2}16^{-j}r_{N+j}+a_{N+1}/16>0.
\]
In particular \(d(x_N,z_N),d(u_N,z_N)<1/(40N^2)\).

*Proof.* The exact four-pole numerator is the moment of
\((1-t)(4+4t+4t^2+2t^3+t^4)\) against \(t^{8(N-1)}dt\) on
([0,1]). Hence \(r_N>0\) decreases and
\(r_N\le15/((8N-7)(8N-6))\). The BBP identity
\(\pi=\sum_{n\ge1}16^{1-n}r_n\) and the recurrence yield the
three legs. Consecutive odds (2N-1,2N+1) are coprime, so
\(H_{N+1}\ge4N^2-1\ge3N^2\).
The last leg is bounded by
\(r_{N+2}/240+1/(16H_{N+1})
\le1/[16(8N+9)(8N+10)]+1/[16(4N^2-1)]<1/(40N^2)\).
The middle leg has absolute value bounded by
\(\max(r_{N+1},1/H_{N+1})/16\le1/(48N^2)\).
Reducing modulo one cannot increase circle distance. Also the first
leg is at most \(r_{N+1}/15\le1/(64N^2)\). QED.

Consequently both the raw and ideal radial payloads differ from
the folded payload by at most
\[
|P(z_N)-P(x_N)|, |P(z_N)-P(u_N)|
\le \frac{23}{20N^2}\le \frac{23}{5k_N^2}.
\]
This is *source-derived error*, and not an equidistribution assumption.

### 3. Unweighted signed-work transfer

**Theorem R2 (disclosed).** Take any finite list of genuine legal
marked segments of length \(\ell\), with initial, first successor
and terminal odd integers \(k_i,l_i,m_i\), respectively. Put
\(w_i=2^{h_{i,1}+\cdots+h_{i,\ell-1}}-1\).
For any phase observable \(V_N\) equal to \(P(x_N)\) or \(P(u_N)\),
define \(\mathcal W(V)=\sum_i w_i(V_{(l_i+1)/2}-V_{(k_i+1)/2})\).
Then
\[
|\mathcal W(P(z))-\mathcal W(V)|
\le \frac{23}{5}4^{\ell-1}
\sum_i\left(\frac2{k_i m_i}+\frac1{l_i m_i}\right).
\]
If the three lists are separately injective, the RHS is at most
\(\frac{207}{10}4^{\ell-1}\), independent of the number of edges
and the largest gap. For arbitrary lists the displayed sum is the
explicit multiplicity-sensitive error bound.

*Proof.* Exact telescoping of all suffix steps gives
\[
2^{s_i}m_i/l_i=\prod_{j=1}^{\ell-1}(3+1/k_{i,j})
\le4^{\ell-1},\qquad l_i\le2k_i.
\]
R1 bounds the difference in each work by
\(\frac{23}5 w_i(1/k_i^2+1/l_i^2)\).
Use the two preceding inequalities. For injective lists each
sum of inverse squares is at most
\(\sum_{k\ {\rm odd}>0}k^{-2}\le1+\int_0^\infty(2v+1)^{-2}dv=3/2\).
Cauchy–Schwarz bounds the two cross sums by \(3/2\).
QED. For \(\ell=1\), work identically vanishes, and the bound
may be replaced by zero.

Thus on a nonrepeating infinite orbit the difference series is
absolutely convergent and its tail tends to zero; on a finite
nonrepeating path or fixed-word cohort the total error is O(1).
No existence of an infinite nonrepeating positive Collatz orbit
is asserted. On the fixed point each work term is exactly zero.
Possible unknown nontrivial cycles are not exempted from the
multiplicity condition. This is a uniform *relative* bound, not
a bound for either work sum separately.

For a single path, summation by parts gives the independent
**exact unweighted signed constraint**
\[
\mathcal W(P)=w_{T-1}\widetilde P_T-w_0\widetilde P_0+
\sum_{t=1}^{T-1}(w_{t-1}-w_t)\widetilde P_t,
\quad \widetilde P=P-29/14.
\]
Therefore
\[
|\mathcal W(P)|\le (27/14)
(w_0+w_{T-1}+\sum_{t=1}^{T-1}|w_t-w_{t-1}|).
\]
This proves endpoint cancellation at constant suffix weight;
it does not give sublinear variation on selected trajectories.
Exact authentic positive and negative finite work examples are
in the receipt, including fixed-point lookahead at the end.
They refute a universal zero-work or universal sign rule.

### 4. Second triangle: actual active conductor and complementary phase

**Theorem R3 (disclosed).** Write the reduced rational \(U_N=A_N/D_N\),
\(D_N=3^{d_N}D'_N\), \(\gcd(3,D'_N)=1\).
AR's native active phase is
\(b_N\equiv 3^{d_N}U_N\pmod{3^{d_N}}\).
It determines the exact real CRT leg
\(\alpha_N=b_N/3^{d_N}\pmod1\).
Set \(\gamma_N=U_N-\alpha_N\pmod1\); its reduced denominator divides
\(D'_N\). Consequently
\[
q_N=e^{2\pi i u_N}=\tau_N\chi_N,\qquad
\tau_N=e^{2\pi i\alpha_N},\quad \chi_N=e^{2\pi i\gamma_N}.
\]
The 2-adic integrality of \(U_N\) means the residual denominator
is prime to 6. This is not a binary real phase; the binary leg is
the gap cylinder and its native weight.

*Proof.* Multiplying \(U_N-\alpha_N\) by \(3^{d_N}D'_N\) gives
\(A_N-b_ND'_N\equiv0\pmod{3^{d_N}}\), by the active-unit definition.
Unique CRT decomposition follows from coprimality. The AR decoder
locates the native window from \(d_N,b_N\bmod3\), and recovers
the actual N when combined with the marked gap/transport
(or the appropriate binary aperture). This reconstructs
\(U_N\) by the genuine zero-origin recurrence, not by choosing
an independent residual phase.

For any edge \(N\to M\), the symmetric polarization identity
\[
q_M^j-q_N^j=
\tfrac12(\tau_M^j-\tau_N^j)(\chi_M^j+\chi_N^j)
+\tfrac12(\chi_M^j-\chi_N^j)(\tau_M^j+\tau_N^j)
\]
is the exact transported edge current on the complex unit circle.
It follows by expansion, with no phase independence. The
corresponding real energy splits exactly into the averages of
the two paths around the rectangle with vertices
\(f_{ab}=P(\alpha_a+\gamma_b)\), \(a,b\in\{N,M\}\).
The ternary leg is
\((f_{MN}-f_{NN}+f_{MM}-f_{NM})/2\);
the residual leg is
\((f_{NM}-f_{NN}+f_{MM}-f_{MN})/2\).
Their sum is \(f_{MM}-f_{NN}\); the mixed rectangle
\(f_{MM}-f_{MN}-f_{NM}+f_{NN}\) is not generally zero (native
witness in receipt). Thus computing only the active ternary leg
is not enough. The binary aperture, active conductor and remaining
odd-prime phase play different, coupled roles.

**Hostile control.** At fixed finite binary precision B, adding
\(2^B m/L\) with \(\gcd(L,6)=1\) to \(U_N\) preserves its binary
residue and its normalized active 3-primary unit (d>=1). Such
changes have dense real residues as L varies. In fact the rational
perturbation has no 3-primary CRT leg. One may change the real
rectangle and its signed work without changing these finite
local observables. This is NOT a competing literal BBP path: it
changes the force/clock recurrence. It refutes inference from
finite local congruences alone, not the native duality. Full
exact arithmetic anchoring and real phase transport are essential.

### 5. Trigonometric current and finite-resolution error

**Theorem R4 (disclosed).** The circle distance has the absolutely
convergent series
\[
d_{\mathbb T}(z,0)=1/4-(2/\pi^2)
\sum_{n\ge1,\ n\rm\ odd}\cos(2\pi nz)/n^2.
\]
Indeed the constant is its integral, and integrating
\(2\int_{-1/2}^{1/2}|z|\cos(2\pi nz)dz\) piecewise gives
\( ((-1)^n-1)/(\pi^2 n^2)\). Uniform convergence follows from
absolute summability and the Fourier representation identifies
the continuous function. Hence
\[
P(z)=1+(4/\pi^2)\sum_{j\in D}\sum_{n\rm\ odd}
\cos(2\pi njz)/n^2.
\]
With \(J_v=\sum_i w_i(e^{2\pi i v x_{M_i}}-e^{2\pi i v x_{N_i}})\),
the ideal work is exactly
\[
\mathcal W(P(x))=\frac4{\pi^2}\Re
\sum_{j\in D}\sum_{n\rm\ odd}\frac{J_{jn}}{n^2}.
\]
Truncating n at K incurs at most
\(48/(\pi^2 K)\sum_i w_i\).
For (u) rather than (x), R3 factorizes every corresponding
current into two transported legs. Each real edge difference is
also \(-2\sin((A+B)/2)\sin((B-A)/2)\) for angles (A,B).
The mean angle measures orientation; the half-difference measures
the chord. One cannot discard either sine as random. For fixed
word cohorts the truncation error after dividing by cohort size
is bounded independently of the birth depth. For variable
weights one must actually control their sum before passing limits.

### 6. Third triangle: active-window cohort parallax

**Theorem R5 (disclosed).** Select a native AR active segment
\(I=[L,R)\) and a fixed word \(\mathbf h=(h_0,\ldots,h_{\ell-1})\).
Write \(H=\sum h_j\), \(s=H-h_0\).
The CR affine semigroup gives precisely one positive odd source
class modulo \(2^{H+1}\), hence one address class modulo \(2^H\).
Intersecting with I gives an arithmetic progression (possibly
empty) \(N_j=n_0+2^H j\), \(0\le j<B\), and exactly
\[
C(N_j)=m_0+3\,2^s j,\qquad
C^{\ell}(N_j)=v_0+3^{\ell}j.
\]
All three lists are injective. This follows from the exact
affine numerator (3k+1) at the first step and CR's full
semigroup \(2^H k_{\ell}=3^\ell k_0+B_{\mathbf h}\);
both equalities are on genuine positive integer sources.
The active window is native, not an arbitrary independently
random selection. The complete gap word has constant suffix
weight \(w=2^s-1\).

Put \(Q=16^{2^s}\). For all integer v, the common radial driver
has precisely two decimations:
\[
e^{2\pi i v x_{N_j}}=
\exp(2\pi i v16^{n_0-1}\pi Q^{2^{h_0}j}),\qquad
e^{2\pi i v x_{C(N_j)}}=
\exp(2\pi i v16^{m_0-1}\pi Q^{3j}).
\]
The decimation speeds \(2^{h_0},3\) are coprime. This is
the relative arithmetic parallax triangle:
binary source class, ternary terminal class, common real
dilation. It is exact for the literal zero source, with
the R2 O(1) unweighted transfer error for DU. In particular
\[
\left|\frac{\mathcal W(P(z))}{B}-
w\left(\frac1B\sum_jP(x_{C(N_j)})
-\frac1B\sum_jP(x_{N_j})\right)\right|
\le \frac{207\,4^{\ell-1}}{10B}
\]
for B>0, including any expanding sequence of native windows.
As \(B\to\infty\), cancellation per cohort member for a
nontrivial word is *equivalent* to equality in the limit
of the two decimated payload means; neither needs individually
to converge to its Haar mean 1. If both fixed progressions
have the equidistribution property, this follows. For normal
pi it follows as well: normality yields genericity for the
base-16 map; decomposing along residue classes of any fixed
power gives invariant limiting measures for that power whose
average is Lebesgue, which is ergodic for that power, so each
is Lebesgue. Within a growing window whose length is comparable
to its endpoint, global prefix averages subtract to give the
same mean. The four AR window types have that comparability,
and fixed word/source/image strides are independent of a.
This is a conditional implication, not a proof of normality.

Coprimality of decimation speeds alone does not establish their
statistical similarity. For example with an alien real driver
whose base-16 expansion is periodic with period \(3\,2^s\)
and exactly one digit 1 per period, the sampling at stride
\(3\,2^s\) is constant and the stride \(2^{s+h_0}\) samples
three distinct rotations. For period >=3 these rotations have
distinct values of P: all rotations lie below 1/14, where P
is strictly decreasing with slope -46.
The constant sequence can be chosen at the smallest rotation;
its mean then differs from the other mean. Such a driver changes
the literal BBP source; it is a control on the inference rule
only. Even full cohort cancellation would not prove cancellation
on a sparsely selected path without a selection/recurrence estimate.

### 7. Claim ledger and next discriminating probe

- **Disclosed:** R1 canonical real lifting; R2 bounded unweighted
  source-transfer error for injective edge lists and general
  multiplicity bound; exact signed Abel constraint; R3 active CRT
  decomposition and mixed transport; R4 harmonic current;
  R5 common-driver two-speed cohort law and conditional mean
  equivalence. Exact definitions and quantifiers above.
- **Observed:** exact source examples and controls in receipt.
  Finite rational approximations to pi phases have rigorous local
  tails \(r_{N+L+1}/(15\,16^L)\); no floating numerics are proof.
- **Refuted:** universal zero/sign of work on finite legal paths;
  inference that finite binary/ternary data or coprime speeds alone
  enforce real phase cancellation.
- **Conjectured / dark:** native relative harmonic cancellation on
  large genuine active windows; stronger pathwise signed work
  decay. The lamp is a bound on the *difference* of the decimation
  sums from the literal BBP recurrence and active-conductor
  dependence, not separate random-phase assumptions. In pathwise
  work one also needs controlled selection/multiplicity and
  weight variation, or another weighted-current estimate.
- **Next probe:** fixed-word windows at increasing conductor depth
  with matched shifted words, separate R3 legs and their fully
  mixed rectangle; test signed Fourier currents versus the exact
  raw/folded transfer error. Repeat with different gap words and
  withheld native windows. A quantitative source estimate
  \(\Re\sum_{j,n}J_{jn}/n^2=o(B)\) would imply actual unweighted
  cohort cancellation; uniform control of the weighted harmonic
  tail or an equivalent direct P estimate is required.
  No unconditional such estimate has been derived here.

Provenance: AR, VC, CR, OC and DU parent packets; all are read-only.
No external physical identification enters the proofs.
