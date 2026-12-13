# DIAGONALIS addendum — the Collatz–Borwein causal horizon

Author cue: "What if every natural number corresponds to a borwein integral ... that 'breaks down' at exactly the number of collatz steps that natural number takes to reach 1?" Continuation of DG-01–11 on draft PR #900, pinned predecessor 189f53565dc5257867a23dd93122b025e7270642. No change to main, core or canonical ledger. Use shortened Collatz T on positive integers, and tau(n)=inf{j>=0:T^j(n)=1}, infinity if empty. Ordinary unshortened Collatz can be treated by retaining separate odd/even clocks, not by identifying the two stopping counts. All results conditional on the actual lawful arithmetic history, no proof of universal termination.

## DG-12 — classical Borwein support criterion (CLASSICAL)

sinc(t)=sin(t)/t, sinc(0)=1. For a finite list of nonnegative widths a_0,...,a_k, define J=(2/pi) integral_0^infinity sinc(t) prod sinc(a_j t) dt. Zero widths contribute identity. If U_j are independent uniform random variables on [-a_j,a_j] (point mass zero for zero widths), then J=P(|sum U_j|<=1). For at least one positive width the product is absolutely integrable, and Fourier inversion at zero of the density of the sum plus an independent uniform [-1,1] gives the formula. With no positive widths use the classical Dirichlet integral. Thus J=1 iff sum a_j<=1, including equality; if sum exceeds 1, an open corner of the product box has positive probability outside [-1,1]. Total probability mass remains one. Reference: D. Borwein and J. M. Borwein, Some Remarkable Properties of Sinc and Related Integrals, Ramanujan Journal 5 (2001), 73–89, Theorem 1(i), pp.75–76, https://www.carmamaths.org/resources/db90/pdfs/db90-119.00.pdf . The paper's theorem and proof were checked. No priority claim for classical ingredients.

## DG-13 — adaptive budget construction (PROVED LOCAL)

Set x_j=T^j(n), R_0=1, a_j=(1/2+3/(4x_j))*max(R_j,0), R_{j+1}=R_j-a_j. All widths nonnegative, their running sum is 1-R_{j+1}. For x_j>=2 and R_j>0, 1/8<=R_{j+1}/R_j<1/2. At the first hit x_j=1, a_j=5R_j/4 and R_{j+1}=-R_j/4. Subsequently widths vanish, so the detector freezes. The integral J_k is one exactly when k<tau(n); the first break occurs at k=tau(n). n=1 breaks at clock zero, baseline k=-1 is one. This is a causal construction, not a proof of finite tau. If no hit occurs, R_j>0 for every finite clock and R_j tends to zero: the support approaches the horizon without ever crossing it. For the adaptive widths, the infinite sinc product integral is well defined by dominated convergence: sum widths finite, and the first positive factor times sinc(t) gives an integrable majorant. Its normalized value is one iff the seed never reaches one.

The coefficient is chosen by the researcher; the same local budget works for any positive-integer-valued map with the same target. It does not discriminate Collatz from a mutant.

Exact first-hit deficit: let m=tau+1, d=R_tau/4, D=1-J_tau. Each earlier width is at least R_j/2, and R_j>=2^(tau-j)R_tau for j<=tau; last width is 5R_tau/4. Thus d<2 min a_j. The two outside corners correspond to two simplices of side-budget d in the uniform box, giving
D=2 d^m/(m! prod_{j=0}^tau 2a_j)
<= 4/(5 m! 4^m 2^(tau(tau+1)/2)).
There is no seed-uniform positive first-hit deficit for this instrument: powers of 2 have unbounded tau and the bound tends to zero. For n=3, tau=5, D=5915/203310501578013671424 (~2.91e-17). This is the normalized deficit, not an absolute integral difference. Use exact rational arithmetic, not a floating point plateau equality test. Factor order is chronological metadata; the raw product is commutative. Before the first hit, x_j=3R_j/(4a_j-2R_j), so the indexed factors recover each state even when the integral value does not distinguish them.

## DG-14 — affine terminal cut back-transport (PROVED LOCAL)

