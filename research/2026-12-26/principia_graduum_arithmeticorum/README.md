# PRINCIPIA GRADUUM ARITHMETICORUM
## Faithful atomic rank, fractional Gamma, and prime-resolved Talisman

Research-only continuation of IG-01–11, parent #1097. No proof of Collatz, and no new proof of RH. "Rank" means moment order or explicitly specified algebraic degree below, NOT cardinality, set-theoretic rank, dimension, or an assertion that these notions coincide. All positive odd integer atoms have positive weights; no Haar-null exception can be discarded. We use the accelerated odd map \(T(x)=(3x+1)/2^{a(x)}\), \(a(x)=v_2(3x+1)\), and its fixed point 1. Even inputs reach their odd part by division.

### GA-01. The exact signed rank Gamma law

Write \(x_n=T^n(x)\), \(P_n=2^{A_n}\), \(A_n=\sum_{j<n}a(x_j)\), \(C_n\) the native carry given by \(C_0=0,\ C_{n+1}=3C_n+P_n\). The complete marked history satisfies
\[
P_n x_n=3^n x+C_n,\quad Q_n=P_n/4^n,\quad X_n=Q_n x_n,
\quad X_{n+1}=\tfrac34X_n+\tfrac14 Q_n.
\]
This is exactly IG's chronological Gamma selector and causal convolution, not a new iid model. Preserve \((x,w,P_n,C_n,Q_n,X_n,\tau)\) with \(\tau=\inf\{j:x_j=1\}\); the map from the mark back to seed is exact. Once \(\tau\) is finite, all subsequent \(a=2\) and both \(X,Q\) freeze. Else \(x_n\ge5\) for \(n\ge1\), since all outputs are odd and not divisible by 3. Then \(X_{n+1}/X_n=3/4+1/(4x_n)\le4/5\). The exception \(x_0=3\) has ratio \(5/6\); all \(X_n\) are nonincreasing.

Use the full-support probability \(\mu(2k+1)=2^{-k-1}\), \(k\ge0\). For \(\alpha\in(0,1]\), \(Z_n=X_n^\alpha\), \(q=3/4\), set
\[
b_n=(qX_n+Q_n/4)^\alpha-q^\alpha X_n^\alpha,\qquad
Z_{n+1}=q^\alpha Z_n+b_n,\quad 0\le b_n\le (Q_n/4)^\alpha.
\]
The bound is subadditivity of positive powers. Thus
\(Z_n=(q^\alpha)^n Z_0+\sum_{j<n}(q^\alpha)^{n-1-j}b_j\),
the order-one causal Gamma of CC/IG with rank-dependent radix \(q^\alpha\). This real forcing is a deterministic function of exact rational marks. Fractional **moment** order is not Gamma semigroup order; even when fractional rank observations are irrational, no integer carry is rounded.

For active energy \(A_\alpha(n)=\sum_{\tau>n}\mu Z_n\), the literal signed balance is
\[
A_\alpha(n+1)=q^\alpha A_\alpha(n)
+\sum_{\tau>n+1}\mu b_n-q^\alpha\sum_{\tau=n+1}\mu Z_n.
\]
The released term is an archived sink, not destroyed information. For \(n\ge1\),
\(A_\alpha(n+1)\le(4/5)^\alpha A_\alpha(n)\).
Dominated convergence gives \(\sum\mu X_n^\alpha\to
\sum_{\tau<\infty}\mu Q_\tau^\alpha\); each never-hitting atom contributes zero normalized energy. This last fact is precisely why normalized dissipation alone cannot decide Collatz. An all-atom fixed-point criterion must use unweighted residuals or survival.

### GA-02. Selected inverse-precision bridge: an explicit sufficient target

Set \(E_p(n)=\sum\mu |x_n-1|^p\) and \(C_s(n)=\sum_{\tau>n}\mu Q_n^{-s}\).
For \(0<p<r\le1\), \(s=pr/(r-p)\), since \(0\le x_n-1\le X_n/Q_n\), Hölder yields
\[
 E_p(n)\le A_r(n)^{p/r}C_s(n)^{p/s}.
\]
Consequently \(\limsup C_s(n)^{1/(sn)}<5/4\) implies \(E_p(n)\to0\). Since any never-hitting atom has residual at least 2 and positive mass, this would prove Collatz. Conversely, one nonhitting atom forces \(\liminf C_s(n)^{1/(sn)}\ge5/4\) from \(Q_n=X_n/x_n\).

