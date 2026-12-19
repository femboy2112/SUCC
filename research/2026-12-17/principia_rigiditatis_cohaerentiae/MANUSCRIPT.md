# Principia Rigiditatis Cohaerentiae
## Signed dipole coherence, native two-rate harmonic transport, and the origin adversary

2026-12-18. Additive child of OR #969,
9d96cf308b5d20223768549c4a2272eb431f0ffe.
Direct donors: OR signed phase occupation and origin passport; AF two-rate
chronological curvature and infinite twist; IN active conductor and legal
affine cohorts; RW actual signed relative payload; CR literal four poles.
All donors are read-only.

**Verdict.** The sign vector and complex phase are genuinely a coupled object:
the sign vector is the incidence boundary of the oriented Collatz edges.
We derive the exact four-leg joint lag spectrum, its native two-rate
chronological transport with controlled defect, and a selected logarithmic
ladder constraint. Persistent unmarked current must cause a positive density
of non-negligible SIGNED four-leg coherence terms. A new hostile construction
shows that even an arbitrary finite authentic digit prefix, preserved local
2/3-primary marks, and all but one authentic force do not uniformly exclude
that bias: one rational force modification can enforce it on any prescribed
finite family of sufficiently late native windows of word (3,2). The actual
zero-origin force passport still must exclude the signed ladder obstruction.

## 1. Incidence boundary, not an arbitrary sign mask

Fix a growing authentic RW/IN legal cohort of B edges of fixed word h.
The addresses N_i=n0+A i and M_i=m0+C i, i=0,...,B-1, obey
A=2^H, C=3*2^(H-h0); all addresses are comparable to B with constants
depending on the word. Work weight w is common and factored out.
Let q_N=U_N mod1 for raw, or Z_N=C_(N+1)/16 mod1 for folded.
Write e(t)=exp(2 pi i t) and y_i=q_(M_i), x_i=q_(N_i).
The edge measure eta_B=B^-1 sum_i delta_(x_i,y_i) is a probability,
and the signed measure sigma_B=(pr_2-pr_1)_*eta_B means, explicitly,
sigma_B=(pr_2)_*eta_B-(pr_1)_*eta_B. Its total mass is exactly zero.

For v integer, define the *oriented dipole*
d_i=e(vy_i)-e(vx_i) and F_v=(2B)^-1 sum_i d_i. Then
\[
d_i=2i\,e(v(x_i+y_i)/2)\sin(\pi v(y_i-x_i)).
\]
Use any consistent real lifts on the right; translating either lift by
an integer flips both factors when appropriate, preserving their product.
Thus orientation and phase midpoint are inseparable; the sine may have
either sign. The lifted phase is the inherited frame coordinate, not a
new independent random angle.

The exact unmarked current intensity is
\[
|F_v|^2=\frac1{B^2}\sum_{i,j}
\sin(\pi v(y_i-x_i))\sin(\pi v(y_j-x_j))
e(v[(x_i+y_i)-(x_j+y_j)]/2).
\]
This equals OR's signed class-pair formula by grouping equal phases.
This is a direct proof from the native edge boundary, not a hypothesis
of a factorized angle distribution. Neither discarding the orientation
nor taking the absolute magnitude of the sine computes this current.

**Theorem C1 (disclosed).** Define the empirical joint Fourier transform
\[
\Phi_B(a,b)=B^{-1}\sum_i e(a x_i+b y_i).
\]
Then F_v=(Phi_B(0,v)-Phi_B(v,0))/2. For lag 0<=h<B put
C_h=B^-1 sum_(i=0)^(B-1-h) d_(i+h) conjugate(d_i).
The expansion has exactly four signs: + image/image, + source/source,
- image/source, - source/image. C_0 is nonnegative <=4 and
\[
C_0=2-2\Re\Phi_B(-v,v).
\]
At h>0 keep the actual correlator: phase is not discarded in any term.

## 2. Native two-rate transport, including the mixed frequencies

