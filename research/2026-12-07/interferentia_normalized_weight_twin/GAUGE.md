# NW-01–03 — Support-preserving scalar normalization and the Cauchy mirror

Direct parent #729 at cd1467110edf23ca5de1aee1942be90b4888e978. Authorial proposal: construct an evil twin with equivalent computational support, rank, arrows and dynamics, while normalizing scalar differences; recover the original by injecting the correct differential weights at the correct computational sites. The normalization below is a faithful coordinate change when its ledger is retained, not an assertion that erasing weights preserves the selected computation. Keep the original four-pole source, literal zero seed and prior research unchanged. Use #709's P,Q lane grammar and #729's operator-valued observer. Classical Cauchy matrix and Smith form facts are not claimed as new.

## NW-01. Exact unit-injection gauge with a differential ledger

Let b=16, x_n=8n, and write the genuine lane offsets and weights as
    P: a=(7,4,3,2), w=(4,-2,-1,-1);
    Q: a=(6,5,4,1), w=(4,2,2,-1/2).
The Q chart is the existing same-period complementary computation, not a new source. For each chart retain four independent lane states L_(i,n) and readout
    L_(i,n)=b L_(i,n-1)+1/(x_n-a_i),
    U_n=sum_i w_i L_(i,n).
The selected initial lane states are all zero; the coordinate identity also holds for arbitrary rational lane initial states.

Let D_n=diag(x_n-a_i), Z_n=D_n L_n. D_n is invertible over Q for every nonnegative integral clock, since none of the a_i is a multiple of eight. The new arrows and readout are
    Z_n=b D_n D_(n-1)^(-1) Z_(n-1)+1_vector,
    U_n=w^T D_n^(-1) Z_n.
Thus every labelled source injection is exactly one, with four separate, nonzero labelled arrows retained. The transport coefficient is
    b D_n D_(n-1)^(-1)=b I+8b D_(n-1)^(-1).
The exact reconstruction schedule is: apply the common b-transport, insert the differential 8b D_(n-1)^(-1) Z_(n-1), inject the unit vector, then apply the weighted readout. For the n=1 comparison with nonzero seeds, D_0 has negative entries and the transport ratio can be negative; no positivity assertion is made there. For n>=2 the transport ratio is positive.

The homogeneous affine map on (L,1) is conjugate between consecutive frames by diag(D_n,1). Its invertibility and labelled state dimension are preserved. Path products telescope: a unit injected at m and read at n contributes w_i b^(n-m)/(x_m-a_i) in the original scalar. Thus the weight ledger is exact at the level of every source address, not merely an equality of completed periods.

