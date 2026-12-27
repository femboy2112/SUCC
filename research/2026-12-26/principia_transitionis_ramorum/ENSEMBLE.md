# TR-07–09. Selected inverse precision and reference renewal

TR-01 complete blocks have odd 2-adic Haar cylinder mass \(2^{-r-t}\), concatenations \(2^{-R-T}\). Hence reference r,t are independent positive geometric(1/2) variables; NOT assumed for actual positive integers. Infinite all-one word Haar-null. Joint marked transform of duration r, total depth r+t and slope m:
\[
 \mathbb E[u^rv^{r+t}m^\alpha]=
 \frac{u3^\alpha(v/2^{1+\alpha})^2}{(1-v/2^{1+\alpha})(1-u3^\alpha v/2^{1+\alpha})}
\]
where ratios inside unit disc. In particular A over J blocks has law \(\binom{a-1}{2J-1}2^{-a}\) for a≥2J. Do not replace real elapsed R by J.

## TR-07. All-atom sufficient condition
Let \(\mu(2k+1)=2^{-k-1}\), \(Q_J=2^{T-R}\); C_s^B(J)=sum_{τ>J} μ Q_J^{-s}, τ hitting time in completed blocks. For p=s/(1+s), TR-02 and Hölder:
\[
 E_p^B(J)=\sum\mu(x_J-1)^p\le
 [q^J\sum\mu(x-1)]^p[C_s^B(J)]^{p/s}.
\]
Thus \(\limsup (C_s^B(J))^{1/(sJ)}<4/3\) proves universal hitting1; a never-hitting atom conversely forces liminf≥4/3. No proof that this bound holds. Reference inverse precision per block:
\[
 \eta_s=\mathbb E2^{s(r-t)}=\frac1{(2^{1-s}-1)(2^{1+s}-1)},\quad0<s<1.
\]
At s=1/4,p=1/5, \(\eta_s^4<4/3\): indeed \(19/16<2^{1/4}<119/100\) by fourth powers; denominator \(5-2(2^{1/4}+2^{-1/4})>14/15\) and \((15/14)^4<4/3\).
Exact tilt \(\nu_s(r,t)=2^{-r-t}2^{s(r-t)}/\eta_s\); density \(h_J(w)=\mu(\mathrm{cyl}(w)\cap\{\tau>J\})/2^{-R-T}\). Then \(C_s^B(J)=\eta_s^J\mathbb E_{\nu_s^{\otimes J}}h_J\). Sufficient selected likelihood growth strictly below \((4/3)^s/\eta_s\); actual selected law not controlled by finite reference result.

## TR-08. Sharp reference moment, distinct-prefix reduction, rank-transfer obstacle
\[
 \rho_\alpha=\mathbb E m^\alpha=\frac{(3/2)^\alpha}{(2-(3/2)^\alpha)(2^{1+\alpha}-1)}
\]
finite for 0<α<log2/log(3/2); equals1 at α=1, <1 for 0<α<1 by strict concavity and >1 above 1 by strict convexity when finite. At α≥critical moment diverges, even for z>0 after adding bounded δ≥0; cannot inherit microtime integer polynomial ranks ≥2 under random block averaging.
On selected distinct nonvacuum prefixes D_J, TR-03 gives
\[
 \sum_{D_J}\mu(x_J+1)^\alpha\le(3J+1)^{\alpha/3}
 \sum_{D_J}\mu(x_0+1)^\alpha\mathcal M_J^\alpha.
\]
RHS sum equals \(\rho_\alpha^J\mathbb E_{\tilde\nu_\alpha}h_J^{init}\), using tilt \(2^{-r-t}m^\alpha/\rho_\alpha\), weighted cylinder density with initial \((x_0+1)^\alpha\) and D_J. Vanishing liminf of polynomial-overhead RHS excludes nonperiodic divergence; cycles separate, or TR-07. This is a precise narrower dependency cut.
On selected signed measures weighted ℓ¹((x+1)^α), B is UNBOUNDED for every α>0: odd Mersenne r→∞ gives ratio \((3^r+1)/2^{r+1}\to\infty\). But B(x)+1≤(x+1)^{log₂3} (r≤log₂(x+1) and bound z′≤z^{log₂3}/2+1≤z^{log₂3}); hence bounded between input exponent α log₂3 and output α, sharp by the same family. Iteration bound \((x_0+1)^{(\log_2 3)^J}\).

## TR-09. Finite shell, exact adaptive aperture
Uniform odd shell [2^{L−1},2^L), L≥2: exact low-bit cylinder masses match Haar on A≤L−2, residual mismatch at most Pr_Haar(A≥L−1)≤4^J(3/4)^{L−1} by generating function at 4/3. Reference affine offset over J blocks has mean 2J/3 (mean m=1, mean δ=2/3, independence across blocks). For endpoint non-descent require product slope≥1/2 or accumulated offset≥2^{L−2}. Markov and finite shell coupling give
\[
 \Pr_{\rm shell}(B^J(x)\ge x)\le4^J(3/4)^{L-1}+2^\alpha\rho_\alpha^J+(2J/3)2^{2-L}.
\]
J=floor(L/5) tends to infinity with all terms vanishing for 0<α<1. Density-one finite shell endpoint descent only, not selected all-time convergence.
Moving aperture: z_J≤z_0^{2^J}. Let L_J=2^J,K=64 L_J²; for k≥K, \(L_J\log_2(2(k+1))\le L_J\sqrt{k+1}\le(k+1)/8\). Thus weighted tail for 0<α≤1 ≤sum_{k≥K}2^{-7(k+1)/8}. Choose nested M_J>2(2K)^{L_J} using binary plus cofinal odd Talisman. First K atoms measured exactly by GA-04 cyclic distance, full energy error bounded by tail. No dissipation from observation alone; branch time cannot reuse smaller chronological aperture.

## Hole contract TR-F
Proposed selected likelihood exponential rate below \((4/3)^s/\eta_s\) (e.g. s=1/4), or smaller-seed descent for the remaining TR-04 candidates. OPEN. Quantifiers every positive odd input and both cycles and divergence via TR-07 (distinct-prefix route only divergence). Sufficient moment may be stronger than pointwise convergence; converse not established. Novelty cut: native pointwise q^J Lyapunov, renewal tilt and local merger/finite shell reductions, not an assertion of selected mixing. Cheapest falsifier to uniform contraction: arbitrarily long genuine expanding block cylinders, odd Mersenne heights, frame Y increase, high moment divergence, shallow prime aliases. Finite selected prefixes cannot certify limiting rates. Next lamp: actual all-time selected inverse precision, selected prime correlation, or new arithmetic merger on remaining candidate classes; bulk prime estimates not a substitute. Preserve exact complementary marks.
