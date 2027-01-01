# PRINCIPIA INNOVATIONIS PISOTIANAE
## Compulsory marked adelic innovation, exact debt coercivity, and paid visibility

Research-only additive child of PA #1159, pinned
`a342333c5482f41d7ecd2e5d874eb810292619b1`. No main merge, universal Collatz
capture, pi normality, RH, or physical interpretation. We derive constraints
for **every** positive accelerated word, then for actual selected no-descent
prefixes, and construct adversarial moving-source families. The new
innovation is a typed defect of the chosen PA rank/word functor, not an
intrinsic energy defined without that comparison.

See [claim ledger](CLAIMS.md), [validation](VALIDATION.md), [receipt](receipt.json).
The paired source, chronological clocks, full signed carry and Talisman
admission remain separate throughout.

## PI-01. Full affine defect functor, not a rank-only observable

Let w_i=(a_1,...,a_i) be the chronological positive accelerated word,
V_i=sum a_j, and A_i=Affine23.word(w_i), with A_0=identity. Its exact
action is T_w(x)=(3^i x+C_i)/2^V_i. The marked arrow compositional
law, original Oily-Macaroni polynomial and paid observation contract
are those of AX1–2 and AO2–3. PA-02's injective word
substitution is S(a)=(13,7^(a-1)) with S_i=Affine23.word(S(w_i)).
At an actual completed prefix cut define the **formal** signed
comparison arrow

    J_i = S_i^(-1) then A_(i+1),   S_i then J_i = A_(i+1).

In ordinary action order J_i=A_(i+1)∘S_i^(-1). Keep all data:
the signed rank (dN,dV)=(i+1-V_i, V_(i+1)-7V_i-6i),
the rational C_J and the predetermined clearing scale

    C_J = [C_(i+1)-3^dN C_(S_i)] / 2^V_(S_i),
    Q_i=2^V_(S_i) 3^max(0,-dN),
    K_i=Q_i C_J in Z.

The actual word and source are not reinterpreted as performing S_i.
J_i starts at the formal comparison endpoint; it need not be a legal
positive actual path. The sequence of J_i plus base identity
recovers all positive prefix marks uniquely: reconstruct A_(i+1)
from S(w_i) then J_i, use the full PA carry decoder, check prefix
extension and the clearing metadata. The signed comparison tape is
an injective encoding on its realized mathematical image; the
unwrapped source, epoch, and literal replay are separately retained.
It is a lift of the native marked chronological representation, not
a choice of independent marginal witnesses.

Write beta=(7+sqrt(73))/2, beta'=7-beta, and W_i=V_i-beta' i as PA.
The rank projection of J_i is

    eta_i = W_(i+1)-beta W_i = dV-beta' dN in O=Z[beta].

The diagram commutes EXACTLY. At the coefficient level
W_i=(V_i-7i)+beta i. Native scalar Gamma at rho=1 reconstructs these
two lanes from (0,a_1-7,...),(0,1,...), and Gamma inverse returns
each impulse. Native Gamma at rho=3 on (0,1,2^V_1,...)
reconstructs the authentic C_i and inverts exactly. Separately
the matrix-coefficient finite resolvent
W_(i+1)=beta W_i+eta_i is inverted by W_0=0 and forward
iteration. This is the explicitly defined extension (I-BL)^(-1),
not a claim that the existing scalar Gamma API accepts matrices.
The three reconstructions commute on the full marked tape. They
cannot be replaced by an observation of eta_i modulo an ideal.

## PI-02. Two exact finite potential certificates

PA-01 gives O/(beta^2) ≅ Z/36; the selected Hensel roots at depth
2 are alpha_2=2 mod4, alpha_3=3 mod9. Their common integer
representative is 30 mod36, with 30^2=0 mod36. Define

    r_i = W_i mod beta^2 = V_i+23i mod36;
    r_(i+1) = r_i+a_(i+1)+23 mod36;
    I_i = 1[r_(i+1) != 30 r_i mod36].

I_i detects a joint nonzero rank innovation, not a raw carry change.
Equivalently at least one of the two selected depth-2 ports of
eta_i is nonzero. Let I=sum I_i. The ternary-only projected
automaton uses

    t_i=V_i-4i mod9, t_(i+1)=t_i+a_(i+1)-4 mod9;
    J_i^3 = 1[t_(i+1) != 3t_i mod9], J=sum J_i^3.

