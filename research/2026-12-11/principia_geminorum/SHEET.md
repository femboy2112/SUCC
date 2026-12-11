# GE-06–07 — Recovered ATLANTIS: all-sheet tomography and the finite-horizon selection problem

This is a durable reconstruction of the distinct unfinished all-sheet ideas from the earlier user turn about a universal talisman, rather than overwriting the previously empty ATLANTIS branch or duplicating sibling source-drag authority. AN-18–19 supplies the solenoid and real seed microscope, AN-24–28 the reference/identity separation and co-moving depth port; CU-05 of CURVARUM supplies a declared radiative stopping model. These are fixed inputs. New deductions below concern exact Fourier coefficients on the whole real seed leaf and the variational obstruction.

## GE-06. Divisor-triangular inverse of the real seed sheet

For finite shell I_B=[B,2B-1] and actual raw phases x_n=frac U_n at original zero, write x_n(s)=frac(x_n+16^n s) for s in T. This is the real transverse seed family only, not full solenoid inverse labels or a law of actual pi. It also applies to arbitrary finite input x_n. Let J_prim(s) be the primitive Green form from GE-02 of the equal chronological measure B^-1 sum delta_(x_n(s)). Its Fourier series in s is absolutely convergent (finite pairs, harmonic weights O(h^-2)). For m,m+r in I_B, r>=1 set k=16^m(16^r-1)>0 and define c_(m,r)=pi² B² times the k-th Fourier coefficient of J_prim(s), with coefficient convention int J_prim(s) exp(-2pi i k s) ds. Then exactly

    c_(m,r)=sum_(d|r) [ (16^d-1)/(16^r-1) ]²
                 exp(2pi i [(16^r-1)/(16^d-1)](x_(m+d)-x_m)).

Proof: positive frequency comes from each unordered i<j, with multiplier h>0 such that h(16^j-16^i)=k, 16 not dividing h. The factor two from both ordered pairs cancels 2 in the Green denominator. Comparing powers of 16 gives i=m: if i<m then 16|h, and if i>m then 16^(m+1)|k, impossible. Thus (16^(j-m)-1)|(16^r-1), equivalent to j-m dividing r by the standard gcd repunit identity (Euclidean algorithm). The h multiplier is congruent to 1 mod 16. Conversely each divisor d of r gives that pair in the shell. This is true for arbitrary phases, including locks and shifted seeds. The d=r term has coefficient one and complex phase z_r=exp(2pi i(x_(m+r)-x_m)); smaller divisor terms involve z_d^h. Recursing in r recovers all relative pair phases exactly. A single overall common phase is not observable through pair-difference energy, and is not needed by p_B or J. The entire seed-spectral field therefore contains the selected relative chronology, not just a Haar average.

Quantitative normalized error: suppose each c_(m,r) is observed with complex error <=epsilon. Subtract previously recovered proper-divisor terms and project the remainder radially to the unit circle (any unit value if it is zero). For true |z|=1 and arbitrary w, ||w/|w|-z||<=2||w-z||, including the zero convention. On the unit circle |z^h-w^h|<=h|z-w|. Proper-divisor reciprocal weights satisfy

    sum_(d|r,d<r) 1/h_d <= sum_(d=1)^floor(r/2) 16^(-(r-d)) <=1/15

for r>=2; r=1 has no contamination. Induction yields uniform reconstruction error <=(30/13)epsilon. This is a calibrated bound for the NORMALIZED coefficients c, not an absolute error bound on raw field samples (normalization pi² B², harmonic k grows exponentially). Actual acquisition of high frequencies/complete seed field, phase orientation and source pin are unpaid. Taking just the mean over s erases all these marked coefficients, yielding no selected cancellation. The exact probe compares direct pair-mode enumeration with divisor formula as formal sums of rational complex phases and checks the reciprocal-weight bound; no numerical claim of access to high-frequency Fourier data.

## GE-07. Coherent selection versus moving finite minimizers

On the compact solenoid G let p_j(g) be the continuous primitive-tent statistic of the equal chronological dyadic shell [2^j,2^(j+1)) of the sheet y_n(g)=A^n g+a_n. Let a_K(g)=sum_(k=0)^K 2^(-k-1) sin²(pi p_k^coord(g)) be AN-25's co-moving source defect (write p_k^coord for inverse-limit coordinate, not shell statistic). It increases to a continuous a(g) with a(g)=0 iff g=0. Fix K_j increasing to infinity. Define

    F_J(g)=sum_(j=0)^(J-1) [a_(K_j)(g)+p_j(g)].

All terms nonnegative continuous. If sup_J min_g F_J(g)<infinity, the closed sublevel sets for a common finite bound are nested, compact and nonempty, so their intersection contains g*. If g*!=0, a_(K_j)(g*)->a(g*)>0 and the sum diverges, contradiction. Therefore g*=0 and sum_j p_j(0)<infinity. Conversely if sum_j p_j(0)<infinity the minima are uniformly bounded by the value at zero. Hence uniform finite-horizon bounded cost iff summability of the authentic statistical defect. This is stronger than normality; its bounded-cost premise is open. For cofactor criterion use continuous raw or completed phases on sheet (actual tail/cofactor error O(n^-2)+1/H_n is dyadically summable, using the proof spine), not a discontinuous snapped cofactor function of g for the compactness argument. No theorem deriving this bound from field equations.

Why sublinear finite optimized cost is too weak: take real seed s in [0,16^-K], g=[s,0], uniformly as comparison only. Then a_(K_j)(g)<=pi² s². On every shell with B=2^j>=K, each pair difference (16^n-16^m)s for distinct n,m sweeps an integer number of periods, so expected p_j=(1-1/16)/B exactly (diagonal remains). Earlier shells contribute at most 15/16 each. Choosing K=ceil(log_16(J+2)) gives

    min_g F_J(g) <= (15/16) log_2 log_16(J+2)+O(1)

as J->infinity for EVERY source, including lock, with an absolute bounded remainder (ceil/floor and small J absorbed). Authentication expectation <=J pi²16^-2K. This is optimization over changing seeds, not a single cofinal observer.

Sharp lock lower bound up to bounded additive error: take x_n(0)=0 for all n and any minimizer g_J. The upper bound gives F_J(g_J)=O(log log J). Since a_(K_j)>= (1/2)sin²(pi p0^coord(g_J)) >=2||p0^coord(g_J)||², we have ||p0||<=sqrt(F_J/(2J)). For shells B<= (log_16 J)/8, all n<=2B-1 have b^n||p0||<=J^-1/4 sqrt(O(log log J)), which tends to zero. Circle tent is 16-Lipschitz; p_j(g_J)>=15/16-O(J^-1/4 sqrt(log log J)) uniformly in these shells. The number of such dyadic shells is log_2 log_16 J+O(1), so the sum of errors is o(1). Thus the lock minimum is exactly (15/16)log_2 log_16 J+O(1) in this asymptotic sense. The actual zero lock has linear statistical cost. Coarse Haar volumes or an increasingly favorable moving seed cannot justify bounded-cost selection. This obstruction applies irrespective of the existence of a physical observer; it is a finite compact variational problem. No normality proof.
