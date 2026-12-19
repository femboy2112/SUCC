# PRINCIPIA PISOT ADELICI — affine anchor rigidity and framed conservation sphere

2026-12-16. Continuation of HP-01–07 (parity-gated integer Hodge
theory), CY (legal affine words), PY (offset pyramid), OR (parity
conjugacy), and the prime-clock activation program. Local donor
e631126d9eb83291d81d239d801a35c7855bdef1, identical tree to authenticated
PR #934 head eb7ace9ee35c15c9c9aece11cef259a62032b843 at bootstrap.
No altered donors. All proofs below are elementary and scoped. “Pisot-type”
means contraction toward an integral phase with non-Archimedean
authentication; no new classical Pisot number or RH equivalence is claimed.

## PA-01. Native affine anchor lattice (PROVED LOCAL)

Use the shortcut Collatz maps
T_b(x)=(3^b x+b)/2, b=0,1; authentication requires b=x mod 2
(integers or rationals with odd denominator). For a nonempty finite
rational packet X=(x_0,...,x_m), let q be its least common denominator
and d=gcd_i |q(x_i-x_0)|, with d=0 for a constant packet. The additive
difference module is exactly (d/q)Z by Bezout, independently of the
chosen anchor. For a rational affine map g(x)=r+lambda(x-x_0),

    LCMden(g(X)) = lcm(den(r), den(lambda*d/q)).               (1)

Indeed the right side clears every image denominator. Conversely
any common denominator must clear r and all the image differences,
hence their integer linear combination lambda*d/q. This yields an
exact local integrality ledger, not a norm estimate. For nonzero
lambda and d the exponent at p is the maximum of 0, -v_p(r) and
-v_p(lambda)-v_p(d)+v_p(q); interpret zero values as valuation +infinity.
For d=0 the first term alone determines the denominator.

## PA-02. Four-endpoint unimodular witness (PROVED LOCAL)

Suppose the packet contains an even-marked edge i and an odd-marked
edge j (not necessarily adjacent). Native transport gives

    2x_(i+1)-x_i=0,       2x_(j+1)-3x_j=1.
    -x_i+2x_(i+1)-3x_j+2x_(j+1)=1.                         (2)

The second line is a difference-module witness (coefficient sum zero).
Thus for any real affine map, even with initially irrational lambda
or translation t, the same four coefficients applied to the images
give lambda. If all four images are integers then lambda is an integer.
If the original packet is integral, any one integral image now forces
t integral. A nondegenerate positive contraction 0<lambda<1 fails;
a positive lattice automorphism has lambda=1. If an integral anchor
is fixed, a positive nonexpanding map must be identity. This remains
true if some of the four endpoints coincide.

For a rational packet satisfying both marked equations, d divides q
by (2); and the even equation expresses q*x_0 as an integer combination
of differences, so d divides q*x_0 and thus all q*x_i. Minimality of q
forces gcd(q,q*x_0,...,q*x_m)=1, hence d=1. In particular every positive
rational cycle has d=1 (all-even/all-odd cycles have fixed points 0,-1).
Its q is coprime to 6: for a word with length n and k>0 odd marks,
x_0=c/(2^n-3^k), and all cyclic rotations have the same denominator
dividing |2^n-3^k|. For an anchor-fixed S-unit deformation
lambda=2^u 3^v, u,v integers,

    LCMden(g(X)) = q * 2^max(0,-u) * 3^max(0,-v).             (3)

This follows from (1) and gcd(q,6)=1. HP-06 full twists are a special
case, with slope powers of the original holonomy. Nonzero prime
denominator cannot be concealed by a compensating real contraction.

Robustness: if each of the four images has distance <=epsilon from
an integer, (2) gives distance(lambda,Z)<=8epsilon. In Q_p, the
same identity implies |lambda|_p<=max |endpoint image|_p, since the
coefficients are integers; in particular integral images imply
lambda in Z_p. No uniform real error floor as lambda approaches zero.
If native edge legality is also required, even and odd affine
commutation defects are respectively -t/2 and (t+1-lambda)/2,
so simultaneous vanishing forces lambda=1,t=0, independently of
integrality. Neither statement concerns arbitrary nonlinear
conjugacies or chronological application of T itself.

## PA-03. Activating denominator-stress wavefront (PROVED LOCAL)

For any positive integer seed x and prefix ending at depth m, define
d_m=gcd_i |x_i-x| (d_0=0). With fixed integer anchor r and rational
nonzero slope lambda, define the p-stress kappa_p(m) as the denominator
exponent of the observed image packet:

    kappa_p(m)=max(0,-v_p(lambda)-v_p(d_m)),                  (4)

taking v_p(0)=+infinity. The inclusion of one additional observed
difference is the exact recursion d_(m+1)=gcd(d_m,x_(m+1)-x).
Divisibility d_(m+1)|d_m makes every kappa_p nondecreasing; a
denominator mode is activated exactly when v_p(d_m)<-v_p(lambda).
This is not a force or a fitted Hodge energy but an intrinsic integer
obstruction; the congruence quotient retains the source arithmetic.