(The flag J_i^3 is scalar and distinct from the full affine arrow J_i.)
These maps descend through finite quotients of the same rank tape.
Define the following integral potentials in residue order:

    h36=(-22,-3,-2,-1,0,0,-16,-15,-14,-13,-12,-11,
         -10,-9,-8,-7,-6,-5) repeated twice.
    h9=(-8,0,0,-2,0,0,-5,-3,-1).

For each state r and each a=1,...,36, with s=r+a+23 mod36,
direct integer comparison verifies

    a +18 I_i -13 >= h36(s)-h36(r).

For every t and a=1,...,9, with u=t+a-4 mod9,

    2a+9 J_i^3 -8 >= h9(u)-h9(t).

These are explicit exhaustive finite certificates, NOT a statistical
fit. There are 1296 and 81 edges. All nonnegative slacks checked in
innovation.py; independent Bellman-Ford relaxation from the auxiliary
zero source gives the same two potentials and checks for negative
cycles. Replacing either target by target+1 fails; adding any positive
multiple of the modulus to a keeps the same edge and increases its
slack. Thus the certificate covers EVERY positive integer a.
Both potentials are minimal at origin 0, so telescoping from W_0=0
proves for every finite word

    V+18 I >= 13 n,         2 V+9 J >= 8 n.       (PI-02)

For an arbitrary segment of length L in an already marked tape these
inequalities lose only 22 and 8, respectively (potential diameters).
This is not a claim of independent or ergodic samples.

The constants are sharp on the declared rank model: (1,1,1) is a
zero-slack cycle with I=J=2, V=3, length 3 returning to origin.
(13) is a zero-slack joint self-loop, (4) a zero-slack ternary
self-loop. Thus neither target can be increased at its specified
weights for all words. The exact Fibonacci-cone boundary witnesses
1^129 13^7 (n=136,V=220,I=86) and
1^27 4^7 (n=34,V=55,J=18) attain both respective inequalities
at E=0. They are formal rank-cap witnesses; no same-source
no-descent condition is inferred merely from ranks.

## PI-03. Fibonacci debt = compulsory innovation on authentic no-descent prefixes

Use FR-02/03's genuine debt E=55n-34V. Substitution into PI-02 gives

    612 I >= 387 n + E,
    153 J >= 81 n + E.                            (PI-03)

These are unconditional for the chosen rank comparison, even if E is
negative. The two expressions contain actual retained ranks, not
predicted Fibonacci density. We now descend to the literal positive
orbit: x_0=x is odd, and every odd state x_i>=x on the prefix.
For x>=13, the shortened Oily-Macaroni identity on x+1 says an odd
microstep multiplies it by exactly 3/2. Any subsequent even microstep
has even departure >=2x>=26 (its final odd endpoint is >=x), so
its multiplicative factor is <=14/27. Hence

    1 <= (x_n+1)/(x+1) <= (3/2)^n (14/27)^(V-n).

Let A=(3/2)^34 (14/27)^21=558545864083284007/562220051373121536.
Then 1 <= A^n (27/14)^E. Exact integer powers verify
A^101<14/27<=A^100, so 101E>n for n>=1. In particular

    I/n >= 43/68 + E/(612n),
    J/n >= 9/17  + E/(153n).

For such prefixes at least 63.235% jointly and 52.941% on the
ternary-only port (indeed slightly more by strict debt) must be
visible at depth two. Small odd positive seeds <13 have direct
finite root replays in FR; a least exceptional positive odd source
would lie within the no-descent floor hypothesis. For a general
positive no-descent prefix, x>=1 gives V<=2n by the exact product
of (3+1/x_i)<=4, hence I>=11n/18 and J>=4n/9 even without
Fibonacci debt positivity. The root oscillator is retained and has
E<0; never apply the floor-13 premise to it.

A further source-relative strengthening uses distinct departure states,
not assumed for cycles. For x>=5 and n distinct positive odd
departures all >=x, the full positive carry product is

    (2^V x_n)/(3^n x)= product_(i<n) (1+1/(3x_i)).

For y>=5, binomial expansion proves (1+1/(3y))^5 <=1+2/y:
multiply the nonconstant terms by y and bound by their values at 5,
where 5[(16/15)^5-1]<2. Sort the distinct odd departures:
the j-th is >=x+2j. Therefore

    [(2^V x_n)/(3^n x)]^5 <= (x+2n)/x.

On no descent, 2^(5V) <=3^(5n)(1+2n/x). Combining PI-02 yields
the fully integer/rational fixed-source coercive inequalities

    2^[5(13n-18I)] <= 3^(5n)(1+2n/x),
    2^[5(8n-9J)]  <= 3^(10n)(1+2n/x)^2.