With raw or folded real lifts u_n, AF/RW give
u_n=16^(n-1) pi - S_n, |S_n|<=1/(40 n^2).
For every positive step D and h>=0,
\[
u_{n+Dh}=16^{Dh}u_n+R_{n,Dh},\qquad
R_{n,Dh}=16^{Dh}S_n-S_{n+Dh}.
\]
In the raw case R is exactly sum_(j=1)^(Dh)16^(Dh-j)r_(n+j),
the original force chronology. In the folded case the expression
includes the true anchor correction and is exact in the inherited lift.
In either case |R| <= (16^(Dh)+1)/(40 n^2).

Define the mixed ladder
\[
\begin{aligned}
K_h(v)={}&\Phi_B(0,v(16^{Ch}-1))
+\Phi_B(v(16^{Ah}-1),0)\\
&-\Phi_B(-v,v16^{Ch})
-\Phi_B(v16^{Ah},-v).
\end{aligned}
\]

**Theorem C2 (disclosed).** For every fixed word, every integer v,
and 0<=h<B,
\[
\boxed{|C_h-K_h(v)|\le
\frac{4h}{B}+
\frac{14|v|}{40B}
\sum_{i<B-h}\left[
\frac{16^{Ah}+1}{N_i^2}+\frac{16^{Ch}+1}{M_i^2}
\right].}
\]
Proof: expand d_(i+h) conjugate(d_i). In its four terms, exactly two
new phases use N_(i+h) and exactly two use M_(i+h). Apply the displayed
native transport and |e(t+r)-e(t)|<= 2 pi |r| < 7|r|. The truncated
spectrum uses B-h edges with denominator B. Complete it to full B:
each omitted edge contributes at most four in absolute value.
QED. This proves that the sign-phase interaction is a coupled
two-frequency transport, not merely the difference of two power spectra.

Choose the logarithmic lag horizon
L_B=max(1,floor(log_16 B/(2 max(A,C)))) (for sufficiently large B,
L_B<B). Then for h<L_B the error is O_hword(log B/B+|v| B^-3/2).
For fixed v it tends to zero, uniformly on this ladder.
The asymptotic horizon for large A,C may be enormous; the exact
finite formula applies at every size, but can have a vacuous error
at small B and h>=1. The probe explicitly retains that fact.

The full joint transform also satisfies the weak invariance identity
\[
|\Phi_B(16^Aa,16^Cb)-\Phi_B(a,b)|
\le\frac{2}{B}+\frac7B\sum_{i<B-1}
(|a|\,|R_{N_i,A}|+|b|\,|R_{M_i,C}|).
\]
The bound is obtained by shifting both lists together by one index
and charging the two endpoints. Thus for fixed a,b any weak
subsequential limit of eta_B is invariant under
T(x,y)=(16^A x,16^C y) mod1: the Fourier coefficients of eta and
T_*eta agree, and trigonometric polynomials determine torus measures.
This is an invariant joining of its marginal dynamics, not evidence
that either marginal is Haar or that the marginals coincide.

## 3. Selected signed ladder rigidity (disclosed)

Extend d_i by zero outside the B edges. For any 1<=L<=B,
sum of all L-step sliding sums is L sum_i d_i. Cauchy-Schwarz with
B+L-1 nonempty padded slots, then expanding the square, gives
\[
\boxed{4|F_v|^2\le
(1+(L-1)/B)
\left[\frac{C_0}{L}
+\frac2L\sum_{h=1}^{L-1}(1-h/L)\Re C_h\right].}
\]
All sums are finite. The bracket is nonnegative by the square
expansion, regardless of the individual signs of Re C_h.
For clarity, the exact expansion is
sum_j |sum_(k=0)^(L-1)d_(j+k)|^2
=B[L C_0+2 sum_(h=1)^(L-1)(L-h) Re C_h].
This is the Fejer energy of the oriented edge current along its
native index chronology.

