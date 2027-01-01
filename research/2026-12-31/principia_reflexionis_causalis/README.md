# PRINCIPIA REFLEXIONIS CAUSALIS
## Native signed Gamma carry, common-rank duality, and completed spectral translations

Parent: PRINCIPIA TRANSPORTATIONIS RESIDUORUM (#1237,
4c5e4671f236123cf333d63c802b6861b623dd78). See HOLE_CONTRACT.md.

Domain: positive odd N-encoded J*0 carrier, paid accelerated word
\(x_{k+1}=(3x_k+1)/2^{a_k}\), exact \(a_k=v_2(3x_k+1)\). Native
TR live RR equality-case revelations, their signed Gamma block, selected
anchor, original-clock price, Ping-Pong and marked Riemann–Zappa chronology
remain available unmodified. The harmonic comparison extends a *paid joint
progression* to a bilateral rank lattice; this does not turn negative
integers into positive Collatz orbits. The arithmetic domain is not a finite
cyclic global Collatz dynamical system.

## RC-01 — exact transported residual lattice (PROVED)

For a compatible TR-02 gate from i to j, the entire paid joint source class
is \(x_i=r+Dq\), q integer, with exact Gamma word \((P,H,C)\),
\(H=3^{j-i}\), and next exact letter/ternary thresholds already imposed.
Hence \(x_j=y+Eq\), \(y=(Hr+C)/P\), \(E=HD/P\), integers.
The source and target anchors are \(t_i,t_j\); old credit depths \(c_i,c_j\).
Set
\[
 a=(r+t_i)/3^{c_i},\quad L=D/3^{c_i},\quad
 b=(y+t_j)/3^{c_j},\quad M=E/3^{c_j}.
\]
They are integral, L,M positive by the exact CRT threshold. Keep unreduced
a,b, not just residues. The full bilateral comparison rank is
\[
 R(q)=a+Lq,\quad S(q)=b+Mq,\qquad
 S(q)=\alpha(R(q)+\delta),
\]
\[
 \alpha=M/L=H3^{c_i}/(P3^{c_j}),\quad
 \delta=b/\alpha-a=K_{ij}/(H3^{c_i}),
 \quad K_{ij}=C+Pt_j-Ht_i.
\]
The last equality is native TR-01, divided by H times the old credit scale.
Actual residuals on a live chronological block select one exact q, not six
independent future choices. Positivity, full clock caps, and terminal masks
still apply pointwise. Incompatible gates have no comparison rank.
For arbitrary d>=1, \(q\bmod d\) is the common rank torsor; its two images
modulo dL,dM retain all offsets. d=6 is the native binary × ternary rank
refinement **of the joint fibre**, not a fresh independent selection of an
old cylinder's six children. CRT identifies rank k with
\((k\bmod2,k\bmod3)\), inverse \(k=3\beta+4\tau\bmod6\).

### Composition requires a pullback, not independent finite clocks

If the next block has source \(c+Nr\), target \(e+Tr\), solve
\(b+Mq=c+Nr\). A common rank exists iff gcd(M,N) divides c-b. If so,
q=q0+(N/g)u, r=r0+(M/g)u with
\(g=\gcd(M,N)\), \(q_0=(c-b)/g\,(M/g)^{-1}\bmod N/g\) (zero if modulus 1),
\(r_0=(b+Mq_0-c)/N\). This is the universal pullback of the two arithmetic
progression embeddings: any common middle point gives a unique u.
The new composed source and target progressions are exact, with
\[
 \alpha_{ik}=\alpha_{jk}\alpha_{ij},\qquad
 \delta_{ik}=\delta_{ij}+\delta_{jk}/\alpha_{ij}.
\]
The signed carry cocycle is retained by this affine composition and the
original Gamma records. This composed gate can be strictly finer than a
direct gate that omits the intermediate threshold. Mod d, original q and
r are images of the refined u with cardinalities d/gcd(N/g,d) and
d/gcd(M/g,d). They are not necessarily permutations. The actual triple
origin 133554870028580552267027101660698150873, clocks 2→6→9,
has image sizes 3 and 2 at d=6. Thus composing independent six-cell
circles would destroy rank information; taking their common refinement
first gives lawful composition. Code keeps both rank lifts, actual rank,
and every parent. No unmodified six-cell functor on arbitrary words claimed.

## RC-02 — exact Fourier-side Gamma kernel (PROVED)