Signed exponents are rational values, no floating certificate. Equivalently,

    I >= ((13-log2(3))n - (1/5)log2(1+2n/x))/18,
    J >= ((8-2log2(3))n - (2/5)log2(1+2n/x))/9.

Thus an infinite injective no-descent orbit would have lower densities
at least (13-log2(3))/18 ≈0.63417 and
(8-2log2(3))/9 ≈0.53667. A periodic survivor does not satisfy
the distinct-departure hypothesis and has only the floor bound.

If a fixed source had subcritical innovation rate with a strict
linear saving at arbitrarily large distinct no-descent prefixes,
the displayed exponential inequality contradicts its logarithmic
occupation allowance. This is a genuine necessary condition, not a
bound from above on actual innovation.

## PI-04. Pointwise norm coercivity and depth pricing

For every positive no-descent prefix, every earlier prefix obeys
i<=V_i<=2i. For a step i>=1, the signed defect ranks satisfy

    -(18i-1) <= dV <= 2-11i,    1-i <= dN <=1.

Indeed V_(i+1)>=V_i+1 and V_(i+1)<=2(i+1).
Using 7<beta<8 and -1<beta'<0, the real expanding projection
eta_i=dV-beta' dN < -(11i-3), and the real conjugate
eta_i'=dV-beta dN <= -(3i+6).
The rank defect is never zero; its integer norm obeys

    (11i-3)(3i+6) <= N(eta_i) <=456 i^2.

The upper bound follows from |dV|<=18i, |dN|<=i and
|N|<=|dV|^2+7|dV dN|+6|dN|^2. For i=0 the first rank element
is nonzero and its norm is bounded by 456. Thus N(eta_i)>=33i^2
for i>=1. The sum of absolute norms grows at least cubically in n.
This is quadratic pointwise **reference-rank** coercivity; it does
not identify the norm with physical energy, finite observer memory,
or an independently bounded source budget.

For B_i=456 max(1,i)^2:
- beta^k divisibility would imply 6^k divides the integer norm;
  6^k>B_i certifies a nonzero joint selected port.
