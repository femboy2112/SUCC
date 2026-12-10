# HG-07–10 — a larger selected aperture for partially disclosed reality

This is the direct arithmetic work. Inherit #780 CA-01–04, #783 HO-08–12 and #778 RV-04–06. Read-only #781 weighted current and #786 signed carry results acknowledged; the new bound controls coarse extra prime readings simultaneously, not a full selected-current cancellation. All ensemble laws below mean uniform sampling of actual clock t on its B-clock interval. The original source remains the literal zero seed.

## HG-07. Mixed character power with a protected primary driver

At N=2B+1 the original reduced terminal denominator q contains the genuine Q_3,Q_5=Theta(B). For each p|q put X_p(t)=[c_p b^-t]_(Q_p)/Q_p, actual unit CRT charge c_p. Let P(t)=sum_(p in P0) X_p(t) mod1, with P0 containing both 3 and 5. Let Y_l(t)=sum_(p in P_l) X_p(t) mod1 for l=1,...,s, where the P_l are pairwise disjoint and disjoint from P0. These are additional actual reality sectors, not a second independent draw. Empty groups are harmless. Assume total distinct bank size m>=2, m<=kappa log_2 log B, kappa<1, max p<=(log B)^A for a fixed A. All actual primary powers <=C0 B. Fix 0<delta<1 and Hmax=floor(B^(1-delta)).

For EVERY integer h with 1<=|h|<=Hmax and arbitrary integers k_l, set f=e(h P+sum_l k_l Y_l). In its lag at 1<=d<B, the reduced 3,5 conductor product is >=Q_3 Q_5/(15 |h| d)>=c B^delta by HO-09. This protects one driver q0>=c' B^(delta/2). Other lag conductors are at most C0 B even if k_l vary with B. HO-09's proof did not require the other unit charges/harmonics to agree with h: choose the lag driver and annihilate all other nonconstant ports with common stride
    L0=D0 prod_(p!=driver) p^max(0,ceil(log_p q_(p,d)/m)-v_p(b^D0-1)),
where D0 is the lcm of base orders mod nuisance primes, and use m differences with H=floor(B^(delta/(8m))) shift choices. The stride budget log L0<=((m-1)/m)log(C0 B)+O(m log(max p+1)) ensures mHL0=o(B). The driver loses at most [(p0 max p)H]^m in conductor and remains nonconstant, with reduced conductor >=c' B^(3delta/8) exp(-O(m log(max p+1)))>p0^2 eventually. The CA-CERT complete Fourier bound plus the 2^-m root cost gives the uniform incomplete lag bound B eps, eps=2 exp(-delta log B/(16m2^m)), exactly as HO-09. The explicit uniformity in ALL nuisance harmonics is important; do not let them cancel either driver, which is why the groups are disjoint.

Consequently for clock label Lambda=t mod J, J<=B/2, group same-label pairs by their chronological differences to obtain
    ||Pi_J f||_2^2 <= d_B := min(1,2J/B+4eps).           (HG-MIXED)
This is a uniform mixed-frequency extension of HO-BANK on the original interval. It also allows a single global polynomial phase of degree <=m+1 by the inherited differencing proof, although not needed below. Constants/onset depend on the fixed budgets and actual driver depth constants; no effective numerical onset asserted.

## HG-08. Exact discrete coarse-screen multipliers and a paid selected pairing

Let D_l=prod_(p in P_l) Q_p, so Y_l(t) lies exactly on the rational grid Z/D_l. Choose K_l>=1 bins with label C_l=floor(K_l Y_l), C=(C_1,...,C_s). Each bin indicator on Z/D_l is an interval indicator (possibly empty). Its normalized DFT coefficient at k!=0 is a finite geometric sum of consecutive integers divided by D_l, with modulus <=min(length/D_l,1/(D_l |sin(pi k/D_l)|)). By sin(pi k/D_l)>=2 min(k,D_l-k)/D_l, its DFT l1 norm is <=3+log D_l. For D_l=1 this also holds. This is exact discrete Fourier expansion, not approximation across bin seams. In particular it does not require the marginal of any Y_l to be Haar.

Write Ccount=prod_l K_l, Fcost=prod_l(3+log D_l), Lcost=Ccount Fcost (empty products one). For each possible label c the product indicator 1_[C=c] expands as a linear combination of e(sum_l k_l Y_l) with sum of absolute coefficients <=Fcost. Minkowski and HG-MIXED yield
    ||Pi_J(e(hP) 1_[C=c])||_2 <= Fcost sqrt(d_B).
The refined conditional mean E(e(hP)|Lambda,C) then has average absolute value <=Lcost sqrt(d_B): expanding E over (Lambda,C) cancels the conditional-probability denominator and reduces it to sum_c E_Lambda |E(e(hP)1_C=c|Lambda)|. This bound is valid even for rare cells. Thus for any data-adaptive bounded predictor G(Lambda,C), |G|<=1,
    |E e(hP) G| <= Lcost sqrt(d_B).                     (HG-PROJ)
For the genuine grouped complementary phase F from HO-08, keep the main bank P0 and all remaining charges in F, including those coarse-disclosed by C. Set F_h=e(hF), A_h=e(hP). The selected Weyl mean satisfies
    W_B(h)= E A_h (F_h-E(F_h|Lambda,C))
             + O(Lcost sqrt(d_B)+|h|/B),                (HG-RESIDUAL)
for fixed h, by the exact grouped transport and HG-PROJ. The actual clock h can be negative. No independence of the remaining hidden reality is asserted. This pays a larger actual, potentially highly correlated side-information screen without changing the distinguished numerator.

## HG-09. Growing-resolution conditional digit law on the expanded screen