With d positive, let \(m=dL,n=dM\). On the ordinary Euclidean Hilbert
spaces of functions on Z/m and Z/n, define isometries of the shared d-rank
space by
\[
 I_a f(a+Lq\bmod m)=f(q),\quad
 I_b f(b+Mq\bmod n)=f(q)
\]
and zero off the indicated fibres. Distinct q modulo d give distinct
endpoint residues. \(U=I_b I_a^*\) is a partial isometry, with
\(U^*U=I_a I_a^*, UU^*=I_b I_b^*\); both projections have rank d.
It maps the paid rank amplitude from source to target, retaining
coefficient and identifying the two arithmetic coordinate systems. It is
not a unitary between whole ambient groups when their sizes differ.

Take positive unitary DFT \(\mathcal F_\ell\) as in TR-05; the Fourier-side
operator \(V=\mathcal F_n U\mathcal F_m^*\) has exact matrix entries
\[
 \boxed{
 V_{jk}=\frac{\mathbf1_{j=k\bmod d}}{\sqrt{LM}}\,
   \exp\!\left(2\pi i\left[\frac{bj}{n}-\frac{ak}{m}\right]\right).
 }
\]
The proof is summing over the shared rank q: each exponential additionally
contains \(q(j-k)/d\), whose d-root sum is d or zero. The d cancels the
normalization \(\sqrt{mn}=d\sqrt{LM}\). Both endpoint phases are retained.
Each rank frequency fans out coherently along the two actual conductors.
The symbolic implementation stores rational turns mod 1 and exact
normalization squared, so huge native moduli need no dense array. Dense
small-control DFTs only check implementation.

## RC-03 — completed reflection and its dual native operator (PROVED comparison)

On any periodic function space let \(J_\ell f(r)=f(-r)\),
\(P_\ell^0=(I+J_\ell)/2,P_\ell^1=(I-J_\ell)/2\), and
\[
 B_\ell=P_\ell^0-iP_\ell^1,\qquad
 \mathcal A_\ell=B_\ell\mathcal F_\ell.
\]
By TR-06, with positive finite DFT sign and negative continuous Fourier
sign, the completed periodic Dirichlet law is
\[
 \Lambda_{\ell,f}^{\epsilon}(s)
   =\Lambda_{\ell,\mathcal A_\ell f}^{\epsilon}(1-s).
\]
Indeed \(\Lambda_{\ell,f}^\epsilon(s)=(-i)^\epsilon
\Lambda_{\ell,\widehat f}^\epsilon(1-s)\). DFT commutes with parity,
\(\mathcal F_\ell^2=J_\ell=B_\ell^2\), so \(\mathcal A_\ell^2=I\)
and A is a unitary involution (including both parity phases).
The unique dual operator making the square commute is
\[
 U^\vee=\mathcal A_n U\mathcal A_m
       =B_n V B_m^*,\qquad
 \mathcal A_n U=U^\vee\mathcal A_m.
\]
Uniqueness follows by right-multiplying with A_m. Dualization squares to
the original U and respects composable maps on a common ambient space;
rank projections also dualize. This is not the assertion \(U^\vee=U\).
Since \(B=(1-i)I/2+(1+i)J/2\), explicitly
\[
 U^\vee_{jk}=\sum_{\rho,\sigma=\pm1}
  c_\rho\overline{c_\sigma}V_{\rho j,\sigma k},\quad
 c_+=(1-i)/2,\quad c_-=(1+i)/2.
\]
All four contributions, possibly interfering, are stored with rational
turns and Gaussian-rational coefficients. No phase discarded. On fully
matched rank lifts composition is exact; RC-01 explains when independent
rank cells cannot be composed unmodified. At m=1 and constant coefficient,
TR ordinary completed zeta is recovered. General cell data is a periodic
Dirichlet completion, not ordinary zeta with a different argument alone.

## RC-04 — raw parity commutation obstruction (PROVED and counterexample)

Raw parity preserves the source support iff L divides 2a; its induced
rank reflection then is \(q\mapsto-q-2a/L\bmod d\), otherwise the source
fibre and its reflected fibre are disjoint. Likewise M divides 2b on
the target. Thus \(J_n U=U J_m\) iff both divisibilities hold and
\(-2a/L=-2b/M\bmod d\). Necessity: invariance of both initial and final
projections and equality of the induced rank permutations. Sufficiency:
equality on the basis of the two fibres and their complements.