- If the selected 2-adic or 3-adic port vanishes at depth k,
  p^k divides the norm (the conjugate is an integral local element
  at the other prime, via PA's two split roots). Hence p^k>B_i
  separately certifies visibility on each selected port.

Every actual no-descent turn is therefore detectable at a cofinal
logarithmic rank aperture. This conclusion uses the unwrapped
marked ranks and exact norm; it does not say every finite fixed
bank observes every turn. The minimal sufficient depths are
computable and generally differ. No inference from a rounded real
eigenvalue.

## PI-05. Deep quiet runs, exact altitude, and optimal hostile controls

For any depth k>=1 let "quiet" mean eta_i=0 mod beta^k.
After k consecutive quiet steps W lies in beta^k O; all subsequent
quiet steps preserve this zero residue. Thus inside a run after
these k steps consecutive W residues both vanish, and the next
increment (a-7)+beta also vanishes. By PA-01,

    a ≡ 7 - [beta]_(6^k) mod6^k.

Write A_k for the least positive integer in that class. Exact values
for k=1,2,3,4 are 1,13,157,1237. For k>=2,
6^k divides N((a-7)+beta)=a^2-7a-6.
For 1<=a<=7 its absolute value <=18<36, and f has no positive
integral zero; hence f(a)>=6^k, providing an increasing lower
bound on A_k without any distribution assumption.

For a quiet run of length ell starting at actual positive odd z,
the final ell-k (if positive) letters have a>=A_k. Since every
T_a(y)<=(4/2^a)y, and endpoint>=1,

    z >= 2^[(A_k-2)max(ell-k,0)-min(ell,k)].

For ell>=k this forces a logarithmic horizon at a fixed entry,
but later entries may grow. No global upper bound on moving
entry altitudes is asserted. Finite quietness is real: the literal
source for (13)^6 realizes a fully quiet depth-two run with the
specified altitude price.

Depth one cannot support an analogous uniformly positive density,
even on arbitrarily long realized no-descent prefixes: w=1^n
gives W_i mod beta=V_i-7i=0 mod6 throughout, so every eta_i is
quiet. Witness x=2^(n+1)-1 has precisely the first n growth steps,
all above x, and the v2(x+1) budget forbids an infinite such run
at one fixed positive x.

Even depth-two asymptotic PI-03 bounds are optimal on *moving*
actual sources. For h=13 (joint) or h=4 (ternary), choose v>=1 and
the least u>=1 with

    3^(3u+v) >= 2^(3u+h v).

This is an exact integer minimal crossing. The word 1^(3u) h^v
has nondecreasing homogeneous multiplier in the first section
and decreasing in the second; all prefix multipliers >=1.
Choose its actual odd source from the native valuation cylinder.
Every prefix actual state is at least the entry source (carry
positive); within each rail the state is strictly monotone, and
departures in different rails have different *next* valuations,
so all departures are distinct. All 1-triples and high self-loops
are zero-slack cycles, giving I=2u (joint h=13) or J=2u (ternary
h=4). By minimality of u, V/n approaches log2(3) from below
as v increases; the corresponding innovation density approaches
the two stated asymptotic limits. The comparison of two integers
and the actual marked replay are verified, including held-out
families. The source must grow at least 2^(3u+1)-1 because of the
initial a=1 rail. This is an exact source-relative hostile control:
a uniform stricter lower density over arbitrary moving actual
sources cannot follow from these rank statistics. A stronger
fixed-source theorem must use the original source and full carry.

## PI-06. Native Talisman activation, adapter, and full information firewall

For the ternary depth-two port the actual scaled TL-01 historical
admission is first_birth(3,2)=7. Compute the signed coefficients
(a_i,b_i) of eta_i and offer them as two explicitly declared integer
masks on the original-zero TL source, together with the cleared
integer K_i from PI-01. In the same marked family, recover each
mod9 from the native paired turn, then evaluate a_i+3b_i mod9.
This exactly equals the ternary innovation flag in PI-02.
At epoch 6 the historical bank rejects the request.
These are paid mask experiments on **computed operands**, not a
claim that BBP natively generates the Collatz ranks, or that an
observer already possesses unpaid rank operands. Binary depth two
is computed from the authenticated marked source or separately
paid, not extracted from integer TL shifts (their 2-power turn is
zero). A fixed epoch 7 can read the declared ternary masks of a
known finite tape; it does not manufacture an infinite tape.

For PI-04 choose k the least positive exponent with 3^k>B_i.
The native first birth b(3,k) uses q=3^(k+1); 3^k<=3B_i gives

    b(3,k) <= (9B_i+7)/4.

Thus a sufficient ternary aperture is available with a quadratic
historical clock envelope, conditional on the computed mask
operands being supplied. This is cofinal admission at a separate
clock, not equality to Collatz turn i nor constant-cost readout.
Actually paying the first few admitted masks is tested; deep
arithmetic residue computations are not mislabeled performed TL.
For normalized signed carry C_J=K_i/Q_i, dividing by nonunit Q_i
costs extra raw depth v3(Q_i) to read the valuation-sensitive
quotient; the receipt retains the raw integer numerator and scale
and never infers an unpaid quotient.

A decisive hostile control even for the COMPLETE depth-two rank
innovation tape AND final exact ranks:

    w=(1,38), u=(37,2), (n,V)=(2,39),
    C_w=5, C_u=3+2^37.

Both are legal at their independently marked source cylinders.
At every cut W residues agree modulo 36; hence all joint and
ternary rank phases agree, and even the shallower paid mod9
cleared-carry numerator masks in this example agree. The full
signed defect tapes differ and reconstruct their own distinct
words. This falsifies a finite phase-only reconstruction.
Do not use the count I or J, the potential, or the positive norm
as a substitute for the raw action/carry, or as a measure of
the causal cost of actual source evolution without a theorem.

## PI-07. What would close the fixed-source proof?

PI-02–06 are compulsory one-sided constraints valid on their
declared domains, including genuine actual integer trajectories.
They do not rule out a hypothetical survivor paying its innovation
obligations through history. The norm and density are defined
relative to the PA substitution, and no upper budget has been
derived from the original marked seed. The moving-source sharp
family shows why mere rank inequalities cannot supply that budget.
The unresolved discriminator is a source-authenticated constraint
linking high innovation density or accumulated signed defects to
finite reserve or necessary descent, incorporating the carry,
source cylinder, and receiving altitude. A legitimate candidate
must survive the paid masks, equal-rank carry alias, root and
moving-source sharp families; no arbitrary-reservoir or stationary
conjugate model can be silently imposed.

Source pins: [PA #1159](https://github.com/femboy2112/SUCC/pull/1159)
and [SF #1158](https://github.com/femboy2112/SUCC/pull/1158);
[FR #1121](https://github.com/femboy2112/SUCC/pull/1121) exact
55/34 floor-13 gate reconstructed from its original OM factor;
[AX1–2](../../../docs/ascensio/AFFINE.md),
[AO2–3](../../../docs/ascensio/OBSERVERS.md).
Sibling #1160–1161 have separate source spectral/anchor premises,
not silently imported or merged here.