The flat comparison machine Z^flat_n=b Z^flat_(n-1)+1_vector has the same labelled graph but is NOT conjugate by this gauge when the differential is omitted. In fact a diagonal gauge producing unit input is forced to be D_n; making the transport simultaneously bI would require D_n=D_(n-1), impossible. A general affine translation that straightens the entire recurrence is possible (#728 ST-02), but then the history appears in that translation. It is not a free removal of source information. The selected all-zero flat lane state evolves identically in every lane, so its observed trajectory alone does not retain four independent scalar signals. Distinguish dimension/rank of the labelled computation from the rank of a projected scalar signal.

## NW-02. The scalar table has exactly rank-one displacement

On arbitrary distinct source clock nodes x_i and distinct active offsets a_j, none coinciding, define the Cauchy table C_ij=1/(x_i-a_j). The displacement identity is
    diag(x_i) C-C diag(a_j)=1 1^T.
This is exactly rank one, not a statement that C itself has rank one. For a square bank of m distinct rows/columns the Cauchy determinant is
    det C = [prod_(i<j)(x_j-x_i)(a_i-a_j)] / [prod_(i,j)(x_i-a_j)].
It is nonzero. These are classical Cauchy matrix identities; see e.g. https://www.uni-ulm.de/fileadmin/website_uni_ulm/mawi.inst.070/ss13/seminarLineareAlgebra/pppc4_cauchy.pdf, Lemmas 3.1/3.2 for displacement and elimination. The direct determinant proof can also be obtained by clearing denominators and using the alternating polynomial factors and the residue at a diagonal pole.

Now normalize by an actual retained row x_0 and column a_0:
    G(x,a)=C(x,a) C(x_0,a_0)/(C(x,a_0) C(x_0,a)).
This is invertible nonzero diagonal row and column scaling of the entire table, preserves rank and every nonzero entry, and makes the first row and column exactly one. Its exact differential is
    G(x,a)=1+(a_0-a)(x-x_0)/[(x-a)(x_0-a_0)].
For shell clocks B<=n<2B with x_0=8B and fixed active offsets this is 1+O(1/B), uniformly. Yet a square four-lane matrix still has rank four. In the normalized square table G, subtract the first row from each other row. The lower-right Schur complement is G_rest-1, whose rank is exactly m-1 by invertibility of G. Thus the common normalized background and the rank-(m-1) differential form retain all original information. The unscaled residual has the explicit factorization
    C(x,a)-C(x,a_0)C(x_0,a)/C(x_0,a_0)
      =[(x-x_0)/(x-a_0)] [(a_0-a)/(x_0-a)] C(x,a).
On remaining distinct rows/columns this is again a diagonally scaled Cauchy table. One may recursively pivot with the same rule, retaining each pivot and its row/column factors, until the full finite bank is reconstructed. This is a precise finite algebraic version of the user's normalized mirror recursion. The small real normalized differential is not zero and not uniformly small in all p-adic places.

## NW-03. Arithmetic cost of the ordinary scalar-moment frame

Let M_k=sum_i w_i a_i^k and V_(k,i)=a_i^k, k=0,1,2,3. For P the vector of four moments is (0,15,151,1209). The determinant of V has absolute value
    prod_(i<j)|a_i-a_j|=120=2^3*3*5.
The exact integer Smith factors of V are (1,1,2,60). Proof using the determinantal divisors: entries include 1, a 2x2 minor from consecutive offsets is 1 in magnitude, all 3x3 minors are even since mod2 rank<=2, and the ordinary three-node Vandermonde on {2,3,4} is 2. The determinant is 120. The standard Smith theorem identifies successive factors by successive gcds of minors (reference https://flintlib.org/doc/algorithms/linear-algebra/hermite-smith.html, Theorem 3). For Q the offsets are precisely the reflected set 8-a of P; row transformation of monomials under reflection is integer unimodular and column reordering is unimodular. Thus the same Smith factors hold for Q. Its actual half-integral weight vector can be multiplied by two for an integer-lattice experiment.

Consequently this particular ordinary-power coordinate map is invertible over Q and over Z_p for p not in {2,3,5}. The maximum loss of recoverable p-adic precision for arbitrary integer weights is v_p(60): two bits at 2, one digit at 3 and 5. The cokernel is Z/2 x Z/60. This is an exact statement about the ordinary moment basis and integer lattice, not a physical assertion that 2,3,5 are intrinsically privileged in every source representation.

There is a useful alternative that illustrates the latter distinction. The combined P,Q support is the seven offsets 1,...,7. Keep all seven labels, with zero coefficients at dormant lanes; this is a common refinement, not a claim that the original single four-lane graph has seven active lanes. The integer binomial-coordinate matrix B_(k,a)=binom(a-1,k), k=0,...,6, is triangular unimodular. Its inverse is the finite binomial inversion (w_a=sum_(k>=a-1)(-1)^(k-a+1) binom(k,a-1) beta_k). In this common frame
    beta_k=sum_(a=1)^7 w_a binom(a-1,k).
The actual P and Q weight rows are respectively
    (0,15,53,78,60,24,4),
    (15/2,34,58,50,22,4,0).
For f(a)=1/(x-a), integer forward differences satisfy
    Delta^k f(1)=k! / prod_(j=1)^(k+1)(x-j).
The Newton finite formula gives the EXACT original forcing in one common seven-channel scaffold:
    r_W(n)=sum_(k=0)^6 beta_k^W k! / prod_(j=1)^(k+1)(8n-j).
The factorial follows by subtracting the two consecutive denominator products at each step; the inversion follows by the binomial theorem. Every source weight is accounted for. The factorials have moved into the scalar readout, while the coefficient change on the common integer lattice has no exceptional prime. This is a coordinate-aware example of how a weight debt can move between instruments without disappearing. The seven-channel common basis is a different triangular support decomposition from NW-01's strictly same-labelled-arrow gauge.

All assertions are exact rational algebra. The finite probe checks both labelled charts, the seven-node union, every Smith minor, and the actual original and complementary readouts. None is a selected-orbit distribution theorem.