Let s,t be the source and target rank reflection offsets if defined,
\(f_s,f_t\) the respective numbers of fixed ranks (solutions of 2q=s,t
mod d; zero for disjoint reflection), and \(h=d\) when both offsets
exist and agree, otherwise h=0. Then exactly
\[
 \|P_n^\epsilon U P_m^\eta\|_{HS}^2
   =\tfrac14[d+(-1)^\epsilon f_t+(-1)^\eta f_s
                  +(-1)^{\epsilon+\eta}h],
 \quad
 \|J_nU-UJ_m\|_{HS}^2=2(d-h).
\]
Expand the squared HS norm by cyclic trace of projections and U. Terms
are trace U*U=d, the fixed-rank traces for each support, and
Tr(U* J_n U J_m), which is zero if either fibre is disjoint from its
reflected fibre; otherwise it is the trace of the cyclic translation
by the offset difference. That trace is d iff the difference vanishes.
All four sectors retain their energies, whose sum is d. This is finite
harmonic mixing, never a quantum-entanglement witness.

Actual hostile second-resonance block (same origin as TR)
268932414164392776572772172233326412733, clocks 106→108, gives
\[
 (a,L;b,M)=(768,1179648;0,2592),\quad
 \alpha=9/4096,\quad\delta=-768.
\]
Source support is not reflection invariant; target support is.
The rank-zero source basis indexed by 768 is a counterexample: \(U J_m\)
kills it (negative 768 is off-fibre), whereas \(J_n U\) sends it to the
basis at zero. At d=6, HS commutator squared is 12, parity-sector squared
norms are ((2,2),(1,1)) in target-row/source-column order. Therefore the
unmodified native map cannot commute even with the parity underlying the
completed reflection in general. This refutes the naive parity-preserving
intertwiner; it does not refute RC-03's properly dualized construction.

## RC-05 — analytic signed carry shift and reflected lowering (PROVED)

Let f(q mod d) be any complex rank amplitude, bounded automatically.
Define the endpoint half bilateral Dirichlet sums, omitting zero exactly,
\[
 Z_R^\epsilon(s)=\tfrac12\sum_{q:R(q)\ne0}
   f(q\bmod d)\operatorname{sgn}(R(q))^\epsilon |R(q)|^{-s},
\]
and similarly Z_S. For Re s>1, they equal the ordinary positive Dirichlet
sums of the corresponding parity projections of I_a f and I_b f.
Choose finite common head \(\mathcal H=\{q:|R(q)|\le D\}\), with
\(D=\max(1,2|\delta|)\). Let H_R,H_S be sums over that same head, each
omitting its own zero. All potentially sign-changing or zero source/target
points lie in this head. Outside it sign S=sign R and
\(|\delta/R|<1/2\). Binomial expansion there yields the exact law
\[
 \boxed{Z_S^\epsilon(s)=H_S^\epsilon(s)+
 \alpha^{-s}\sum_{h\ge0}\frac{(-1)^h(s)_h}{h!}\delta^h
 [Z_R^{(\epsilon+h)\bmod2}(s+h)-H_R^{(\epsilon+h)\bmod2}(s+h)].}
\]
Here (s)_h is the rising factorial. For each rank, expand
\(|S|^{-s}=\alpha^{-s}|R|^{-s}(1+\delta/R)^{-s}\).
The term \(R^{-h}\) multiplies the signed parity, proving that **every
odd carry order switches parity**. No sign or zero may be moved out of
the head. This yields a genuine carry-sensitive observable beyond
transporting the amplitude alone.
Absolute convergence and exchange of sums for Re s>1 follow from the
uniform geometric bound in h (rising factorial/h! grows at most
polynomially on compact s sets). More explicitly on a compact s set,
for h sufficiently large choose h0 with Re(s)+h0>1 uniformly. Then the
tail over q at order h is bounded by a constant times
\((|\delta|/\min_{\mathrm{tail}}|R|)^{h-h0}\), using convergence of the
h0 sum and the fixed factor \(|\delta|^{h0}\); if delta=0 only h=0
survives. The ratio is strictly below 1/2, and the remaining finite
h terms are meromorphic by TR-06. Thus the grouped expression admits
meromorphic continuation on C; equality by uniqueness of continuation.
No unrestricted rearrangement at singularities: use meromorphic germs
and keep head with its matching term.

