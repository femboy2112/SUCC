# Principia Rigiditatis Lorentz–Radialis
## Marked two-rate frame transport, radial Ward law and uniform angular rigidity

2026-12-18; additive child of RP #971, commit
377ae4dc804fc3dcfc13545e847aa9354f558d75.
Read-only donors: RP-01–06 (Riesz–Pascalis), TR-01–05
(Transversae), LC-01–08 (Talisman conductor), MH/TF (Mahler/Talisman),
2026-10-30/lorentz_clock_tiling/LORENTZ_CLOCK_TILING.md LC-6–10,
and 2026-10-30/noether_radix_ward/NOETHER_RADIX_WARD.md NWR-01–02.
All results are paper algebra on the declared carrier, not physical
spacetime, new Lean theorems or a proof of pi normality.

**Verdict.** The complete marked two-rate arithmetic frame has an exact
cotangent split-signature boost, and its prime-bin quotient has an
exact indefinite Hermitian form with direction-independent coherent
line. Every nonzero two-coordinate angular rechart of every sliding
radial aperture (including adaptive recharting) has a uniform
O(B^(delta-1/2)) transverse budget. Thus the SIGNED radial action is
stable under the rotating frame at every scale, and the accumulated
dyadic angular work is o(1). We prove the precise residual radial
Haar work law. The coherent growth term is still not bounded by
the native force; a common period-four scalar orbit provides a hostile
control for purely geometric contraction. No selection is inferred
from the transverse reference.

## LR-01. Authentic cotangent Lorentz clock (PROVED LOCAL)

RP-02's cofactor u_n=k_n/H_n solves
u_n=16u_(n-1)+c_n/H_n modulo 1. Between n<m,
\[
u_m=16^{m-n}u_n+\sum_{t=n+1}^m16^{m-t}c_t/H_t\pmod1.
\]
Equivalently multiply by H_m. The transition is exact on the original
P/Q chronology and retains the integer carry; no new force is inserted.
This follows by substitution because every H_t divides H_m.

Fix the affine cohort of RP-01, with steps A,C. On the unwrapped
affine branch, variation holding the original source and winding
integers fixed obeys delta X_(i+1)=D delta X_i, D=diag(16^A,16^C).
This also follows directly by sewing the scalar affine maps, and is
the tangent map before quotient; it does not permit a changed seed in
the selected problem. The dual covector transport is P_(i+1)=D^(-T)P_i,
the NWR-01 adjoint rule on each leg. Consequently
\[
\mathscr L=\operatorname{diag}(16^A,16^C,16^{-A},16^{-C}),
\qquad
\mathscr L^T\begin{pmatrix}0&I\\I&0\end{pmatrix}\mathscr L
=\begin{pmatrix}0&I\\I&0\end{pmatrix}.
\]
This is an exact O(2,2) split-signature isometry of tangent-cotangent
clock variations, two null-coordinate boosts of rapidities A log16,
C log16. It is also symplectic with the antisymmetric off-diagonal
form. The same algebra works mod every odd p, since 16 is a unit.
It extends the archival null Lorentz clocks to the actual two
rates; it does not equate this tangent-cotangent quadratic form
with selected spectral energy. Keeping the authentic force fixed
makes this a coordinate/adjoint symmetry, not permission to vary
the zero origin.

## LR-02. Prime-bin frame, coherent line and indefinite metric (PROVED LOCAL)

For each genuine transverse prime p of RP-03 retain the two marks
\[
m_{i,\alpha}=(a16^{N_i-t},b16^{M_i-t})\in\mathbb F_p^2
\]
for frequency (a,b) of the signed arm alpha. These are NOT independent.
At i+1 the marks are precisely D m_(i,alpha) mod p; the same native
clock as LR-01. Retain the literal phase omega_(i,alpha), sign s_alpha
and bank coordinate gamma unchanged. For a birth block b define
Y_(p,b) in the direct sum over gamma of C^(F_p^2) by adding each
s_alpha e(omega) at its marked position (collisions add, not overwrite).
Empty birth blocks are retained.

