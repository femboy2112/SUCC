# Audit: post-birth coefficient families and their real completion

## Scope and verdict

Audited against PO-02 in
`research/2026-12-09/principia_potestatis/THEOREMS.md`, read directly with
`git show 64c01df4be0608e41989d6b3e8d4a0913256282a:...`.

The proposed eight-pulse resummations, integrands, derivative identity, and
limits are correct. The resulting theorem is a real completion of the
universal rational coefficient families. Its finite modular realization is
an exact statement about the authentic source under PO-02's restriction
`p>max(M,7)`. It is not convergence of a fixed prime's long-time charge or a
proof of cancellation in the selected Weyl average.

At a finite complete cutoff the two family sums do **not** cancel:
their sum is strictly positive. The real limiting cancellation is a
boundary identity between the two coefficient families, not cancellation
between different prime-primary torsion components.

## S1. Recovering the authentic charge formula and its domain

Let

    g(n)=60/(8n-7)-30/(8n-4)-15/(8n-3)-15/(8n-2),
    alpha_n=sum_(t=1)^n g(t)/16^t.

For a prime p>max(M,7), the source address mp with 1<=m<=M is active exactly
when mp mod8 is in {1,4,5,6}. The corresponding (j,c_j) is respectively
(7,60),(4,-30),(3,-15),(2,-15), and its row is n=(mp+j)/8.
No other lane at that row is divisible by p, and no p^2 address has been
reached. The authentic depth-one current label is

    [c_j m^-1 16^-n]_p.

Writing r=p mod8 and epsilon_r=(2/p), Euler's criterion gives

    16^n = epsilon_r^m 2^((m+j)/2) mod p.

The inverse epsilon equals epsilon because it is +/-1. Thus the reduction
of the rational

    s_(m,r)=c_j epsilon_r^m / (m 2^((m+j)/2))

is the original current; inactive m have s=0. In particular, for the zero
seed at cutoff n=floor((Mp+7)/8),

    [p alpha_n]_p = [sum_(m<=M) s_(m,r)]_p.

This is a reduction of a p-integral rational, not its real fractional part.
All source row signs, binary factors and the original boundary are retained.

The formula defines rational coefficients for all positive m independently
of p; the assertion that their sum realizes the depth-one native charge has
the additional condition M<p. At m=p, the address p^2 is active and the
native current has order p^2; the rational s_(p,r) has denominator divisible
by p and cannot be reduced as a p-integral depth-one coefficient.

## S2. Exact block families and source self-reproduction

Pulse by pulse, r=1 and r=5 give the same rational coefficients, as do r=3
and r=7. This pairing was already proved in PO-02. Let

    S+_K=S_(8K)(1)=S_(8K)(5),
    S-_K=S_(8K)(3)=S_(8K)(7).

The nonzero terms in block m=8k+1,...,8k+8 are:

| m offset | plus-family pulse | minus-family pulse |
|---|---|---|
| 1 | (15/16)16^-k 4/(8k+1) | 0 |
| 2 | 0 | (15/32)16^-k (-8)/(8k+2) |
| 3 | 0 | (15/32)16^-k (-4)/(8k+3) |
| 4 | (15/16)16^-k (-2)/(8k+4) | (15/32)16^-k (-4)/(8k+4) |
| 5 | (15/16)16^-k (-1)/(8k+5) | 0 |
| 6 | (15/16)16^-k (-1)/(8k+6) | 0 |
| 7 | 0 | (15/32)16^-k 1/(8k+7) |
| 8 | 0 | 0 |

Therefore

    S+_K=(15/16) sum_(k<K)16^-k
              [4/(8k+1)-2/(8k+4)-1/(8k+5)-1/(8k+6)]
         =alpha_K,

    S-_K=(15/32) sum_(k<K)16^-k
              [-8/(8k+2)-4/(8k+3)-4/(8k+4)+1/(8k+7)].

The equality S+_K=alpha_K is an exact rational self-reproduction statement:
one class of universal post-birth pulse coefficients reproduces the
original source completion after grouping eight pulse indices. At primes
p>8K it gives the corresponding native modular charge. It does not assert
that the physical row index of that charge is K; the actual terminal row is
floor((8K p+7)/8)=Kp.

## S3. Integral identities and the completed limits

Put

    f+(t)=15(4-2t^3-t^4-t^5)/(16-t^8),
    f-(t)=(15/2)(-8t-4t^2-4t^3+t^6)/(16-t^8),
    w_K(t)=1-t^(8K)/16^K.

Termwise integration of the finite geometric sum gives

    S+_K=integral_0^1 w_K(t) f+(t) dt,
    S-_K=integral_0^1 w_K(t) f-(t) dt.