Put \(g_{\ell,\epsilon}(s)=
\ell^{s/2}\pi^{-(s+\epsilon)/2}\Gamma((s+\epsilon)/2)\).
Then \(\Lambda_{m,I_a f}^\epsilon=g_{m,\epsilon} Z_R^\epsilon\),
and similarly at target n. Write \(\eta_h=(\epsilon+h)\bmod2\).
Multiplying by \(g_{n,\epsilon}(s)\), and using TR-06 for each
completed transform, yields the explicit dual lowering identity
\[
\begin{split}
 (-i)^\epsilon \Lambda_{n,\widehat{I_b f}}^\epsilon(1-s)
 &= g_{n,\epsilon}(s)H_S^\epsilon(s)\\
 &+\alpha^{-s}\sum_{h\ge0}\frac{(-1)^h(s)_h\delta^h}{h!}
 \frac{g_{n,\epsilon}(s)}{g_{m,\eta_h}(s+h)}
 \big[(-i)^{\eta_h}\Lambda_{m,\widehat{I_a f}}^{\eta_h}(1-s-h)
      -g_{m,\eta_h}(s+h)H_R^{\eta_h}(s+h)\big].
\end{split}
\]
Read as a meromorphic identity of grouped expressions (not individual
products at coincident poles). The reflected argument is **lowered by h**
relative to 1−s, with sign-sensitive coefficient, conductor ratio,
Gamma factor, parity phase and complete head subtraction. There is no
binary/ternary Euler-factor substitution. This proves spectral transport
of the paid affine Gamma carry, not that an ordinary scalar zeta value
can decode the entire infinite trajectory.

### Coherence of the signed series on shared rank

After RC-01 pullback, affine composition has delta =
delta1+delta2/alpha1. Choose a common finite head large enough that
\((|\delta_1|+|\delta_2|/\alpha_1)/|R|<1/2\) on the tails.
Absolute double series can then be regrouped. Order h after the two
transports has coefficient
\[
 \sum_{k=0}^h \alpha_2^{-s}\frac{(-1)^k(s)_k\delta_2^k}{k!}
 \alpha_1^{-(s+k)}
 \frac{(-1)^{h-k}(s+k)_{h-k}\delta_1^{h-k}}{(h-k)!}
 =(\alpha_1\alpha_2)^{-s}
    \frac{(-1)^h(s)_h}{h!}(\delta_1+\delta_2/\alpha_1)^h .
\]
Use (s)_k(s+k)_(h-k)=(s)_h, then the binomial theorem. Parity adds mod 2,
reflected argument decreases by h total; exact finite heads are evaluated
on the same pulled-back rank so no head information disappears.
This gives a coherence identity for the actual Gamma cocycle, with
non-unit rank strides handled by RC-01. The integer-s certificate
independently enumerates each coefficient convolution; finite Mellin
probes use exact rational arithmetic, a finite rank window, and bound
the omitted h-orders by the first omitted term divided by 1−r, where
r=|\delta/R|(s+h+1)/(h+2) for the succeeding ratio after order h+1.
For s>=2 these ratios decrease, so the geometric bound is rigorous.
This does not constitute a numerical proof of analytic continuation;
the latter is above.

## RC-06 — exact completed polar bookkeeping and terminal boundary (PROVED)

For the even completed endpoint, TR-06 gives residues
\[
 \operatorname{Res}_{s=1}\Lambda_{m,I_a f}^0(s)
   =(\sum_{q\bmod d} f(q))/\sqrt{dL},\quad
 \operatorname{Res}_{s=0}\Lambda_{m,I_a f}^0(s)=
 \begin{cases}-f((-a/L)\bmod d)& L\mid a,\\0&\text{otherwise}.\end{cases}
\]
Similarly target denominator sqrt(dM), and its zero rank -b/M if integral.
Residue at 1 therefore scales as alpha^(-1/2) (including zero numerator).
At 0 the support itself can change under signed affine carry; odd
completion has neither even polar term. The actual second-resonance
example RC-04 has the *full comparison* rank-zero point R=768,S=0,
source integer 2261,target integer 5; next exact letter 4 sends 5→1.
Thus it is a formal zero/terminal boundary, not a positive live
revelation. For the uniform amplitude on all six rank cells, source
zero-pole residue is 0 and target residue -1. For the actual transported
rank of the large origin (cell 2 mod 6), both zero-pole residues are 0,
so do NOT attribute the comparison pole birth to its actual live
impulse. Rank zero is kept in the finite head and in the native zero mask;
rank 2 retains its actual nonzero residual and signed price. This is a
concrete mechanism by which the affine carry transports zero-support
information without assigning infinite credit. Deleting the head, or
declaring the comparison zero a live pole, fails.

## RC-07 — Ping-Pong and Riemann–Zappa transport (PROVED marked lift)