For a nonzero row ell=(l1,l2) let A_ell sum a vector along the fibers
ell.m=j, and S sum all its coordinates (both maps separately per gamma).
Let P_ell=A_ell^* A_ell/p and P_0=S^*S/p^2 (one coherent line
per gamma). They are orthogonal projections in the positive ambient
Hilbert product: A_ell A_ell^*=p I_p. P_0 is independent of ell.
If ell and ell' are not proportional, each joint fiber intersects
in precisely one point, so P_ell P_ell'=P_0. Proportional rows
give the same projection. The directions on the native clock
ell=(16^(Ah),16^(Ch)) repeat with ord_p(16^(A-C)).

The signed metric is
\[
K_\ell=S^*S-A_\ell^*A_\ell
=p^2P_0-pP_\ell.
\]
For the original row (1,1), this is exactly the mismatched-bin
mask in RP-05 on the lifted marks; the sign and phase are retained.
Per gamma its eigenvalues are p^2-p on the coherent line,
-p on ran(P_ell-P_0) of dimension p-1, and zero on ker P_ell.
Thus the nondegenerate quotient has complex Hermitian signature
(1,p-1) (realification (2,2p-2)); on real two-plane sections
there are genuine Lorentz boosts, but it is not a physical Lorentz
metric or the same form as LR-01.

