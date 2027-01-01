# PRINCIPIA CLAUSURAE SPECTRALIS (CL)
## Three-position rail surgery, source-identifying prime clocks, and same-order edit exclusion

2026-12-31 — additive sequel to RIGIDITATIS ADELICAE #1218, coupled to
the original-zero BBP Gamma and OPERATION TALISMAN. **Disclosed exact
arithmetic rigidity, not a proof of OT-08 or normality.** The Weyl form
below is an equivalent criterion, not a new estimate.

### 0. Source, objects, and the three positions

Use the repository's one-based force marks $n\ge1$:
$$
r(n)=\frac4{8n-7}-\frac2{8n-4}
-\frac1{8n-3}-\frac1{8n-2},\qquad U_n=16U_{n-1}+r(n),\quad U_0=0.
$$
Tap marks are pairs (n,lane). Their raw denominators are $8n+s$
with $s\in\{-7,-4,-3,-2\}$, and coefficients $c=4,-2,-1,-1$.
Use the original marks, not a sampled CRT phase or reset trajectory.
For a window $w=[n,n+L-1]$ its local Gamma transport is
$$
G_w=U_{n+L-1}-16^LU_{n-1}=\sum_{t=0}^{L-1}16^{L-1-t}r(n+t).
$$
A local zero of the *displacement* does not reset $U_{n-1}$.
The exact J*0 representation is the marked sum of the convolutions
$(e,1)*(0,c/d)$ evaluated at 16. The full multiplication journal,
unwrapped rational result, winding, reduced residue, Gamma word and
inverse are retained. Addition at an existing coefficient is not
insertion of a chronological tick: an integer superposition has zero
circle residue but leaves raw winding.

Leah's proposed three logical situations receive a common finite
path category: objects are marked chronological boundaries, arrows
are sequences of full radix ticks. A native window has L consecutive
original marks. An insertion retains every original mark in order and
adds q ticks at gaps 0,...,L; gap 0 is **before**, gap L **after**,
and the strict intermediate gaps are **inside**. The initial and
terminal boundary frames can retime uniformly; original labels may
not be relabelled without recording it. The affine composition law
$(a,b)\circ(c,d)=(ac,ad+b)$ on steps $x\mapsto16x+r(n)$
gives the marked path functor. A pair of full ticks has slope 256,
not 16: equality as affine maps on more than one input requires a
different frame or extra transport. Equality at a single phase is
weaker, and is precisely why an independent pole certificate matters.

On the infinite ordinary successor order, a fixed finite prefix can
be prepended at the cost of a shift of origin; an event after *all*
natural marks has order type omega+1, not a new finite clock of N.
Literal adjacency-preserving insertion between consecutive integer
marks is impossible by definition. This alone says nothing about
the possibility of an additional weighted form on the same indices.
We prove the stronger **arithmetic phase test** of marked edits, not
an order-theoretic tautology.

### 1. The source already knows each force clock (CL-01)

Using the positive decomposition of the native rational force
or the integral of $x^{8(n-1)}(4-2x^3-x^4-x^5)$ over [0,1],
$r(n)>r(n+1)>0$. The first two values are 47/15 and 106/819.
The first fractional part is 2/15, larger than the second whole
force; every subsequent force lies in (0,2/15). Thus $r(n)\bmod1$
identifies n uniquely, and the first integer winding is 3.

In consecutive original raw observations this identity is witnessed
by $U_{n+1}-16U_n=r(n+1)$, even modulo an integer. A shifted clock
cannot still be the original consecutive force. This is a statement
about the *forced rational* orbit, not the completed pure radix orbit.

### 2. Prime clocks: a stronger version of the adelic resultant (CL-02)

Fix an exponent cap H>=L-1 and cutoff y>=8H+5. For two distinct
source marks in the window their denominator difference is nonzero
and at most 8(L-1)+5 in absolute value. Hence any prime p>y dividing
one denominator cannot divide another.

