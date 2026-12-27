# PRINCIPIA COERCIVITATIS REGENERATIVAE

**Macaroni Press I · research draft · no universal conclusion.**
The question is whether a positive integer can keep buying above-critical
regeneration from its own history. Sections 2 and 4 give a local reserve
and a quantitative restriction on recharging it. Section 5 attacks the
remaining cases. See [contract](CONTRACT.md), [receipt](receipt.json)
and [source commits](sources.json).

## 1. Normalizations and a weaker sufficient test · proved conditionally

Write T for the shortened map (3x+1)/2 on odd inputs and x/2 on even
inputs. One odd-to-odd accelerated letter v consumes v shortened dates.
A maximal return is the shortened word 1^a 0^e, or a−1 letters 1
followed by v=e+1. If x+1=2^a t with t=3^b u, gcd(u,6)=1, its odd run
has T^j(x)+1=3^j 2^(a−j)t for 0≤j≤a. Thus e=ν₂(3^a t−1)≥1, and
for y at its end and y+1=2^a' t' we have

    2^(e+a') t' = 3^a t + 2^e − 1.
    2^(a+e) y = 3^a x + (3^a − 2^a).

With h=ν₃(2^e−1), b'=min(a+b,h) off the tie. On the tie divide
through by 3^h to get b'=h+ν₃(u+(2^e−1)/3^h). Even e gives
h=1+ν₃(e) by cubing 4 and lifting, odd e gives zero. PCC.run
retains the full tie, complementary units, paths, both clocks and lift.

For genuinely joined returns sum d=2a−3e, g=2a'−3e and w=5g−a.
Writing K=Σa and A=Σ(a+e) gives

    D = 5K−3A = 2(a₀−aₘ)+Σg,
    Σw = 5D−K+10(aₘ−a₀),    5d−a = 9a−15e.

The homogeneous critical debt per odd input is 5−3 log₂3,
approximately 0.2451125. Actual growth includes the positive affine
correction. With all odd inputs ≥33 the product of (3+1/x) over the K
odd dates is ≤(100/33)^K. Therefore D≤C+K/5 implies

    x_end/x₀ ≤ 2^(C/3) [(100/33) / 2^(8/5)]^K.

Indeed A≥8K/5−C/3, and 256·33^5−100^5=18,660,608.
A nonnegative potential paying w suffices with C=2a₀+H₀/5. It even
suffices to bound 5D−K above along any cofinal sequence on each
hypothetical surviving orbit. Every positive odd and even run is finite,
so K→∞ there, forcing positive integers to tend to zero along those
cuts. This rules out both escape and cycling under the hypothesis.
Initial halving terminates. The complete ordinary trajectories for
1..32 are in the receipt, with at most 111 steps and independent
odd-subsequence checks. An unconditional pointwise bound of this
kind still needs proof. Finite retrospective maxima are circular.

## 2. A constructible reserve on recurring edges · proved

At the current x take a,e,t as above. Set P=2^(a+e), R=3^a,

    f=(R−P)t+2^e−1,     N=floor((ν₂(f)−1)/(a+e)).

For f=0 set N=infinity. N counts exactly the consecutive returns
starting here with this pair (a,e) and landing rank a, including a
last landing even if the next exit changes. To see this, hold the
template fixed at any input of rank a. If its actual exit h differs
from e, ν₂(f)=min(e,h) by subtraction of 3^a t−1 and P t−2^e.
If h=e then f=2^e(y−x), whose order is e+min(a,a') when a' differs,
and at least e+a+1 otherwise. In the matching case the same expression
at y equals Rf/P. Induction proves the assertion, including the fixed
point exception. No future hit time enters the calculation.

Take H(x)=(9a−15e)N if R>P, zero otherwise. Expansion gives e/a <
log₂(3/2)<3/5 and f>0, so H is finite and nonnegative. On every
expanding edge whose next pair agrees, w=H(x)−H(y) exactly. More
generally for that fixed template continued until the first failure of
the landing-rank test, this is the minimal nonnegative budget on its
matching edges (pay the same positive price N times). A move to a
different template may require new credit. Keep its **signed** charge

    r = w − H(x) + H(y),    Σw = H(x₀)−H(xₘ)+Σr.

It vanishes in expanding interiors. Contracting words may still have
positive relaxed price, e.g. a=17,e=10. A fixed return there requires
an actual odd positive t=(2^e−1)/(P−R). Clearing each tested pair
does not clear unbounded pairs. Bounding cumulative r without terminal
reserve is sufficient and unproved. Retaining H(xₘ) gives an exact
reformulation. The result so far pays interior edges only.

## 3. Necessary observer size and initial budget · proved obstructions

* On the exact t quotient, 83→47→121→91→103→175→445→167 is
  joined, all inputs above 32, and returns to t=21 with total w=28.
  The ranks are different. Even a zero net rank correction fails to
  detect the projected cycle with supplied sources
  47,121,91,103,351,83 and supplied terminal 47. Its local scores
  sum to 3, rank seams to zero, final J to −35,389,440.
  PCC's old [11,55] example sums to zero for the relaxed score.
* At b'=2 in PCC's prescribed-rank family x=2^(a'+3)·3−3,
  the edge alone costs 10a'−31. Both ends can be arbitrarily high.
  Any universal initial reserve has limsup H₀(x)/log₂x ≥10.
* Even if the ranks at both ends are fixed, arbitrarily many genuine
  consecutive positive scores survive any prescribed finite modulus M.
  Choose a≥2 with (3/2)^a=1 modulo the prime-to-6 part of M
  (a multiple of the unit order suffices). Set e=1, D=R−P>0,
  C=R−2^a. D is prime to 6M. Take L a positive multiple of 3PM
  with P^n L=C modulo D and L≤3PMD. For 0≤j≤n set

      x_j = (P^(n−j) R^j L−C)/D.

  These are integers since P≡R mod D. In x_j+1 the subtracted term
  is 2^a. Hence a is exact, b=0, and t≡−1/D mod M at every date.
  The affine recurrence and odd endpoints prove e=1. These positive
  states increase strictly and can start above 32. Every seam is true.
  At a=2 this is the −5 shadow, with L=24M. Its n+1 states must all
  be distinguished by any sound potential graph carrying the trace,
  even if states are assigned from histories. For fixed a and M this
  costs at least log₂(x₀)/(a+1)−O(1) states. Fixed local windows
  and finite phase cycles give no uniform bound. This result does
  not exclude an unbounded, input-dependent reserve.

## 4. Consecutive switch theorem · proved on selected positive histories

Use three consecutive runs of possibly **different composite templates**,
indexed 0,1,2. Each template is any nonempty word of full returns,
with (A_i,K_i,C_i) from chronological composition. Assume expansion
D_i=3^K_i−2^A_i>0, and n_i≥1 actual copies. Write

    P_i=2^(n_i A_i), R_i=3^(n_i K_i), p_i=−C_i/D_i,
    F_i(x)=D_i x+C_i, M=max_i(D_i+C_i),
    P_i L_i=F_i(x_i), R_i L_i=F_i(x_(i+1)), Q=max_i L_i.

Both equalities follow by iteration about p_i. Coprimality makes L_i
a positive integer (even at odd boundaries). Conversely the odd
endpoint test and divisibility certify the actual path. For a fixed
parity word each input has exactly one residue mod 2^A, by solving
the successive parity constraints, equivalently by the invertible
odd multiplier of its mark. The terminal parity specifies one more
bit. The multiplied mark for n copies is (nA,nK,C(R−P)/D).
Hence requiring even L is precisely that odd-endpoint cylinder.

Assume adjacent poles differ. At seam i=1,2 put

    d_i = D_(i−1) C_i − D_i C_(i−1),
    z_i = D_(i−1) P_i L_i,     z_i−d_i = D_i R_(i−1) L_(i−1).
    Z_i = z_i/d_i = (x_i−p_i)/(p_(i−1)−p_i).

This is a common normalization even if the ordered pairs of templates
never repeat. Taking N=z₁d₂−z₂d₁ and X=x₁, Y=x₂ yields

    min(P₁,P₂) min(R₀,R₁) | N,       |N| ≤ 2 M^4 Y.

Indeed z_i is divisible by P_i, and one may subtract d_i on each
side for the ternary comparison. Use |d_i|≤M² and z_i≤M²x_i.
A distinct signed high quotient survives division. In particular

    N ≠ 0   ⇒   32 M^28 Q^7 ≥ X².                         (I)

Proof. Bound the product of minima below by the least of
X²/(L₀L₁), XY/(L₀L₂), XY/L₁², Y²/(L₁L₂), since D_i≥1.
The last three cases give X≤2M^4 Q², sufficient for (I).
In the first, R₁≤P₁^(8/5) since 3^5<2^8 and K₁≤A₁. Thus
Y≤(MX)^(8/5)/L₁^(3/5), and X^(2/5)≤2M^(28/5)L₀ L₁^(2/5).
Raise to the fifth power. Using a sharper rational r≥K₁ log₂3/A₁
in (1,8/5] gives exponent (2−r)/(3−r) in place of 2/7.

**Zero audit.** If N=0, then X≤2M² or R₁/P₁≤2M⁴. Indeed
Z₂−1=(R₁/P₁) Z₁ (p₀−p₁)/(p₁−p₂). For X>2M², |Z₁|>2,
and each nonzero pole separation lies in [1/M²,M²].
Therefore for any fixed finite expanding dictionary, choose the
largest n with (3^K/2^A)^n≤2M⁴ across its templates (zero allowed).
This is a terminating integer loop. In the zero case at large X,
L₁≥X/2^(n·max A). Thus **every** triple with distinct adjacent
poles leaves Q at least a computable positive constant times X^(2/7).
No assumption that a formal rational code is a positive integer.
In particular an infinite expanding concatenation over this dictionary
with adjacent switches and uniformly bounded L is impossible. The
states grow without bound by the least expansion ratio. Scalar height
alone for one run allows bounded L at arbitrary height.

## 5. Second attack · reduced determinant for alternating runs

For ranks 3,2,3 with e=1 and arbitrary positive copy counts, the poles
are −19/11,−5,−19/11. Opposite orientations prevent zero. In the
notation above, Z₁=11(X+5)/36 and Z₂=−(11Y+19)/36. Direct reduction
shows **the same modulus** divides 11(X+Y)+74 (both numerators
are divisible by their respective P and become the same constant
modulo their respective incoming R after orienting). At X≥33 this
positive number is ≤25Y. Thus

    X ≤ 25 Q²    or    11^15 X^14 ≤ 30^15 Q^29.

The three mixed or late minima give the first alternative. In the
early case use R₀P₁≥11X²/(L₀L₁), Y≤(X+5)^(16/15)/L₁^(1/15)
by 3^5<2^8, and 25(38/33)^(16/15)<30 by powering.
In particular Q≫X^(14/29), and Q>X^(2/5) already for X>25^5.
The improvement is a lower bound on unspent affine quotient on
at least one run, with its **entry** X measured at the first switch.
It gives no sign on the next renewal. Treating L as spent energy
would reverse the logic. The probe includes a deliberately small
first residual 876 at 229638139 where the next two are large.

**Remaining gate.** A lower bound on the residual restricts repeated
near-saturation. It permits many short unrelated episodes, which can
all have positive surplus. Control signed resets for those episodes,
including contracting positive-price marks, or exclude their least
sources by co-terminal rewinds. Finite triple tests do neither.
