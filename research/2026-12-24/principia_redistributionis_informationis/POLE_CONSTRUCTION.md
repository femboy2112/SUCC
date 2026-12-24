# IR-00 — Construct the zero-seeded formally hypothesized CUCC from the literal BBP poles

This is the primary construction requested by the author. It does not start by naming pi, by choosing a digit trajectory, or by assuming the goal. It starts with the four marked rational pole lanes and the radix 16. Its form is an inverse-resolvent problem, with an empty accrued boundary and a complete source-constrained future. The derived solution is exact; the normality predicate of its complete chronological readout remains a separate hypothesis.

## 1. The literal seed grammar

For lane labels (d,c)=(0,4),(3,-2),(4,-1),(5,-1), define signed source measures on t in [0,1]:

    mu_d(dt)=c t^d dt.
    M f(t)=t^8 f(t).
    P(t)=sum c t^d=4-2t^3-t^4-t^5.

Then int M^n dmu_d=c/(8n+d+1), reproducing the original pole for j=n+1. P=2(1-t^3)+(1-t^4)+(1-t^5)>0 on [0,1); its zero at t=1 is retained. The signed marks are not replaced by the positive total. Define the formally hypothesized CUCC H_0 as the tuple

    (b=16, M, {(d,c,mu_d,S_{d,0}=0)}, {unknown nu_d}, G),

where each nu_d is a finite signed Borel measure on [0,1] constrained by the original pole moments, and G is an attached goal predicate (e.g. base-16 normality of the chronological completed readout), **not** a premise. Empty accrued boundary means no chronological source mass yet transferred. The measures nu_d are unknowns of the completion problem, not guessed numerical values. The constraints for all n>=0 are

    16 int t^{8n} dnu_d - int t^{8(n+1)} dnu_d
      = c/(8n+d+1).

This simultaneously expresses the BBP source grammar and the radix exchange. By polynomials in t^8 (dense in continuous functions because t->t^8 is a homeomorphism of [0,1]), these constraints are equivalent to the signed measure identity

    (16-t^8) nu_d = mu_d.

This is a full moment equality, not a finite test. Proof of equivalence: the finite signed measure difference annihilates all powers of t^8, then all their polynomial linear combinations, then all continuous functions by uniform polynomial approximation and finite total variation; uniqueness of finite measures gives zero. We do not infer the full sequence from a finite prefix without the explicit exact source grammar.

## 2. Existence and uniqueness: resolution of the hypothesized object

Since 15<=16-t^8<=16, multiplication by its inverse is bounded and everywhere defined on [0,1]. There is one and only one finite signed measure per marked lane:

    nu_d(dt)=c t^d/(16-t^8) dt.
    nu(dt)=sum_d nu_d(dt)=P(t)/(16-t^8) dt.

Thus positivity of nu is derived from the pole cancellation, not imposed on the individual lanes; negative lanes remain negative. The complete CUCC at the zero seed is the tuple of marked nu_d, exact zero accrued fields, and the source-resolvent operator. Its total readout is

    A = int_0^1 P(t)/(16-t^8) dt
      = sum_{j>=1} 16^{-j} r_j
      = pi/16.

The second equality is a uniformly convergent geometric expansion; the final equality uses the classical BBP identity. It is not used anywhere to construct the measure. Formally complete means the object is uniquely specified and the relevant identities proved; it does not imply every proposition about it has been decided. G=normality has NOT been proved.

Finite geometric resolution:

    nu_d^(J)= (1/16) sum_{m=0}^{J-1}(t^8/16)^m mu_d,
    nu_d-nu_d^(J)=(t^8/16)^J nu_d.

Exact TV bound ||remainder||_TV<=16^{-J}||nu_d||_TV<=16^{-J}|c|/[15(d+1)]. There is no sign ambiguity within a lane; no remainder is discarded. For an arbitrary moment n retain each signed lane partial

    L_{n,J,d}=sum_{m=0}^{J-1}16^{-m-1} c/(8(n+m)+d+1),

plus a one-sided error of magnitude < |c|/[15*16^J(8(n+J)+d+1)] with the sign of c. Independently summing four intervals gives a valid interval; using the literal source polynomial cancellation gives the sharper joint interval of IR-02. The finite seed is exactly four zero accrued fields plus four certified nonzero signed future intervals, tied by one common operator. `marked_seed` returns this structure without any pi input. The receipt computes both the independent lane bound and the source-coupled bound. The finite measure description retains density/pole marks, not just four scalar masses.

## 3. Pointwise SUCC–FUCC superposition

Write T=t^8 and Q=T/16. With each completed measure nu_d define the normalized past/future measure fields

    S_{d,n}=(1-Q^n)nu_d,
    F_{d,n}=Q^n nu_d.

At n=0, S_{d,0}=0 and F_{d,0}=nu_d. Their sum is **the full marked invariant measure** nu_d, not only the invariant scalar. The exchange density is

    S_{d,n+1}-S_{d,n} = (1-Q) Q^n nu_d = 16^{-n-1} T^n mu_d,
    F_{d,n+1}-F_{d,n} = -(S_{d,n+1}-S_{d,n}).

Integrating gives the exact lane-wise normalized exchange of IR-01, and summing lanes recovers the literal r_j. Raw unnormalized fields are 16^n S_{d,n}, 16^n F_{d,n}. Integration yields U_n, T_n, X_n. In particular X_n is not inserted as a guessed closed form: X_n=16^n int sum nu_d follows from the pointwise measure identity. No resampling or character averaging.

**Bra–ket realization.** On the direct sum of four L^2([0,1],dt) channels, let M be multiplication by t^8, J=diag(1,-1,-1,-1), and v_d(t)=sqrt(|c|) t^(d/2). Then

    r_{n+1}=<v|J M^n|v>,
    T_n=<v|J M^n(16 I-M)^(-1)|v>,
    U_n=<v|J(16^n I-M^n)(16 I-M)^(-1)|v>.

