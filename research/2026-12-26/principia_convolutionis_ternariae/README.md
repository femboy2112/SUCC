# PRINCIPIA CONVOLUTIONIS TERNARIAE
## Native carry-preserving spline calculus of Oily-Macaroni

**Research only, additive.** Exact parent #1093 at `a23f38194bb3b695d630694637d7c8f43ee4ac70` (including CONVOLUTIONIS CAUSALIS and FRACTALIS ADELICI). Leah's 2026-12-26 observation: the 3-adic place conceals a family of triangular, inverted and signed linear/quadratic/higher polynomial convolutions. This packet steelmans that observation as a split carry algebra, derives its connection to authentic chronological Gamma and Talisman, and gives a logarithmic ternary certificate at the first strict coefficient crossing. No claim of novelty for classical finite splines, generating functions, CRT, or elementary digit addition. No global Collatz, pi normality, RH or physical claim. Source pins in SOURCE_BLOBS.txt.

**Notation firewall.** Write Q=3^h for spatial ternary aperture; B=3 or B=1/3 for the Collatz chronological operator parameter, B=16 or 1/16 for the BBP chronology. The exponent of a Laurent monomial encodes an integer being added (or an age when explicitly using the age variable t). Its coefficient is a count or signed weight; the indeterminate is NOT the 3-adic integer 3. A Laurent polynomial of point impulses, an ordinary base-3 digit expansion, a chronological series, and a solenoid character are distinct typed objects. A user-specified character is an evaluation, not a computational seed.

## CTn-01 — Polynomial spline family and exact boundary derivative [PROVED LOCAL; classical components]

For integers Q>=1 and m>=1 define U_Q(z)=sum_(r=0)^(Q-1) z^r and K_(m,Q)(k)=[z^k]U_Q^m, zero off 0<=k<=m(Q-1). It counts ordered m-tuples of aperture digits with sum k (not selected Collatz paths). Since U_Q=(1-z^Q)/(1-z),

    K_(m,Q)(k) = sum_(j=0)^m (-1)^j binom(m,j) binom(k-jQ+m-1,m-1),

where the last coefficient is zero when k-jQ<0. This holds for all integer k by formal coefficient extraction (including k<0). On each interval between knots jQ it is a polynomial of degree at most m-1. At m=2 it is the rising/falling triangle min(k+1,2Q-1-k) on support. At Q=3, m=2 yields (1,2,3,2,1); m=3 yields (1,3,6,7,6,3,1), the quadratic spline with its central knot correction. Reflection k -> m(Q-1)-k preserves K by digit complement r -> Q-1-r. More generally every integer signed difference of order d>=0 is exactly

    (1-z)^d U_Q(z)^m = (1-z^Q)^m (1-z)^(d-m).

For d<=m this lowers the interior degree by d, with all knot terms retained; d=m leaves the m+1 signed Pascal impulses at jQ. For d>m the extra differences act on these impulses. For m=2 the first derivative is +1 on 0..Q-1, -1 on Q..2Q-1. Negative or reflected kernels are signed linear combinations, not probability distributions unless positivity and normalization are separately established.

Refinement is exact on unwrapped indices:

    U_(3Q)(z)^m = U_Q(z)^m U_3(z^Q)^m.

Unique mixed radix representation of each individual digit proves this also combinatorially. It holds for all Q, and radix 3 is selected by the actual Collatz multiplication and terminal congruence below, NOT by a uniqueness theorem about splines. Dropping one boundary impulse falsifies the exact derivative (including its total zero for d=m>=1).

## CTn-02 — Split residue/quotient algebra and multi-resolution carry transfer [PROVED LOCAL]

Over any commutative coefficient ring R, the finite Laurent polynomial ring R[z,z^-1] has the exact folded presentation

    R[y,y^-1][z]/(z^Q-y) ~= R[z,z^-1],    y -> z^Q.

