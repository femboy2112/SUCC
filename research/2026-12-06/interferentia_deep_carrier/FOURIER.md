# DC-03–05 — square-root completion and conditional real-place carrier mixing

All clocks, p-primary carrier phases, and labels are defined in CONVOLUTION.md. The source is unchanged. Classical finite Fourier completion is standard; the particular coset autocorrelation proof below is elementary. For background on Gauss sums and completion see Montgomery–Vaughan, Multiplicative Number Theory I, chapter 9. The proof does not require a new Gauss-sum estimate or a claimed general result on exponential sums of the full pi orbit.

## DC-03. Exact finite spectral bound of a principal-unit orbit

Let p be odd, q=p^r, a a unit modulo q, and g a unit with s=v_p(g-1) satisfying 1<=s<r. By lifting the exponent, the subgroup <g> equals the units congruent to 1 modulo p^s, with period P=p^(r-s). For e_q(z)=exp(2 pi i z/q), the P-periodic f(t)=e_q(a g^t) has zero mean (its values traverse a translated additive grid of denominator P). Its cyclic autocorrelation is exactly
    C(k)=sum_(t=0)^(P-1) f(t+k) conjugate(f(t))
        =sum_(j=0)^(P-1) e_q((a+p^s j)(g^k-1)).
Here the enumeration is a coset as a runs through a*g^t, independent of temporal ordering. The sum is zero unless p^(r-s) divides g^k-1, otherwise it equals P e_q(a(g^k-1)). LTE gives precisely p^min(s,r-s) nonzero correlations for k modulo P, including k=0. With unnormalized time DFT F(l)=sum f(t)e(-lt/P),
    |F(l)|^2 <= P*p^min(s,r-s) <= q.                  (DC-3)
This follows by expanding the squared magnitude and collecting cyclic lags. No use of complex floating values.

Expand an incomplete sum of f over consecutive times in its DFT. For an untwisted interval remove all full periods (zero mean); the remaining interval has length <P. The geometric progression bound min(P,1/(2||l/P||)) and the harmonic sum give
    |sum_interval f(t)| <= C sqrt(q)(1+log P).
The same bound holds after multiplying by e(xi*t) for any real xi on an interval of length <=P: at the at most two nearest frequencies use length P and sum the reciprocals of the remaining distances to the P-grid. For length <=C0 P split into at most ceil(C0) intervals. If additive frequency h has valuation v, reduce r to r-v and replace a by the corresponding unit h/p^v times a. The mean-zero bound holds whenever the reduced r>s. Its sqrt bound is at most sqrt(original q). At r<=s the orbit is constant and no cancellation claim is made. The exact support counts and these reductions are calibrated in probe.js.

## DC-04. Conditional uniform real-phase cancellation for the actual deep carrier

Use address modulus M=9*2^a*5^c, with a=floor(alpha log_2 B), c=floor(gamma log_5 B). By the inherited isometries the retained actual binary, nine-clock, and source five-adic address is exactly one class modulo M (U_n mod2^a, J_n mod9, D_5(n) mod5^c). This does not treat local phase data as independent clocks. Assume fixed
    alpha>=0, 0<=gamma<theta, alpha+4theta<1/2.
On one address class in the shell let N be its actual size, eventually >=B/(2M). Define label Lambda to contain the joint three low return mantissas Z_p, the plateau identity and that address class. Give each bad start a singleton label. Expectation refers to uniform choice among these actual N starts, not randomizing a seed.

On each good plateau, by MV-06 and DC-02 the periods of the Z_p along address step M are
    m_p=p^(ell_p-nu_p-s_p), s_p=1+v_p(M)
for all sufficiently large B (exponents positive by gamma<theta and bounded losses). They are relatively prime. Thus conditioning on their joint label within this plateau is exactly restriction to one progression of stride M P_low, P_low=prod m_p, intersected with the plateau; no wrapping or padding. There are at most P_low such progressions per plateau. In particular
    M P_low = O(B^(alpha+3theta)).
The factor 5^c cancels the corresponding loss of period. For a chosen deep prime p, along this progression the full deep numerator has unit ratio g=16^(M P_low), with
    v_p(g-1)=1+v_p(M P_low)=ell_p-nu_p.
