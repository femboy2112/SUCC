# Principia Rigiditatis Antifocalis
## Two-rate native bright anti-focusing, infinite frame twist and dark record

2026-12-18. Additive child of IN #967,
c0c758cc69678ea65804b1e5fcfa48bb95843beb.
Direct donors: IN, MG, RW, AR, DU, HI, DO, HR and the literal
four-pole force. All donor and archival material remains read-only.

**Verdict.** The actual TWO Collatz-decimated real chronologies
supply a second-order stencil annihilating the homogeneous
radial phase and retaining a nonzero literal tail. At fine
aperture this excludes macroscopic bright focusing even at
the identity embedding, including all pairs of source and
successor histories. A countably infinite unitary twist
extends the phase record to all finite-order signed charge
histories; the reduced fold has an exact block structure.
The coherent identity port after chronology tagging decays.
The original untagged port is not identified with it.
A single alien force edit preserves the preceding history,
all subsequent literal forces and local binary/ternary marks
while keeping a macroscopic untagged work bias. Thus the
remaining zero-origin source-specific arrow is real.

## 1. Exact chronology and native tail curvature

Keep \(U_0=0,\ U_N=16U_{N-1}+r_N\) with the original BBP force
\(r_N=4/(8N-7)-2/(8N-4)-1/(8N-3)-1/(8N-2)\).
Write
\[
P_0(t)=(1-t)(4+4t+4t^2+2t^3+t^4).
\]
The DU/RW future Green tail has the exact integral
\[
T(x)=\int_0^1 \frac{t^{8x}P_0(t)}{16-t^8}\,dt,\quad
U_N=16^{N-1}\pi-T(N).
\]
The literal folded lift \(Z_N=C_{N+1}/16\) is
\[
Z_N=16^{N-1}\pi-T_f(N)-a_{N+1}/16,\quad
T_f(x)=T(x+1)/16,\quad 0\le a_{N+1}<1/H_{N+1}.
\]
MG proves \(1/H_{N+1}\le(2N+1)2^{-2N}\).
Write either real lift as \(u_N=16^{N-1}\xi-S_N\):
raw \(S_N=T(N)\), folded \(S_N=T_f(N)+a_{N+1}/16\).
On the literal source \(\xi=\pi\). The same representation
holds with a changed homogeneous constant \(\xi\) after
a single alien edit, when all later forces are literal.
No alteration of \(\xi\) is allowed in the certified source.