Insert C2 with L=L_B. For fixed v,
\[
\boxed{4|F_v|^2\le
\frac{2-2\Re\Phi_B(-v,v)}{L_B}
+\frac2{L_B}\sum_{h=1}^{L_B-1}(1-h/L_B)\Re K_h(v)+o(1).}
\]
The o(1) is bounded explicitly by the C2 defect plus the prefactor
correction, uniformly on h<L_B, as B grows for the fixed word.
This is a pointwise inequality for the literal selected embedding,
not an averaging of conductor parameters or an independent phase model.

**Corollary C3 (disclosed, necessary rigidity).** For fixed v!=0
and epsilon in (0,1], if |F_v|>=epsilon along growing native windows,
then on each sufficiently large such window at least
epsilon^2 L_B/4 lags h in [1,L_B) must have Re K_h(v)>=epsilon^2.
Indeed C_0/L_B=o(1), so the weighted K sum is at least 3epsilon^2.
Each Re K_h<=4; lags below threshold contribute at most epsilon^2
because sum of weights times 2/L_B is <=1. The others contribute
at most 8 times their fraction. Rearrange. Consequently a bound
forcing the positive part of the signed mixed ladder to average
to zero would prove literal fixed-harmonic decay. Bounding only the
two marginal terms, or only marked fine contact, does not establish
that four-term constraint.

For an invariant limiting eta, let V_T on L2(eta) be composition by T.
It is an isometry even though T is not invertible. If d=e(vy)-e(vx)
is an L2 coboundary d=g-g composed with T, its mean is zero.
A universal continuous coboundary identity on the entire torus
is impossible: take x=0 and y=1/(16^C-1), a T-fixed point with
d!=0 for v=1. Thus one needs the *selected* invariant joining
or source-specific control, not an identity valid at arbitrary origins.

## 4. Hostile origin: an arbitrarily long finite bias corridor

The next construction explicitly distinguishes original force from
counterfactual arithmetic. It is not a counterexample to pi normality.
Take word (3,2) so A=32,C=12. All source addresses occupy one residue
class mod 8, independent of window (the legal word fixes N mod 32).
Image addresses alternate between two classes mod8. At least floor(B/2)
of them do not have the source residue class.

Prescribe any finite fractional radix prefix of length p (including
the literal one), and choose a rational comparison origin xi_* whose
subsequent digits repeat an eight-digit block, one digit 8 and the
others 0. Choose its rotation so that the digit at every source
address n>p is 8. For all n>p, the ideal phase
x_n={16^(n-1)xi_*} is then
a=8*16^7/(16^8-1) at the source residue, and at most a/16<1/31 at
other residues. Here 1/2<a<1/2+10^-8. The integer part of xi_* can
be 3. For P_R, P_R(1/2)=1, P_R(0)=4, Lipschitz constant 46.
Therefore every non-source residue contributes payload larger
than P_R(a)+3/2, since
4-46/31-(1+46*10^-8)>3/2. For a window entirely after the prefix,
its ideal signed score exceeds (3/2) floor(B/2)/B. The other
edges have score zero. Also Re e(a) is close to -1, real parts
at other residues exceed 0.97 by cos t>=1-t^2/2 and 2pi<7.
In particular the comparison origin supports a persistent signed
current along all sufficiently large word (3,2) windows.
This uses no randomness. Real comparison lifts with the same tails
retain the homogeneous-blind AF annihilators.

Now preserve **rational** phases and all but ONE literal force.
Fix any cut k and binary precision b>=0. Choose a rational
delta from the dense set {2^b m/L: integers m,L, L>0, gcd(L,6)=1}.
Define
\[
U_n^\delta=U_n+\mathbf1_{n\ge k}16^{n-k}\delta.
\]
The initial clock stays zero for k>=1; forces are literally r_n
except at k, where they are r_k+delta. For n>=k the added term
is 3-integral and belongs to 2^b Z_2. Thus the actual active
3-primary mark of U_n (when its depth is positive) is unchanged,
and the dyadic residue mod2^b is unchanged. Legal Collatz addresses
and conductor windows are untouched as address data. The comparison's
full prime-to-3 denominator/conductor need not be native: we do not
claim that the alien denominator is in the original Pascal conductor.
The higher annihilators and later force defects are unchanged
whenever all participating addresses are at or beyond the cut.

