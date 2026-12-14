# TD-08 — The irreducible finite-window Green action

Addendum to TD-01–07. The observer's finite aperture is not the whole carrier. We can make that distinction quantitatively: even the best finite weighted screen has a strictly positive Green energy relative to the continuous Haar reference. No statement here assumes BBP normality.

## Exact gap and imbalance ledger (PROVED LOCAL)

Let a probability measure mu on T have m distinct atoms x_i with positive weights w_i, sum_i w_i=1. Enumerate them cyclically and choose increasing lifts x_0<...<x_(m-1)<x_m=x_0+1. Define gaps ell_i=x_(i+1)-x_i>0, sum ell_i=1. Let g be the unique mean-zero periodic primitive of mu-Haar. Between atoms g has slope -1, and its jump at x_i is w_i. Write c_i for its midpoint value on the open ith gap (equivalently its mean on that gap).

By the Fourier/Parseval identity from TD-04,

    J(mu-Haar)=2 integral_T g².

On the ith gap, g is affine, so its integrated square is exactly ell_i c_i²+ell_i³/12. Consequently

    J = (1/6) sum_i ell_i³ + 2 sum_i ell_i c_i².

Put a=1/m. The identity x³-a³-3a²(x-a)=(x-a)²(x+2a), summed over the gaps, gives

    J = 1/(6m²)
        + (1/6) sum_i (ell_i-1/m)²(ell_i+2/m)
        + 2 sum_i ell_i c_i².

Every excess term is nonnegative. In particular the minimum Green action among all probability measures supported on at most B atoms is 1/(6B²), attained precisely by a rotated, equally weighted B-point grid. Indeed equality first requires m=B and all gaps equal; then all midpoint values must vanish, and the primitive's jumps force every weight to equal 1/B. Conversely the uniform grid has exactly this energy. Collisions in a sampled B-point window can only raise its support-count floor. The equality characterization includes the one-atom case.

The terms distinguish finite support capacity, spatial gap nonuniformity, and imbalance of the primitive induced jointly by geometry and atom weights. The latter two are mathematical squared discrepancies, not physical energy transfers or independently available thermodynamic reservoirs. This decomposition is exact for each finite carrier screen.

## Equally weighted empirical window (PROVED LOCAL)

For sorted coordinates 0<=x_0<=...<=x_(B-1)<1, including repetitions, the exact pair-sum expression in TD-05 can also be completed into a square:

    J = 1/(6B²) + 2 Var_i(x_i - i/B),

where Var_i is population variance with equal weights 1/B. To check it, set u_i=i/B and use Var(u)=(B²-1)/(12B²) and

    Cov(x,u)=(1/(2B²)) sum_i (2i-B+1)x_i.

The TD-05 formula is J=1/6+2 Var(x)-4 Cov(x,u). Completing the square proves the identity.

The centered quantile displacement measures the excess over the finite support minimum, with a common translation removed. It is not an assertion of a fixed global circular optimal-transport cut, nor an estimate of the actual source as B grows. All integer starts and the literal zero-seeded source remain necessary in the selected BBP limit.

Combining TD-04 with this floor gives the universal operational obstruction

    Delta_E(mu) >= pi² a_E/(12 B²),    E>0, a_E=min(1/2,sqrt(E/2)).

This weaker, fixed-energy obstruction complements the sharper growing-energy rank obstruction of TD-06. We do NOT infer that actual BBP approaches the optimum grid. That would require bounding the selected quantile or gap/imbalance excess. The finite support floor tends to zero and is therefore consistent with normality.

## Exact controls

Executed gap_probe.mjs: 1,496 rational weighted finite-screen configurations, 38,779 ordered weighted Bernoulli pairs, 374 equally weighted quantile-variance checks, 164 exact minimizer cases. The primitive integral and pair sum were computed separately. Every assertion passed in the tool isolate. These tests include repeated sampled coordinates, positive nonuniform weights and nonuniform gaps. The general identities follow from the derivations, not from finite enumeration.

The existing BBP phase-cell certificates in channel_probe.py evaluate the same J without harmonic truncation, and therefore certify upper bounds on its excess over 1/(6B²) by the exact cell energy and the phase-cell error estimate. No extrapolation or physical horizon theorem.