The common denominator is positive and bounded away from zero on [0,1].
The infinite series converge absolutely and uniformly there. Pure
polynomial cross multiplication proves

    f+(t)+f-(t)=(15/4) d/dt log[(2-t^2)/(t^2-2t+2)],
    f+(t)-f-(t)=15/[2((t-1)^2+1)].

The logarithm has equal zero values at t=0 and t=1. The integral of the
second expression is 15pi/8. Consequently, with beta=15pi/16,

    lim_K S+_K=beta,
    lim_K S-_K=-beta.

This argument evaluates the limits directly by elementary integration; it
need not assume the BBP evaluation to identify them.

## S4. Finite neutral residual, signs, and rigorous tails

Let

    L(t)=(15/4)log[(2-t^2)/(t^2-2t+2)].

For 0<t<1, the ratio exceeds one because the numerator minus denominator
is 2t(1-t). Thus L(t)>0 in the interior, while L(0)=L(1)=0. Integration by
parts gives the exact finite identity

    C_K := S+_K+S-_K
         = (8K/16^K) integral_0^1 t^(8K-1)L(t)dt > 0,  K>=1.

In particular S+_1=47/16, S-_1=-325/112, and C_1=1/28. A claim of exact
finite neutrality is false. The real cancellation is at the completed
boundary K=infinity.

The plus integrand factors as

    f+(t)=15(1-t)(4+4t+4t^2+2t^3+t^4)/(16-t^8),

which is nonnegative. The minus integrand is

    f-(t)=-(15/2)t(8+4t+4t^2-t^5)/(16-t^8),

which is nonpositive. Hence S+_K increases to beta and S-_K decreases to
-beta. On [0,1], the first parenthesis lies between 4 and 15; the second
lies between 8 and 15. Its monotonicity follows from
4+8t-5t^4 >= 4+3t >0. The denominator lies between 15 and 16. We obtain:

    15/[4*16^K*(8K+1)*(8K+2)]
      <= beta-S+_K
      <= 15/[16^K*(8K+1)*(8K+2)],

    15/[4*16^K*(8K+2)]
      <= beta+S-_K
      <= 15/[2*16^K*(8K+2)].

In particular

    0<C_K<=15/[2*16^K*(8K+2)].

The different tail orders are meaningful. The plus integrand vanishes at
t=1; the minus integrand does not. Elementary endpoint concentration of
t^n gives the sharper asymptotics

    beta-S+_K ~ 15/[16^K*(8K+1)*(8K+2)],
    beta+S-_K ~ (15/2)/[16^K*(8K+1)],
    C_K       ~ (15/2)/[16^K*(8K+1)].

For example the first follows by writing the plus integrand as (1-t) times
a continuous function with value 15 at t=1, and comparing its integral
against integral_0^1 t^n(1-t)dt=1/[(n+1)(n+2)]. This is a proof, not a fit.

## S5. Completion and charge-selection boundaries

1. **Fixed p cannot take this limit.** For M=8K, PO-02 requires p>8K.
   Taking K to infinity must vary p, or stop interpreting the rational
   coefficients as depth-one native charges. Higher-depth prime-power
   currents enter the original chronology and must then be included.

2. **Real convergence does not give p-adic convergence.** For fixed p>5,
   infinitely many active s_(m,r) have p-adic valuation zero; their terms
   do not tend to zero. The original literal series is even more explicit:
   at address p^(2ell), congruent to 1 mod8, its row is
   n=(p^(2ell)+7)/8. The 60/p^(2ell) lane has valuation -2ell, every other
   lane is p-integral, and 16 is a p-unit. Hence
   v_p(g(n)/16^n)=-2ell. The original increments do not tend to zero in
   Q_p, so the original chronological series cannot converge there.

3. **Real tail size does not bound modular angle size.** If S=u/v reduced
   and a=[S]_p, then the exact identity remains
   a/p=k/v+u/(vp), where k=(va-u)/p. The root-of-unity term k/v survives.
   At K=1, S+=47/16: p=17 gives a=4 and k/v=1/16; p=41 gives a=26 and
   k/v=9/16. Replacing a/p by S/p fails even at the first block.

4. **The two families are not two charges at the same prime.** Each prime
   has its own residue class and thus one actual family. The real sum of
   the two universal charts is not a direct sum charge-neutrality law.
   Moreover nonzero charges at different primes cannot cancel in Q/Z:
   if a/p+b/q=0 mod1 for distinct p,q, reduction after multiplication by
   pq forces a=0 modp and b=0 modq separately.

5. **The selected signed bridge remains unpaid.** This resummation
   identifies a source self-similarity, an exact real antisymmetry after
   completion, and quantitative real tails. It does not give a bound on
   the modular phase alphabet, selected carry contraction, protected
   harmonic transfer, Weyl means, or thermal negativity. Those require
   the actual source-selected modular/Archimedean transport, not an
   interchange of real and prime-adic limits or an independent bath.

