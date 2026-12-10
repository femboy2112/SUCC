# IC-08 — Strict adaptive advantage after contextual interference

## Theorem: exact contingent acquisition for coherent targets (DISCLOSED)

Fix X=Z/M, a finite coherent amplitude A as IC-02, evidence coset K=(a mod L), and a finite menu of noiseless character queries k_i at fixed nonnegative costs c_i. No prior distribution. All queries remain available. Goal is to output the exact value of A for every state consistent with evidence, not to recover every underlying character. IC-03 gives an exact stopping rule: the restricted nonzero-frequency coefficients must vanish.

For query k, put J=lcm(L,M/gcd(M,k)). Each exact outcome refines the coset to one of a+jL mod J, 0<=j<J/L. All occur among possible states and the observed character value determines which one; this follows from the intersection of the two cyclic congruences. For a worst-case deterministic exact policy:

    V(a,L)=0 if IC-03 decodes;
    otherwise V(a,L)=min_(i:J_i>L) [c_i+max_(0<=j<J_i/L) V(a+jL,J_i)].

Empty minimum is infinity. Proof: every informative transition strictly increases the divisor L, so induction from the finest cosets proves this dynamic programming identity. A query that cannot refine the coset has deterministic known output and can be discarded at nonnegative cost. The value can depend on a, unlike CD-05's fixed-character target. A fixed (nonadaptive) subset of observations yields residue modulus J=lcm of their required register sizes; it succeeds for all inputs iff the global translation quotient L_min divides J. Indeed the fixed bank leaves full cosets of J, and A constant on every such coset is exactly translation invariance under J. Costs are a declared model and exclude implementation overhead unless explicitly included. No arbitrary optimal experiment grammar or physical inference oracle is claimed.

## Strict and unbounded adaptive advantage (DISCLOSED family)

Let s>=2 and a_0,...,a_(s-1)>1 be pairwise coprime positive integers, each coprime to s. M=s product_i a_i. Define the constructed coherent target

    A(x)=sum_(i=0)^(s-1) 1_(x=i mod s) chi_(M/a_i)(x)
        =(1/s) sum_(i,j=0)^(s-1) e(-ij/s) chi_(M/a_i+j M/s)(x).

This is an exact character diagram sum, not an assumption of a native state distribution. The indicator formula is the finite geometric-series identity. For each branch, its Fourier charges are distinct; for distinct branches i,i', compare charges modulo a_i: the i charge is invertible, the i' charge is zero. Hence no global cancellations. Gcd of M and all charges is one: modulo each prime dividing some a_i the corresponding branch is invertible; primes dividing s cannot divide all charges in a branch because their difference M/s is coprime to s. Therefore L_min=M.

Declare available observations precisely x mod s, x mod a_i for each i (the corresponding fundamental characters), each cost one. Fixed acquisition must take all s+1 queries by CRT and the global quotient. Adaptive acquisition first observes selector i=x mod s; on this coset all other branches vanish by exact interference, then observes x mod a_i and decodes A. Worst-case cost two. No single query is sufficient uniformly, by the global translation quotient. Consequently optimal worst-case costs are s+1 versus 2, and their ratio is unbounded as s grows. The proof depends on the specified menu: a cheap full-register query would alter the result. This does not contradict CD-05: its target is a bank of individual characters, while here the target is a coherent aggregate whose necessary information depends on the acquired outcome. The observer's **policy** can compress, even when the global translation-equivariant representation cannot.

The code checks this theorem for s=2,3 against an explicit candidate-set minimax recurrence (no coset/support reasoning), all 30 and 210 input states, plus varied non-selector diagrams and unequal costs. It checks removed query failures. Native B=8,...,256 packet conductors are multiples of 30; pull the s=2 comparison target back along x mod 30, then the same adaptive cost gap holds while actual branch selection depends on the native packet. This is a constructed readout on the authenticated terminal chart, not evidence the natural echo statistic has an adaptive selector decomposition. Use this to motivate a real goal-bank search, not to claim normality.
