# IN-04–06 — Source-local resolvent, escape, and the common clock ket

## IN-04. Exact killed occupation trichotomy (PROVED LOCAL)

Let X be a countable discrete state space with a deterministic map and absorbing target, killed on first arrival at that target. Work on ell¹(X) with K the substochastic coefficient pushforward of a surviving step (target not in X); ||K||<=1. For initial basis point e_x in X define

    v_r(x)=(1−r)(I−rK)^{-1} e_x=(1−r) sum_{n>=0} r^n K^n e_x, 0<r<1.

Neumann series converges absolutely. Let τ be the first arrival time, infinity for no hit. Pairing with the constant effect gives

    ||v_r(x)||_1=<1,v_r(x)>=1−r^τ  if τ finite, and 1 otherwise.

This is SP-04 in the state rather than effect picture. The following stronger classification depends on which topology of occupation is measured.

1. If τ finite then ||v_r||_1→0, by the formula.
2. If the path never hits but eventually enters a cycle of length l, starting after t steps, then each cycle point has weight (1−r)r^{t+i}/(1−r^l)→1/l, i=0,...,l−1, and all transient mass tends to zero. Thus v_r converges in ell¹ to the uniform cycle measure.
3. If the path never hits and never repeats, each coordinate appears at most once, so v_r(y)→0 for every y while ||v_r||_1=1. For any f∈c_0(X), the tail outside a finite set has arbitrarily small sup norm, hence <f,v_r>→0. There is no ell¹ norm limit (a norm limit would have all coordinates zero). Thus a true escape is weak-* loss of mass at infinity in ell¹=c_0*, not convergence in the full ell∞-effect pairing: the effect 1 detects retained mass. If the path repeats, determinism makes it eventually periodic, so the cases exhaust all possibilities.

It follows that the bounded family A_r=(1−r)(I−rK)^{-1} has an ell¹ strong operator limit as r↑1 iff every nonhitting orbit is eventually periodic: necessity by case 3, sufficiency by convergence on basis and density of finite-support sequences, with ||A_r||<=1. Its strong limit is zero iff all initial states hit the target. Its pointwise weak-* limit on each basis is zero for both termination and escape, so weak-* convergence alone cannot certify termination. The complementary constant-effect measurement is essential. These are exact topology distinctions, not a new exclusion of Collatz counterexamples.

On the literal shortened positive Collatz graph, kill at 1. Since 2^k reaches 1 after exactly k steps, ||A_r||_{ell¹→ell¹}=1 for EVERY 0<r<1 and ||(I−rK)^{-1}||=1/(1−r). Indeed sup_k(1−r^k)=1, and the Neumann bound is matching. This actual arithmetic example is unconditional, unlike a conjecture about its ultimate behavior. In particular no uniform operator-norm decay of A_r is possible even if the Collatz conjecture is true. If a strong limit exists at all, operator norm convergence to it still fails on the terminating power-of-two seeds. The spectral radius of K is one (||K^n||=1 for every n). Distinguish this directed transfer resolvent from #883/#884's weighted graph Laplacian Green operators. Neither poles nor nonvanishing global norms alone certify a selected source's escape.

## IN-05. Uniform halting-rate obstruction (PROVED LOCAL / classical undecidability)

For a compiled IN-01/02 program, kill at HALT. Fix the error target 1/2. Suppose a total computable procedure on (program,input) returned a rational r∈(0,1) such that for every terminating input, ||v_r||_1<=1/2. Then r^τ>=1/2 for those inputs. By repeated exact rational multiplication compute the first n with r^n<1/2. Every terminating case must halt before n. Simulate n steps and decide whether it halts, contradicting the undecidability of the included two-counter family. The procedure is assumed total on all inputs; a partial algorithm that works only by observing eventual halt does not contradict this result. Nor does this rule out a bound specialized to Collatz or BBP. It excludes a universal computable Gandalf that gives a certified sufficient Abel aperture for all terminating programmable instructions. This strengthens the SP-03 qualitative halting firewall into a quantitative uniform-rate obstruction.

## IN-06. A shared marked clock Green ket (PROVED LOCAL)

Retain the original source and actual trajectory. Let |n,x_n> denote pairwise orthogonal chronological records of one orbit, extending by a target/absorbing record after a hit, so W|n,x_n>=|n+1,x_{n+1}> is the unilateral shift on that marked clock space. With 0<r<1,

    |Ψ_r> = sqrt(1−r) sum_{n>=0} r^{n/2}|n,x_n>
          = sqrt(1−r)(I−sqrt(r)W)^{-1}|0,x_0>.

Orthogonality gives norm one. The underlying clock resolvent on the initial ket has squared norm 1/(1−r), regardless of what trajectory labels occur. For a diagonal effect F with values f(x_n,n), expectation is the Abel average (1−r)sum r^n f(x_n,n). Thus Collatz pre-hit indicator gives 1−r^τ (or 1), and the actual completed radix orbit Fourier phase e^{2πih x_n} gives its Abel Weyl coefficient. This is an exact common computational clock instrument, with different selected observables. The same clock norm does not distinguish a constant, periodic, or normal tape; a claim based only on the clock's norm is defeated by these controls. The effect bank must be calibrated on the actual labels. The formal generating variable is not physical time, and a normalized Abel clock state is a declared reference weighting, not evidence of physically preparing an infinite superposition.

Next: derive source-specific control of local surviving mass or of the nontrivial marked cycle effects, and compare with selected inverse-tree/Green estimates without losing the same seed. For arbitrary programmable systems, IN-05 identifies a real logical boundary. For the fixed Collatz arithmetic the open obligation is narrower and remains unresolved.