Use the unique normal form sum_(0<=r<Q,c in Z) a_(r,c) z^r y^c; Euclidean division k=r+Qc, valid even for negative k, gives inverse coefficient bijection. The product of two basis elements has residue t=(r+s) mod Q and quotient c+d+floor((r+s)/Q). This is associative (integer addition), including arbitrary signed coefficients. The carry cocycle obeys the two bracketings' equality since both extra quotients are floor((r+s+u)/Q). No coefficient is lost. Setting y=1 is a non-injective projection; z^0 and z^Q collide. Iterated folding Q then Q' simply writes c=a+Q'b and is canonically the fold at QQ' via residue r+Qa and quotient b. This is a compatible inverse system of residue reports, with explicit integer high parts at every finite resolution, not a claim that the ordinary integer group is already complete.

For m>=1, incoming c and outgoing d in {0,...,m-1}, output residue r in [0,Q), define the carry-transfer matrix indexed by r,

    M_(Q,r)[c,d] = K_(m,Q)(r+Qd-c).

Every input tuple has exactly one residue and carry via divmod(c+sum digits,Q); maximum c+m(Q-1)=mQ-1 makes the prescribed states closed. For m=2 the two rows are (r+1,Q-1-r) and (r,Q-r). These are complementary opposing linear slopes — folding onto a residue hides the exchange. In every row the sum over d is Q^(m-1): after choosing the first m-1 input digits, the last has a unique residue giving r. Thus a uniform marginal hides nonuniform carry; q-fold marginal mass is not a descent statistic.

For any Q,Q'>=1, r=r0+Q r1,

    M_(QQ',r) = M_(Q,r0) M_(Q',r1).

Proof: write each digit a_i=b_i+Q e_i, low block sum with incoming carry c gives r0+Q u, upper block with incoming u gives r1+Q' d. Unique splitting induces a bijection on tuples, and summing over intermediate u yields matrix multiplication. For Q=3^h, all orders are powers of the SAME three local matrices, with order determined by the output ternary digits. Keep the intermediate indices for a literal history; matrix multiplication alone sums away which tuple produced a coefficient. For actual digits replace the uniform polynomial U_3^m at a site by product of the actual point impulses z^a_i. Then its transition matrix has one permitted transition per incoming state and retains the full labeled tuple. This is the common algebra, not a claim that the literal digit tuple is uniform or statistically independent.

## CTn-03 — Literal Oily-Macaroni signed spline lift [PROVED LOCAL]

CCa-01 and CCa-06 are the exact parent. For a legal positive valuation word w=(a_1,...,a_n), let A_j=sum_(i<=j)a_i, P_j=2^A_j, A=A_n, x positive odd seed, x_n actual terminal. Keep all word, seed, origin and endpoint marks. Define the signed and unsigned summands

    c_j=3^(n-1-j)P_j,
    d_j=c_j [(2^a_(j+1)-3)x-1],    0<=j<n.
    C=sum_j c_j,  D=sum_j d_j=(2^A-3^n)x-C=2^A(x-x_n).

The selected polynomial is product_j z^c_j=z^C or product_j z^d_j=z^D. Replacing a point impulse by U_Q is a deliberate finite aperture experiment, NOT the selected trajectory. E.g. one may add an independent formal translation aperture to the selected impulse z^C U_Q^m; this does not modify C and retaining its original marks separates kernel and selected history.

Literal digit journal for any finite list of signed integer summands v_i: for depth h, write each v_i=sum_(k<h) a_(i,k)3^k+3^h h_i with digits 0,1,2 and signed high quotient h_i (Euclidean division). Set carry t_0=0 and digit/next carry by

    t_k+sum_i a_(i,k) = r_k+3t_(k+1), 0<=r_k<3.
    sum_i v_i = sum_(k<h) r_k 3^k + 3^h(t_h+sum_i h_i).

Proof telescopes after multiplying each local equation by 3^k and summing; the high terms are mandatory. This is the deterministic version of CTn-02's transfer law. The actual word and seed recover every v_i, while the journal retains per-site signed sum, digit list, entering/leaving carries and high quotients; it can be refined by continuing each term's quotient. Backwards regrouping is independent of chosen block width. For h=0 it is simply the original sum. Negativity is certified by the final signed quotient: since remainder is in [0,3^h), the total is negative iff the quotient is negative, zero iff both quotient and remainder vanish. Dropping the signed quotient falsely turns -1 into 3^h-1. These are admissible integer countercontrols, not necessarily legal Collatz margins.