## S6. Unit-sensitive boundary authentication and its exact capacity

The finite long/short relation repairs a specific loss of the charge-only
description if one new observable is explicitly retained: the short
prefix's p-adic unit residue. Let K>=1 and p>max(8K,7) be prime. For a seed s
that is p-integral, the homogeneous recurrence gives

    alpha_n(s)=alpha_n(0)+s.

Both alpha_K(0) and s are p-integral; p alpha_(Kp)(0) is p-integral by
PO-02. Thus every reduction in the following identities is defined:

    [p alpha_(Kp)(s)-alpha_K(s)]_p=[-s]_p,
                                             p=1,5 mod8;

    [p alpha_(Kp)(s)+alpha_K(s)-C_K]_p=[s]_p,
                                             p=3,7 mod8.

Proof: the corresponding expression at s=0 reduces to zero by S2. The
seed changes the expression by (p-1)s or (p+1)s, respectively, whose
reductions are -s and +s. There is no limiting argument.

Equivalently, let eta_p=chi_4(p)=(-1)^((p-1)/2), distinct from PO-02's
epsilon_p=(2/p). Define

    D_(p,K)(s)=[p alpha_(Kp)(s)-eta_p alpha_K(s)
                       -(1-eta_p)C_K/2]_p.

Then

    D_(p,K)(s)=-eta_p [s]_p.                 (S-SEED)

The long depth-one charge remains exactly seed-blind:

    [p alpha_(Kp)(s)]_p=[p alpha_(Kp)(0)]_p,

because ps=0 modp. The short readout [alpha_K(s)]_p instead retains
information in Z_p/pZ_p. This is different information from the negative
valuation component in Q_p/Z_p. In fact the short prefix and this seed
both have zero charge in Q_p/Z_p at such a p. A charge-only instrument
cannot implement S-SEED; its state or observation must explicitly retain
the p-integral unit digit. The long/short identity shows how to use that
digit in a source-authenticated comparison.

For reduced s=u/v with p not dividing v, S-SEED vanishes exactly when
p divides u. Consequently every nonzero dyadic seed is separated by any
admissible prime not dividing its numerator. A chosen finite bank can
still miss a nonzero seed whose numerator is divisible by every prime
in the bank. This is the necessary null control, not a defect of the
identity.

For the NO01 shell aliases s=k/16^N with 0<=k<16^B, let P be a finite
bank of distinct primes p>max(8K,7) and M=product_(p in P) p. Each witness
gives the exact word residue

    k = -eta_p 16^N D_(p,K)(s) modp.

Classical CRT therefore gives k modM. The bank identifies every k in
the prescribed word range if and only if

    M >= 16^B, equivalently log_2 M >= 4B.   (S-CAPACITY)

If M>=16^B, distinct admissible k cannot differ by a nonzero multiple of
M. If M<16^B, the two admissible values k=0 and k=M give identical witness
vectors. This proves both directions, including an explicit failure
control. It is the classical CRT capacity statement specialized to the
source-derived witness, not a new CRT theorem or an asserted physical
resource lower bound.

This counts the alphabet capacity of a specified bank that recovers the
entire word. It does not say that authenticating a prescribed seed always
requires 4B bits, that acquisition has zero cost, or that those observations
bound carry gate complexity. The useful gain is an explicit way to detect
the missing boundary when the unit residue is retained. Neither its
existence nor full recovery of the seed proves selected dynamical
cancellation or thermal negativity decay.

## Exact replay

`python source_resummation_audit.py` was executed. All arithmetic is integer
or Fraction; the polynomial identities are checked by exact coefficient
cross multiplication with no symbolic library and no transcendental
decimal comparison. The receipt records 512 block checks, 2048 pulse
pairings, 128 literal-source block identities, 1238 full rational native
charge checks and 619 row-current checks, 149 complete-block modular
charges, 26 first depth-two boundary failures, five polynomial identities,
and 256 rational tail enclosure checks.

The boundary extension was also executed: 2829 unit-sensitive witnesses
and the same number of long-charge seed-blind controls, including signed
dyadic seeds, p-divisible numerators and other p-integral rationals. Five
complete-domain bank cases checked 800 actual word reconstructions,
including banks below and above M=16^B. Mutation controls detect omission
of the short unit residue and reversal of the witness sign in 1958 cases
each; two below-capacity banks retain the predicted 0 versus M collision.

Mutations reject finite neutrality, the wrong last-minus-lane sign, and
replacement of modular angles by real rational lifts. The exact full
state check computes alpha from the original four-lane source, rather than
only comparing two reorganizations of the pulse formula. This is an
independent implementation route with shared mathematical provenance, not
an independent reasoner or a finite proof of normality.