Let M>=1, A_M=floor(M P). Denote by tau_M the average conditional TV distance of A_M from uniform given (Lambda,C), equivalently TV of law(A_M,Lambda,C) from uniform_M times the actual marginal law(Lambda,C). Suppose
    M Lcost^2 d_B ->0,   M/Hmax ->0.
Then
    tau_M << (M Lcost^2 d_B)^(1/4)+sqrt(M/Hmax) ->0.      (HG-DIGITS)

Proof with explicit costs: conditional on Lambda=j, for each label c define the subprobability measure mu_(j,c) of P restricted to C=c. Its mass is p(c|j); its h-th character integral is E(e(hP)1_C=c|Lambda=j). Smooth P alone by an independent positive Fejer kernel of integer order H<=Hmax. The total TV of the smoothed joint law from Haar times the actual label marginal is
    (1/2) E_j sum_c int |(mu_(j,c)*Fejer_H)(x)-p(c|j)| dx
       <= (1/2) Ccount Fcost sqrt(2H d_B),
by Parseval, Jensen, HG-08 and Fourier support |h|<H. To compare the M-bin labels of the original and smoothed P, their discrepancy requires either a Fejer displacement exceeding sigma or a smoothed point within sigma of a bin boundary. The first probability is O(1/(H sigma)) by the Fejer kernel's explicit sine bound; the second is at most 2M sigma plus the smoothed joint TV just paid. Haar discretization is uniform on M cells. Hence
    tau_M << Lcost sqrt(H d_B)+2M sigma+1/(H sigma).
Take sigma=(MH)^-1/2 when H>=4M (otherwise use trivial bound 1), and H=min(Hmax,floor(sqrt(M/(Lcost^2 d_B)))). If d_B=0 use Hmax. The stated assumptions allow H/M->infinity. Rounding costs only constants. Optimizing gives HG-DIGITS. This proof pays the discontinuity in P digits; the nuisance readouts were exact discrete interval DFTs. It does not claim conditional convergence for arbitrary unrelated or fully saturated labels.

Example: for fixed bank size m, fixed theta<1 and J<=B^theta, d_B=O(B^-alpha) with alpha=min(1-theta,delta/(16m2^m)). Each D_l<= (C0 B)^m and s fixed, so Fcost is polylogarithmic. If M<=B^gamma, Ccount<=B^beta, gamma+2beta<alpha and gamma<1-delta, the conditions hold. For growing bank use the explicit Lcost^2 penalty rather than this fixed-bank exponent. For any fixed finite set of nuisance groups, additional readouts can have entropy of order L log b (or more) at M=b^L, unlike the crude conditioning budget H(C)=o(L). They are admissible because their actual signed correlations with the protected primary field are bounded, not because their entropy is assumed small. The asymptotic range is intentionally conservative; smaller constants or stronger two-port completion may improve it.

## HG-10. Robust inverse coupling at the enlarged screen, including birth-free intervals

Take M=b^L, L->infinity and L=o(log B), satisfying HG-DIGITS. Entropy continuity by maximal coupling gives
    H(A_L|Lambda,C) >= L log b -tau_M log(M-1)-h2(tau_M).
The exact HO-08 carry relation Z_L=(A_L+F_L+carry) mod M, carry in {0,1}, implies
    I(A_L;F_L|Lambda,C)>= H(A_L|Lambda,C)-H(Z_L|Lambda,C)-log 2.
Suppose the actual completed selected mean has a persistent fixed harmonic |W_B(h)|>=eta>0 along infinitely many shells. HO-11's radix transport and fixed-word Pinsker argument, now with the grouped O(1/B) phase error, give H(Z_L)/L <= log b-c_(eta,h)+o(1), with c_(eta,h)=eta^2/(32 m0), b^m0>=8pi |h|/eta and b^m0>|h|. Conditioning cannot increase visible entropy. Thus
    I(A_L;F_L|Lambda,C)/L >= c_(eta,h)-o(1).
Moreover let G be the birth-free event of HO-12 (t>=L and no conductor birth in the next L native clocks). Its discarded fraction f=o(1) by prime-power counting. Conditioning on G changes the joint law by TV f, and the uniform-reference product with the changed label marginal by at most another f. Thus the same entropy lower bound holds with tau_M+2f capped by one. For the visible entropy use the same continuity bound at the M-word alphabet and the previous unconditional entropy upper bound. Hence
    I(A_L;F_L|Lambda,C,G=true)/L >= c_(eta,h)-o(1).      (HG-BIRTHFREE)
This strictly enlarges the HO-BIRTHFREE instrument (which conditioned only on the clock label). A sublinear upper bound on that actual conditional coupling in ANY such admissible aperture, on all dyadic shells, suffices for base-16 normality. Neither necessity at arbitrary prescribed growing depths nor the upper bound is established.

Interpretation: more of reality can be holographically disclosed while the missing coupling persists if there is nonnormality. The residual cannot be ascribed simply to low-resolution clock information, these controlled extra prime readouts, or recent conductor birth masks. The hidden objects themselves remain in the carrier. The unresolved selected winding may still align with the primary field through other old charges, exact carries or high-complexity relations. A same-forcing lock with identical retained primary bank remains a negative control for deriving independence from local propagation alone. HG-SCREEN's exact-denominator aliases show finite screen non-identifiability, not a proof of the existence of such a persistent alignment in pi. Next prove an actual source-specific signed inverse bound in HG-RESIDUAL or a sublinear information upper bound in HG-BIRTHFREE. Do not condition on the target word itself and call the resulting loss of variance a proof.

The probe uses exact source fractions, unit fibers and grouped phases, exact histogram counts at M=16 and a four-bin nuisance reading of the actual 7+11 ports; entropy values and the independent interval DFT reconstruction are floating diagnostics. Finite sample saturation is visible when J is large. No asymptotic claim is inferred from these values.