Chronological compatibility uses CCa's exact identity C_uv=3^|v| C_u+2^A_u C_v; in the group algebra this is multiplication of the dilated point impulses z^(3^|v| C_u) z^(2^A_u C_v). The deterministic journal applies to both sides with all original terms and word marks. Dilation by 3 is a shift in the digit journal; binary multiplication by 2^A is a unit modulo each 3^h but has a nontrivial lifted quotient. Specifically 2^A(r+Qc)=r'+Q(2^A c+floor(2^A r/Q)), r'=2^A r mod Q. Thus the triangular aperture may be transported by the actual Oily binary/ternary coupling without a spurious residue-only ring isomorphism. The finite legal graph remains the parent's actual integer lattice, not a product of independent digit experiments.

## CTn-04 — Computational Gamma's exact ternary stroboscopic spline [PROVED LOCAL]

GC-01/03 gives T_s(B,L)=(I-B L)^(-s) for finite nilpotent chronological shift L (rational s in the implementation; formal complex s allowed) and the exact fold relation. Re-derive in a scalar age variable t:

    (1-Bt)^(-s) = H_Q(Bt)^s (1-(Bt)^Q)^(-s),
    H_Q(z)=1+z+...+z^(Q-1).

At positive integral shape m, the fine folded polynomial is literally CTn-01's spline. With c_s(j)=(s)_j/j!, the full-residue identity at age N is

    c_m(N) B^N =
      sum_(k≡N mod Q, 0<=k<=N) K_(m,Q)(k) B^k c_m((N-k)/Q) B^(N-k).

The quotient (N-k)/Q is a nonnegative coarse age; the spline's own quotient floor(k/Q) is a carry into that age. Combinatorial proof: distribute N over m ordered weak compositions and split each age a_i=r_i+Q b_i. Choose the folded fine sum k, then the count of coarse b_i is c_m((N-k)/Q). Thus the triangular and higher spline rails are the finite remainders of actual computational Gamma's integer shape. This is not a second, unrelated smoothing construction.

For general s rational, exact rail coefficient

    [z^k] H_Q(z)^s = sum_(0<=j<=k/Q) (-1)^j binom(s,j)c_s(k-Qj).

The same Gamma sewing identity holds with this coefficient by formal multiplication on finite nilpotent histories. Fractional rail corrections need not be positive or finite before truncation: for 0<s<1 and Q>=2 the coefficient at k=Q is c_s(Q)-s<0, since c_s(Q)/s=product_(i=1)^(Q-1)(s+i)/(i+1)<1. This explicitly refutes positive fractional spatial kernels on this basis. For reverse 0<B<1 the normalized GC age law supplies factor (1-B)^s; the exactly normalized factorization uses ((1-B)/(1-B^Q))^s H_Q(Bt)^s and the coarse normalized age kernel. For B=3 on nilpotent history use unnormalized T_s, not a real probability law. For s in Z_3 the B=3 forward infinite series also converges on bounded Z_3-valued sequences (binomial coefficients c_s(j) in Z_3 by density of nonnegative integers, |3^j|_3 ->0); semigroup follows from coefficient identity and uniform convergence. No analogous conclusion at the real B=3 place.

Native attachment: CCa-03 X=(C_0,...,C_n)=T_1(3,R_-) (0,P_0,...,P_(n-1))=T_1(1/3,R_+) (-P_0/3,...,-P_(n-1)/3,C_n). Apply the CTn-04 identity in either actual operator with its corresponding endpoints. For the signed D history CCa-06 replaces P_j by P_j[(2^a_(j+1)-3)x-1]; reverse input has the corresponding negative one-third force and actual D_n endpoint. The linear coefficient bookkeeping of a marked summand history commutes with T_s: if a linear projection E acts on a fixed coefficient space, E T_s=T_s E termwise since chronological shifts only move time. In particular sum over summand labels reconstructs scalar order; signed difference and linear fold commute when applied to polynomial coefficient histories. Every order is invertible on this finite linear history by T_(-s). This **does not** imply nonlinear digit normalization or multiplication of separately averaged histories commutes. In the nonlinear group-algebra product, use GC-04 common temporal age (same index on all factors), or CCa-04 common cut. The product of the two point impulses for the chronological carry contributions at each cut is the same actual point impulse z^C; averaging the products therefore retains it; independent averages introduce mismatched cut sums and the parent's strict excess in their unwrapped first moment. The split rails and original terms are retained even when reporting their aggregate. No decay of selected orbit is inferred.

