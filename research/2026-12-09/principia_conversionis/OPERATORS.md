# CV-01, CV-03 — The actual Gamma coupling and its opposite EPR representation

## Genuine source algebra (not a Beta replacement)

On positive integer labels let S|n>=|n+1>, V_p|n>=|pn>, p an authenticated prime. Use the finite-support core of ell^2(N_{>0}). Then V_p S=S^p V_p and V_p^* S^p=S V_p^* (the latter includes the zero nonmultiple sector, as RSFP-01). S and V_p cannot be unitarily conjugate on this space: S has one-dimensional range complement, while V_p has infinitely many absent nonmultiples. BF-01 already records this sharp obstruction. Thus the proposed rotation must be a transport of a retained operator HISTORY, not a literal identity of S and V_p or a conjugacy of their bare shifts. Full residue clock n=p(m-1)+r+1, 0<=r<p, retains all inverse branches. On a finite cutoff compress forward injections to zero if their target leaves the aperture; increasing forward words agree if both full endpoints remain inside, and otherwise both vanish in the forward braid. Reverse boundary gates require their own checks.

Put g(n)=Gamma(n+1)=n!, G=diag(g(n)). For a finite aperture define the forward Gamma lift
    A_G=G A G^(-1).
In particular S_G|n>=(n+1)|n+1>, V_p,G|n>=g(pn)/g(n)|pn> (with cutoff). The forward braid survives exactly, by common similarity. Equivalently on the infinite weighted Hilbert space with norm sum |x_n|^2/g(n)^2, G maps ordinary ell^2 unitarily onto that space; transported S,V_p are bounded isometries there. On bare ell^2 the growing Gamma-lift coefficients are unbounded, so the algebraic core is not a bounded similarity on bare ell^2. The conjugation is flat and cannot by itself generate physical curvature.

To couple actual fractional SUCC lanes to FUCC, define D_p(z)=Gamma(pz+1)/Gamma(z+1)^p, initially Re z>=0 (holomorphic on an open neighborhood of that half-plane away from the relevant poles). Gauss multiplication (DLMF 5.5.6) divided by its value at z=0 gives exactly
    D_p(z)=p^(p z) product_(r=1)^(p-1) [Gamma(z+r/p)/(Gamma(r/p) Gamma(z+1))].
Use the real log p for the complex power. The p-step lifting is not p unrelated copies of the unit-step operator; the fractional lane r/p and the common normalization are mandatory. For integer n>=0 the recurrence is
    D_p(n+1)/D_p(n)= product_(r=1)^p(pn+r)/(n+1)^p,
    D_p(n) (n!)^(p-1) = p^n product_(j=0)^(n-1) product_(r=1)^(p-1)(pj+r).
This is precisely FGF-9 and fucc_braid_resonance_capsules G-T1 with denominators cleared; the coefficient ratios for S_G,V_p,G are the same common Gamma cocycle. Legendre gives
    v_q(D_p(n))=sum_(k>=1) floor(p {n/q^k}),
and for q=p the value equals s_p(n), the base-p digit sum. These are real carry witnesses, not holonomy of the flat affine square. The normalized Gamma choice is an analytic law, not determined by the recurrence and integer endpoints alone (the periodic Gamma mutant in the frozen source germ is a hostile control).

For genuine primes p,q, nested subdivision of the same endpoint has the exact identities
    D_(pq)(z)=D_p(qz) D_q(z)^p = D_q(pz) D_p(z)^q.
Proof: cancel Gamma(qz+1)^p, respectively Gamma(pz+1)^q. The same prime-order transport follows by refining fractional addresses through the actual mixed-radix permutation, not naive digit transposition. Composite pq is the composition of authenticated primes, not an extra independent primitive. All positive-integer proofs also work formally for composite multipliers; algebra alone does not authenticate primality. At every finite aperture source order, cutoff, arithmetic seed and multiplicity labels must be retained. For actual BBP source evolution use BF-01 F_(n,m) with the signed forcing and U_0=0; the bare prime multiplication of clock addresses must NOT be confused with multiplying the BBP state by p.

## Gamma-weighted EPR rotation (new-to-this synthesis)

Use the finite paired state
    |Omega_G> = Z_N^(-1/2) sum_(n=1)^N g(n)^(-1)|n,n>,
    Z_N=sum_(n=1)^N g(n)^(-2)>0.
This choice is an explicit Gamma-weighted preparation, not the inherited arithmetic zeta Gibbs state, nor the continuum HHI state of Pontis. The Schmidt weights are positive on the finite marked support. For every matrix A the unique mirror on the other factor is
    M_G(A)=G^(-1) A^T G = (G A G^(-1))^T,
    (A tensor I)|Omega_G>=(I tensor M_G(A))|Omega_G>.
Indeed coefficient matrices are A G^(-1) and G^(-1) M_G(A)^T. The mirror is a linear anti-isomorphism, M_G(AB)=M_G(B)M_G(A); it is not generally *-preserving in the original ordinary Hilbert metric. For the actual source injections,
    M_G(S)|n+1>=(n+1)|n>,
    M_G(V_p)|pn>= (pn)!/n! |n>,
zero off each image. The latter coefficient equals D_p(n)(n!)^(p-1), so the fractional Gamma and self-carry data occur in the reversed amplitude itself. Thus the forward Gamma lift and EPR opposite operator really are transposes on this same weighted paired state. This is a precise answer to the author's rotation, not a statistical analogue. It is compatible with the zeta-weighted mirror of RSFP/BF-02, which uses a different explicitly chosen Schmidt law.

On the infinite source the state still normalizes (sum (n!)^-2 finite). The two reversed operators are densely defined weighted shifts with maximal square-summability domains, generally unbounded in the ordinary Hilbert norm. The paired state belongs to the domains of I tensor these particular mirrors, since the squared norm after applying one of them is exactly Z^(-1) sum g(n)^-2=1. For finite increasing compositions the same telescoping ratio and domain check apply. This does not give a mirror for every bounded A on the whole infinite algebra, nor a deterministic physical operation implementing an unbounded mirror. A conditional Bell contraction is not a causal channel, as PO-01. All these formulas are based on positive state weights and no negative local energy.

Next test: derive this selected Gamma Schmidt weighting from an independently fixed physical material state or from an authenticated dynamical preparation; do not select it after measuring the desired geometry. Retain bare shift and fake-composite controls, opposite-order versus same-order composition, and ordinary-transpose mutation. Exact finite contractions and source products are in the probes.