For an initial all-even run of m>=1 edges, d_m=x/2^m; the final
difference from x has odd multiplier and the first has a power of 2
multiplier relative to x/2^m. For an all-odd run,
x_j+1=(3/2)^j(x+1), hence d_m=(x+1)/2^m by the same first/last
gcd argument (3^m-2^m is odd). An even start has exactly v_2(x)
initial even edges; an odd start exactly v_2(x+1) initial odd edges:
the valuation of x_j (even) or x_j+1 (odd) falls by one each step.
One more edge has the other mark. Equation (2) then makes d_m=1
forever, simultaneously for every prime. The certain saturation
depth is <=bit_length(x)+1; saturation can occur earlier, e.g.
seed 31 has d_m=(16,8,4,2,1,1) for the initial 111110 history.
The arithmetic witness is finite and independent of excursion size.

In SUCC/FUCC language the emerging chronological rail contributes
differences, while the retained observer forms their primitive
integral module. CUCC's authenticated affine freedom is their joint
constraint. This is an interpretation of (1)–(4), not an asserted
equivalence of the broader program. Seed 31 illustrates the difference
between rapid lattice saturation and potentially long orbital excursion.

## PA-04. Product-formula conservation sphere (PROVED LOCAL)

For positive rational S-units lambda=2^u 3^v, normalized valuations
give the balanced log vector

    L(lambda)=(u log2+v log3, -u log2, -v log3),  sum L=0.
    ||L||^2=2[(u log2)^2+(v log3)^2+uv log2 log3].              (5)

The plane is generated by roots (1,-1,0),(1,0,-1), at angle pi/3;
the scale per step is log2 or log3. This is the multiplicative
three-place product formula, not conservation of additive offsets.
Choose orthonormal chart X=(L_infty-L_2)/sqrt(2),
Y=(L_infty+L_2-2L_3)/sqrt(6), z=X+iY. Then the exact sphere codec

    P(z)=(2X,2Y,|z|^2-1)/(1+|z|^2) in S^2
    z=(P_x+i P_y)/(1-P_z).                                  (6)

The sphere is the one-point compactification selected here, not a
unique consequence of conservation. All finite S-unit slopes are
recoverable from non-north points in the image. Merely normalizing
L loses radial size (lambda and lambda^2 coincide), whereas
stereographic compactification retains it at every finite point.
At mixed integer saturation, admissible anchor-fixed positive
S-unit slopes have u,v>=0, a wedge of angle pi/3 whose image is a
spherical lune bounded by two meridians connecting both poles
(1/6 of round-sphere area, not a statistical probability). This
wedge contains no real contraction; the identity is the south pole.
An omitted-prime countermodel is lambda_m=(6m+5)/(6m+1), m>=1:
neither v_2 nor v_3 detects its denominator and lambda_m->1.
Exact three-place log balance for positive rationals forces all omitted
prime valuations zero by unique factorization; approximate balance
cannot enforce that. For a finite set of s primes, use the full
s-dimensional balanced plane and S^s, with signs separately marked.
No continuum physics or gravitational holography is inferred.

## PA-05. Parity fibre over the sphere (PROVED LOCAL)

Let w=(b_0,...,b_(n-1)) with k=sum b_i. The affine slope and offset are

    T_w(x)=(3^k*x+c_w)/2^n,
    c_w=sum_(j:b_j=1) 2^j 3^sum_(i>j)b_i.

Legal integer seeds form one cylinder r_w+2^n Z with
r_w=-c_w*(3^k)^(-1) mod 2^n, chosen 0<=r_w<2^n.
Proof by the lift below, starting at zero depth. The slope sphere
retains (u,v)=(-n,k), but loses ordering (10 vs 01). To retain the
cylinder, set z by (5)-(6), eta=exp(2*pi*i*r_w/2^n) and take

    (a,b)=eta*(1,z)/sqrt(1+|z|^2) in S^3.
    Hopf(a,b)=(2Re(conj(a)b),2Im(conj(a)b), |b|^2-|a|^2).    (7)

This is the standard Hopf circle bundle with a chosen finite chart
section. It projects onto (6); recover n,k from z, then eta=a/|a|,
then r_w using the known order 2^n, then w by iterating T on r_w
exactly n times. Thus the framed sphere is an injective mathematical
encoding of finite parity words. It is not an encoding of the
chosen integer seed x without the extra lift h=(x-r_w)/2^n:
seeds r_w and r_w+2^n have the same frame and endpoint difference
3^k. The integer h, or full compatible residue tower for an
infinite word, is essential. For n->infinity the base tends to
north along every itinerary as |L_2|=n log2; the chart becomes
singular there. A single compactified limit cannot retain the whole
history. The exact construction uses marked integers, not floating
phase inversion.

## PA-06. Root-of-unity activation and signed-integer phase rigidity (PROVED LOCAL)

