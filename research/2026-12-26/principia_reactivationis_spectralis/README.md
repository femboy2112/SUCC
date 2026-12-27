# PRINCIPIA REACTIVATIONIS SPECTRALIS
## A carried Walsh–Gamma–Oily transport theorem

2026-12-26 · research-only · stacked on RIGIDITATIS SPECTRALIS #1098.
All finite formulas are exact. The code language is restricted, the receiver
experiment a declared encoding, and the masked Talisman port a comparison.
No assertion of normality, global Collatz convergence or selected-history
coercivity. See CLAIMS, PROVENANCE and VALIDATION.

### 1. Native order-raised Gamma mixer (RX-01)

Use RS's authentic source chart J>=0, width t+1, ordered lanes a=(1,4,5,6),
d_(j,a)=8(J+j)+a, normalized y=x/d, Walsh W as in RS, W W^T=4I.
Write w_j=(A_j,beta_j)=W y_j and g_j=(A_j-A_(j+1))/15; RS
retains A_0 and all three beta at every age. The source quotient loses
3(t+1)+1 dimensions if those variables are dropped. Put q=1/16,
gamma_r(s)=(s)_r/r!, G_s=(1-qS)^(-s), S the causal zero-filled shift.
All powers here act in the truncated history algebra, not a choice of
new basis or new clock.

The exact native raw coefficient mixer from age l=j-r to j is

    M_(j,l) = (1/4) W diag(d_(l,a)/d_(j,a)) W^T
            = I - 8r K_j,
    K_j = (1/4) W diag(1/d_(j,a)) W^T.

Using r gamma_r(s)=s gamma_(r-1)(s+1), summing the full finite history gives

    w'_j = (G_s w)_j - 8 s q K_j (S G_(s+1) w)_j.
    m_j = -8 s q K_j (S G_(s+1) w)_j.

Thus the complementary reactivation is a **raised Gamma order**, not
an independent noise term. The exact visible force is

    g'_j = (G_s g)_j - A_0 gamma_(j+1)(s) q^(j+1)/15
           + (m_(j,0)-m_(j+1,0))/15.

Proof: commute the forward difference through truncated G_s; the
extra convolution at j+1 is precisely the origin boundary. Then take
the difference of m. The formula holds for all rational/real shape s
as a finite polynomial in s. The two computations in reactivation.py
compare the order identity applied via native Oily CCa.order to the
original RS.raw_gamma, cell by cell, including beta, origin and raw
coefficient result. Inversion by order -s is exact on the full chart;
no claim that the compressed force has this inverse.

### 2. Quantified reactivation and the anchor obstruction (RX-02)

Let D=8(J+j), d_min=8J+1. The off-diagonal first row of K_j is

    kappa_1 = (1/(D+1)+1/(D+4)-1/(D+5)-1/(D+6))/4
    kappa_2 = (1/(D+1)-1/(D+4)+1/(D+5)-1/(D+6))/4
    kappa_3 = (1/(D+1)-1/(D+4)-1/(D+5)+1/(D+6))/4.

They are strictly positive: first two group positive reciprocal
differences; the third compares
3/((D+1)(D+4)) > 1/((D+5)(D+6)).
Pairwise reciprocal differences give component bounds
(6,4,3)/(4 d_min^2), whose Euclidean norm sqrt(61)/4<2.
The asymptotic weights are (3,2,1)/2 since expansion at infinity
cancels the constant term. In particular ||kappa_j||_2<2/d_min^2.

For purely complementary input A=0, the causal convolution bound
sum_r |gamma_r(s+1)|q^r <= (1-q)^(-(|s|+1)) follows termwise from
|(s+1)_r| <= (|s|+1)_r for real s. Difference has operator norm <=2.
Hence, uniformly in finite width,

    ||g'||_2 <= 32 |s| q / (15 d_min^2 (1-q)^(|s|+1)) ||beta||_2.