**Theorem C4 (disclosed, finite hostile family).** Fix any finite
collection of genuine word-(3,2) windows with B>=8 and all selected
addresses sufficiently large and strictly after both k and p.
There exists ONE nonzero rational edit delta as above, preserving
the prescribed prefix of xi_* in the mutated origin
xi_delta=pi+16^(1-k)delta, for which on EVERY specified window
\[
\boxed{D_B(\xi_\delta)>1/2,\qquad \Re F_1(\xi_\delta)> 2/5.}
\]
Here use the raw phase and genuine P_R, not folded resewing.
Proof: xi_* is strictly interior to its prefix cylinder.
By rational density make xi_delta as close to xi_* as needed
for this finite collection, so every selected ideal phase differs
by circle distance <1/2000 and the prefix is unchanged.
The genuine Green tails are <1/2000 at sufficiently large
addresses; then the raw phases differ from the comparison digits
by <1/1000. For the payload the mean-difference error is at most
92/1000. Since floor(B/2)/B>=7/16 when B>=8, the score exceeds
(3/2)(7/16)-92/1000>1/2. For F_1 the ideal real part is at least
(1.96/2) floor(B/2)/B; perturbation is <7/1000 by Lipschitz
and the normalization 2B. Since (1.96/2)(7/16)-7/1000>2/5,
the stated harmonic bound follows. Nonzero edit can be chosen
since every nonempty open interval contains infinitely many
eligible rationals. QED. The rational interval decoder and
direct exact phase distances certify the finite experimental
version without requiring pi as numerical input.

The quantifier is intentional: for every finite family there
exists a (possibly different) rational edit. It is not a single
rational edit supporting bias for infinitely many windows. The
rational periodic comparison driver itself has that infinite
property but does not preserve rationality of the original
clocks; it is not asserted to be a valid alternative BBP passport.
Unlike the earlier one-window mutant, C4 shows the same kind
of selected macroscopic obstruction can be arbitrarily long
while local marks and force recurrence survive. No universal
bound with constants uniform over these edits follows solely
from these local data, higher annihilators and finite prefix.

## 5. Claim ledger and next discriminator

- **Disclosed:** C1 incidence/dipole law and C2 literal two-rate joint
  Fourier defect; C3 selected signed-ladder necessary condition and
  C4 arbitrary finite hostile corridor with rational phases.
- **Observed:** exact rational probes at the declared windows,
  including overlap and signed polynomial identities. Tests of the
  finite C2 radius may be vacuous for nonzero lags; no asymptotic
  decay inferred from them. The finite rational edit is a mutation
  control, not a new source attributed to pi.
- **Refuted:** treating c and e as independent, dropping the
  negative cross legs, or claiming that all invariant joinings
  have zero relative current. For instance the above periodic
  comparison phases are a countermodel to decay from homogeneous-
  blind annihilators; the explicit T fixed point already refutes
  a universal continuous coboundary. The one-force rational
  mutation validates discrimination on a finite family.
- **Open:** demonstrate source-specific suppression of the positive
  signed K ladder for the literal zero-seeded history, for each
  fixed harmonic v, rather than bounding its four terms by
  unsigned occupancy. The origin constraint now has a precise
  joint Fourier witness. Need a force-sensitive estimate retaining
  the original prime denominators and the zero boundary, not just
  the recurrence after a cut. It would imply decay of the literal
  relative work by uniform trigonometric polynomial approximation
  of its continuous payload (fixed word). This is not a full
  pi-normality equivalence without the other necessary tests.
- No physical ER=EPR, RH, Collatz or pi normality theorem claimed.
