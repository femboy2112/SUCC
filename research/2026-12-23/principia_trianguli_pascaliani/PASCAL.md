# PRINCIPIA TRIANGULI PASCALIANI
## Oily beta moments, exact divisor-birth tensor and pole-faithful partial Pascal apertures

2026-12-23. Additive research child of COMPLETIONIS ORDINALIS #1006,
head 22a946bbce574a54a030c0df895278171eb60d82,
tree 5e8de7188ab7b67e0c94354a42d105f2f7626845.
No external RH proof used or replayed; the status convention in
[RH_HANDOFF](../../../docs/RH_HANDOFF.md) applies. Independent SUCC energy
bound remains OPEN. No zero positions used in constructing or testing
the source. No merge, frozen donor changes or canonical ledger edits.

## 0. Contract and source recovery

The strongest faithful reading: use actual finite Gamma/Pascal cells
and their arithmetic carry field BEFORE passing to the analytic carrier.
Construct partial apertures that preserve the completed prime response,
with signed and unobserved complements recorded. Do not infer that
the local divisibility law proves global cancellation. No imaginary
physical causality, identification of BBP digits, or finite proof by
infinite execution.

Pinned source modules inherited at the parent:
- [COMPLETIONIS CO-01--06](../principia_completionis_ordinalis/COMPLETION.md):
  minimal common clock, dyadic squarefree window, stable zero-origin
  transport, completed Mellin pole charge and exact energy-growth
  exponent, factorial eta-transfer blindness, fake-six and matched
  reflection controls.
- [Universal N carrier UN-01/02/04](../../2026-10-30/universal_n_carrier/UNIVERSAL_N_PASCAL_GAMMA_ZETA.md):
  integer Pascal cell Gamma/product formula, finite Dirichlet spine,
  measure-valued Pascal register and golden tiling. Not new here.
- [PASCAL source supplement](../../../docs/CLAIM_SUPPLEMENT_PASCAL_SOURCE.md):
  Kummer, signed Pascal/Mahler source and real phase firewall.
- [OILY source bridge §3](../../2026-10-26/OILY_MACARONI_SOURCE_BRIDGE.md):
  authentic finite beta law, exact Mellin moment and chosen golden
  reference. [OILY positive field](../../2026-10-26/OILY_POSITIVE_FIELD_GAMMA_COCYCLE.md):
  four-pole BBP Laplace measure and harmonic/log free-energy finite part.
  [Pascal Oily signed lift](../../2026-10-29/pascal_oily_bbp/PASCAL_OILY_SIGNED_LIFT.md):
  exact positive Bernstein/thinning of that actual field, not a proof
  of digit cancellation.
- [PYRAMIDIS PY-04/05](../../2026-12-14/principia_pyramidis/THEOREMS.md):
  Collatz parity-node multiplicities and Kummer carry vs internal
  branch carry distinction. [OM-B2/B3](../../2026-12-11/oily_macaroni_collatz_moonshot/BOUNDARIES.md):
  multiplier/sign blindness of route counts, first-moment criticality.
- [CUCC](../../../docs/CUCC.md): paired common marked readings; raw
  source and retained complement are different types from the observer.