Here is a distinction from Haar. The reference binary word law on \(a\ge1\) is \(2^{-a}\) (odd 2-adic cylinder mass \(2^{-\sum a}\)); \(\kappa_s=4^s/(2^{1+s}-1)\) is its exact inverse-precision moment. Define the tilted law \(\nu_s(a)=(2^{1+s}-1)2^{-(1+s)a}\) and density \(h_n(w)=\mu(\mathrm{cyl}(w)\cap\{\tau>n\})/2^{-A(w)}\). Then, by nonnegative sums,
\[
 C_s(n)=\kappa_s^n\,\mathbb E_{\nu_s^{\otimes n}} h_n.
\]
This is an exact selected-history difference, not an independence claim. Example \(r=1,p=1/3,s=1/2\) gives \(\kappa_s^{1/s}=4/(2^{3/2}-1)^2\approx1.1965<1.25\); bounding the tilted likelihood growth rate by anything strictly below \((5/4)^s/\kappa_s\) suffices. Doing so for all times on the actual atomic law is OPEN. Finite observation cannot discharge it.

For the uniform odd shell \([2^{m-1},2^m)\), \(m\ge2\), size \(2^{m-2}\), each word of \(A\le L=m-2\) has its exact Haar frequency (cylinder modulus \(2^{A+1}\)); the complement has mass \(t=\Pr_{\rm Haar}(A>L)\). On that complement \(Q_n^{-s}\le B=\min(2^{sn},2^{s(2n-m+1)})\). Both complement expectations lie in \([0,Bt]\), yielding \(|\mathbb E_{\rm shell}Q_n^{-s}-\kappa_s^n|\le Bt\). The shell comparison is un-killed; it does not control selected low shells at long times. Killing is handled only by the actual likelihood formula.

### GA-03. Set sheets and rank greater than one

Finite subsets \(S\subset\mathbb N_0\) encode integers by \(\sum_{j\in S}2^j\). The whole powerset is a binary-coordinate model of \(\mathbb Z_2\), not a real numerical summation nor a statement that an arbitrary powerset dissipates. For positive increments \(h_i\) divisible by the cylinder modulus \(2^{A+1}\), the signed mixed cube
\(\sigma=\sum_{J\subseteq[1,k]}(-1)^{k-|J|}\delta_{x+\sum_{i\in J}h_i}\)
lies in a shared legal affine sheet \(F_w(t)=M_w t+c_w\), \(M_w=3^{|w|}/2^A\). Its moments of degrees \(j<k\) vanish, and its \(k\)-th moment is \(k!\prod h_i\), by iterated finite differences. After transport the top moment is multiplied by \(M_w^k\). This retains the signed excess data: coincident scalar encodings alone do not identify marked cubes. Distinct same-word atoms differ by multiples of \(2^{A+1}\) initially and nonzero multiples of \(2\cdot3^{|w|}\) finally. A distinct fixed pair cannot share an infinite word.

For the Haar reference single-step \(M=3/2^a\), \(\mathbb E M^\alpha=3^\alpha/(2^{\alpha+1}-1)\), strictly below one for \(0<\alpha<1\), equal at one, greater above one by strict log convexity and the two endpoints. In the vacuum coordinate \(u=x-1\), \(u'=Mu+\eta,\ \eta=(4/3)M-1\). In particular \(\mathbb E[(u')^2]=9u^2/7+10u/7+13/21\). This follows from \(\mathbb E M=1,\ \mathbb E M^2=9/7\). The lower-degree terms represent affine vacuum insertion, even before any conditioning. The raw top rank grows; adding ranks is not automatic dissipation.

Uniform contraction is impossible even on the actual integer carrier. The killed deterministic transfer on signed measures with norm \(\sum_{x>1}|\sigma(x)|(x-1)^\alpha\), projected at 1, has spectral radius \((3/2)^\alpha\). Indeed surviving columns have ratio bounded by \( ((3/2)^n(x+1)/(x-1))^\alpha\le (2(3/2)^n)^\alpha\) for \(x\ge3\); for \(x=2^{n+1}-1\) the first \(n\) depths equal 1 and the endpoint is \(2\cdot3^n-1\), attaining the asymptotic lower rate. In unweighted \(\ell^1\) the norm of every power is 1. These are finite runway obstructions, compatible with every atom eventually hitting 1.

### GA-04. Fractional spectral Talisman and complete aperture

Use the authentic CC Talisman rows \(R_N,D_N\) (signed four lanes, chronological radix-16 recurrence and cumulative reduced denominator LCM). For any odd divisor \(d\mid D_N\), its paired report of integer residual \(e=x_n-1\) is exactly \(e/d\bmod1\). Retain the base report and literal binary residue \(e\bmod 2^b\) separately; the native adelic turn kills some dyadic information, so an even harmonic report alone is not a dyadic readout. CRT yields \(e\bmod M\) for \(M=2^b d\).