All operators commute here and the resolvent is bounded with norm <=1/15. The signed form uses the explicit J; it is not a positive Hilbert norm. Alternatively sum the pole lanes as P and take w(t)=sqrt(P(t)) in one ordinary L^2 channel; then T_n=<w|M^n(16I-M)^(-1)|w> and the scalar is positive. The signed direct sum retains provenance that the combined w alone does not. Neither M nor this resolvent is the physical EHHS generator D; no physical units or kinetic action inferred.

## 4. Native positivity and an exact grammar discriminator

For n,k>=0, the source mixed moments are

    int t^{8n}(1-t^8)^k dmu_d =
      c k! 8^k / product_{j=0}^k (8n+d+1+8j).

Beta integral (substitute q=t^8) gives this formula; binomial expansion gives an independent finite signed combination of original poles. After sum across the lanes it is strictly positive for every finite n,k because P>0 on the interior. The same positivity holds for nu, by multiplying the density by (16-t^8)^(-1)>0; its moment inequalities are complete-monotonicity (alternating finite differences) on the compact multiplication rail. These are not sign cancellation of circle characters; positivity of a moment law cannot by itself imply normality. The probe compares both exact beta routes and encloses the positive complete moments.

**Rigidity of the retained pole grammar.** With offsets d fixed, if two residue vectors give equal source moments at any four distinct n>=0, their difference rational function R(z)=sum delta_c/(8z+d+1) vanishes there. Clearing denominator gives polynomial of degree <=3, hence zero; partial fractions force every delta_c=0. In the weaker model family of at most four distinct simple poles each (with no pole at the measured indices), eight distinct exact moments identify the rational function: after combining at most eight distinct denominators the numerator has degree at most seven. This identifies the effective poles and residues (zero and repeated residues must be coalesced). Neither argument proves that a sequence actually lies within the assumed grammar. The near-source rational rival IR-07 is not in the identical four-pole family: matching four genuine moments within that family would force equality everywhere, contradicting rational vs irrational total. This gives a concrete structural discriminator distinguishing IR-07 from admissible native completions, not a proof of normality. Three separated four-address sets recover (4,-2,-1,-1) exactly, with a mutated source moment rejected by a fresh fifth address. Exact rational solve, no regression fitting.

## 5. The Gamma object is already inside this zero-seed completion

Push nu to x=-log t on x>0. Its positive density is

    dnu_x = e^{-x} P(e^{-x})/(16-e^{-8x}) dx.

This follows by the change of variables (endpoints have zero measure). For n>=0, k,g>=1 define B_g(y)=sum_{j=0}^{g-1}16^{g-1-j}y^j. Define the unnormalized native lag-block image

    d lambda_{n,k,g}(x)
      = (1/16) e^{-8nx} (1-e^{-8kx}) B_g(e^{-8x})
        (16-e^{-8x}) dnu_x.

It is a deterministic positive weighted transport of the exact initial CUCC completion, not a new seed. Cancelling the resolvent leaves the native source density

    (1/16) exp(-(8n+1)x) P(e^{-x})
           (1-e^{-8kx}) B_g(e^{-8x}) dx.

Now use the original pole cancellation P(e^{-x})=2(1-e^{-3x})+(1-e^{-4x})+(1-e^{-5x}); each (1-e^{-dx})=x int_0^d e^{-ux}du. The lag factor similarly gives x int_0^{8k} e^{-vx}dv. Thus the density is exactly a positive sum of x^2 exp(-(8n+1+8j+u+v)x) over the marked RG rectangles d=3,4,5, w=2,1,1 with weight 16^{g-1-j}/16. Its mass is

    (1/16) sum_{j=0}^{g-1}16^{g-1-j}(r_{n+j+1}-r_{n+j+k+1}),

identical to RG's rectangle mass and negative IG signed block. This is the earlier parent chart's 1/16 normalization, not a changed source. The exact moment at nonnegative integer p is

    int x^p d lambda
       = (p!/16) sum_{j,d}16^{g-1-j} c_d [
           (8(n+j)+d+1)^(-p-1)-(8(n+j+k)+d+1)^(-p-1)].

Divide by the mass, scale by a=8n+1, and for integer p compare to Gamma(3) moments Gamma(3+p)/2, obtaining exactly RG's calibrated integer response ratio. The complex Mellin characteristic M_n(omega)=int (a x)^{i omega} d lambda / int d lambda is the authentic CT-06 multiplier; exponential decay at infinity and local x^2 behavior ensure absolute integrability for real omega. The equality follows without fitting a spectral law or measuring D.

The unnormalized weighting is strictly positive on x in (0,infinity). Thus it is injective on finite measures of that open domain wherever the weighted measure is defined: on compact subintervals divide by the continuous positive weight, then exhaust the interior. Normalization alone loses the mass; endpoint atoms or states outside this source domain would need separate treatment. The native density has no endpoint atoms. This is a source-measure image/recovery statement, not the identification of the operator spectral law of a prepared observer in EHHS with the completed circle empirical law. CT's open state-preparation and all-scale joining problems persist.

## Verdict

This is the requested **literal BBP pole construction of the null-accrual, formally hypothesized CUCC**, with exact symbolic completion at the measure level, a pointwise two-way exchange, a signed operator representation, constraints/refinement rather than assumed normality, and an explicit source-to-Gamma measure bridge. No information has been injected externally. Future unknown numerical history is retained by one-sided signed lanes and an exact resolvent remainder; unknown model assumptions and the infinite goal are not silently certified. The new probe, `poles.py`, verifies concrete algebra, not a universal theorem from finite observations.
