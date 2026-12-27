# Prime-resolved rank and RH handoff

External theorem status as of 2026-12-26: the Lean FRO / Mathlib Initiative November 21 announcement reports certifying Levent Alpöge's Lean formalization of the Riemann hypothesis. See repository docs/RH_HANDOFF.md and the formalization/announcement links in SOURCE_BLOBS.txt. We use the classical consequences of RH on that basis; no independent Lean replay is performed, no claim that SUCC's own RH program is closed. The Clay problem page seen during this round still listed RH; that administrative surface is not proof verification. All results below state exactly where RH enters, so the proofs also stand conditionally if the source status changes.

## 1. Prime-power aperture measures survival, not just rank

Let \(R\ge2,\ L_R=\operatorname{lcm}(1,\dots,\lfloor R\rfloor)\), \(\psi(R)=\sum_{p^k\le R}\log p=\log L_R\). On the actual nonnegative integer residual \(e=x_n-1\), define
\[
 V_R(e)=\sum_{p^k\le R}\log p\,1_{p^k\nmid e}
       =\log(L_R/\gcd(L_R,e)).
\]
Use \(\gcd(L_R,0)=L_R\). For \(e>0\), \(0\le \psi(R)-V_R(e)=\log\gcd(L_R,e)\le\log e\). For \(e=0\), \(V_R=0\). This is a prime-weighted bank of exact *zero-residue* indicators; no replacing a valuation by an approximate real log. The authentic Talisman supplies all odd prime powers by horizon \(5\lceil R\rceil\) (GA-04), binary separately.

Writing \(S_n=\sum_{\tau>n}\mu\), the actual expected visibility \(B_R(n)=\sum\mu V_R(e)\) obeys
\[
 0\le S_n-\frac{B_R(n)}{\psi(R)}
 \le\frac{n\log(3/2)+\sum\mu\log(x+1)}{\psi(R)}.
\]
Proof: pointwise bound above plus \(x_n+1\le(3/2)^n(x+1)\); Jensen gives \(\sum\mu\log(x+1)\le\log4\). This needs only \(\psi(R)\to\infty\) sufficiently fast for a chosen moving \(R\). With RH, Schoenfeld's explicit bound \(|\psi(R)-R|<\sqrt R(\log R)^2/(8\pi)\) for \(R\ge73.2\) quantifies the aperture calibration. Take \(R_n=n^2+74\); the visibility normalized by actual \(\psi(R_n)\) differs from \(S_n\) by \(O(1/n)\); normalizing instead by \(R_n\) adds \(O(\log^2 R_n/\sqrt{R_n})\). PNT already supplies asymptotic \(\psi(R)\sim R\); RH supplies the sharper calibration, not the survival limit.

A fixed bank can be blind to the positive residual \(L_R\). A sublinear bank is not justified by the elementary height bound even if RH holds: a synthetic alias \(L_R\) grows like \(\exp(R)\), hence for \(R=o(n)\) fits under \((3/2)^n\). This is an observability counterexample, not an asserted chronological orbit.