Write y_n=(3^k r_n+c_n)/2^n, the integer endpoint for canonical
residue r_n. Given next legal bit b, the only choice of new binary
digit epsilon is

    epsilon=(b-y_n) mod 2,
    r_(n+1)=r_n+2^n epsilon,
    c_(n+1)=3^b c_n+b*2^n,
    y_(n+1)=(3^b*(y_n+3^k epsilon)+b)/2.                    (8)

Indeed shifting seed by 2^n changes its depth-n endpoint by odd
3^k, flipping its parity; (8) enforces the desired gate. Induction
proves the unique cylinder and establishes native root transport

    eta_(n+1)=(-1)^epsilon exp(pi*i*r_n/2^n),
    eta_(n+1)^2=eta_n.                                      (9)

The sign is a carry, determined by native affine transport, not a
free braid or a chosen phase cancellation. Thus the activating
word canonically gives a compatible inverse tower of square roots
of unity and a unique x in Z_2. This is closely related to the
classical 2-adic Collatz parity conjugacy (Bernstein–Lagarias,
*The 3x+1 conjugacy map*, Canad. J. Math. 48 (1996), 1154–1169);
our phase variable is the seed residue, not the itinerary read
directly as binary digits.

**Signed-integer anchor criterion.** For any compatible tower
r_n in [0,2^n), eta_n=exp(2*pi*i*r_n/2^n),

    eta_n -> 1  iff  x in Z embedded in Z_2.                 (10)

Proof: theta_n=r_n/2^n has theta_(n+1)=(theta_n+epsilon)/2.
If eta_n->1 then eventually theta_n lies in [0,1/4) union
(3/4,1). To remain inside this union at the next step, a lower
arc point must take epsilon=0, and an upper arc point epsilon=1.
Hence all later binary digits are constant; the represented 2-adic
integer is nonnegative on the lower branch and negative on the
upper. Conversely eventually-zero or eventually-one digits give
the stated phase convergence at geometric rate 1/2. Zero is also
included; positivity needs orientation and exclusion of zero.
For any fixed positive seed x, r_n=x for all n with 2^n>x,
independent of whether its Collatz orbit converges. This is the
precise Pisot-type aspect: normalized residue phase heals through
native integer lifts. It cannot distinguish cycling from escape
and is not a classical algebraic-integer conjugate theorem.

**Sharp asymptotic gap.** Every x in Z_2 outside Z satisfies
limsup |eta_n-1| >= sqrt(3). If the limsup were smaller, eventually
theta_n would lie in [0,1/3) union (2/3,1). A lower point taking
epsilon=1 moves to [1/2,2/3), outside both arcs, and similarly an
upper point taking epsilon=0 moves into (1/3,1/2). So the tail
would be constant. Equality is attained: alternating lift digits
epsilon_(2j)=0, epsilon_(2j+1)=1 represent x=2/(1-4)=-2/3 in Z_2,
and their even/odd normalized residue subsequences converge to
2/3 and 1/3 respectively (the two-step multiplier is 1/4).
Both limiting phases have chordal distance sqrt(3) from 1. This
is a sharp asymptotic discriminator between ordinary and nonordinary
2-adic anchors, not a uniform finite-aperture gap (arbitrary
initial digits may coincide). Ordinary anchors have limsup zero.

## Crucible / claim ledger

| Claim | Verdict | Boundary / falsifier |
|---|---|---|
| PA-01/02 | PROVED LOCAL | arbitrary finite rational packets for (1); both marks for (2); rational mixed d=1; singleton and same-mark controls |
| PA-03 | PROVED LOCAL | fixed affine gauge on observed integer packet only; earlier saturation possible; changes of gauge can evade monotonicity |
| PA-04 | PROVED LOCAL | positive rational S-units only; omitted prime family refutes approximate place sufficiency |
| Bare slope sphere recovers ordering | REFUTED | 10 vs 01, and every same (n,k) class |
| PA-05/06 | PROVED LOCAL | finite word codec and inverse residue tower; two seeds per cylinder refute anchor recovery from a finite frame |
| Phase convergence implies orbital convergence | UNSUPPORTED | phase convergence follows solely from signed integer anchor, no orbit hypothesis; would require an additional theorem |
| Uniform positive-cycle exclusion / escape exclusion | OPEN | need joint offset/phase/archimedean escape obstruction; neither (2) nor (10) supplies it |

Next discriminating probe: at a fixed integer anchor, couple the
exact square-root branch law to the normalized affine endpoint
y_n/3^k (or exact offset) and the real displacement; compare distinct seeds or segments sharing count, valuation balance
and a prescribed finite-resolution phase class, without erasing
temporal orientation. Identical full anchored state has exactly one
legal continuation, so do not claim a contrast there.
Seek a source-derived bound on accumulated offset that distinguishes
a genuine excursion from a putative cofinal escape, rather than
using anchor phase convergence as a surrogate. A complete observer
keeps the inverse tower, not just the compact sphere's north pole.

References: donor HP manuscript, CY/PY/OR in the existing tree;
Bernstein and Lagarias as above; classical product formula and
Hopf fibration, whose explicit formulas are proved/checked here.
See VALIDATION.md for numerical versus exact probe boundaries.