This is a normalized Walsh contrast-to-force estimate (not raw
coefficient energy, selected history, or the anchored upper-raw metric).
The j=0 contrast beta_1=1, all else zero, provides exact nonzero
reactivation for s>0 at every later age: A'_j=-8 s q gamma_(j-1)(s+1)
q^(j-1) kappa_(j,1)<0. Thus the native kernel is not Gamma-invariant.

RS's upper_raw variation v obeys v_(j+1)=16v_j-g'_j. Starting at zero,
telescoping gives

    v_j = A'_j/15 + sum_(k=1)^(j-1) 16^(j-1-k) A'_k
          -16^(j-1) A'_0/15,

so here |v_j|>=16^(j-2)|A'_1| for j>=2. This refutes transfer of the
uniform O(J^-2) force estimate to the forward zero-origin response
without a complementary anchor. With terminal-zero reference instead,
v^R_j=sum_(k=j)^(t-1)16^(j-k-1)g'_k, and

    v^F_j = v^R_j - 16^j v^R_0;   ||v^R||_2 <= q/(1-q)||g'||_2.

The homogeneous mode is carried, not deleted. The reciprocal anchor is a
comparison solution, not a permitted resetting of the authentic source.
The unbounded ratio with width arises in a declared coefficient
perturbation, not necessarily an admitted selected BBP orbit.
RS frozen regular-chamber coercivity measures the resulting v, so this
obstruction cannot be dismissed by relabeling the quotient energy.

### 3. The four Walsh words as Oily-Macaroni time symbols (RX-03)

Encode +1 as 1 and -1 as 0 in lane order (1,4,5,6). W is symmetric:
its four columns are I=1111, L=1100, M=1010, R=1001. These words
are exactly the first-1 even-weight words, an affine F2-plane, a Klein
four under XNOR with identity 1111. This statement concerns signs only.

For the shortened Collatz step T(x)=x/2 (even), (3x+1)/2 (odd),
write a chronological parity word left to right, NOT binary integer
digits. A step at time j transforms the affine mark (k,C) to
(k+1,3C+2^j) for odd and (k,C) for even, with elapsed time j+1.
The full endpoint satisfies 2^A y=3^k x+C. Because 3 is a binary
unit, each prescribed parity word selects exactly one residue mod 2^A:
inductively each new parity chooses one of the two lifts. The odd
endpoint chooses one further bit. Thus each odd-sewn block maps the
lattice x=x0+32h to y=y0+2*3^k h, retaining h.

| label | odd valuation word | k | C | x0 mod32 | y0 | residue mod 3^k |
|--|--|--:|--:|--:|--:|--:|
|1111|(1,1,1,1)|4|65|31|161|80|
|1100|(1,3)|2|5|19|11|2|
|1010|(2,2)|2|7|1|1|1|
|1001|(3,1)|2|11|29|17|8|

Derivation: positions of 1 are starts of odd accelerated segments;
their successive differences, including terminal position 4, are the
CCa valuation word. This exactly recovers CCa.mark and lattice (not a
new analogue). The three contrasts exhaust two-part positive
compositions of 4 and their C=3+2^j for j=1,2,3. I has four odd steps.
On the actual minimal inverse/sibling rail SK.I, SK.S from #1099, the
blocks have sibling heights (0,0,0,0), (0,1), (0,0), (1,0) at the
representative seeds. These heights need not be constant on all
cylinders; the general routine calculates, rather than assumes, each.

For concatenated labels b_0,...,b_(m-1), concatenate TIME words, which
is equivalent to concatenating valuation words because endpoints are odd.
The algebra is noncommutative affine composition:

    K=sum k_b, A=4m, C_(j+1)=3^(k_b) C_j+16^j C_b.
    x=x0+2^(4m+1) h, y=y0+2*3^K h.

The carry mark includes every power, chronological step, quotient,
and block boundary. It is exactly CCa.mark and CCa.lattice.
This is not concatenation of source integer digits.

### 4. A ternary suffix decoder with rank (RX-04)

Given any finite concatenation in this language, retain total odd-step
count K and terminal residue r=y mod 3^K (equivalently C*16^(-m)).
The number of blocks m need not be separately supplied. For K=0 empty;
K odd or negative is outside language. For positive even K:

* r mod9=2 -> 1100; r mod9=1 -> 1010.
* r mod9=8, K=2 -> 1001.
* r mod9=8, K>=4, r mod27 not 26 -> 1001.
* r mod9=8, K>=4, r mod27=26 -> 1111 if r mod81=80; otherwise reject.
* Other residues reject.

Proof: 1111 implies -1 mod81. The ambiguous 1001 has predecessor
(16y-11)/9; this is zero mod3 exactly when y=-1 mod27. With K>=4 a
1001 suffix necessarily has preceding odd transitions, so its predecessor
must be a ternary unit: every accelerated odd output is a unit mod3.
Therefore the ambiguous overlapping mod9 port is separated by the next
ternary digit, conditioned on remaining rank. Subtract the chosen C_b
and divide by 3^(k_b) to obtain

    r_prev = (16r-C_b)/3^(k_b) mod 3^(K-k_b).

Check the congruence and the interior unit when rank remains. Repeat.
This decreases K, proves uniqueness by induction, and reconstructs
m, all CCa marks, and the complete word. Conversely a successful
sequence recomposes the original residue; every word has a positive
odd-sewn binary cylinder. Given exact positive odd y, reconstruct
x=(16^m y-C)/3^K, reject invalid positive source/cylinder, retain h.
No extra assumption of finite Collatz convergence.

K is essential: y=161 is reached from x=31 via 1111 (K=4) AND x=285
via 1001 (K=2). The latter has initial source divisible by 3, allowed
at the beginning but not at an interior odd endpoint. This is a real
rankless alias, not a numerical accident. At K=2,4,6,8,10 the number
of codewords is 3,10,33,109,360: N_K=3N_(K-2)+N_(K-4),
N_0=1, N_negative=0. Exactly N_K residue classes decode.

### 5. Two native geometries and the missing language (RX-05)

On U=Z_3^times, define phi_b(z)=(3^(k_b) z+C_b)/16.
The affine maps are strict 3-adic contractions on U. Their images are
disjoint: the two rank-2 contrasts 1100/1010 occupy separate mod9
residues; 1001 has two mod27 residues other than 26; 1111 occupies two
mod243 residues reducing to 26 mod27. Counting mod243 gives 18,18,18,2
classes (56/162=28/81 of unit Haar measure). On these interior maps
the choice is unambiguous even without the finite total rank, unlike
the root boundary above. Iterated nested images (reverse ancestry,
not the forward orbit limit) form a compact arithmetic fractal.
Its dimension d solves 3*3^(-2d)+3^(-4d)=1:

    d = -log((sqrt(13)-3)/2)/(2 log 3) = 0.54376017345...

For completeness: the disjoint compact first-level images have positive
separation delta, U has diameter one, and each cylinder is a similarity
of ratio product r_b with r_b=3^(-k_b). Iterating the sum-of-diameters^d
identity gives the upper bound. Assign mass product r_b^d to cylinders.
At scale epsilon take the first cylinders of diameter <=epsilon.
If one such cylinder meets a ball of radius epsilon its mass is
<=epsilon^d. If several meet, their longest common prefix has diameter
<=epsilon/delta by separation of its distinct children (ultrametric).
Thus any ball has mass <=delta^(-d)epsilon^d, giving the reverse bound
by summing over covers. This is a dimension of the restricted nested
code, not integer density, orbit dimension, or the dimension of all
Collatz trajectories.

On the binary time side, m labels specify 4m usual binary parity bits
and an odd terminal. Among odd seeds modulo 2^(4m+1) exactly 4^m of
16^m lie in this aperture: conditional Haar mass 4^(-m). The infinite
word set has binary parity cylinder dimension log(4)/log(16)=1/2 by
the same cylinder measure proof, and Haar mass zero. These are
different place metrics; no isometry asserted. The reference interior
Haar ratios 9:9:9:1 are not an empirical distribution of trajectories.

