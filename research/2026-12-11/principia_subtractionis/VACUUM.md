# SU-04–05. Finite observers, exact seed aperture and source-preserving vacuum

## SU-04 — The static-carrier seed-aperture theorem (DISCLOSED)

For b=16 (or any integer b>=2), alpha in R/Z, h a fixed nonzero integer, shell I_B=[B,2B), z_n={b^n alpha}, W_B(h)=mean_I e(h b^n alpha). For Haar-distributed initial alpha the functions e(h b^n alpha) are orthonormal, hence int |W_B|²=1/B. Any L² seed density rho gives |int rho W_B|<=||rho||_2/sqrt(B). This is an ensemble theorem, not a pointwise guarantee at the original BBP alpha=pi/16.

Now model initial finite aperture by adding independent uniform seed error t in [-w/2,w/2] (w>0). The exact smeared character is

    W_B^w(h)= B^-1 sum_I e(h b^n alpha) sinc(pi h w b^n),
    sinc(x)=sin(x)/x, sinc(0)=1.

Let d=floor(log_b(1/w)). Uniformly in alpha and w>0,

    W_B^w(h)= B^-1 sum_(n in I_B, n<=d) e(h b^n alpha) + O_(b,h)(1/B).

Proof: for n<=d, |1-sinc(pi h w b^n)| <= (pi² h²/6)b^(2(n-d)); for n>d, |sinc|<=b^(d+1-n)/(pi|h|) since w>b^(-d-1). Sum the two geometric tails; truncating to the shell only reduces the bound. This is a sharp causal-resolution cutoff, not a fitted rate. At w_B=b^(-gamma B), the surviving fraction is clamp(gamma-1,0,1)+O(1/B). On any constant completed lock alpha=1/(b-1) for b>2, W_B^w=e(h alpha) clamp(gamma-1,0,1)+O_h(1/B), despite the same underlying nonnormal path. For b=2 use alpha=0. At gamma<=1 even a lock looks Haar at every fixed nonzero mode; at gamma>=2 its shell signal is retained up to O_h(1/B). For arbitrary alpha, if w_B b^(2B)->0 then raw and smeared coefficients differ by O_h((w_B b^(2B))²); the cutoff also gives preservation for gamma=2 in shell mean. Finite output-coordinate jitter is different: its sinc factor is independent of n and tends to 1 as its width tends to 0.

The authentic raw BBP source U_n has |{U_n}-z_n|_circle < (8n+1)^-2 by the proof spine, so fixed-h transport costs O_h(B^-2). The same static marked source graph has a fixed nonadmissible real seed s=1/5-pi/16 whose completed orbit is constant 1/5. For an exact rational finite control define s_B=-16^(-2B) U_(2B)(0), keeping the identical original forcing but changing seed. On B<=n<2B,

    U_n(s_B)=-sum_(j=1..2B-n)16^-j r_P(n+j),

hence -(8n+1)^-2<U_n(s_B)<0. Its shared-origin primitive detector
    p_B=mean_(n,l) (1-16||x_n-x_l||)_+ -1/16
satisfies p_B>=15/16-32/(8B+1)^2. This is an exact moving comparison, NOT one fixed admissible seed; the original zero anchor rejects it. In particular static connectivity cannot by itself rule out arbitrarily late finite locks. The exact source/cofactor/lock receipt provides finite controls only.

## SU-05 — Faithful subtraction theorem and tuning information (DISCLOSED conditional)

Let K f(x)=f(bx mod1) on L²(T) with Haar reference. K is isometric, K^* e_h=e_(h/b) if b divides h, zero otherwise; Q=I-KK^* projects to nonzero primitive modes (b does not divide h). With H=-1/2 d²/dx² on the mean-zero subspace, psi_B=H^(-1/2)(mu_B-Haar) defined by its square-summable Fourier coefficients, D_B=||Q psi_B||². Exact identity D_B=J(mu_B)-b^-2 J(T_*mu_B) with J=||psi_B||². On chronological empirical shells T_*mu_B-mu_B has two endpoints divided by B, so D_B=(1-b^-2)J(mu_B)+O(1/B). Consequently D_B->0 on covering dyadic shells iff normality; this is inherited CVL-03, not a new proof.

Suppose an independently specified history-subtracted native amplitude r_B=R_B Q psi_B+eps_B, with ||R_B v||>=c||v|| for the primitive state sector, c>0 independent of B. Then sqrt(D_B)<=(||r_B||+||eps_B||)/c. A vanishing residual and error give normality, provided source transport is faithful. A fading response or scalar subtraction is insufficient. Proving this actual factorization, calibrated lower bound, and null residual for the zero source is the open theorem. A fixed static geometry makes comparing reference and response well typed, but does not prove any of the three.

A second route: take finite random variables J0 (undressed predecessor digit), V (retained suffix), L (tuning transcript). Suppose J=sigma_(L,V)(J0), a permutation for each L,V; no deletion/reweighting of selected clocks. Then H(J|L,V)=H(J0|L,V). Thus exactly

    log b-H(J|V)
      <= log b-H(J0|V)+I(J0;L|V).

No independence premise. The bound is sharp: independent uniform J0, L=J0, sigma_L(j)=j-L gives lock J=0, requiring log b bits in nats. If L carries no additional branch information conditional on V, the conditional deficit cannot increase. For V equal to the actual length-ell future digit suffix, CVL-04 root-sum and Pinsker give for b not dividing h

    |W_B(h)| <= sqrt(2[log b-H(J0|V)+I(J0;L|V)])
                   +2 pi |h| b^(-ell-1).

The actual word and suffix must be retained; arbitrary uniform reference cannot replace J0. Divisible frequencies follow by radix shift and endpoints.

Growing-block improvement: let J0 and J now be k_B-digit words, permutation for each L,V; replace log b by k_B log b in the entropy identity. If the deactivated conditional deficit and I(J0;L|V) are both o(k_B), then k_B log b-H(J)=o(k_B). Suppose J is the actual length-k_B chronological word beginning at a uniform clock in I_B, k_B->infty, k_B=o(B). This implies normality along those shells. Proof: fix ell; partition the word into m=floor(k_B/ell) disjoint ell-blocks and a remainder. Subadditivity gives its deficit >= sum_j (ell log b-H(J_j)). Each block distribution differs in TV from the unshifted ell-word law by at most k_B/B by sliding interval endpoints. On the fixed finite alphabet b^ell entropy is uniformly continuous; hence deficit >= m(ell log b-H(J_first_ell)-o(1)). Divide by k_B, conclude the fixed ell deficit vanishes and use finite Pinsker. This does not demand uniform control at every growing aperture. The transcript capacity bound I<=H(L|V) can be useful only if the actual native budget is sublinear in k_B. A complete clock label has log B nats and usually does not supply this premise; finite deterministic words cannot have entropy above log B. The proof does not assume independence of actual BBP digits.

Null carrier is a state on a specified observable algebra, not numerical zero, zero total stress, or absence of arithmetic connectivity. Removing the literal BBP recurrence forcing yields a zero orbit and is the wrong subtraction. All-order null statistical law must be distinguished from Haar reference, pure ground state, and inaccessible entangled records. No implication from finite observer defect to randomness without a distribution theorem. Compare RC-03/04 reversible masking, CVL-01 fixed and moving locks, FM-06 path optimization, MO-03 conservative co-motion, and CH phase fading.