Choose a prime witness for a mark if in addition
$$
\operatorname{ord}_p(16)>H .
$$
Store the full exponent e=v_p(d), the raw factorization and the
residues 16^j mod p for 1<=j<=H. Such a prime certifies not merely
the pole but the clock at which it was transported. Different marked
poles have distinct witness primes.

Let an assignment a send every original pole to an exponent in
[0,H], or to the deletion symbol bottom, interpreted as weight zero.
Its exact observation is $F(a)=\sum (c/d)16^{a}$, with the stated
deletion convention. Consider a second assignment b. At a changed
mark the weight difference is $16^b-16^a$, or a signed power of 16
if exactly one side is deleted. It is nonzero modulo p by the order
condition; p is also coprime to c. No other mark has a p denominator.
Consequently the exact rational difference satisfies
$$
v_p(F(b)-F(a))=-e.
$$
Let P(a,b) be the product of p^e over changed marks with witnesses.
They are distinct, so
$$
\boxed{P(a,b)\mid\operatorname{den}(F(b)-F(a)).}
$$
All factor, lag and signed impulse information survives. If every
mark is witnessed, the assignment-to-rational-phase map into Q/Z
is injective, even allowing deletions. For a fixed nonzero Fourier
mode h with p not dividing h the same obstruction applies to h times
the phase. More generally include each p^e for which v_p(h)<e.
Missing witnesses yield a partial product, never a fabricated
certificate. This result needs neither estimates of prime gaps nor
independence of prime labels.

For an external rational correction C, exact phase repair
$F(b)-F(a)+C\in\mathbb Z$ requires
$$
\boxed{P(a,b)\mid\operatorname{den}(C).}
$$
For closure at mode h retain exactly the required witnesses above.
Proof: if a repaired witness denominator had valuation less than e,
the negative valuation -e would persist. Nonzero rational phase is
not a uniform *real metric* lower bound beyond its reciprocal
denominator. Do not replace this exact observation by an upper bound
on close-bin occupation.

### 3. Almost every polylogarithmic window is fully witnessed (CL-03)

Let B->infinity, H=O((log B)^A) for any fixed A>0, and L<=H+1.
For all sufficiently large B put
$$
y_B=\exp\left(\frac{\log B}{(\log\log B)^2}\right),
$$
which exceeds 8H+5, and let the finite bad prime alphabet E consist
of the primes <=y_B together with prime divisors of
$\prod_{d=1}^{H}(16^d-1)$. The latter contribute at most
2H(H+1) distinct primes, because the logarithm base 2 of the product
is <2H(H+1). Failure at a mark means its entire denominator is
E-smooth. We count actual marks, not random ones.

For $u=\log y_B$, take $\sigma=1-1/u$, eventually >=1/2.
The elementary Rankin counting inequality is
$$
\#\{m\le C_0 B:\operatorname{supp}(m)\subset E\}
\le(C_0B)^\sigma\prod_{p\in E}(1-p^{-\sigma})^{-1}.
$$
It is just the sum of m^(-sigma) over allowed positive integers.
The fixed C_0 can be chosen 20 because n is in [B,2B) and the
window extends only polylogarithmically. For p<=y_B,
$p^{-\sigma}\le e^2p^{-1-1/u}$. The Euler product at 1+1/u
and the integral comparison for the positive Dirichlet series give
$$
\sum_{p\le y_B}p^{-\sigma}\le e^2\log\zeta(1+1/u)
\le e^2\log(1+u).
$$
The remaining bad primes p>y_B contribute at most
$2H(H+1)y_B^{-\sigma}=o(1)$.
Since -log(1-z)<=C z for 0<=z<=2^(-1/2), with an absolute C,
the logarithm of the finite product in Rankin is O(log(1+u)).
It follows that the exceptional integer count is at most
$$
B\exp[-(\log\log B)^2+O(\log\log B)].
$$
Each fixed linear pole lane maps source clocks injectively to those
integers. Union over four lanes and at most H+1 offsets (padding
every window to H+1) costs only O(log log B) in the exponent.
Therefore, uniformly for all L<=H+1, outside at most
$$
\boxed{B\exp[-(\log\log B)^2+O_A(\log\log B)]}
$$
starting clocks in [B,2B), **every pole in every such window** has
an exclusive witness p>y_B with order of 16 greater than H.
In particular the fraction of exceptional clocks tends to zero.
This also controls every fixed Fourier mode for all sufficiently
large B. Witnesses are local-exclusive, not necessarily fresh to
the entire historical LCM conductor. No independence asserted.