## CTn-05 — Talisman resolves spline carry rails, and an explicit native ternary clock [PROVED LOCAL]

TL-01/02 and CCa-05/08: authentic R_0=0, R_N=16 R_(N-1)+g_N with the four original lanes g_j=60/(8j-7)-30/(8j-4)-15/(8j-3)-15/(8j-2), D_N=lcm denominators(g_j). For integer v and odd modulus M, the prescribed same-source diagnostic phase ratio is

    chi_(1/M)(iota(R_N+v))/chi_(1/M)(iota(R_N)) = exp(2 pi i v/M).

The phase turn gives v mod M exactly in the mathematical oracle; the paired readout is a diagnostic, not an extra authentic BBP trajectory. Evaluation of CTn-02's polynomial at z=exp(2 pi i/M) is the corresponding group-algebra homomorphism. In a Q-fold, y=z^Q. Setting M=Q annihilates the quotient; at M=Q*3^j it resolves the quotient modulo 3^j when the residue is known. For uniform m-summand aperture and incoming carry 0..m-1, choose 3^j>=m: this separates the full nonnegative carry labels. Equivalently exact residue histogram at that conductor separates all coefficients of the lifted block polynomial; character orthogonality over all harmonics is an alternative evaluation, not numerical phase inversion. For a general signed quotient use an authenticated magnitude bound or cofinal refinement (the latter recovers a 3-adic integer, not its real sign without a lift). E.g. -1 and Q-1 have equal Q-report and opposite signs. The same-source phase ratio for the sum is also the product of the individually masked phase ratios by character additivity; the underlying actual lane journal and terms remain available. The unwrapped integer sign/seed is not supplied by a lone phase.

**Explicit native birth clock.** For any h>=1 let e be the smallest even integer >=h+1, N=(3^e+7)/8. It is an integer (3^even=1 mod8). Then 8N-7=3^e and the other three denominators are 3^e+3, +4, +5. Since e>=2, the first lane has v_3=1-e, the second v_3=0 (v_3(3^e+3)=1), and the last two v_3=1. The unique minimal valuation cannot cancel; hence v_3(g_N)=1-e, so 3^h divides D_N. The archived TL-01 is cofinal; this gives a direct witness with N<=(9*3^h+7)/8. It is an upper bound on admission, not a minimality result nor an efficiency claim for arbitrary measured source. Dropping the factor 15 would shift the valuation and is forbidden. All four lanes, sign, seed, conductor and exact source R_N remain unchanged.

## CTn-06 — Logarithmic ternary suffix certificate at first coefficient crossing [PROVED LOCAL]

Let w be an actual positive odd itinerary through its first strict coefficient crossing: n>=1, 2^A>3^n, 2^A_j<=3^j for every j<n. A strict coefficient crossing is NOT necessarily the first real descent. CCa-06 yields the exact interval

    L=3^n-2^n <= C <= U=min(C_max, n*3^(n-1)),
    C_max=3^(n-1)+2^(A-n+1)(3^(n-1)-2^(n-1)).

Each prior P_j<=3^j, so every summand 3^(n-1-j)P_j<=3^(n-1), proving the second upper bound; the other two bounds follow from the parent's sharp fixed-(n,A) inequalities. Since x_n is odd, integer legality gives

    C ≡ 2^A - 3^n x (mod b),   b=2^(A+1).

Take the smallest k>=0 with 3^k b>U-L. Because b>2*3^n,

    (U-L)/b < n/6,

so any k with 3^k>=max(1,n/6) suffices. In particular k=O(log n); if n<=6, k=0 suffices. Now in the actual carry, all terms except the last min(k,n) are multiples of 3^k. Knowing A and the last min(k,n) letters, the needed residue is

    r = C mod3^k
      = sum_(i=0)^(min(k,n)-1) 3^i 2^(A-(a_n+...+a_(n-i))) mod3^k.