To avoid projecting arbitrary histories onto this thin language, any
four-bit time block is encoded losslessly by (Walsh label, first-bit
flip, last-bit parity correction). Force bit0 to 1, retain flip; flip
bit3 if necessary for even total weight, retain flip. Reverse both
operations. Preserve actual initial/terminal parity, all lengths and
carry; do not interpret arbitrary flagged blocks as the accelerated
Walsh sublanguage. A time block may cut an unfinished odd segment and
requires its boundary state. This simple 16-state completion is not
a proof that flags dissipate.

### 6. Native Gamma delayed scalar emission (RX-06)

The columns of W are the four sign words. At each marked age l<t
choose one actual source lane a_l (1,4,5,6) with normalized coefficient
y_l=e_(a_l), so aggregate A_l=1 and beta is its column complement.
Set age t to zero. This is a declared comparator signal in the
authentic marked denominator chart, not the actual fixed BBP coefficient
sequence. Original g knows the boundary only, not the lane choice.
After raw Gamma the observable aggregate is

    A'_j = 1_(j<t) + sum_(l<j) gamma_(j-l)(s) q^(j-l)
                                  d_(l,a_l)/d_(j,a_l).

From visible g' plus carried A'_0=1 recover every A'_j by difference.
At j=1,...,t subtract known earlier terms and own known aggregate. The
residual is exactly s q d_(j-1,a_(j-1))/d_(j,a_(j-1)).
These four values are distinct for sq!=0, since d_(j-1,a)/d_(j,a)
=1-8/d_(j,a) strictly increases with a. Their pairwise absolute gaps are

    8 |s q| |a-b|/(d_(j,a)d_(j,b)).

Hence a lag-one exact decoder recovers all lanes by induction,
including the last from the extra terminal cell. This is bona fide
native Gamma reactivation of previously invisible information; the
full input is separately recoverable through G_-s on coefficients.
The decoder retains each residual, candidate value, gap and recovered
symbol, and uses RX-03/04 to recover all Oily marks. Exact rational
shape, signed shape, different q, and fresh mixed-input holdouts are
tested. The original four lanes are still independent coordinates;
without the one-hot unit signal constraint the scalar quotient remains
dimension-deficient. Without terminal cell, differing last symbol
aliases; s=0 or q=0 kills separation. The gap decays as J^-2 at
fixed order/lag; finite-error decoding needs carried error propagation.

### 7. Talisman masked sewing (RX-07)

Use donor CT.birth_bound(K) to obtain an actual source clock n at
which 3^K divides the raw lane denominator D. CCa.talisman_rows
recovers full same-source R=15 P_n, checked against the inherited Duck
lifted orbit. CT.masked_ternary(R,C,3^K) recovers C mod3^K
through the exact signed same-source turn, retaining raw R, D, all
lanes, source clock, and the supplied mask C. Multiply by 2^(-A)
mod3^K to get the terminal residue; RX-04 decodes the word. The mask
is the comparator's exact CCa chronological carry, not a secret
learned from looking at unmodified Talisman. The signed CT journal
retains all native summands, high terms, interdigit carries and
quotient; its full value is C. Exact source probes K=2,4,6 at
n=11,92,821. Neither the exponentially growing birth bound nor this
masked readout proves endogenous selected-history control.

### 8. Next falsifiable target (RX-08 OPEN)

For arbitrary actual selected BBP/Gamma histories, derive a mechanism
that correlates three complementary Walsh coordinates, origin, flags
and anchor against the full reciprocal carry, rather than choosing
one-hot emissions or resetting the anchor. Test actual admitted
histories separately from interventions. Seek a bound on the
homogeneous-mode excitation under authentic Gamma/Talisman coupling,
uniform in a growing chronological window. For Collatz, determine the
actual conditional frequencies/return-time tails of Walsh aperture,
of forbidden words, and of seam carry states under a faithful integer
carrier; finite frequency observations cannot certify termination.
Unrestricted ternary decoding from only four Walsh words is refuted by
the missing binary information and rankless alias. Any proof of
universal return requires control of the entire completed language and
cannot just use the two nice rails. No proof of pi normality or Collatz
is supplied.