Use the existing DG-03 recurrence A_j=3^s_j, B_0=0, M_den=2^j with B_{j+1}=3^e_j B_j+e_j 2^j. The actual state is x_j=(A_j n+B_j)/2^j, with B_j>=0. For fixed cut theta=3/2, define the inverse affine boundary
V_j=(theta*2^j-B_j)/A_j.
It depends on the chronological parity word alone (and the chosen boundary), not a supplied stopping time or direct evaluation of x_j=1. Then V_j-n=(2^j/A_j)(theta-x_j). For actual positive integer x_j, V_j>n iff x_j=1. Let L_{-1}=0, L_j=max(0,V_0,...,V_j), b_j=(L_j-L_{j-1})/n. All b_j>=0, and sum through k=L_k/n. DG-12 implies the first break of the accumulating sinc product occurs at tau(n). The ordered coefficients and clock are retained marks; the record discards nonrecords and is not an injective history codec.

The inverse boundary has the stronger gap V_j<=3n/4 whenever x_j>=2: put beta=2^j/A_j, so beta*x_j=n+B_j/A_j>=n. Then V_j=n-beta*(x_j-3/2)<=n-(1-3/(2x_j))*n<=3n/4. At x_j=1, beta>=n and V_j=n+beta/2>=3n/2. Thus before hit L_j<=3n/4, and at first hit L_tau=V_tau>=3n/2. This is exact, not a statistical estimate. More generally any cut 1<theta<2 gives prehit upper theta*n/2 and terminal lower theta*n.

At a finite parity aperture k, all legal seeds in a residue cylinder use the same V_j and L_k. The exact terminal cut is n<L_k. At most one positive seed in that cylinder can have hit one by clock k: if n'>n are in the same cylinder, then x_j(n')-x_j(n)=A_j*(n'-n)/2^j>=1 for every j<=k. Hence the larger seed's states are all >=2. This sharpens the meaning of the cut; a finite parity word alone without the actual positive seed mark does not determine termination.

## DG-15 — uniform first-break witness (PROVED LOCAL)

Take squared record increments c_j=(L_j^2-L_{j-1}^2)/n^2. Before termination sum c_j<=9/16, hence J_k^(2)=1. At first hit, old support S=L_{tau-1}^2/n^2<=9/16, and new width c_tau>=9/4-S>=27/16>1+S. Therefore for every possible earlier convolution value y in [-S,S], the interval [-1-y,1-y] lies inside [-c_tau,c_tau]. Conditional probability of being inside the unit aperture after the new uniform factor is exactly 1/c_tau. Hence
J_tau^(2)=1/c_tau<=16/27.
There is a uniform normalized drop >=11/27 at first passage. At n=2 equality holds, so the constant is sharp. The n=1 convention S=0 gives J_0=4/9. Unlike the adaptive detector, the gap is independent of the clock. It is not a universal computable bound on the clock; an arbitrarily long plateau remains possible absent termination proof. One can freeze the widths after the first crossing if a bounded infinite product is desired. No need to do so to establish finite first passage.

The squared record is an explicitly chosen analytic gain, not a uniquely induced physical energy. For a general positive integer affine branch system with nonnegative additive terms and integer state values, the same back-transport construction can work with its actual branch multipliers. In particular shortened 5x+1 with cycle 13,33,83,208,104,52,26 remains on the plateau forever. The exact gain and detector therefore do not prove Collatz, pi normality or physical gravity.

## DG-16 — open discriminating target

Prove from the *actual* positive-integer Collatz branch history that every selected record L eventually crosses its seed, without assuming stopping or imposing a condition equivalent to it as a hypothesis. The current reformulation exposes an exact inverse-cut observable; it supplies no such uniform-in-seed crossing proof. In SUCC terminology: SUCC supplies forward parity chronology; FUCC transports a fixed terminal cut through the marked affine inverse; the proposed CUCC readout is a support/aperture comparison against the same seed. This respects shared carrier semantics but is not an integration of the full CNJ framework. The Fourier probability distribution is an auxiliary construction, not a physical vacuum or a source of randomness in Collatz. Mutant maps with known cycles are essential negative controls. A future useful theorem must constrain selected record growth, not just the observable's gain.

## Validation receipts

Run python borwein_probe.py and python borwein_quadratic_probe.py in this directory. Python Fraction replay actually executed: 256 actual seeds, 8,756 clocks including posthit, 31 exact simplex vs full inclusion-exclusion comparisons (m<=10), max observed tau 81, and 256 hostile 5x+1 clocks. Second rational replay: 1,024 actual seeds, 42,096 clocks, all quadratic support and first-hit inequalities passed; exact n=2 sharpness. Both use direct state iteration as a check of the affine decoder, not independent human referees. The initial larger JS BigInt run timed out before returning results; no pass claimed. No numeric oscillatory integration was used. Root/provenance/observer/ordinal/Lean and hosted CI not run or verified. No claims promoted in the canonical ledger. All work additive on existing draft.
