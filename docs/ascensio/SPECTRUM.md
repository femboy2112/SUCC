# What the representations remember

Use the notation and Haar normalizations of [AX4](AFFINE.md), with $R=\mathbb Z[1/6]$, $U=\langle2,3\rangle$ and $G=R\rtimes U$ discrete. Use ordinary function composition here. Thus $gh$ performs $h$ first. The group element $(b,u)$ acts by $x\mapsto ux+\Delta b$. Write $e(t)=\exp(2\pi it)$. The [exact charts](../../observational_succ/affine_spectrum.py) and [replay](../../tests/test_affine_spectrum.py) test the formulas on rationals. Infinite-dimensional statements use analysis.

## AS-1. The lifted representation is a countable multiple of the regular representation

**PROVED LOCAL.** On $A=\mathbb R\times\mathbb Q_2\times\mathbb Q_3$ with product Haar, let $K_g f(x)=f(g^{-1}x)$. Then
$$
 K\simeq \lambda_G\otimes I_{\ell^2(\mathbb Z\times\{0,1\})}.
$$
This determines the representation of **the full discrete affine group** on the common lift. Restricting the source to a chosen path would change the theorem.

Use the classical self-duality of each local field with real positive and finite negative additive characters, and Fourier transform with the conjugate pairing. Normalize the finite unit **balls** to mass one. The integer principal parts give the pairing $\theta_b(\xi)$ of AX4 on a diagonal translation. Product Plancherel and the unit modulus give
$$
 \widehat{K_{b,u}f}(\xi)=e(-\theta_b(\xi))\widehat f(u\xi).
$$
Indeed put $x=uy+\Delta b$ first on integrable test functions. The missing phase on the compact quotient is precisely the one in this formula.

Discard the null sets where either finite coordinate is zero. Write $\xi=y/v$ uniquely with $v\in U$ and $y$ in
$B=\mathbb R\times\mathbb Z_2^\times\times\mathbb Z_3^\times$. In fact $v=2^{-v_2(\xi_2)}3^{-v_3(\xi_3)}$. The disjoint shells each use the same Haar measure on $B$. For a canonical AX4 cell representative $z$, the elements of $B$ over $[z]$ are exactly $z+\Delta n$ with $n\in\mathbb Z$ avoiding one class modulo 2 and one modulo 3. Integrality forces $n$ integral. Exactly **two** residue classes remain modulo 6. Order these residues increasingly and write $n=6k+r_i(z)$. Each of the resulting sheets $(k,i)$ maps measure-preservingly to the cell, by partitioning into the finitely many residue cases and translating each piece. This is a Borel decomposition. A globally continuous choice would contradict AX5.

On each sheet the representation now reads
$$
 (K_{b,u}F)(z,v)=e(-\theta_{b/v}(z))F(z,v/u).
$$
Independently take the left regular action on $\ell^2(R\times U)$, given by $f(t,v)\mapsto f((t-b)/u,v/u)$. Fourier transform in the discrete variable $t$ gives $e(-\theta_b(x))F(ux,v/u)$ on $\Sigma\times U$ since $\widehat R=\Sigma$. The measure-preserving change $z=vx$ gives exactly the sheet action. This proves the unitary equivalence.

**Consequences.** The group operators generate a faithful representation of the reduced group algebra. A nonzero finite-dimensional invariant subspace is impossible. Restrict to translation by 1, which would have an eigenvector there, whereas it shifts each infinite coset bilaterally. On $L^2(\Sigma)$ this same translation is identity. For the countable marked seed space the measure class changes again. The diagonal lattice is null for product Haar.

In the dense chart, `Frequency.split` and `join` are inverses away from the two zero sets, retaining the source and epoch. `pull` returns the multiplier in turns before complex evaluation. Testing two successive pulls checks the twisted carry, including the order convention. Erasing the sheet works for the equivalence of **representations on individual sheets**. Erasing it from a point decoder loses the lift.

## AS-2. A prime-bank spectral limit with its trace error

**PROVED LOCAL, using classical amenability.** For any $m>1$ prime to six use the permutation representation $P_m$ on the *whole* affine line $\mathbb Z/m$ with the same history, as in [AO-5](OBSERVERS.md). For $g=(b,u)$ let $d=\gcd(m,\operatorname{num}(u-1))$ using reduced fractions with positive denominator. Then
$$
 \operatorname{tr}_m(P_m(g))=\frac{d}{m}\,1_{d\mid\operatorname{num}(b)}
