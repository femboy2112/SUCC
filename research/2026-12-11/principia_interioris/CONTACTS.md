# IT-02–04 — The contact logarithm, finite interaction and smoothing

Use b=16, atomic probability mu=sum_i w_i delta_xi with distinct grouped sites on an odd common denominator q. Let E_b average translates by j/b and sigma_p=(I-E_b)mu. E_b removes no frequencies divisible by b and kills the other frequencies; I-E_b is the primitive projection. Since gcd(b,q)=1, x_i+j/b are all distinct. sigma_p has w_i(1-1/b) at x_i, -w_i/b at the other b-1 translates. Total mass zero. Let F_p be its mean-zero primitive, F_p'=sigma_p as distributions (not an antiderivative of mu itself). By GE-01 and AN-43, the rotated Green vector is sqrt(2) F_p. Put d=sum_i w_i² and D=(1-1/b)d. The sum of squared jumps is exactly D. For 0<h<=minimum gap h_* among translated sites, disjoint crossing intervals give

    ||F_p(.+h)-F_p||²=h D.

Proof: outside the disjoint intervals of length h preceding each jump, the increment is zero; inside it is that jump. With negative h use |h|. On the bq grid h_*> =1/(bq). Hence integral_epsilon^h_* ||increment||²/h² dh=D log(h_*/epsilon) exactly. This is a real-space critical contact law, not thermodynamic heat.

To relate to the Fourier moment, for every L² field F on T, by Parseval and nonnegative integration,

    int_0^1 ||F(.+h)-F||²/sin²(pi h) dh = 4 sum_(k in Z) |k| |Fhat(k)|²,

allowing infinity, since int_0^1 sin²(pi k h)/sin²(pi h) dh=|k| by finite geometric-series orthogonality. For F_p, Fhat(k)=sigma_hat(k)/(2pi i k), k!=0. This is a direct periodic H^(1/2) energy formula. More generally the Fourier weights |k|^(2s) of F_p converge for s<1/2 by boundedness of muhat and diverge for s>=1/2, since the nonzero grouped atomic power has positive mean on primitive modes (see below). The exact logarithm is the critical-order phenomenon. No number of finite support sites by itself cuts off the continuum modes; they are determined by the sites and weights if these are given exactly. In particular the primitive charge has zero IT-01 interior Dirichlet remainder when the mesh contains all translated sites, although its half-derivative diverges. This falsifies identifying the whole divergence with independent unresolved interior variables.

## IT-03. Exact contact subtraction and the finite off-diagonal term

For real t not congruent to zero or a nonzero j/b modulo one, put

    L_b(t)=-log(2 |sin(pi t)|)+(1/b)log(2 |sin(pi b t)|).
    S_L=sum_(1<=k<=L,b not|k) |muhat(k)|²/k.
    D_L=sum_(1<=k<=L,b not|k) 1/k = H_L-(1/b)H_floor(L/b).

Then

    S_L-d D_L -> R_b(mu)=sum_(i!=j) w_i w_j L_b(x_i-x_j).

Derive from expanding power into the diagonal d and conjugate pairs, and summing Re sum e(kt)/k = -log|1-e(t)| by the power series -log(1-z) and Abel's theorem (or Dirichlet convergence). Subtract b-multiples by dividing their harmonic weights by b. The arguments are nonsingular because q is odd and distinct sites. D_L=(1-1/b)log L+(1-1/b)EulerGamma+(log b)/b+o(1). The exact diagonal subtraction removes also the scheme-specific constant rather than silently treating it as physical charge.

Uniform finite-q error for probabilities:

    |S_L-d D_L-R_b| <= q/L, L>=1.

Indeed geometric sums of e(kt) have modulus <=1/|sin pi t|; summation by parts bounds the tail by 1/((L+1)|sin pi t|). The multiples tail gives 1/[b(floor(L/b)+1)|sin(pi b t)|]. Each denominator sine has magnitude >=2/q on distinct odd residues (sin(pi a/q)>=2 min(a,q-a)/q). Add the two errors and use sum_(i!=j) w_i w_j<=1. The bound is paid at the actual conductor; it is not uniform at fixed L as q grows.

For Abel regulator eps>0 let S(eps) weight the same k terms by exp(-eps k). The exact diagonal is

    D(eps)=-log(1-exp(-eps))+(1/b)log(1-exp(-b eps)).

After subtraction the limit is the same R_b. To see a controlled error, use

    log|1-exp(-eps+2pi i t)|
      = log(2|sin(pi t)|)-eps/2
          +(1/2)log(1+sinh²(eps/2)/sin²(pi t)).

The linear eps terms cancel in the primitive difference. Using log(1+x)<=x and the sine bound gives

    |S(eps)-d D(eps)-R_b| <= q²/8 [sinh²(eps/2)+sinh²(b eps/2)/b].

D(eps)=(1-1/b)log(1/eps)+(log b)/b+o(1). The hard and Abel schemes give the same off-diagonal term with their respective exact diagonal removed. They do not define the same unsubtracted finite part. All statements concern arithmetic spectral moments, not a QFT renormalization of stress.

Negative control: for mu uniform on an odd q-grid, d=1/q and R_b=-(1-1/b)(log q)/q<0 when q>1. Proof: multiplication by b permutes nonzero residues and product_(j=1..q-1) 2sin(pi j/q)=q (evaluate (z^q-1)/(z-1) at one). Its primitive Green energy is (1-b^-2)/(6q²)>0 and tends to zero. Hence subtraction does NOT produce a positive operator expectation or a physical Berry charge that can simply replace <P>. The normalized unsmoothed first moment still diverges at each fixed q; its log coefficient is proportional to q. The two limits q->infty and cutoff->infty do not commute without a joint scaling law. This is not evidence of a source instability or normality.

## IT-04. Positive smoothing and sharp thresholds

Let J_p(mu)=sum_(k!=0,b not|k)|muhat(k)|²/(2pi²k²), the original primitive Green observable, equivalent up to fixed constants to canonical tent p_B (GE-02). For s>=0 define positive chiral coefficients

    c_k^(s)=muhat(k)/(sqrt(2) pi k^(1+s)), k>0 primitive.

No normalization by the small selected defect. For every probability the l² norm is bounded by 1/12. For a fixed finite odd atomic cloud, positive mean primitive power follows from the finite geometric sums (IN-07): sum_(k<=L,b not|k)|muhat(k)|²=(1-1/b)d L+O_mu(1). Partial summation gives the sharp thresholds for finite first and second mode-index moments: first iff s>0, second iff s>1/2, with logarithmic critical divergences. For every fixed s>=0 the vanishing norm of c^(s) along any probability family is equivalent to J_p->0: upper bound by J_p/2, converse split at any fixed L, finite low modes controlled by c^(s), tail of J_p <=1/(pi² L). The same reasoning applies to positive weights on every primitive mode with uniformly summable upper bound and fixed nonzero low-mode gains. Thus a fixed smoothing may preserve the *zero-limit criterion*, without preserving the magnitude of the signal at each aperture.

For finite hard truncation at L, J_p tail <=1/(pi² L), uniformly for every probability. L_B->infty suffices for asymptotic *absolute* accuracy; no uniform control of the raw first moment or exact-grid phase reconstruction follows. The next construction deliberately chooses s=1 to retain the full primitive criterion in its second moments rather than normalize a singular Green ray.