Classical references: Kummer/Lucas/Legendre (e.g. Caro, Girard and
Schmitt, [Integers 21](https://community.middlebury.edu/~jschmitt/papers/CaroGirardSchmitt21.pdf));
Ram's interior GCD identity (1909, stated also in
[this paper](https://ojs.wiserpub.com/index.php/CM/article/download/5017/2952/57400));
Bakir Farhi, [LCM of binomial coefficients](https://arxiv.org/abs/0906.2295);
[NIST DLMF 5.12.1](https://dlmf.nist.gov/5.12.E1) Euler beta integral,
[25.2](https://dlmf.nist.gov/25.2), [25.4](https://dlmf.nist.gov/25.4),
[25.16](https://dlmf.nist.gov/25.16), analytic zeta and Chebyshev
identities. No claim of priority for classical facts or the elementary
prefix extension; the following proofs specify the new local transport
and boundary within this program.

## TP-01. The complete carry field and its exact prefix meet [PROVED]

For integer n>=1, define B(n,k)=binomial(n,k), 0<=k<=n.
The actual integer Pascal recurrence produces every cell.
For every prime p define the FULL Kummer word as the column-by-column
carry positions of the base-p sum k+(n-k). Its count is

    v_p B(n,k)=sum_{a>=1}(floor(n/p^a)-floor(k/p^a)-floor((n-k)/p^a)).

The original marked row and the addresses n,k,p determine the
digit words and individual carry positions; the count alone does NOT
determine the positions. Preserve the integer row, from which all
words and counts can be deterministically reconstructed. Real log
B equals sum_p v_p B log p (finite), with the usual prime/real
product formula. No independent law on the prime axes.

Let L_0=1, L_K=lcm(1,...,K). For 1<=K<=n put

    D(n,K)=gcd{B(n,k):1<=k<=K},     D(n,0)=n.

The K=0 reading is explicitly the initial integer label, not an
empty-set gcd convention. K>=n is saturated at D=1. Then

    D(n,K)=n/gcd(n,L_K).                                    (1)

Proof: K=0, n=1 immediate; D divides B(n,1)=n. For p|n put
a=v_p(n), b=min(a,floor(log_p K)), for K>=1. By
B(n,k)=(n/k)B(n-1,k-1) and valuation integrality, all entries
have valuation at least a-b (combine the n/k lower bound and
nonnegativity). At k=p^b<=K, Lucas gives B(n-1,p^b-1) congruent
to 1 mod p: the lowest b digits of n-1 are all p-1 because
b<=a; other digits of p^b-1 are zero. Thus this lower bound
is attained exactly. Every p|n is handled; primes not dividing
n cannot occur in the GCD because B(n,1)=n. This proves (1),
including K>=n by saturation. The witness k may differ with p;
there is no assertion of one row cell attaining every prime minimum.
No primality oracle is required to compute the GCD from Pascal.

The full interior D(n,n-1), n>=2, equals p exactly at n=p^a,
otherwise 1 (Ram). By symmetry D(n,floor(n/2)) is already the
full interior GCD. In a prime-power row n=p^a all interior
positions force a carry in that p-basis and one can attain exactly
one carry. The cumulative product of these GCDs is L_N.
Farhi's independent formula N*lcm_k B(N-1,k)=L_N recovers the
same clock; this is a separate identity, not a proof of RH.

## TP-02. The two-dimensional birth tensor and exact unknown carry [PROVED]

Define for 1<=k<=n the positive integer aperture transition

    J(n,k)=D(n,k-1)/D(n,k).

Equation (1) gives the EXACT divisor-birth relation

    J(n,k)=p   if k=p^a divides n;   1 otherwise,
    log J(n,k)=Lambda(k) 1_(k|n).                            (2)

The diagonal log J(n,n)=Lambda(n) (n>=2), but all proper-divisor
entries remain part of the raw data. For k=1 the transition is 1.
The row tensor telescopes to log n; the diagonal is the genuine
successor activation, the proper off-diagonal sum is log n-Lambda(n).
This is divisor incidence, not a new divisor distribution.
In fact for every aperture K>=0,

    log D(n,K)=sum_{k|n, k>K} Lambda(k).

The unobserved tail between K and n-1 is deterministic on the full
integer row, not zero, and has explicit labels and sign. If K<n/2 it
can include genuine prime-power divisors that are NOT diagonal events.
Example n=6, K=2: D=3, not the correct full interior 1. A false prime
birth is thereby manufactured by early closure of a true Pascal row.
The probe must distinguish a prefix meet from the full interior.

Rectangular identity for X>=1, integer K>=0:

    sum_(n<=X) log D(n,K)
     =sum_(K<d<=X) Lambda(d) floor(X/d)
     =log(floor(X)!)-sum_(d<=K) Lambda(d) floor(X/d).         (3)

At K=floor(X/2) every surviving d occurs once; (3) is exactly the
squarefree LCM moving window log Q(X) from CO-01, or
psi(X)-psi(floor(X/2)). Thus finite Pascal rectangles recover
that entire prior energy observable, not merely a marginal.
For smaller K the integer floor multiplicities are indispensable.
Summing all d recovers the factorial and its eta blindness, diagnosing
why it is unsafe to discard the tensor before choosing an aperture.

## TP-03. OILY-MACARONI is the reciprocal Pascal sheet [PROVED]

In the original OILY source bridge §3 take the EXACT finite law

    X_m has density (1-x/m)^(m-1) on 0<x<m, m>=1 integer.
    M_m(z)=E[X_m^z]=m^z product_(j=1)^m(1+z/j)^(-1),
             Re z>-1.

The normalization integrates to one. Euler's beta integral with
z=k>=0 integer yields

    M_m(k)=m^k m! k!/(m+k)!.

Therefore at EVERY interior Pascal cell n=m+k, m,k>=1,

    M_m(k)/m^k = M_k(m)/k^m = 1/B(n,k).                      (4)

The two orientations keep their separate m^k and k^m scale
factors; their quotient M_m(k)/M_k(m)=m^k/k^m is exact.
With the rational values (not rounded floats),

    v_p M_m(k)=k v_p(m)-v_p B(n,k).

The complete Kummer word is recoverable from (m,k,p), and the
normalized rational reciprocal supplies the precise carry count
at every prime. In particular for 1<=K<n the prefix GCD valuation
is the NEGATIVE maximum over k<=K of the valuation of the normalized
reciprocal M_(n-k)(k)/(n-k)^k. The arithmetic meet on the integer
cells becomes a prime-wise extremum on the actual Oily beta sheet,
and exposes (2). The factorial/Gamma common ancestry is now an
explicit equation for every cell, not a fitted real constant.

The same inherited finite law has logarithmic derivative at z=0,
E log X_m=log m-H_m -> -gamma, and limit exponential law with
Laplace fixed point lambda=(sqrt(5)-1)/2. The Oily offset
lambda-gamma is a declared reference of this law. The original
BBP positive four-pole endpoint has Gamma(2) limit and a DIFFERENT
Laplace fixed point. Neither scalar offset alone determines row
valuations, primes, or their cancellation; using m->infinity before
the exact rational readout can destroy their arithmetic data.

Authentic BBP check (inherited positive partition, independent
rational verification here): with a=8n-7 and (s,w) =
(0,4),(3,-2),(4,-1),(5,-1), define r(n)=sum w/(a+s).
In t=e^(-x), integrate the positive kernel
t^(a-1)(4-2t^3-t^4-t^5) against finite Bernstein grades
B(b,j)t^j(1-t)^(b-j). Each signed lane is EXACTLY

    w B(b,j) Beta(a+s+j,b-j+1)
    = w B(b,j)/[(a+s+b) B(a+s+b-1,a+s+j-1)].

Every lane's denominator is thus a marked Pascal cell plus explicit
integer scale. The lanes are retained separately before summation;
grade mass is positive, and sum over j returns the authentic r(n).
This matches the earlier Oily/Pascal source instrument (orientation
of t versus 1-t declared). The original unwrapped BBP recurrence
U_0=0, U_n=16U_(n-1)+r(n) and its future tail are NOT replaced or
inferred from the prime GCD. The prime-clock source is distinct;
no claim that its energy bound implies BBP normality.

Collatz OILY connection: in the inherited shortened parity map
T_z(x)=x/2 when even, (z x+1)/2 when odd (z odd), every length-n
parity word occurs exactly once mod 2^n, by the standard induction:
lifting a residue by 2^n preserves prior parities and flips the
next because z^s is odd. A node with k odd steps thus has cardinality
B(n,k). Equations (1),(2),(4) read the arithmetic of those actual
node multiplicities, NOT the internal affine offset of the selected
Collatz path. z=5 and z=3 have identical counts; both retain
2^n T_z^n(x)=z^k x+c with different c. This is the inherited
multiplier-blindness control. No Collatz descent or termination
conclusion follows from these exact Pascal/Oily couplings.

## TP-04. Pole-faithful proportional windows and stable ordinal energy [PROVED]

For fixed integer r>=1 choose c with 1/(r+1)<=c<1/r. Set
S_r(x)=sum_(1<=n<=x) log D(n,floor(c n)) for x>=1.
By (2), each surviving mark d|n means n=m d and d>c n
iff m<1/c. Hence EXACTLY

    S_r(x)=sum_(m=1)^r psi(x/m).                             (5)

At the left endpoint c=1/(r+1) the strict inequality excludes
m=r+1; at the right endpoint a mark is lost, so it is excluded
from this aperture range. Define psi and R zero before x=1,
R(x)=psi(x)-x otherwise. The correct chronological mean is
sum_(m<=r, m<=x) x/m, not H_r x at x<r. With this zero-origin
carry the discrepancy is

    R_r(x)=sum_(m=1)^r R(x/m),   R_1=R.

For Re s>1 unfold the finite sum, then continue meromorphically:

    W_r(s)=P_r(s) W(s),  P_r(s)=sum_(m=1)^r m^(-s),
    W(s)=-zeta'(s)/(s zeta(s))-1/(s-1).

Full conductor-one completion, exactly as CO-03, is

    W(s)=-xi'(s)/(s xi(s))+1/s²-1/s
          -log(pi)/(2s)+Psi_G(s/2)/(2s),
    xi(s)=s(s-1)pi^(-s/2) Gamma(s/2)zeta(s)/2.

All Gamma/pole terms are multiplied by P_r, none removed.
At finite cutoff X the exact transform is
sum_(m<=r,m<=X) m^(-s) W_(X/m)(s) using CO-03's entire
finite transform with its endpoint; no tail from beyond X is
manufactured. Re s>1 is the interchange domain, not a claim
of ordinary Euler convergence elsewhere.

r=2 is a real improvement over full interior meets:
aperture c in [1/3,1/2) reads LESS than half each row, but
P_2(s)=1+2^(-s) has NO zeros for Re s>0. Hence no nontrivial
zeta pole there can be canceled. At a zero rho of multiplicity
m, residue -m P_2(rho)/rho has magnitude at least
m(1-2^(-Re rho))/|rho|, uniformly protected for Re rho>=1/2.
No numerical zero positions required.

For sigma>0 define E_r,sigma(X)=integral_1^X |R_r(x)|²
x^(-1-2sigma) dx, with E_1=E from CO.
Logarithmic time t=log x, f_sigma=exp(-sigma*t)R(exp t)
zero before t=0. Right shift S_h on finite [0,log X] is a
contraction. The r=2 weighted signal is (I+a S_log2)f_sigma,
a=2^(-sigma), so by both triangle inequalities,

    (1-a)^2 E_1,sigma(X) <= E_2,sigma(X)
                         <= (1+a)^2 E_1,sigma(X).            (6)

The signed inverse sum_(j>=0)(-a)^j S_log2^j is literally
finite on every finite time interval and uniformly bounded
by 1/(1-a). In real x, R(x)=sum_(j>=0)(-1)^j R_2(x/2^j)
with finite active terms. This inverse preserves signed carry,
unlike factorial's eta(s) transfer: a finite Pascal aperture
has an exact stable cofinal inverse on the requisite half-density.
By CO-03/04 its energy has identical critical growth exponent
2 max(Theta-sigma,0), and convergence for every sigma>1/2 is
equivalent to RH. Not an unconditional bound.

More broadly E_r,sigma(X) <= (sum_(m<=r)m^(-sigma))² E_1,sigma(X).
For an arbitrary fixed r, even if P_r has transfer zeros,
adjacent apertures have no common zeros because

    P_(r+1)(s)-P_r(s)=(r+1)^(-s).

In the time-domain EXACT difference R_(r+1)(x)-R_r(x)=R(x/(r+1))
recovers every prior prefix <=X/(r+1) at cutoff X. Thus

    (r+1)^(-2sigma) E_1,sigma(X/(r+1))
       <= 2[E_r,sigma(X)+E_(r+1),sigma(X)]

for X>=r+1 (zero lower term before that). This joint observation
recovers the entire ordinal energy up to a known lag, without
requiring a zero-free theorem for P_r. Joint energy completion
and growth exponent detect the same obstruction. No future
sample is read: at finite X the recovered prefix is explicitly
shortened. For each fixed r, the two apertures can be arbitrarily
small fixed fractions of a row. The constant depends on r and
does NOT allow r to grow without control.
For r>2 a single aperture may be noninvertible at a given
half-density; don't infer bounded inverse from (5) alone.

## TP-05. Sublinear aperture failure: premature completion is quantifiable [PROVED]

Fix 0<alpha<1 and take K_n=floor(n^alpha), a growing but sublinear
Pascal prefix. Put S_alpha(X)=sum_(n<=X) log D(n,K_n).
Then

    S_alpha(X)=(1-alpha) X log X + O_alpha(X).               (7)

Proof: use the fixed rectangle K=floor(X^alpha) in (3). From
the finite factorial identity, classical Chebyshev psi(x)=O(x)
(and hence bounded rounding error), and Stirling,

    sum_(d<=Y) Lambda(d)/d = log Y+O(1).

Indeed log(floor(Y)!)=Y sum Lambda(d)/d+O(psi(Y)) and
log(floor(Y)!)=Y log Y+O(Y). Thus fixed rectangle (3) with
K=floor(X^alpha) is (1-alpha) X log X+O(X). Since K_n<=K,
the row-wise prefix sum is greater or equal. Its excess is

    sum_(d<=K) Lambda(d) #{n<=X: d|n, n^alpha<d}
       <= sum_(d<=K) Lambda(d) d^(1/alpha-1)=O_alpha(X),

where d>floor(n^alpha) iff d>n^alpha (integer d),
and the upper bound follows from partial summation and psi(Y)=O(Y).
This proves (7) without RH. The extra contribution is a deterministic
collection of proper-divisor carry, not spurious new primes.

For ANY fixed real c0, the discrepancy S_alpha(X)-c0 X has
asymptotic (1-alpha)X log X and its Mellin-weighted quadratic
energy diverges for every sigma<=1 with sigma>0, including the
entire RH half-density regime. This is a false alarm arising
from incomplete aperture, NOT evidence of genuine off-line zeros.
It refutes the inference that any cofinally growing prefix
suffices to recover the genuine diagonal source under a linear
chronological normalization. If one re-centers by the log term,
further residual analysis is required; no assertion made there.
There is no contradiction with the fixed proportional aperture
theorem, since there the number r of proper-divisor channels
is fixed and paid. Growing r is an extra transport problem.

## TP-06. Controls, remaining native inequality and unknown carry ledger

- Calibration: exact Pascal recurrence vs integer binomials (tests),
  prefix GCD vs independent LCM path, prime-depth labels vs sieve,
  interior meet vs Farhi identity, divisor birth tensor, literal
  Kummer words vs repeated integer division and full prime product.
  Explicit first fake-six alias at prefix K=2: D=3, full GCD=1.
- Negative: fake composite weight at six and matched non-Euler
  reflection factor at p=101 from CO-06 retained. The unchanged
  Pascal source rejects them at the original altered mark.
  The r=2 multiplier cannot hide hypothetical poles at Re>0,
  including matched reflection-factor poles; it does not prove
  that arbitrary support-correct weights are authentic. Conductor
  of the matched reflection pair differs from genuine one (CO-06);
  actual Gamma/pole accounting is written in TP-04.
- Null: n=1 gives D=1; K>=n removes the entire row, not a correct
  interior observer. Origin mean for r=2,3 includes the declared
  inactive dilations. Row-summed factorial can lose poles
  (CO-05). Wrong half-density sigma>1 is too easy.
- Oily moment calibration: polynomial rational integral independent
  of factorial quotient; four-pole lane rational partition against
  direct signed polynomial integrations. Collatz z=3 / mutant z=5
  counts match, so count-only inference fails; no identity of their
  actual trajectories. A real-valued asymptotic beta law without
  exact arithmetic marks cannot identify the prime source.
- Preserve each integer row and address, entire Kummer word available
  by deterministic digit addition, raw integer marks, pre-meet
  contributions, signed inverse, orientation and unobserved cutoff.
  Probe stores full rows through 64; compiles all prefixes through
  256; larger rows and words are reproducible from exact recurrence,
  not inferred to be observed beyond the cutoff. For BBP all signed
  lane terms retained and tail unknown as in the parent. No
  independent resampling of the prime axes.

The new target is an authentic cofinal estimate for the partial
Pascal readout S_2 (or the joint pair):

    sup_X E_2,sigma(X)<infinity for every sigma>1/2.

Equation (6) proves this is EXACTLY the original desired energy
bound; not a proof that it holds. For the discrete squarefree
window CO-02 gives an alternate equivalent positive series.
Positive carry counts, local normalization, factorial smoothing,
sublinear prefix growth and small finite energy samples do not
pay signed cancellation of the long chronology.

Dependency-cut ranking (qualitative): (1) finite prefix GCD and
divisor tensor (chosen: exact arithmetic, new window and sharp
alias obstruction); (2) Oily reciprocal beta sheet (exact cross
orientation, not cancellation); (3) joint adjacent-aperture
transfer (no shared-zero obstruction at any fixed width, growing
width unpaid); (4) original signed Weil pin (separate positivity
problem). Probe ladder predeclared: identity disagreement or
enclosure failure = reject; overlapping finite enclosures =
ambiguous for a numerical comparison, not global convergence.
Proof ladder: obtain uniform quantitative arithmetic bounds
for R_2 or derive a discriminating obstruction for a proposed
source correlation estimate. Test against fake-six, prime-only
reweight and matched reflection factors. The partial Pascal frame
dominates scalar factorial completion for pole visibility and
explicit aperture accounting; no independent global RH proof
or BBP/Collatz theorem follows. RH PROVED BY THIS PACKET: NO.