**Cofinality, with finite admission bound.** For any odd prime power \(p^k\le R\), if \(p\ge5\) select the positive row \(j\le p^{k+v_p(30)}\le5R\) satisfying \(8j-4=0\bmod p^{k+v_p(30)}\). The three other denominators differ by 3, 1, 2, hence only the lane \(-30/(8j-4)\) has negative valuation and it forces \(p^k\mid D_j\). For \(p=3\) isolate \(-15/(8j-3)\) at a row \(j\le3^{k+1}\le3R\); the other offsets are 4, 1, 1. Thus the odd part of \(\operatorname{lcm}(1,\ldots,\lfloor R\rfloor)\) divides \(D_{\lceil5R\rceil}\). We need not claim this is the earliest admission. Paired masks depend on the actual retained residual; not an independent hidden-state oracle.

For \(M\ge2\), put \(\delta_M(e)=\min_{k\in\mathbb Z}|e-kM|\).
On \(\mathbb Z/M\), with \(A=\{0,\ldots,\lfloor M/2\rfloor-1\}\),
\(\delta_M(x-y)=|(A+x)\triangle(A+y)|/2\), half the squared distance of binary arc indicator vectors. Indeed the overlap loss is exactly the smaller circular displacement. Hence \(\delta_M\) is conditionally negative definite. For \(0<\alpha<1\), integration by parts gives
\[
 \delta_M^\alpha=\frac{\alpha}{\Gamma(1-\alpha)}
       \int_0^\infty(1-e^{-t\delta_M})t^{-1-\alpha}\,dt.
\]
For \(t>0\), the kernel \(e^{-t\delta_M}\) on arc vectors is strictly positive definite: the full binary-cube matrix is the tensor power of the positive definite two-by-two kernel with diagonal 1 and off-diagonal \(e^{-t/2}\), and the distinct arcs give a principal submatrix. On finite cyclic groups this gives positive eigenvalues at every Fourier mode. Therefore, taking normalized Fourier coefficients of \(k(e)=\delta_M(e)^\alpha\), \(w_h=-\widehat k(h)>0\) for \(h\ne0\), and
\[
 \delta_M(e)^\alpha=\sum_{h=1}^{M-1}w_h(1-\cos(2\pi he/M)).
\]
The equality uses \(k(0)=0\) and evenness. At \(\alpha=1\) weights are nonnegative but may vanish. This supplies a genuine fractional Gamma integral of authentic cyclic Talisman modes and a faithful finite energy; not a postulated Talisman Hamiltonian equality.

Whenever \(M\mid M'\), \(\delta_M\le\delta_{M'}\le|e|\), and \(\delta_M(e)=|e|\) once \(M>2|e|\). Monotone convergence along unbounded nested apertures recovers exactly \(E_\alpha(n)\) at each fixed time. For simultaneous moving time/aperture, \(x_n+1\le(3/2)^n(x+1)\). On the first \(n\) atoms choose \(M_n>4n(3/2)^n\); for example \(2^{2n+4}\) times the cumulative odd Talisman denominator. They are observed exactly. Remaining tail contributes at most
\[
 \sum_{k\ge n}2^{-k-1}|T^n(2k+1)-1|^\alpha
 \le 2(n+2)(3/4)^n,\qquad 0<\alpha\le1,\quad n\ge1,
\]
using \(t^\alpha\le t\) for \(t\ge1\) and summing the geometric tail. Thus the full atomic energy differs from its finite spectral measurement by an exponentially vanishing amount, regardless of Collatz. All atom labels and exact carry are retained outside the scalar measurement. This is an observation theorem, NOT temporal dissipation of raw integer energy.

Every fixed modulus \(M>2\) fails as a universal Lyapunov function: write \(M=2^b d\), \(d\) odd. If \(b\ge3\), choose \(x=1+M\) and \(a=2\); residual goes from \(M\) to \(3M/4\). If \(b=2\), choose \(x=1+2M\), \(a=2\); residual \(3M/2\). If \(b\le1\), then \(d>1\), choose \(x=1+2d\), \(a=1\); output residual \(3d+1\) is not divisible by \(d\). All start at zero observed cyclic energy and exit to positive. A fixed aperture must not replace the infinite carrier.

### GA-05. RH, prime weight and the surviving selected correlation

See [PRIMES.md](PRIMES.md) for exact prime-power visibility, fractional Euler weights, and two prime-distribution applications of the externally certified RH. No RH assumption is needed for GA-01–04. The remaining target is selected-orbit (not unconditional prime-counting) control. See [CLAIMS.md](CLAIMS.md) and [VALIDATION.md](VALIDATION.md).