For comparison one may use the weaker cutoff 8H+5 and sigma=3/4
when H=O(log B) to obtain B^(3/4+o(1)) bad starts by bounding
the number of bad primes by O(H^2) and their sum of inverse
3/4-powers by O(sqrt(H)). The stronger cutoff above gives the
larger *individual conductor*, not the smaller exceptional count.
Both are unconditional counting statements.

### 4. Three-position theorem and compulsory repair (CL-04/05)

A one-tick insertion with value v at gap g among L original clocks
changes the original exponent $a_t=L-1-t$ to
$b_t=a_t+1_{t<g}$. The inserted contribution is $16^{L-g}v$.
Keep all these terms separately. Compare the edited window with
a uniformly retimed original $16^kG_w$, k=0 or 1:
* **before**, g=0: b=a, so k=0 preserves original transport. An
  integer external contribution is invisible in Q/Z but not in
  unwrapped Gamma.
* **after**, g=L: b=a+1, so k=1 preserves original transport. This
  records the extra terminal tick and integer carry.
* **inside**, 0<g<L: either reference shifts a nonempty side.
  Exactly 4g marked poles differ for k=0, and 4(L-g) for k=1.
  On a fully witnessed window, no integer insertion (at any
  magnitude) repairs the raw rational phase in either frame.

For multiple insertions q with L+q-1<=H, b_t=a_t+q_t where q_t
is the number of inserted ticks strictly after original row t.
An insertion at gap g is after original row t iff t<g (0-based).
The sequence q_t is nonincreasing. It is constant exactly when
all insertions lie before or after the window. All possible boundary
references k=0,...,q are tested. A nonconstant q_t differs from
every uniform shift on at least one row, all four poles of that row
being moved. Integer additional terms have denominator one, so
again no interior insertion can close exact raw phase.

**Native boundary exception.** There is a genuine early-clock
counterexample to unconditional interior exclusion: (15r(1)=47).
In a three-force window starting at 1, inserting an integer at gap 1
and taking reference k=0 shifts only the first force by one clock.
The discrepancy contributed by that row is
(15\cdot16^2r(1)=47\cdot16^2), an integer. The added integer term
is also integral. Thus raw phase closes, while the unwrapped
winding does not vanish. This window has no prime-clock witnesses.
The full receipt preserves both observed early-clock interior
aliases (single insertion and mixed exterior/interior insertion).
The density-one theorem deliberately does not discard or forbid them.