Writing U_h for mark permutation m -> D^h m,
\[
U_h^*K_\ell U_h=K_{\ell D^h},\qquad S U_h=S.
\]
This is exact passive covariance on the marked fiber, not invariance
of a fixed active projection. In particular it does not say that a
new chronological block is the old block permuted: actual phases,
forcing and membership change as the physical index advances. The
angular bound below holds the actual phase cloud fixed. In fact K_ell differs from K_ell'
when directions differ. The coherent vacuum projection P_0 remains
unchanged; on its orthogonal complement distinct transverse line
subspaces are orthogonal. Explicitly the metric difference is
p(P_ell-P_ell'). Removing the second mark before changing clock
would destroy this covariance: two marks with the same sum can
have different boosted sums. No claim of actual spacetime locality
or statistical phase independence.

## LR-03. Radial sweep with a uniform angular budget (PROVED LOCAL)

Let B, Gamma_L, P_B, delta and L be exactly as RP-01–05.
Number genuine source-leg prime-birth blocks consecutively,
including empty blocks; write D_B for their finite span. Zero-pad
Y_b outside the span. For integer r>=1 and a in Z put
W_(p,a,r)=sum_(b=a)^(a+r-1) Y_(p,b).
All sums below have finite support. Use normalization
N_r=|P_B| B^2 r. Fix a row ell_p with both entries nonzero mod p
for each p (possibly different for each r). Define
\[
U(r)=N_r^{-1}\sum_{p,a}\|S W_{p,a,r}\|^2,
\quad
T_\ell(r)=N_r^{-1}\sum_{p,a}\|A_{\ell_p}W_{p,a,r}\|^2,
\qquad J_\ell(r)=U(r)-T_\ell(r).
\]
U is the nonnegative selected sliding-aperture action, independent
of ell, not a Lorentz norm. T is the true one-coordinate transverse
mean on this aperture. It is nonnegative.

**Uniform angular theorem.** For every r>=1,
\[
0\le T_\ell(r)\le \tau_B=O_{\mathbf h,v}(B^{\delta-1/2}).
\]
The same theorem allows a different nonzero-entry row per p,a,r,
chosen even from the actual phases. Proof: for large B the
frequencies of either arm are not jointly zero mod p (RP-03);
nonzero l1,l2 preserve that property. Along the cohort the
projected bin is the field polynomial
l1 a 16^(n0-t) z^A + l2 b 16^(m0-t) z^C, z=16^i.
It is nonconstant of degree <=d=max(A,C). Thus for any one
gamma and any bin, at most M_p=2d(1+B/ord_p16) of the 2B
signed atoms occur globally. Any aperture inherits the bound.
If an aperture contains n_a edges, the positive norm of its
projected sum squared is <=M_p 2n_a by Cauchy-Schwarz (phases
and signs retained). Sum over all a: sum n_a=rB exactly,
including boundary apertures. Sum over bank and p, divide N_r;
RP-03's prime-order estimate gives the result. Finite exceptional
small p are irrelevant asymptotically. The proof works for
signed adjacent-window details W_(a,r)-W_(a+r,r) as well:
the two windows are disjoint, each coefficient has modulus one,
each atom occurs in 2r such differences; normalize by N_(2r).
This yields the same tau_B bound.

**Uniform active-frame action rigidity.**
\[
|J_\ell(r)-J_{\ell'}(r)|=|T_{\ell'}(r)-T_\ell(r)|\le\tau_B.
\]
For dyadic r_j=2^j r_0 up to D_B and any native clock rows
ell_(p,j) (even arbitrary nonzero-entry rows), total absolute
angular rechart work, measured at fixed apertures, is
O(log B * tau_B)=o(1). There are O(log B) scales as D_B=O(B).
This is a selected-cloud theorem: the SAME authentic phases are
held fixed across the angle changes. It does NOT control the
common coherent U(r), which can increase with r. It remains true
for comparator phase clouds and hence cannot select the origin.

## LR-04. Exact radial current and terminal readout (PROVED LOCAL)

For fixed ell let C_ell(h) be the RP-05 signed mismatched coupling
over ordered block pairs at absolute distance h, averaged over p
and divided by B^2 (on the same marked state). Thus C_ell(h) real.
Set G_ell(r)=r J_ell(r) and G_ell(0)=0. Counting overlapping
apertures gives
\[
G_\ell(r)=\sum_{h\ge0}(r-h)_+ C_\ell(h),\quad
C_\ell(r)=G_\ell(r+1)-2G_\ell(r)+G_\ell(r-1)\quad(r\ge1).
\]
C_ell(0)=G_ell(1). No second derivative is taken through a changing
angle. For r>=D_B every pair has h<r, so
C_tot=2J_ell(2r)-J_ell(r).
For ell=(1,1), C_tot = E_cof(0)-A_B from RP-03, exactly.
At r_0=floor(B^(1/5))+1, RP-05 bounds |J_ell(r_0)| by
O(B^(delta-11/40)) uniformly also for nonzero-entry ell (the
mask has absolute value <=1). Let J be least j with r_j>=D_B.
With ell fixed, write Delta_j=J_ell(r_(j+1))-J_ell(r_j). Then
\[
C_{tot}=J_\ell(r_0)+\sum_{j=0}^{J-1}\Delta_j+2\Delta_J.
\]
This endpoint factor two matters: a sliding window at maximal
span is not identical to the full-window energy. Allow different
angles ell_j, replace Delta_j by J_(ell_(j+1))(r_(j+1))-
J_(ell_j)(r_j), and use the selected terminal row (1,1).
The exact identity holds up to O(tau_B) from the endpoint
recharts; or recover the fixed-row increments at cost
O(log B tau_B). This proves the angular work is paid without
any assumption of cross-scale independence.

## LR-05. Lorentz–Haar work law and remaining coherent deficit (PROVED LOCAL)

At a fixed row ell put V_(p,a,r)=W_(p,a,r)-W_(p,a+r,r)
and define D_U(r)=N_(2r)^(-1) sum ||S V||^2 and
D_T,ell(r)=N_(2r)^(-1) sum ||A_ell V||^2. The parallelogram
identity, translating a sum of zero-padded windows, yields
\[
U(2r)=2U(r)-D_U(r),\qquad
T_\ell(2r)=2T_\ell(r)-D_{T,\ell}(r).
\]
Hence for any new row ell' the exact defect is
\[
J_{\ell'}(2r)-J_\ell(r)
=U(r)-D_U(r)+T_\ell(r)-T_{\ell'}(2r).
\]
Equivalently J_ell'(2r)=2J_ell(r)-D_U(r)+D_T,ell(r)
+T_ell(2r)-T_ell'(2r). All angular terms are uniformly paid by
LR-03; even over O(log B) steps they cost o(1).
The surviving radial work is the **coherent aperture deficit**
U(r)-D_U(r), not the angular rechart work. Positive detail leakage
can compensate coherent growth; no sign of that deficit is implied
by the isometry.

Combining LR-04, RP-02/03/05, with Delta^U_j=U(r_j)-D_U(r_j):
\[
E^{raw}_{B,L}(0)=
\sum_{j=0}^{J-1}\Delta^U_j+2\Delta^U_J
+O(B^{\delta-11/40}+B^{\delta-1/2})+O(e^{-cB}).
\]
Proof: telescope U directly, terminal E_cof=2U(2r_J)-U(r_J)
by same pair counting, U(r_0)=J_ell(r_0)+T_ell(r_0). In fact
angular errors telescope in the direct coherent readout, avoiding
a logarithm; the cumulative absolute angle-work bound remains
valid. No sign or temporal probability assertion is hidden here.

**OPEN precise arrow:** prove an upper signed sum B^o(1) for the
actual U-D_U terms with literal RP force and Mahler boundary,
e.g. a potential V(r) with 0<=V(r)<=B^o(1) uniformly and
Delta^U_j <= V(r_j)-V(r_(j+1))+B^o(1) uniformly at dyadic steps.
Uniformly bounded V pays the extra terminal term; with only a
bound on V(r_0), require a separate terminal increment bound.
A uniform subpolynomial upper on each Delta^U_j
suffices since O(log B) factors are subpolynomial.
Persistent selected |F_v|>=epsilon along an expanding cohort
forces this signed sum to be >=B^(epsilon²/(16 log R)-o(1))
by RP-01. No full selected decay is asserted.

## LR-06. Hostile common scalar orbit (REFUTED geometric shortcut)

Use the real rational zero-force comparator
x_n={16^(n-1)/(16^4-1)} on genuine legal (3,2) edges.
Here A=32,C=12; take the legal source residue N=23 mod32
(e.g. N=119 maps to M=45, increment 32 maps to 12).
Then N=3 mod4 and M=1 mod4 throughout that cohort. Thus the
two coordinates are different fixed phases of their two-rate
shift: x_N=16^2/(16^4-1), x_M=1/(16^4-1).
For v=1, d=e(x_M)-e(x_N)!=0 constant, and every bank character
has the same modulus |d| after signing: E=|Gamma_L| |d|^2.
This grows like B^(delta+o(1)) at RP's logarithmic depth, and
violates subpolynomial control. The comparator uses one common
scalar orbit, actual legal edges, native bin marks, cotangent
boosts and all the uniformly paid transverse/rechart and near
bounds. It does NOT use the literal BBP force, original zero
seed or Mahler passport: not a counterexample to literal pi.
It decisively refutes the inference from Lorentz covariance
and angular decay alone to selected decay. All-negative or
all-positive interpretations of the radial signed flux must
also survive this boundary control.

## Claim ledger and next discriminating probe

- LR-01–05: PROVED LOCAL / DISCLOSED algebra and asymptotic bounds
  under the same cohort and prime-order hypotheses as RP. No new
  external estimate or authority asserted.
- LR-06: REFUTED purely geometric extrapolation on the explicitly
  broader comparison class. Authentic BBP remains a separate object.
- Finite receipt: OBSERVED exact formal rational phase expansion,
  actual P/Q carries, frame projections, empty-block and terminal
  controls. Finite artificial Riesz depth may exceed the asymptotic
  depth; finite tests are not evidence for asymptotic saving.
- OPEN: coherent radial deficit of LR-05. Next lamp: derive a
  multiscale discrete Ward potential for this scalar coherent
  sector from the authentic Mahler numerator/height and P/Q
  carry chronology; discriminate the common period-four driver
  and finitely altered authentic prefixes, not just angular
  projection noise. Relative decay alone is not pi normality.
