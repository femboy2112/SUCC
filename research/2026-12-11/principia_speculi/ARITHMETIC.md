# SP-04–05 — Collatz and radix spectral rails in the mirror

## SP-04. Exact analytic Collatz transfer and the first-passage dual (PROVED LOCAL)

Use shortened (NOT accelerated odd-only) Collatz map T(n)=n/2 for even positive n, (3n+1)/2 for odd positive n. Let F(z)=sum_{n>=1} p_n z^n, with absolutely summable coefficients, and F_e(z)=(F(z)+F(-z))/2, F_o(z)=(F(z)-F(-z))/2. The exact state transfer is
\[
(\mathcal L_C F)(w^2)=F_e(w)+w F_o(w^3).
\]
Proof: even n contributes p_n w^n; odd n contributes p_n w^{3n+1}; both powers even, so the expression is a single-valued series in z=w² independent of square-root choice. Coefficient is precisely the sum of masses with T(n)=j. At |z|≤1 absolute convergence follows from coefficient contraction. No continuous extension of Collatz to nonintegers required. This formula is ordinary parity generating-function algebra, not a new proof of descent. Use the journal if actual path distinctions matter; a marginal mixture can merge.

Kill the process on hitting 1. X={2,3,...}, Q acts on bounded observables by (Q f)(x)=f(Tx) if Tx∈X and zero otherwise. Define r(x)=1[Tx=1]=1-Q1. For |q|<1, G(q)= (I-qQ)^(-1) is the bounded Neumann resolvent. The hitting generating function is
\[
g(q)=qG(q)r,\quad g_x(q)=
\begin{cases}
q^{\tau(x)},&\tau(x)<\infty,\\
0,&\tau(x)=\infty,
\end{cases}
\]
where τ is first hit of 1, since Q^k r(x) is exactly the indicator of first hit at k+1. This is a special deterministic form of the classical killed-chain resolvent (see e.g. https://lips.cs.princeton.edu/the-fundamental-matrix-of-a-finite-markov-chain/ for finite-state fundamental matrix; countable result follows from the displayed norm-convergent series). Pairing with initial p is the state/effect dual, and for finite n it equals the cumulative first-hit generating polynomial plus future tail.

A useful exact Abel identity:
\[
1-g(q)=(1-q)(I-qQ)^{-1}1,\qquad 0<q<1.
\]
Proof: (I-qQ)1=(1-q)1+q r. Thus the pointwise Abel limit of the right side is 0 precisely for an eventually hitting seed, and 1 for a nonhitting seed. All positive Collatz iff this limit is zero at **every** positive x>1; ordinary Collatz and shortcut arrival at 1 equivalent by the omitted even steps. A divergence/cycle witness yields the opposite limit. This is an exact analytic proof obligation, not its discharge. The positive seed law is actual deterministic, no Haar replacement.

Crucial countercontrol: on positive n with transition n→n-1 killed at 0 every seed terminates, yet τ(n)=n is unbounded, and sup_n (1-g_n(q))=1 for every q<1. Q has norm 1 at every power (states arbitrarily far from boundary), and the uniform-norm resolvent diverges as q→1, even though pointwise Abel residual vanishes. Hence global spectral pole/norm blowup does not imply nontermination. Need a source-local Abel estimate with limits ordered, not a demand for uniform spectral gap. Negative or 5x+1 cycles give further nonhitting controls for other maps. TE-06's rescue lifts are alternative marked seeds; the analytic transfer does not move an actual seed between lifts.

Focused literal first-passage histogram: all 999 seeds 2..1000 reached 1 within 200 shortened steps, max 113; exact killed mixture vs individual replay agrees. No universal inference. Next source-specific target: bound the actual local survival Abel residual, or an actual Green/escape kernel that enforces it, with the same seed retained. Existing #883/#884 spectral boundaries remain open.

## SP-05. The same shift defect on the radix spectral rail (PROVED LOCAL, classical Fourier algebra)

For integer b≥2 let T_b(x)=bx mod1 on the circle with Haar measure, and e_h(x)=exp(2π i h x). Koopman U f=f∘T_b is an isometry on L²(T) since Haar preserved; its adjoint transfer L f(x)=b^(-1)sum_{j=0}^{b-1} f((x+j)/b). Verify by change of variables on each interval or Fourier basis. Thus

    U e_h=e_{bh},
    L e_h=e_{h/b} if b divides h, else 0,
    LU=I, UL=P_{divisible frequencies},
    [L,U]=I-UL=P_{primitive frequencies}.

Each nonzero integer h is uniquely b^k r with k≥0 and b∤r (also for negative h). The closed span of e_{b^k r} is a unilateral shift rail, unitarily equivalent to the SP-01 register space by |k>↔e_{b^k r}. Constants are a separate fixed mode, with zero defect. The primitive-frequency boundary is exactly the analogue of the register zero test; algebraic link to earlier tent observable blindness and FUCC spectral projection. It supplies a shared operator basis, **not** native branching/independent writable registers or source control. Haar transfer is an integral identity for the circle, not statistics of one actual orbit of pi. The selected orbit x_n={b^n pi/16} for b=16 still requires all nonzero Weyl averages to vanish; use DFU/SO fixed-aperture audit. No substitution of Haar for selected orbit.

ANULI #889's marked finite binary tree automorphism Q_n of the shortened Collatz parity journal is another chart; its compatible limit is the 2-adic parity conjugacy, and the shift of the parity tape corresponds to iteration. For the reference space only: normalized Haar is pushed to fair-bit product, while actual positive integers are a countable Haar-null source. This is not a claim that Collatz is a universal machine or has no exceptional positive seeds. A fixed shift acting on a predetermined tape supplies no arbitrary program control. The ANULI Bell/Weyl commutative relative algebra and marginal-null interaction sectors of #887/#888 can be additional observables under an authenticated chart, not extra unrestricted computational instructions.

Next: build typed native radix/control interfaces and a certified joint transfer with source marks. For pi specifically, bound actual predecessor or Weyl discrepancy rather than deriving normality from existence of the shift rails.