The rational extension is quantitative. In the density-one regime,
m changed witnessed poles impose
$$
\log\operatorname{den}(C)>m\log y_B .
$$
C is the aggregate external correction AFTER transport; if a single
inserted rational has numerator and denominator unrelated to
the native source its transport by 16^j can only reduce its
denominator. For a polynomial repair budget den(C)<=B^D, at most
$D(\log\log B)^2$ pole marks can move. In an L~c log B window
a single central insertion g,L-g >= epsilon L requires at least
4 epsilon L moved poles in either reference, and hence a
superpolynomial correction conductor:
$$
\log\operatorname{den}(C)>\frac{4\epsilon L\log B}{(\log\log B)^2}.
$$
Consequently **even a single arbitrary rational whose denominator
has a fixed polynomial bound cannot repair such a central splice**.
This includes a single inserted four-pole force whose source
index is O(B^D') for fixed D'. Several rational repairs may have
much larger aggregate denominator; the theorem uses their actual
aggregate conductor, not their count. Prepending/appending are
boundary operations, not licenses to modify native U_0 or the
completion. A hostile rational payload constructed from -delta
repairs a selected splice exactly and pays the full required
conductor: the restriction is real, not unconditional injectivity
against arbitrary denominator-bearing alterations.

### 5. Same-order edit exclusion theorem (CL-06)

This is a precise, restricted realization of the proposed
completeness statement. For each gap between consecutive native
marks n,n+1 in a shell [B,2B), consider extra full ticks with integer
payloads, or aggregate correction supported on a fixed finite prime
alphabet. Suppose:
1. original marks, forcing and their two-row Gamma displacement
   are preserved modulo integers up to one *uniform* boundary shift;
   equivalently the exact local comparison above admits a reference
   k=0,...,q_n which closes phase;
2. q_n<=H_B-1 for H_B=O((log B)^A), so the two-row extended
   exponent cap is H_B;
3. the source origin is fixed, all local edits belong to that one
   history, and the original observed phase labels are held fixed
   in the comparison (reindexing rather than changing the orbit).
   Extra labels receive their chronological position weight, not
   arbitrary unbounded signed mass. Preservation of the original
   labels is an additional hypothesis, not inferred from local repair.

For each good two-row window any positive q_n is an interior
splice and is impossible by CL-04 (fixed alphabet cannot contain
a witness p>y_B for sufficiently large B). Thus edited gaps are
confined to the exceptional set of CL-03. Total inserted ticks in
the shell are at most H_B times its exceptional size, hence o(B).
Summing over dyadic shells gives o(N) inserted ticks up to N.
The same argument applies to any fixed nonzero mode when y_B>|h|.
Any finite before/after boundary is harmless in the reindexing
result below; a genuinely different origin is not such a reindex.

For phase labels z_1,...,z_N (any compact label space), let the
original chronological measure be
$$
\mu_N^w=\frac1{W_N}\sum_{n=1}^N n\delta_{z_n},\qquad W_N=N(N+1)/2 .
$$
After q insertions at arbitrary gaps, the old phase at old n has
new position n+d_n>=n. With inserted phases arbitrary, the new
unnormalized positive measure contains the old: difference is a
positive measure of mass W_(N+q)-W_N. For any |f|<=1,
$$
|\mu_{N+q}^{w,edit}(f)-\mu_N^w(f)|
\le 2(1-W_N/W_{N+q}) .
$$
Equivalently this bounds total variation in the norm with max 2.
Thus q=o(N) excludes any new same-order component in the normalized
weighted rail due solely to these authenticated reindexing edits.
It does NOT exclude existing Fourier coherence of the original
phase law. If inserted payload amplitudes themselves are arbitrary
weights instead of chronological indices, require an independent
o(W_N) absolute-weight budget. A sparse huge payload may be of
same order; integer raw winding is not such a budget.

### 6. Exact weighted Weyl form and the missing identification (CL-07)

Use the actual completed phases $z_n=\{16^{n-1}\pi\}$, n>=1; the
one-digit shift relative to another indexing is immaterial. Put
$A_N(h)=\sum_{n<=N}e(hz_n)$, $B_N(h)=\sum_{n<=N}n e(hz_n)$.
Summation by parts gives
$$
B_N=N A_N-\sum_{k<N}A_k,\quad
A_N=B_N/N+\sum_{k<N}B_k(1/k-1/(k+1)).
$$
Consequently for each fixed h, $A_N=o(N)$ iff $B_N=o(N^2)$.
Via Weyl, normality is equivalent to
$$
\forall h\ne0:\quad
\mathcal W_N(h)=\frac{|B_N(h)|^2}{W_N^2}
=\frac1{W_N^2}\sum_{m,n<=N}mn\,e(h(z_n-z_m))\to0 .
$$
This is the positive same-order coherent projection on the integer
rail, not an independently established decay. Finite-order
positivity is automatic for every phase law. The weighted empirical
limit shares radix invariance: shifting n to n+1 changes the
normalized weight sum by O(1/N). A non-Haar limiting measure yields
a nonzero invariant signed zero-mass defect, but invariance alone
does not force that defect to arise from insertion of a new mark.
For example alpha=1/3 gives the same label 1/3 under multiplication
by 16 on every original index; no inserted generator, exact full
integer rail, maximal weighted Fourier coherence. Even irrational
alpha=sum_{k>=1}16^(-k^2) is nonnormal: for fixed d only O(d sqrt N)
of the first N positions have a nonzero digit in the next d
places. The original labels alone cannot exclude an invariant
defect, and complete generator set is not complete coupling law.

**Native completion is the crucial adversary.** The raw
Gamma displacement that our prime witnesses distinguish is exactly
compensated in the authentic completion:
$$
T_m=\sum_{k>=1}16^{-k}r(m+k),\quad
16^LT_{n-1}=G_w+T_{n+L-1}.
$$
Thus $U_m+T_m=16^{m-1}\pi$ and the completed phases obey a pure
radix step. The tail difference is not a locally bounded rational
edit; it cancels the very force whose exact witness we proved. Both
interval endpoints of this identity are checked by the native tail
enclosures for aligned depths. Even a fixed-length raw window
G_w=O(n^(-2)) approaches the neutral real phase while its reduced
denominator can grow beyond y_B. Therefore exact conductor
separation cannot alone exclude near collisions at the Talisman
aperture. Nor is a nonzero invariant defect an off-line zeta zero:
the analogy is structural only, no RH identification.

### 7. Toward OT-08: what closed, what did not

The pinned OPERATION TALISMAN gate is
$$
\frac1{N\log M_X}\sum_{n\in I_X}\log(1+\chi_X(n))\to0
$$
at the prescribed common prime-window scale M_X and *raw* actual
selected phase x_n={U_n}. The per-start complementary prime charge
chi_X is defined in the pinned campaign. Its conditional bridge to
completed fixed-word entropy is unchanged. OT-08 is a sufficient
moving-scale gate; qualitative normality or the equivalent weighted
Weyl form does not imply that moving-scale gate on arbitrary phase
laws. We have not bounded chi_X or any long selected near-return
count. In particular a high-charge pair is not yet an edit of the
same marked force word; it may be a genuine near intersection of
two chronological positions.

What changed: a density-one, exact, fully marked clock-identity
instrument goes beyond instantaneous gcd separation. It excludes
interior insertions in the specified source-coupling category,
gives a superpolynomial repair-price theorem for central splices,
and rules out same-order edit-generated phase defects under the
local hypotheses. These lemmas are independent of the conclusion
normality. The upgrade from *all* persistent selected Fourier
defects or high-charge cells to this restrictive surgery model is
not derived and cannot be assumed.

Next lamp: source-sensitive approximate coupling rigidity at the
actual common-window scale. Given two actual RO-5 quotient
returns, use the exact signed Gamma displacement and full
source-selector numerator to derive a bound on how often their
near congruence can recur, with an explicit seam budget for the
authentic tail. The prime-clock certificate is designed to test
any proposed realization as a retiming/merger defect. A credible
next lemma must force actual hot-cell concentration either into
such paid splices with independently bounded aggregate conductor
or into another separately bounded class. Simply naming the
observed concentration an "artificial rail" is circular. No
probabilistic substitution or assumed finite source alphabet.

See HOLE_CONTRACT.md, CLAIMS.md, PROVENANCE.md, VALIDATION.md and
the exact full carry receipt for the executable discriminators.