The literal residual dynamics is \(2^a e'=3e+4-2^a\). For \(p\ge5\) dividing both \(e,e'\), \(p^{\min(v_p(e),v_p(e'))}\mid4-2^a\) if \(a\ne2\); if \(a=2\) all such valuations are preserved. For \(a=1\) no odd prime is shared. In general unequal valuations of \(3e\) and forcing give the minimum; equal valuations can cancel and increase. RH bounds the supply of weights, not the selected cancellation events. The \(p=3\) case uses \(v_3(3e)=v_3(e)+1\).

## 2. Exact fractional Euler mass

For any \(\alpha>0\), the generalized Jordan weight
\[
 J_\alpha(d)=d^\alpha\prod_{p\mid d}(1-p^{-\alpha})
 =\sum_{h\mid d}\mu_{\rm Mob}(h)(d/h)^\alpha
\]
is positive, including \(J_\alpha(1)=1\). Multiplicativity and telescoping on prime powers give
\(e^\alpha=\sum_{d\mid e}J_\alpha(d)\) for \(e\ge1\).
The zero residual MUST be isolated; every positive \(d\) divides zero and would otherwise produce a spurious infinite vacuum.

Therefore the actual unnormalized atomic energy decomposes into nonnegative prime-coupled mass
\[
 E_\alpha(n)=\sum_{d\ge1}J_\alpha(d)\sum_{x:e_n(x)>0,\ d\mid e_n(x)}\mu(x).
\]
It is a Tonelli identity, with no assumed independence or squarefree truncation. Truncating at \(d\le R\) only loses a nonnegative term bounded by
\(R^{\alpha-\beta}E_\beta(n)\) for \(\beta>\alpha\), since a missed divisor implies \(e>R\) and the entire divisor sum is \(e^\alpha\). For fixed time all moments are finite under the geometric atomic law. This Euler weight is different from the spectral cyclic weight in GA-04; both reconstruct the same integer power in the cofinal limit but are not identical mode-by-mode.

## 3. RH controls the smooth *bulk* fractional mass

For \(w\in C_c^\infty((0,\infty))\) and \(\alpha>0\),
\[
 \sum_{d\ge1}J_\alpha(d)w(d/R)=
 \frac{R^{1+\alpha}}{\zeta(1+\alpha)}\int_0^\infty t^\alpha w(t)\,dt
 + O_{\alpha,w,\epsilon}(R^{1/2+\epsilon})
\]
for each \(\epsilon>0\), using RH in the standard equivalent bound
\(M(z)=\sum_{h\le z}\mu_{\rm Mob}(h)=O_\epsilon(z^{1/2+\epsilon})\).
The Dirichlet series is \(\zeta(s-\alpha)/\zeta(s)\) for \(\Re s>1+\alpha\); the estimate can be proved directly without contour zero-sum interchange.

Proof. Expand the Jordan weight by Möbius inversion and write \(g(t)=t^\alpha w(t)\), extended smoothly by zero, \(I=\int g\). For \(u>0\) set
\(F(u)=\sum_{m\ge1}m^\alpha w(mu)-Iu^{-1-\alpha}\).
Poisson summation yields \(F(u)=u^{-1-\alpha}\sum_{\ell\ne0}\widehat g(\ell/u)\); Schwartz decay makes \(F,F'\) vanish faster than any fixed power as \(u\downarrow0\). For sufficiently large \(u\) the original sum vanishes and \(F(u)=-Iu^{-1-\alpha}\). Using the absolutely convergent Möbius Dirichlet series at \(1+\alpha\), subtract the displayed main term; the remainder is exactly \(\sum_{h\ge1}\mu_{\rm Mob}(h)F(h/R)\). Abel summation has zero endpoint terms and absolute bound
\[
 O_\epsilon\left(R^{1/2+\epsilon}
      \int_0^\infty u^{1/2+\epsilon}|F'(u)|\,du\right).
\]
The integral is finite for \(0<\epsilon<1/2+\alpha\) by the two endpoint estimates. Larger \(\epsilon\) follow by weakening a smaller exponent. All expansions at finite \(R\) involve compact support or absolutely convergent tails. QED.

This is a rigorous RH-dependent bulk rank-mass estimate. It does NOT estimate the correlation of \(J_\alpha(d)\) with selected event \(d\mid e_n(x)\). In particular a bulk prime law cannot justify replacing the selected divisibility probabilities by \(1/d\), or by Haar word frequencies. The exact selected tilted likelihood in GA-02 and the exact selected divisor masses are different candidate interfaces for a future bridge. To prove universal descent it suffices to prove \(E_\alpha(n)\to0\) (stronger than pointwise termination for this fixed atomic measure unless uniform integrability is known), or \(S_n\to0\) (equivalent by continuity of probability from above and positive atomic mass), or the inverse-precision growth bound GA-02. No such conclusion is asserted here.