**Lemma A1 (disclosed).** For x>=1, \(T(x)\asymp x^{-2}\),
\(-T'(x)\asymp x^{-3}\), with positive absolute constants.
The same holds for \(T_f\).
Proof: \(4(1-t)\le P_0(t)\le15(1-t)\) and
\(15\le16-t^8\le16\). Bounding the integral by beta
integrals gives the first result. Differentiate under
the integral, and use
\(1-t\le-\log t\le(1-t)/t\):
\[
\frac4{(8x+1)(8x+2)(8x+3)}
\le -T'(x)
\le \frac{16}{8x(8x+1)(8x+2)}.
\]
These are integrable majorants locally at x>=1.
For addresses n,m comparable to B, with bounded fixed
progression steps A,C and shift j<=O(log B), it follows
that
\[
|S_n-S_m|\asymp |n-m|/B^3
\]
outside a ridge \(|n-m|\le B/\log B\), and that
\[
|(S_{n+Aj}-S_{m+Cj})-(S_n-S_m)|
=O_{\mathbf h}((j+1)/B^3).
\]
For the folded case add the exponentially small anchor
terms, which are absorbed on the stated domain.
Thus the signed tail differential is stable up to
relative o(1) through a logarithmic short block. QED.

## 2. Two-rate stencil: the real source cannot focus arbitrarily finely

Fix a complete legal word \(\mathbf h=(h_0,\ldots,h_{\ell-1})\)
on a growing genuine active segment. RW gives the
two lists \(N_i=n_0+2^H i,M_i=m_0+3\,2^{s_0} i\),
\(H=\sum h_j,\ s_0=H-h_0\), size B each.
All endpoints are comparable to B for fixed word.
For any ordered pair of list types, advance their
indices together along a diagonal. This gives steps
\(A,C\in\{2^H,3\,2^{s_0}\}\) and a phase difference
\[
\theta_j=u_{n+Aj}-u_{m+Cj}.
\]
Set \(a=16^A,b=16^C\).

If a=b then offsets 0,p with coefficients \(a^p,-1\)
annihilate the entire homogeneous component. If a!=b,
choose any \(0<p<q\); the offsets 0,p,q with coefficients
\[
(c_0,c_1,c_2)=
(a^p b^q-a^q b^p,\ a^q-b^q,\ b^p-a^p)
\]
annihilate both geometric sequences. Consequently, exactly
on real lifts, with no unknown winding term,
\[
\boxed{\sum_{j\in\{0,p,q\}}c_j\theta_j
=-\sum_{j\in\{0,p,q\}}c_j(S_{n+Aj}-S_{m+Cj}).}
\]
Here indices of the coefficients follow the ordered offset list.
For the same-rate case use its two offsets.
Since a,b are distinct powers of 16, the first coefficient
dominates: \(|c_0|\ge6(|c_1|+|c_2|)\).
Indeed after exchanging a,b if needed,
\(c_0\ge(15/16)a^p b^q\) and \(|c_1|+|c_2|\le2b^q\).
For same-rate the dominance factor is at least 16.
This is source-specific real curvature, distinct from IN's
3-primary resonant divided-difference valuation.

**Theorem A2 (disclosed, selected fine anti-contact).**
For either actual raw or folded lifts, set
\(Q=\lfloor B^{1/2}\rfloor\), and let \(\mathcal F_Q\)
be reduced circle rationals with denominator at most Q.
For sufficiently large B there exists \(c_{\mathbf h}>0\)
such that the fraction of all ordered pairs of the two
lists, counted with multiplicity, whose phase difference
lies within \(\rho=c_{\mathbf h}/(B^2\log B)\) of ANY
center of \(\mathcal F_Q\), is \(O_{\mathbf h}(1/\log B)\).
The same conclusion holds after an arbitrary homogeneous
seed shift at a fixed earlier clock, provided the later
force is literal.

Proof. The ridge of close address pairs \(|n-m|\le B/\log B\)
costs O_word(B^2/log B+B), since each progression has
positive integer step. Partition every index diagonal
into blocks of length
\(L=\lfloor\log B/(8\log D)\rfloor\), \(D=\max(a,b)\);
L tends to infinity. There are O(B) diagonals.
Suppose three distinct nonridge contacts occur in one
block (two suffice for same rate). Treat the first as
origin, use the stencil above. By Lemma A1, through the
block the signed tail difference stays within relative
o(1) of its initial value, whose absolute value is
at least c_word/(B^2 log B). The coefficient dominance
then implies
\[
\left|\sum c_j\theta_j\right|\ge
c'_{\mathbf h}|c_0|/(B^2\log B).
\]
The sum of coefficient magnitudes is O(D^(2L))=O(B^1/4),
and all tails are O(B^-2), so this combination is O(B^-7/4).
Write each contact as an exact rational lift \(f_j\), with
denominator at most Q, plus an error of absolute value <=rho.
The combined rational lift has denominator at most Q^3:
if nonzero its magnitude is >=Q^-3>=B^-3/2.
For sufficiently large B the upper bound O(B^-7/4) plus
the combined errors excludes that possibility. Hence
the combined rational equals zero. But taking c_word in
rho sufficiently small makes \(\rho\sum|c_j|\) smaller
than the lower bound for the nonzero native stencil.
Contradiction. Thus each block contributes at most two
nonridge contacts, even for pair-dependent centers.
Summing over blocks and adding the ridge gives
O_word(B^2/log B). The cancellation of the homogeneous
component is exact for every xi, so also holds for the
declared post-edit controls. QED.

With the authentic HI aperture
\[
A_K(x)=K^{-1}\sum_{h=0}^{K-1}e^{2\pi ihx},
\quad \Phi_K=|A_K|^2\le\min(1,(4K^2\|x\|^2)^{-1}),
\]
A2 yields the following new literal selected result:
\[
\boxed{
\frac1{4B^2}\sum_{i,j,\sigma,\tau}
\max_{f\in\mathcal F_Q}
\Phi_K(u_{i,\sigma}-u_{j,\tau}-f)
=O_{\mathbf h}(1/\log B)
}
\]
uniformly for \(K\ge B^2(\log B)^2\).
Here sigma,tau range over source and successor labels.
Outside the contacts, the envelope is O(1/log^2 B).
This is not the identity-parameter Fourier delta of IN;
it rules out fine REAL phase-pair focusing at the
selected embedding, a different, genuinely causal probe.
The same bound holds if the phase pairs are multiplied
by a FIXED nonzero harmonic, by scaling the tail and
constants. No coarse-angle or low-harmonic cancellation
is inferred from a fine contact estimate.

## 3. The coupled bright bridge and dark record at the identity

Retain both the SUCC/FUCC path label and its chronological
phase. In the 2B-dimensional label space, let
\[
|\omega\rangle=(2B)^{-1/2}\sum_i|i\rangle,\qquad
|\psi_{v,t}\rangle=(2B)^{-1/2}
\sum_i s_i e^{2\pi iv a_t U_i}|i\rangle ,
\]
where s_i is -1 on sources, +1 on first successors;
the native fixed-word work weight w is kept separately.
At t=0, \(\langle\omega|\psi_{v,0}\rangle\) is
the normalized signed raw harmonic current \(J_v/(2wB)\)
when w!=0. For w=0 work is zero; the unweighted phasor
difference is still defined. Folded phases are another
choice at the literal embedding.

Use TWO coherent charge registers to keep both phase
orientations. Define
\[
|g_K(u)\rangle=K^{-1/2}\sum_{h=0}^{K-1}e^{2\pi ihu}|h\rangle,
\quad V_K|i\rangle=|i\rangle|g_K(u_i)\rangle|\overline{g_K(u_i)}\rangle.
\]
The bar is the complex conjugate in the specified charge basis.
This is an isometry because the original labels are orthogonal.
Its record Gram is exactly \(\Phi_K(u_i-u_j)\).
The two orientations are mathematical ancillas, not two
independent BBP histories. This is an explicit, declared
phase-tag readout, not a physically forced horizon.

Let \(\Pi_{\rm br}=|\omega\rangle\langle\omega|\otimes I\)
be the coherent path port with the full record retained.
Then the bright probability
\[
p_{\rm br}=\|\Pi_{\rm br}V_K|\psi_{v,t}\rangle\|^2
\le(4B^2)^{-1}\sum_{i,j}\Phi_K(u_i-u_j)
=O_{\mathbf h}(1/\log B)
\]
by A2, uniformly in v and t, INCLUDING t=0, for the
stated native aperture. The coefficient phases can be
arbitrary unit phases for this bound. The complementary
probability is exactly 1-p_br by orthogonality.
The charge register is an extra causal-information record:
if it is ignored, path coherences have been dephased.
It is not physical temperature or destruction of information.

At the literal embedding, denote
\(F(v)=(2B)^{-1}\sum_i s_i e^{2\pi iv u_i}\).
Expanding both charge registers gives the exact identity
\[
\boxed{
p_{\rm br}(v,0)
=K^{-2}\sum_{h=1-K}^{K-1}(K-|h|)|F(v+h)|^2.}
\]
Therefore for all integer v,
\[
K^{-1}\sum_{|h|\le K/2}|F(v+h)|^2
=O_{\mathbf h}(1/\log B).
\]
This is a selected harmonic-band anti-focusing theorem,
not a bound on every member of the band. A single fixed
harmonic has weight 1/K in the bridge.

The inherited IN conditional bin theorem also holds for
the tagged current at raw phases: each fixed charge output
adds a unit coefficient \(e^{2\pi i(a-b)U_i}\) independent
of t, without changing the native t-bin occupancy.
Average the conditional Parseval bound over the two charge
registers. At any fixed harmonic v,
\[
\mathbb E_{t_0,r}p_{\rm br}(v,t)\ll_{\mathbf h}
\min\{1/\log B,\ B^{-1/2}+3^{v_3(|v|)}/R\}.
\]
Here v!=0, R is the remaining IN support; the factor w
has canceled in the normalized harmonic state.
This uses genuine IN conditional support AND the native
real chronology; at R=1 the first, chronological-marked
bound remains effective. It resolves the marked port only.

## 4. Infinite-dimensional frame twist and fold: all finite orders

The finite apertures are not the definition of the complete
carrier. Let \(K_N=\operatorname{odd}(L_{8N-3})\) as MG, and
use the nested lifted conductors \(D_N=16^N K_N\).
They contain the actual raw phase denominators through N
and folded denominators through N-1. Each divides the next.
The direct-limit phase-label group
\[
G=\bigcup_N D_N^{-1}\mathbb Z/\mathbb Z
=\mathbb Q/\mathbb Z
\]
is countable; the equality follows because every finite
prime-power denominator eventually appears. No continuum
flat state over G is assumed.

Let \(\Gamma\) be the free abelian group of finitely supported
integer histories on positive addresses with two labels
(raw and folded). The native phase homomorphism is
\[
\Theta(\gamma)=\sum_N(\gamma_N^u U_N+\gamma_N^z Z_N)\pmod1.
\]
Every finite-order signed interaction is an evaluation of
this homomorphism, including arbitrarily high orders; no
Taylor truncation in differential order is involved.
Absolute winding can be retained in a separate real-lift
history register, since this phase map alone only sees
phase modulo one. The infinite Hilbert space uses
\(\ell^2(\Gamma)\otimes\ell^2(G)\) and the exact frame twist
\[
\boxed{\mathbb U|\gamma,q\rangle
=|\gamma,q+\Theta(\gamma)\rangle.}
\]
This is a permutation unitary of the orthonormal basis,
with inverse addition of -Theta. It is compatible with
all earlier conductor inclusions once the finite input
history and phase label occur in the finite carrier.
Additivity of Theta composes the controlled twists for
individual signed marks in ANY finite order. The group
is not a claim that different physical causal orderings
are identical: the declared history register carries only
these additive phase charges, and additional ordering and
winding labels may be kept orthogonally.

Prepare the charge vacuum |0>. The infinite fold is the
isometry \(\mathbb V|\gamma\rangle=|\gamma,\Theta(\gamma)\rangle\).
Its record labels the phase equivalence classes, with
kernel ker Theta of invisible charge differences.
It may not be replaced by the many-to-one map
\(|\gamma\rangle\mapsto|\Theta(\gamma)\rangle\) alone.
The full state retains the entire encoded input.
If the charge output is not observed, the exact reduced
fold on trace-class history density operators is
\[
\boxed{
\mathcal E_\infty(\rho)=
\sum_{q\in G} P_q\rho P_q,\quad
P_q=\sum_{\Theta(\gamma)=q}|\gamma\rangle\langle\gamma| .
}
\]
This is a trace-preserving completely positive idempotent
map: the P_q are mutually orthogonal with strong sum I.
On density matrices the positive sum converges in trace
norm, and extends by linearity to trace-class operators.
It retains all coherences inside equal-phase classes and
kills exactly the cross-class coherences. Its fixed
observable algebra consists of the block diagonal operators
commuting with all P_q. This is a precise characterization
of the complete phase-fold observer at arbitrary finite
interaction order, not a unique physically mandated choice.

The finite two-charge fold has entrywise kernel
\(\Phi_K(\Theta(\gamma)-\Theta(\gamma'))\).
This tends to the indicator of phase equality as K grows.
For each trace-class density the corresponding channels
converge to \(\mathcal E_\infty\) in trace norm: on finite
coordinate blocks entrywise convergence suffices; approximate
a density by a finite-coordinate truncation in trace norm
and use contractivity of both channels on Hermitian inputs.
The finite charge STATES in a common infinite charge register
need not converge in norm (normalized uniform packets spread);
this channel convergence and the separate exact group-label
unitary provide the infinite fold without inventing an
unnormalizable uniform state. For an actual finite cohort,
the exact infinite bright port is
\((4B^2)^{-1}\sum_q|\sum_{i:u_i=q}s_i|^2\)
at t=0 (unit phase factors equal within each class).
It obeys A2 by the equality-contact subcase.

This provides an ER/EPR-shaped algebraic record:
for a finite d-dimensional preparation subspace, the Choi
state of the isometry has reference reduction I/d, as in HI.
All of the record, including the dark complement, can be
recovered by the inverse controlled twist. No actual spacetime
wormhole, Hawking radiation or heat is established.

## 5. Higher-order chronological annihilator

For any finite set of signed affine clock legs
\(\theta_j=\sum_\lambda c_\lambda u_{n_\lambda+A_\lambda j}\)
with positive integer steps, let \(\mathsf S\) be the shift
on the sample index j and let \(\mathcal A\) be their distinct
radix rates \(16^{A_\lambda}\). The exact operator
\[
\boxed{\mathscr L=\prod_{a\in\mathcal A}(\mathsf S-a)}
\]
annihilates ALL homogeneous radial modes, at any finite order.
Consequently
\(\mathscr L\theta=-\sum_\lambda c_\lambda
\mathscr L S_{n_\lambda+A_\lambda j}\).
The homogeneous source phases are paid exactly, not by
dropping second or third differentials. For n_lambda/B
tending to positive lambda values and bounded j,
the original force asymptotic \(r_N\sim(15/64)N^{-2}\)
(from the four-pole numerator or beta integral) gives
\(T(N)\sim(1/64)N^{-2}\), \(T_f(N)\sim(1/1024)N^{-2}\).
Hence \(B^2\mathscr L\theta\) tends to
\[
-c_* \prod_{a\in\mathcal A}(1-a)
\sum_\lambda c_\lambda/\lambda_{\rm scale}^2,
\]
where c_* is the appropriate tail coefficient for a
common raw/folded choice. This supplies a higher-order
nonresonance test whenever the signed reciprocal-square
sum is nonzero. Coinciding or canceling legs and vanishing
leading sums require more source terms; no generic
all-orders anti-contact estimate is claimed. The infinite
twist preserves these higher-order differences for further work.

## 6. Crucible: why the untagged identity spike remains

The marked port is NOT the original current. At finite K,
postselect both charge outputs at basis value zero;
the amplitude on each path is exactly 1/K, independent
of phase. Conditional on this record outcome (probability
1/K^2), the original unmarked path state is recovered exactly.
Thus the small tagged bright probability cannot simply be
divided into a pointwise bound on the unmarked probability.
At infinite resolution the complete inverse unitary recovers
the unmarked state, not a forced vacuum. This is exact
record conservation of the HI/DO kind.

A stronger anti-inference control uses ONE alien force at
a fixed clock j0 preceding a growing native (3,2) word
in odd historical windows. Here the source range and
image range are disjoint and separated by a distance
comparable to B (M approximately 3N/8).
For each horizon choose a real driver alpha whose base-16
digits are zero on the source address interval and one on
the image interval, extended at each end by a growing margin
shorter than the separation. Such alpha can be rational
by choosing finite digits. Choose one rational force edit
eta at j0 with denominator prime to six and numerator
divisible by any prescribed 2^b, approximating
\((\alpha-\pi)/16^{1-j0}\) with accuracy o(16^-J)
after accounting for the horizon J and fixed j0.
Equivalently use the exact raw finite endpoint U_J to
choose the edit (as in the probe); the residual future
tail at J is O(J^-2). The real homogeneous constant is
changed to \(\xi=\pi+16^{1-j0}\eta\), with arbitrary
precision on a finite horizon because this rational
edit grid is dense. All prior forces, the zero initial
seed and all subsequent forces are unchanged.
At every later clock the edit contribution is 3-integral
and zero modulo 2^b, so all actual active depth/units
and the prescribed finite binary residues stay unchanged.
The canonical projection lattice remains the same.
One force is nonliteral; this is a horizon-dependent
alien control, not a different legal BBP path.

Its raw real source phases approach zero and the image
phases approach 1/15 as B grows, because the literal
future tails vanish. Since the DU P satisfies P(0)=4,
P(1/15)=14/15, the normalized unmarked work tends to
\(-46w/15\), a nonzero limit (w=3 on this word).
Nevertheless A2 holds uniformly on these mutants
because the homogeneous term was eliminated and all
post-edit forces are literal; the infinite and finite
marked ports contract as proved. IN's occupancy uses
the unchanged active units, so the conditional-group
bounds also survive. This refutes any proposed proof
using only post-cut local force chronology, bin occupancy,
the infinite phase fold, or fine contact suppression to
deduce untagged selected cancellation.
It does NOT refute cancellation on the authentic zero
seed AND fully literal force passport.

## 7. Claim ledger and next lamp

- Disclosed: A1 tail differential; A2 native two-rate selected
  real anti-contact/bright screen; exact chronological
  two-charge isometry, conditional/identity marked port
  contraction and harmonic-band estimate; countably infinite
  phase twist, exact reduced block fold and convergence;
  arbitrary finite-order annihilator and stated nonresonance
  condition. Both raw and folded gates in A2 are authentic.
- Observed: exact rational stencil/tail interval probes,
  finite group-algebra port identities, history-twist
  composition, true conductor inclusion and finite
  contact envelopes; single-edit control receipt.
- Refuted: full record-preserving transport or marked bright
  suppression implies untagged identity cancellation;
  post-cut chronology and actual local unit data determine
  the macroscopic selected bias without the literal earlier
  source passport.
- Dark: a quantitative bound on the signed unmarked
  low-frequency amplitude at identity, requiring a
  source-sensitive estimate pricing the zero-origin full
  literal chronology and phase-complement record. The
  higher-order annihilator gives a concrete source of
  new differential tests, but degeneracies need separate
  proofs. No pi normality, Collatz descent, RH or physical
  heat/ER=EPR solution claimed.
