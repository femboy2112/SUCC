# Actual rail transport, protected output modes, and source interaction frames

## Sources and scope

This is an additive paper derivation from #822 (`b176eb20da6843a4adcc360862988fed712c1a60`, bounded current and
source decoder), #821 (`bf9ab2675a7b0e3288a117328b7de50430cb2634`,
`principia_talismanis/README.md`, TL-01–07), and #820
(`3e936ce6e62020e7f18807d886cbf4ac4a0def4a`,
`principia_interferentiae/CHARTS.md`, CH-1). The earlier source-native path
integral and Fourier birth vertex are in `principia_causalis/CAUSAL_PATHS.md`,
CA-05/06. They already supply exact finite oscillatory path sums. No physical
quantization, independent rail probability, or new normality proof is asserted.

The results below identify which modes a declared observational decoherence
can remove while preserving the original source, and which it necessarily
retains. Chronological cancellation is kept distinct from averaging alternate
representations of one already selected state.

## RT-1. Exact source Koopman cocycle is unitary

Use the actual additive carrier of TL-02,

    S=(R x Zhat)/{(m,m):m in Z},
    iota(r)=[r,(r at 2,0 at every odd prime)],  r in Z_(2).

The source g(n) has odd reduced denominator, so this embedding is defined.
For q=a/d in Q, chi_q=exp(2pi i a p_d) is the specified rational character.
Define F_n(x)=16x+iota(g(n)) and U_n f=f composed with F_n.

Both multiplication by 16 and translation are Haar-preserving automorphisms
of S. Consequently U_n is unitary on L2(S,Haar), and

    U_n chi_q = chi_q(iota(g(n))) chi_(16q).

The complete profinite compensation in the coefficient is retained. For
nonintegral q it must not be replaced indiscriminately by exp(2pi i q g(n)).
For m<=n put k=n-m+1 and G_(m:n)=sum_(j=m)^n 16^(n-j)g(j). Exact composition
is

    F_(m:n)(x)=16^k x+iota(G_(m:n)),
    U_(m:n)chi_q=chi_q(iota(G_(m:n)))chi_(16^k q).

Each terminal character has one backward transported charge label and a known
unit-modulus source phase. Products of these factors are the interaction
weights of the inherited deterministic source path integral. Merely composing
more actual source arrows produces no Hilbert-space norm loss.

This is a statement about the full carrier and its Haar Hilbert space, not a
claim that the chosen initial point samples Haar. The zero source selector is
one point; unitary transport preserves that distinction.

## RT-2. Two exact interaction frames, and where the source goes

The prefix frame C_n(x)=x-iota(R_n) is available from the finite original source.
It satisfies

    C_n F_n C_(n-1)^(-1)(x)=16x.

For the actual zero seed, C_n(iota(R_n))=0. Nevertheless the original observable
in this frame is

    chi_q(C_n^(-1)x)=chi_q(iota(R_n))chi_q(x).

The source has moved into the time-dependent readout. Dropping this factor
would replace the original problem by a constant zero observation.

A different frame preserves the usual real completed phase. Let

    T_n=16^n beta-R_n,  beta=15pi/16,
    Theta_n=[T_n,0],  Y_n=X_n+Theta_n,
    X_n=16^n X+iota(R_n).

The tail identity T_(n+1)=16T_n-g(n+1) gives exactly

    Y_(n+1)=16Y_n+eta_(n+1),
    eta_j=[0,(g(j) at 2,0 at odd primes)].

Thus eta_j belongs to the native blind binary fiber H2 of TL-04. The real
forcing disappears in this frame while the original binary source innovation
remains. The exact formula is

    Y_n=16^n(X+[beta,0])+[0,(R_n at 2,0 at odd primes)].

On the real circle p_1(Y_n)=16^n p_1(X+[beta,0]), but this does not delete the
selected initial phase. The tail frame needs beta/T_n as mathematical objects;
finite rational leaders provide the already proved enclosures. It is not a
free finite-computation evaluation of infinitely many future source terms.

## RT-3. Native binary blindness and the exact transport commutator

Let

    H2={[0,(a at 2,0 at odd primes)]:a in Z2}.

It lies in ker p_1 and 16H2 is a subgroup of H2. Therefore any two initial
states differing by H2 have exactly the same entire future real-circle output
under the same source forcing. This is a well-defined forward factor:

    p_1 F_(m:n)(x)=16^k p_1(x)+G_(m:n) mod1.

Repairing the hidden binary fiber is necessary for full carrier reconstruction,
but does not, by itself, alter these future real output statistics.

Let P_odd be Haar averaging over H2, equivalently the projection retaining
characters whose reduced denominator is odd. For a rational q let a(q) be the
exponent of 2 in its reduced denominator, with a(0)=0. Then

    (P_odd U_(m:n)-U_(m:n)P_odd)chi_q
      = chi_q(iota(G_(m:n)))chi_(16^k q),  if 1<=a(q)<=4k,
      = 0,                                     otherwise.

**Proof.** The two indicator multipliers are respectively
1_(a(q)<=4k) and 1_(a(q)=0); multiplication by 16^k removes exactly 4k binary
denominator bits. The source phase is common to both terms. QED.