This uses the exact v_p(16^9-1)=1 and LTE. Its effective denominator before frequency reduction is p^(K_p(n)-nu_p) comparable to B. For all 1<=|h|<=B^eta with fixed eta>0 and eta+theta<1, the reduced denominator depth exceeds ell_p-nu_p, because p^(K_p(n)-ell_p)>B^eta eventually. DC-03 therefore bounds the sum on each conditioned progression by O(sqrt B log B), uniformly in h. Summing the absolute values over the actual labels yields
    E | E[e(h X_p)|Lambda] |
       <= O( C P_low_max sqrt(B) log B / N + d C/N )
       = O(B^(alpha+4theta-1/2) log B).                (DC-4)
The bad-singleton term O(M B^theta/B) is dominated under the stated hypotheses. This estimate is uniform in the chosen address class and p in the fixed S, with constants depending on d, exponents, primes and inherited loss bounds. It is a real-place cancellation result for a source-selected deep component, not only its low digits. It applies also when the conditioning bank is weakened by dropping any labels (conditional expectation contraction). Taking fixed address depth, theta=1/16 and eta=1/8 gives O(B^-1/4 log B).

For every Lambda-predictable phasor G of magnitude <=1,
    |E[e(h X_p) G(Lambda)]| <= the right side of DC-4.
This holds even for labels varying with the plateau, and does not say the actual residual is predictable in that sense.

## DC-05. The temporal convolution and its frequency support obstruction

For this separate assertion use a fixed address modulus M, fixed h!=0, and 0<theta<1/2. On the N chronologically ordered starts in one address class define f_t=e(h X_p(n_t)), g_t=e(h Y_p(n_t)), z_t=e(h V_(n_t))=f_t g_t. For the normalized finite time DFT
    fhat(l)=N^-1 sum_(t=0)^(N-1) f_t e(-lt/N)
(and likewise g,z), the exact signed convolution is
    zhat(l)=sum_(k mod N) fhat(k) ghat(l-k),
    zhat(0)=sum_k fhat(k) ghat(-k).                   (DC-5)
The DFT is on the finite list; this is an algebraic transform, not a claim of cyclic wrap of physical states.

On a good plateau of the address class the reduced denominator of f is comparable to B for fixed h; the free orbit's period is also comparable to B (fixed M,d, bounded nu). Every sampled interval has length O(period), including partial first/last periods. DC-03's uniformly modulated version bounds its contribution to EVERY time frequency by O(sqrt B log B). There are O(B^theta) plateaus, and O(B^theta) bad starts, whence
    ||fhat||_infinity=O_(h,d,M,theta)(B^(theta-1/2) log B). (DC-6)
This holds on all sufficiently large shells. In particular the full temporal carrier spectrum becomes flat in the sense of a vanishing maximum coefficient; Parseval gives sum |fhat|^2=1. For any temporal set A of cardinality K, Parseval and Cauchy–Schwarz imply
    |zhat(0)| <= ||fhat||_infinity sqrt K
                     +(sum_(k outside A)|ghat(-k)|^2)^1/2.   (DC-7)
Thus if the actual residual admits an approximation in normalized L2 by o(B^(1-2theta)/(log B)^2) Fourier modes with vanishing error, the selected Weyl average at that h tends to zero. With theta=1/16 the sufficient support scale is o(B^(7/8)/(log B)^2). This is a spectral COMPLEXITY condition, not a proof that the actual residual is sparse. If |zhat(0)|>=epsilon, any approximation with tail norm <=epsilon/2 needs at least a constant times epsilon^2 B^(1-2theta)/(log B)^2 modes. More directly the signed alignment of the two spectra in DC-5 must persist. Broad support alone is not a sufficient condition for locking. Do not discard the signs or infer independence from the two different convolutions.

Exact hostile calibrations: setting g=conjugate(f) yields z=1, fully locked, while f still satisfies the proved flatness. A constant residual gives cancellation. These are synthetic signal tests, not claimed to be the original complementary forcing. A genuinely source-selected bound must constrain g, not just f.