This is a literal suffix, not a Haar sample. The two coprime congruences specify a single congruence class mod b*3^k. Since the interval width is less than that modulus and the actual C lies inside, it has exactly one representative inside the interval. Recover it without inspecting the omitted prefix summands. With r_B=(2^A-3^n x) mod b, set z=r_B+b*((r-r_B)b^(-1) mod3^k) (for k=0 take z=r_B), M=b*3^k; then

    C = z + M ceil((L-z)/M).

CCa-01 decodes the ENTIRE valuation word from (n,A,C); the final exponent is recovered from A. In particular the selected margin D=(2^A-3^n)x-C is recovered exactly, with the full carry and no assumption of independent trajectories. Equivalently the normalized margin J=(x-x_n)/2=( (2^A-3^n)x-C )/b lies in an interval of width <n/6 and is directly determined by a ternary residue mod3^k (b invertible mod3^k). This is a compressed exact verification certificate, not information creation: the seed already determines its legal itinerary; knowing n,A and actual suffix is part of the evidence. For arbitrary claimed marks one must verify legality/first crossing; the CRT interval alone is not a proof of those hypotheses. Not claiming an algorithm that discovers the first crossing or reads its future without performing work.

CTn-05 reports the suffix residue at a native clock bounded by (9*3^k+7)/8=O(n) for k>0 (using the chosen minimal k; if k=0 no extra ternary port needed). The selected integer residue can be read from the same-source diagnostic on the bounded suffix summands, without constructing the whole C first. This is a conductor admission bound conditional on the actual marked clock, not a physical oracle or a speedup guarantee.

**Exact crucible:** seed 27, first strict coefficient crossing n=37, A=59, last two letters (4,3). L=450283768452043891, U=5553501505988967477; b=2^60. The binary class alone leaves multiple interval candidates. k=2 suffices, r=7 mod9, C=1100931843921811423, D=2305843009213693952, x_n=23. Row 11 of the authentic BBP conductor admits 9 (indeed 27); the independent direct recurrence and the suffix/CRT reconstruction agree. Deleting the ternary constraint makes the interval certificate ambiguous; retaining a residue but dropping the bound would also leave infinitely many candidates. The example is not a new proof of an already known trajectory's convergence.

## CTn-08 — All polynomial carry rates and native Gamma response [PROVED LOCAL]

The complementary slopes in CTn-02 are the first member of a whole **signed moment filtration**. Importantly, this is an exact theorem on the normalized uniform aperture transfer, conditional on ANY chosen residue, not a mixing conjecture about actual Collatz orbits.

Let m>=1, Q>=1, and fix r. Write A_(Q,r)=M_(Q,r)/Q^(m-1) as a stochastic matrix on entering and leaving carry states c,d=0,...,m-1. Let S=sum_i a_i for an independent uniform tuple in {0,...,Q-1}^m (this is a deliberately defined aperture measure). For every 0<=ell<m, the moment E[S^ell | (c+S) mod Q=r] is independent of r and c and equals the unconditional moment mu_ell=E[S^ell].

Proof: expand S^ell into monomials of total degree ell. Each uses at most ell<m of the m digit variables, so choose an unused digit. Fixing all other digits, exactly one of its Q values achieves the specified residue, independently of those fixed values. Thus the conditional law of the other m-1 digits is unchanged; each monomial expectation equals its unconditional one. Linearity proves the assertion at all ell<m. At higher order this need not hold (Q=3,m=2,r=c=0: conditional S^2 differs from its unconditional moment).

Since d=(c+S-r)/Q on this same fibre,

    (A_(Q,r) d^ell)(c)
      = Q^(-ell) sum_(j=0)^ell binom(ell,j)(c-r)^(ell-j) mu_j.

It is a polynomial in c of degree ell, with leading coefficient Q^(-ell) (mu_0=1). The carry state set has m points, so evaluation of polynomials of degree <m is a basis over Q (rational numbers) by interpolation. Every A_(Q,r) is simultaneously triangular in this degree flag, with exact diagonal spectrum

    1, Q^(-1), Q^(-2), ..., Q^(-(m-1)).