This is an exact partial isometry. In particular, for f in L2(S,Haar),

    ||(P_odd U_(m:n)-U_(m:n)P_odd)f||_2^2
       =sum_(q:1<=a(q)<=4k) |fhat(q)|^2.

Its operator norm is one for every k>=1. The real output characters q in Z
are protected: they lie outside this commutator strip. The noncommutation
measures a moving observation boundary, not selected real-phase decay.

Backward real observations can distinguish H2. For h_a=[0,(a,0_odd)],

    p_1(16^(-k)h_a)=-[a]_(16^k)/16^k mod1.

This is p_(16^k)(h_a) by character transport. Hence k inverse source steps
can require 4k hidden binary bits, with the original forcing offsets subtracted.
This is why forward factor sufficiency and complete reversible knowledge are
different obligations. The natural-extension history register gives the corresponding
explicit digit-history implementation.

## RT-4. Adding genuine prime rails is balanced after completion

At a fixed terminal N, write R_N=A/q. Let H be a unitary divisor of q,
E=q/H, so gcd(H,E)=1. Put

    c_H=[A E^(-1)]_H,  u_H=[A H^(-1)]_E,
    R_N=z_H+c_H/H+u_H/E.

The selected chart is

    X_H(t)=[c_H16^(-t)]_H/H,
    F_H(t)=[z_H+c_H H^(-1)]_(16^t)/16^t.

Its exactly completed complement is

    F_H^sharp(t)=F_H(t)+(u_H/E+T_N)16^(-t) mod1.

Then, without error,

    X_H(t)+F_H^sharp(t)=y_(N-t) mod1.

If H'=Hp appends a full prime-primary factor coprime to H, define
eta_p(t)=X_(H')(t)-X_H(t). For a depth-one old prime this is exactly
[c_p16^(-t)]_p/p modulo one. The chart transition is

    X_(H')=X_H+eta_p,
    F_(H')^sharp=F_H^sharp-eta_p.

All signs and actual numerators are retained. The source output is invariant.
An entire cube of prime-chart choices is a family of balanced redistributions;
closed chart loops have zero total phase discrepancy. Using uncompleted binary
F instead leaves the explicit difference of omitted fractions times16^(-t),
which the inherited tail estimates pay. It is not unexplained source curvature.

## RT-5. Protected diagonal theorem for any source-preserving rail dephasing

For a probability nu on the circle define the balanced channel

    G_nu f(x,z)=integral f(x+eta,z-eta) dnu(eta).

For the joint Fourier character e(ux+vz), its eigenvalue is

    integral e((u-v)eta)dnu(eta).

Every diagonal character u=v=h therefore has eigenvalue EXACTLY one. If nu is
Haar, all off-diagonal characters vanish and the retained algebra is precisely
functions of x+z. The marginals become Haar on every fixed-sum fiber, but the
entire output law is unchanged. Any repeated sequence of such channels fixes
all diagonal modes, regardless of how completely each individual rail mixes.

More generally, let S_out be the output map of any state space, and let K be a
Markov kernel supported on the fiber S_out(x')=S_out(x) at every input x. Then
K(f composed with S_out)=f composed with S_out for every bounded f. In
particular the output pushforward of every initial law, every actual signed
output character and its Bernoulli Green energy are preserved. This elementary
factor identity does not require a probability law on pi; apply it to any finite
empirical actual-source measure.

At finite bins the same statement uses the authenticated carry:
Z=(U+V+C) mod M. A balanced transformation U->U+a,V->V-a preserves Z when the
carry/residual phase is retained. Dropping C changes the observable. Independently
averaging the two rails can destroy Z, but that channel no longer preserves the
chosen source output.

This is a precise obstruction to obtaining normality merely by repeated
source-preserving re-encodings of its rails. It is not an impossibility theorem
for a chronological arithmetic cancellation estimate.

## RT-6. Quantitative source-fidelity cost of apparent contraction

Suppose an original phase X and a transformed phase X' are coupled with
E||X-X'||_T<=epsilon. For any integer h,

    |E e(hX)-E e(hX')|<=2pi |h|epsilon.

For the Bernoulli Green energy J(mu)=E B2({X-Y}) with independent paired copies,
the 1-Lipschitz kernel gives

    |J(Law X)-J(Law X')|<=2epsilon.

Thus, at a FIXED nonzero harmonic h, a claimed character loss eta must pay
epsilon>=eta/(2pi|h|). A Green-energy loss eta must pay epsilon>=eta/2.
An order-one loss at fixed h therefore requires an order-one phase-transport change unless actual chronological cancellation has
already been proved. Balanced chart changes have epsilon=0 after completion.
Their observational decoherence cannot erase the normality-bearing diagonal.
These inequalities provide a discriminating calibration for any proposed
path-integral reduction, not an assumption that the source is close to Haar.

## What remains arithmetic

The current-conditioned theorem in CURRENT_CHART.md proves a complementary
positive result: in almost every admissible genuine prime chart, accurate
actual current records make the rails conditionally almost maximally coupled.
The records barely disclose either rail separately; they disclose the selected
sum. Normality would require the decoded sums to cancel across their actual
chronological record values. None of the vertical fiber channels above controls
that horizontal source frequency law.