$$
for the normalized trace. Solve $(u-1)x=-b$ modulo $m$, clearing unit denominators. A nonzero pure translation has trace bounded by $|\operatorname{num}(b)|/m$ and exactly zero once $m>|\operatorname{num}(b)|$. A nonidentity dilation has normalized trace at most $|\operatorname{num}(u-1)|/m$. The identity has trace one. Linear extension bounds the error on every finitely supported sum by the weighted sum of these bounds over nonidentity terms, using absolute coefficients. The limit is the coefficient of identity, the faithful canonical trace on $C^*_r(G)$.

Let $a=a^*\in\mathbb C[G]$. Along **any** such moduli tending to infinity, the empirical spectral measures of $P_m(a)$ converge weakly to its regular trace distribution. Apply the preceding result to each power, using the common interval $[-\|a\|_1,\|a\|_1]$ and polynomial approximation. In fact the spectra converge in Hausdorff distance to $\operatorname{spec} K(a)$. The group is an extension of abelian groups, hence amenable. By the classical full/reduced group C*-algebra theorem (Hulanicki's weak containment criterion), each $P_m$ factors through the regular algebra. Thus no finite eigenvalue lies outside that spectrum. Every relatively open neighborhood of each spectral point has positive limiting mass by faithfulness of the regular trace applied to a nonnegative continuous bump. A finite cover gives the other inclusion asymptotically. Applying this to $a^*a$ gives operator norm convergence for arbitrary finitely supported $a$.

The trace convergence extends to **every fixed element** of $C^*_r(G)$ by polynomial density and the unit norms of the trace states. Applying that extension to continuous functional calculus gives the same spectral conclusion for every fixed self-adjoint element and the norm conclusion for every fixed element.

This answers a precise version of replacing a three-place instrument with growing prime banks. It even allows a single good prime raised to increasing powers. It does **not** identify the groups or give a uniform statement for a growing polynomial. Translation by $m$ acts trivially at level $m$ and shifts on the lift. A quotient retaining only slopes also fails already for a fixed nonzero translation.

The [moving spectral window](WINDOW.md) now gives uniform estimates for varying operators with a first moment budget. It includes an explicit finite chart, a smaller Fourier threshold and matching worst-case order.

## AS-3. Harmonic descent and the native Hamiltonians

**CLASSICAL and recovered.** Here are the actual changes of category used in applying AS-1 and AS-2.

* For discrete $G$ acting continuously on $A$, functions of finite group support with compactly supported continuous coefficients multiply by $(f_g[g])(h_k[k])=f_g(h_k\circ g^{-1})[gk]$, with adjoint $(\bar f_g\circ g)[g^{-1}]$. Covariance $K_g M_h K_g^{-1}=M_{h\circ g^{-1}}$ proves both formulas and gives the transformation groupoid convolution representation. AS-1 concerns the group part. It does not by itself prove faithfulness of every crossed-product representation. The lattice quotient has enlarged stabilizers and forgets all lattice translations.
* For a Schwartz–Bruhat function on $A$, periodize over $\Delta R$. Its $h$-coefficient is $\widehat f(\Delta h)$ by unfolding the unit cell. AX4 identifies **all** characters. For a tensor with finite factors locally constant and compactly supported, the periodization is smooth in the real coordinate and invariant under an open compact subgroup in the finite coordinates. Thus frequencies lie in $6^{-k}\mathbb Z$ for some $k$, with arbitrarily fast real decay. Fourier inversion at zero gives $\sum_{t\in R}f(\Delta t)=\sum_{h\in R}\widehat f(\Delta h)$. Finite sums of tensors suffice in this test space. Compare [#129 PD-07–09](../CLAIM_SUPPLEMENT_PONTRYAGIN_ADELES.md). This has no implication for a completed Weil sign.
* On a directed tower of finite quotient groups, normalized Haar pullback is isometric by equal fiber size. The adjoint averages on fibers. Cylinder functions separate limit points and are uniformly dense on the compact inverse limit by Stone–Weierstrass. Hence their Hilbert direct limit gives $L^2$ there. On cyclic levels $n\mid m$ the frequency $k$ goes to $km/n$. See [profinite Hilbert](../../observational_succ/profinite_hilbert.py). The topology and the selected sampling law are independent inputs.
* For successor $S$ on $m$ positions the [GA-03–04](../../research/2026-12-13/principia_gandalf/README.md) operator $H=I-(S+S^*)/2$ has symbol $1-\cos(2\pi k/m)$. Remove the constant spectral mode. Under scaling $m^2 H$ the inverse eigenvalues at fixed nonzero $k$ tend to $1/(2\pi^2 k^2)$. For centered representatives they are bounded by $1/(8k^2)$ by concavity of sine on $[0,\pi/2]$. Dominated convergence therefore gives the limiting convolution kernel $B_2(\{t\})=\{t\}^2-\{t\}+1/6$ by two integrations by parts. Removing frequencies divisible by $b$ gives $B_2(\{t\})-b^{-2}B_2(\{bt\})$. This recovers the signed [primitive Green kernel](../../research/2026-12-13/principia_gandalf/CUCC_PRIMITIVE_COUPLING.md). Green energy depends on the full joint measure. A single point still has positive energy.
* The [logarithmic Jacobi Hamiltonian](../../observational_succ/interacting_arithmetic_hamiltonian.py) adds an independent potential and coupling. The chronological generator of Gamma on a nilpotent tape is instead $\sum_{k\ge1}\rho^k L^k/k$ by the finite logarithm, as in [IS-03](../../research/2026-12-26/principia_interactionis_spectralis/README.md). Nonzero nilpotence rules out self-adjointness for a positive definite inner product. None of these identifications selects a physical flow.

## AS-4. Further realizations and where functoriality stops

**Recovered with explicit model assumptions.** For a lattice $\Lambda\subset\mathbb C$, a complex linear map $z\mapsto az$ descends to the corresponding elliptic tori iff $a\Lambda\subseteq\Lambda'$, by checking representatives. For nonzero $a$ this forces commensurability after scaling. In particular a nonzero isogeny from the Gaussian square lattice to the Eisenstein lattice would put both $a,ai$ in $\mathbb Q(\sqrt{-3})$, impossible by taking their ratio. The common norms and paired transports of [#1072](../../research/2026-12-25/principia_ramificationis_eisensteinianae/CLAIMS.md), [#1119](../../research/2026-12-26/principia_maximitatis_causalis/CLAIMS.md) and [AX3](AFFINE.md) use separate carriers. Commuting level maps induce inverse-limit maps coordinatewise. Equal norm alone supplies no such square. See also [elliptic spectralis](../../research/2026-12-19/principia_elliptica_spectralis).

For the declared oscillator model of [#1125 DT-03–05](../../research/2026-12-26/principia_dimensionis_tertiae_decimae/README.md), a canonical pair contributes 2 and one weight-two reparametrization ghost contributes $-26$ in standard Virasoro normalization. Thus $p$ identical pairs cancel that one anomaly precisely at 13. In its word grading $2(3V+2n)$ would give a **different** charge. Use the actual substituted rank $L'=5V+3n$ with $n$ ghost copies, giving $2L'-26n=10(V-2n)$. A fixed-index nonzero intertwiner must preserve charge by the central commutator. Substitution of $(2)$ by $(2,1)$ changes it from 0 to $-10$. Even zero charge does not imply a loop. The word $(1,3)$ has $V=4,n=2,C=5$, and $2^V-3^n=7$ does not divide 5.

[Compensation #1127 CV-04–08](../../research/2026-12-26/principia_compensationis_virasorianae/README.md) changes the category to complexes with auxiliary sectors and zero modes. A compensated chain map can coexist with that failed intertwiner. For the elementary homotopy identity $Kh+hK=N$, a closed vector of nonzero $N$-degree $d$ is $K(hv/d)$. Degree zero must be retained. This argument alone supplies neither the donor's full BRST domain nor a physical gauge theory. The [#1131 budget](../../research/2026-12-26/principia_sustentationis_virasorianae/CLAIMS.md), [#1132 entropy](../../research/2026-12-27/principia_entropiae_reciprocae/CLAIMS.md) and [#1133 reserve](../../research/2026-12-27/principia_reservae_causalis/CLAIMS.md) have different hypotheses. A useful next test is a uniform bound on actual positive prefixes after charging the auxiliary degrees. Neither a vanishing central term nor a Haar entropy balance supplies that bound.
