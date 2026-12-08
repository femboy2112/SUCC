# Harmonic arithmetic — actual forcing, prime ports, and the selected lift

Retain pinned #703 and #702/#700 source passports. No assumption about uniformity of the canonical chronological digits or independently random source primes.

## HA-06 — A genuine digamma identity on the four signed poles

Let S(N)=sum_(n=1)^N r(n) with the ORIGINAL BBP forcing (not the exponentially weighted endpoint pi/16). With weights w=(4,-2,-1,-1) and offsets a=(1/8,1/2,5/8,3/4), digamma's unit recurrence psi(z+1)-psi(z)=1/z gives exactly

    S(N)=(1/8) sum_i w_i [psi(N+a_i)-psi(a_i)].

Because sum_i w_i=0, the divergent log N and common Euler–Mascheroni terms cancel. Since sum_i w_i a_i=-15/8 and psi(N+a)=log N+(a-1/2)/N+O(N^-2) at fixed a,

    S(N)=C-15/(64N)+O(N^-2),
    C=(-4 psi(1/8)+2 psi(1/2)+psi(5/8)+psi(3/4))/8
     = pi/4+5 sqrt(2) pi/16+5 log(2)/8
                       +5 sqrt(2) log(1+sqrt(2))/8.       (HA-8)

Use the classical Gauss rational digamma formula (DLMF 5.4.19, https://dlmf.nist.gov/5.4.E19) and digamma asymptotic (5.11.2) to evaluate C. For an independent elementary route, sum the positive Mellin kernel of #689 over n:

    C = integral_0^1 [4-2t^3-t^4-t^5]/[1-t^8] dt.

Cancel 1-t at the endpoint. With u=sqrt(2) the exact partial fractions are

    (t+3)/(4(t^2+1)) + 3/(4(t+1))
    + [(-4+5u)t+10-3u]/[8(t^2+ut+1)]
    + [(-4-5u)t+10+3u]/[8(t^2-ut+1)].

The two quadratic fractions split into derivative coefficients (-4+5u)/2 and (-4-5u)/2 and residual constants 5-u and 5+u, respectively, all with the factor 1/8. Their inverse-quadratic integrals are u*pi/8 and 3u*pi/8 by completing squares and the arctangent values at 0 and 1. Their endpoint logarithms are log(2+u) and log(2-u), equal to log u +/- log(1+u). Adding the simple remaining fractions proves HA-8 directly.

Exact symbolic partial-fraction verification and 50-digit numerical quadrature agree with the closed form 3.38604761959719... (numerical comparison is not a proof; the displayed elementary integrations are). This is a calibration on genuine source data. It is not an identity for the weighted BBP endpoint, and not seed-sensitive: the same forcing persists under all homogeneous seeds. Any argument inferring a selected normality bound solely from this cancellation would also apply to the locked counterseed, and is false. In particular this is NOT a proof about Euler–Mascheroni irrationality or a new connection to zeta zeros.

## HA-07 — Conditional exceptional-lift cardinality bound, not selected-point typicality

Use PI-06's actual noninitial prime-birth block j, fresh prime ell>8(B+d), and nonzero primary component alpha_n=ell D_n mod ell for every n in that block. At earlier blocks this component is zero. Keep the complementary factors and earlier multipliers fixed as in BC-04. If one uniformly ranges over the nonzero primary unit u at ell, the current real phase ranges over ell-1 of the ell evenly spaced values of a translated 1/ell-grid, since alpha_n is a unit. Earlier phases do not change. Future primes have not yet arrived. The selected value is u=1; no stochastic law for the actual source is assumed.

For one earlier point, an open arc of radius 1/H contains at most 2ell/H+1 points of the full grid. Since ell>8H and H>=2,

    (2ell/H+1)/(ell-1) <= 3/H.
    E_u c_n(u) <= 3N/H < 6M.

No joint independence of the points within a block has been used. For every epsilon>0 this bounds the number of bad unit lifts for this actual previous phase bank:

    #{u !=0 : c_n(u)>M H^epsilon}/(ell-1)
          <= delta=min(1,6 H^(-epsilon)).                 (HA-9)

Equivalently, at each birth the high-load condition occupies a small fraction of admissible primary lifts, even for an adversarial earlier real phase configuration. The formula gives a deterministic cardinality bound, not a conclusion about the actual identity lift.

Now explicitly place the finite uniform product measure on the relative cyclotomic family from BC-04, with all unselected prime factors fixed and independent chosen nonzero multipliers (an analysis ensemble only). Let Y_j be the number of bad arrivals in block j divided by M. Then 0<=Y_j<=L_j/M<=1 and E[Y_j|past]<=delta L_j/M. For t>=0, convexity e^(tY)<=1+(e^t-1)Y gives

    E exp(t sum_j Y_j) <= exp(delta (e^t-1) N/M).

This follows by repeated conditional expectation in chronological order; no assumption that arrivals within a block are independent. For eta>delta, Markov with t=log(eta/delta) yields

    Pr(F_B(epsilon)>=eta)
       <= exp(-(N/M)[eta log(eta/delta)-eta+delta]).        (HA-10)

At fixed epsilon,eta>0 for all sufficiently large B the exponent is -Omega_(epsilon,eta)(H log H), because H<=N/M<2H. Thus a persistent positive fraction of high-load arrivals demands an increasingly exceptional sequence of primary lifts in this declared ensemble.

This is not an upper bound on F_B(epsilon) at the selected all-one vector. A single prescribed vector can belong to an arbitrarily small exceptional set. Its product probability can be far smaller than this upper bound; short algorithmic description of the vector does not pay its relative-entropy or selection cost. BC-09 rational horizon shadows and the cancel seed remain hostile controls. No independent random actual prime clocks, random perturbations of pi, or inferred truth probability.

## Next actual proof target

Use PI-06's exact one-sided residue recovery c_n^+, c_n^- on literal U_0=0, with the BC-08 complementary quotient and oriented carry ledger retained. For each fixed epsilon>0 prove that the actual selected identity lift lands in the high-load set on o(N) arrivals, ALL B. HA-9/10 delineate the forbidden family but do not select the actual point. Seek a source-first constraint on actual real lifts that rules out sustained membership. Unlike AC-10, no power-decay estimate on the exceptional fraction is required. A successful theorem may tolerate an arbitrarily small-density population of huge loads.

A proposed bound must use actual zero-seed lifts rather than only gamma cancellation, prime-primary residues, ensemble means, or finite fitted shell trends. Test new predeclared nonaligned holdouts; retain all endpoint ambiguities, the prime-birth chronology, and source provenance. This is a weaker sufficient arithmetic target, not a solution. 