For each actual incoming TR link retain its Gamma word, exact rank,
six-cell map, phase certificate, two separate amplitudes at selected
cell q mod 6 (signed normalized transport and original-clock primitive
price). Weight is not a probability; unit amplitude tests and actual
weight channels remain separate. In the first-live event there is no
incoming link, and root 1 is null. For every TR marked ordered pair,
before and after clocks are reconstructed independently from the
original mark indices. Each product of two sign weights is the sum
of the tensor rank amplitudes (only one occupied cell per nonzero
factor). Exact equality checked for all four sign products in both
channels, prior/after, including paid lookahead. The dual tensor map
is \(U^\vee_i\otimes U^\vee_j\) by linearity of the two independent
rank coordinate lifts; raw lag, pair report equality, block lag,
exclusion, roof debt and native scalar Zappa are not altered. We do not
claim that a scalar sum is invariant after replacing it by an arbitrary
Fourier component. Neither entanglement nor spectral coercivity is
deduced from this separable tensor bookkeeping.

## RC-08 — uniform fixed-origin relative spectral-shift budget (PROVED)

On the actual live link i→j define
\[
 \rho_{ij}=\delta_{ij}/R_i,\qquad
 F_i=Q_i3^{c_i}R_i=W_{i+1}+\sigma_iQ_{i+1}.
\]
TR-04 gives exactly
\[
 \boxed{\rho_{ij}=(F_j-F_i)/F_i,\qquad
 1+\rho_{ij}=F_j/F_i>0.}
\]
This is the dimensionless shift in the Mellin binomial series evaluated
on the actual residual, not a cylinder density. Because a live event
has target odd \(x_{i+1}\ge3\), \(W_{i+1}\ge x_0\), and
\(F_i=Q_{i+1}(x_{i+1}+\sigma_i)\ge(2/3)W_{i+1}\ge 2x_0/3\),
the inherited distinct-source signed variation bound becomes
\[
 \sum_{\text{successive live, distinct prefix}}|\rho_{ij}|
 \le \frac{3}{2x_0}\sum |F_j-F_i|
 \le \boxed{\tfrac32(9\,2^{40}-7)}.
\]
The last bound is uniform in the initial integer. It is extremely loose,
but unlike a positive price bound it controls *relative order-one*
spectral translations themselves. For every epsilon>0 the number of links
with |rho|>=epsilon is at most this constant divided by epsilon.
Actual live \(R_i\ge3\) since it has further nonzero ternary revelation,
so its rank belongs to the finite head of RC-05 iff |rho|>=1/2.
Thus an infinite nonrepeat with infinitely many live links has only
finitely many actual-head exceptions: eventually the expansion is
valid on every actual link and rho tends to zero. This is a conditional
spectral adiabaticity statement, not a physical thermodynamic assertion.

For any fixed integer h>=1 on the remaining |rho|<1/2 links,
\(\sum|\rho|^h\le2^{1-h}\sum|\rho|\), so each normalized shift order
has absolute summability (a fixed compact-s set also bounds the
binomial coefficients as in RC-05). The relative Mellin distortion
\((1+\rho)^{-s}\) has summable deviation from 1 on compact s sets
by integrating its derivative in rho on [-1/2,1/2].
The signed product telescopes exactly
\(\prod(1+\rho_{ij})=F_{\rm last}/F_{\rm first}\)
and powers are unambiguous for positive ratios. No logarithm branch
is selected for a negative gain. Indeed
\(\sum|\log F_j-\log F_i|\le 3/(2x_0)\sum|F_j-F_i|\)
by the same lower bound. Hence the normalized product of affine
carry distortions has finite nonzero limit on a hypothetical nonrepeat
with infinitely many live links, or a finite eventual-1 history.
This does not count arbitrarily small relative shifts or forbid
arbitrarily many backward frontier motions; nor does it constrain
an indefinitely repeated nontrivial cycle by this distinct-prefix
proof. A nonrepeat exceptional orbit could in principle have ever
smaller relative carries; this is exactly the next obstruction.

## Frontier verdict

RC-01–08 are genuine exact finite/local proof steps and an analytic
comparison theorem. They close the paid affine transport/reflection
edge and refute naive raw parity commutation. The mere conjugation in
RC-03 alone would be only a reformulation; RC-02's explicit kernel,
RC-04's counterexample, RC-05's convergent carry-dependent analytic
series/coefficient coherence, and RC-06's pole support rule pay the
novelty tax. Full nonlinear Collatz conjugacy, source-sensitive lower
renewal cost, unweighted history exhaustion, cycle/divergence exclusion,
RH/OT-08 and physical ER=EPR remain OPEN. Next lamp: determine whether
sequence-level parity/pole/shift information, weighted by original-clock
price, after RC-08's normalized large-shift exhaustion, but coupled across actual common ranks, yields a coercive fixed-origin
observable not defeated by shrinking weights or alternating sign cancellation.