For Q>1 they are distinct; each matrix is diagonalizable individually, NOT necessarily in a common eigenbasis. The shared degree filtration is the canonical assertion, and no unjustified common eigenvectors are needed. At Q=3^h all positive-order rates are 3^(-h ell). Unnormalized rates are Q^(m-1-ell). In particular m=2 recovers the two complementary slopes: a signed difference of the two possible incoming carry states propagates with multiplier exactly 1/Q at every specified r.

More generally let nu be a signed row measure on carry states with moments 0 through ell-1 zero for some ell<m. The triangular relation shows that nu A_(Q,r) still annihilates those lower moments, and its ell-th moment equals Q^(-ell) times the original. For any sequence of residue digits r_0,...,r_(h-1), the normalized product equals A_(3^h,r) by CTn-02 and produces exactly 3^(-h ell), regardless of the residue sequence. The explicit nonzero test measure nu(c)=(-1)^(ell-c) binom(ell,c) on c=0..ell has all lower moments zero and ell-th moment ell! (finite differences of a monomial). This permits signed tests of every rung, not just a first-moment analogy. The full transfer is invertible as a rational linear map for Q>1; suppression of a signed mode is not deletion of its unwrapped source.

**Native Gamma coupling.** Fix a coherent nested residue path and apply GC-02's normalized chronological age law k_s^B(h) to the *complete common-age carry transfers*, using one age h for every factor of the transfer history. On the ell-th signed moment quotient just proved, its exact response for real s>0 and B in (0,1) is

    sum_(h>=0) k_s^B(h) 3^(-h ell)
      = [(1-B)/(1-B*3^(-ell))]^s.

Proof: direct evaluation of the normalized negative-binomial generating function at 3^(-ell); absolute convergence since the weights sum to one, and all moments bounded over the finite carry-state space. For the native CCa reverse clock B=1/3, the first two nontrivial rates are (3/4)^s and (9/13)^s. The first number matches the LV centered vacuum multiplier numerically; no equality of the LV dynamical object with this ensemble quotient is established. For BBP B=1/16 the analogous first moment aperture rate is (45/47)^s, not (3/4)^s. Degree zero is fixed, as required by common-history mass conservation. At finite horizon keep every omitted age's weight or condition explicitly: the untruncated formula is not a claim for a truncated renormalized kernel. The actual carry state and all signed history/lifts remain, and the response only bounds the specified ensemble moment quotient. A delta replacing the uniform aperture destroys the conditional moment argument; it is not a selected-orbit decay theorem.

## CTn-07 — Selected obstruction and next lamp [OPEN / REFUTED shortcuts]

All of CTn-01–06 and CTn-08 are exact finite identities or scoped reconstruction theorems. The same algebra accommodates controlled negative rails, fractional Gamma signs, and signed literal margin. The triangle convolution does not uniquely characterize the 3-adic numbers: it is a general radix law, and the actual ternary specialness is the multiplication-by-3 / binary-unit coupling and native 3-power port. Marginal uniformity cannot imply selected descent; CTn-02 gives a uniform folded count at every radius, while arbitrarily long legal all-a=1 runways are explicit CCa-07 counterexamples to a fixed universal descent horizon. The parent's seed 165 -> 167 finite word with 2^A>3^n refutes slope-only sufficiency for arbitrary crossing words, not the first-crossing claim. Sign is restored by the quotient or interval, not by positivity of the uniform spline. CTn-06 requires a first strict coefficient crossing exists and does not prove that it occurs for every positive seed. Even existence alone does not prove strict real descent at that crossing.

**Next discriminating target:** use the CTn-06 short suffix and the literal legal binary class to bound the signed reconstruction's interval index for all genuine first crossings, and separate zero-return and positive-growth cases. The first-coefficient-crossing descent claim would fail at a legal first-crossing seed x>1 with J<=0; a proof would need a uniform inequality excluding those cases (or a smaller valid common-terminal representative), plus a proof of eventual crossing for every seed. Search the exact thin CRT aperture, not averages of a repeated spline or independently re-sampled Gamma paths. The carry journal lets us identify the exact term or missing endpoint responsible for a failure. Finite probes do not answer the universal statement.
