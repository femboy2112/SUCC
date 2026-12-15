# PRINCIPIA PHASIUM LIMITIS — cyclotomic resolution of ternary boundary shells
## RN-55–60 | 2026-12-14 | PROVED LOCAL, coverage OPEN

Author cue: the former roots-of-unity decoder rings should distinguish
different roots in the same boundary shell. Read AGENTS.md, docs/METHOD.md,
[DG-122–127](../../2026-12-12/principia_diagonalis/CYCLOTOMIC_FELLOWSHIP.md),
[DG-128–134](../../2026-12-12/principia_diagonalis/CYCLOTOMIC_DECODER_RINGS.md),
[RN-17–21](TERNARY_ROOTS.md), and [RN-46–54](ADELIC_BOUNDARY.md).
The inverse-history range, lifetime, and whole-block grade compilers
are used as proved local ingredients. The parity conjugacy, root-of-unity
decoder, finite capture theorem, and arithmetic source gate are inherited,
not new priority claims. This joins those instruments to the marked
boundary and proves a fiber-product identity, a finite conductor window,
and reciprocal phase/height laws. No physical quantum assertion.

### RN-55 — two clocks, exact shell × marked phase factorization

Fix y=1. Let R_L be the set of positive odd multiples of 3 whose FIRST
accelerated return to 1 is after L>=1 steps. Write the gaps of the actual
chronological path as a_1,...,a_L and A=sum a_i. Each gap encodes the
shortened T-word 1 0^(a_i-1), so the concatenated word w has A bits and
L ones. Let K be its big-endian binary integer and

    theta(n) = (3K+2)/(3*2^A),
    zeta(n) = exp(2 pi i theta(n)).

The terminal suffix is the cycle's phase 2/3 at state 1. This is precisely
the DG-122 phase chart. Because the terminal odd predecessor is not 1,
a_L is even and >=4: 2^a_L=3x+1 with x>1 and x odd. Hence K is divisible
by 8, and v2(3K+2)=1. The reduced phase denominator is exactly
3*2^(A-1). Equivalently the first shortened entry into {1,2} is at A-1,
one tick before arrival at 1. A root with a fixed first-hit clock L has
an exact primitive marked phase in Phi_(3*2^(A-1)); the order depends
on the binary clock A, not merely L.

**Theorem.** Restrict to finite prefixes from 1 to n in R_L, in reverse
chronological gap order, followed by arbitrary infinite legal inverse
tails. Their joint boundary and phase image is

    { (Z,zeta(n)) : such a marked prefix and tail }
        = (3^L Z_3^x) × { zeta(n) : n in R_L }.           (1)

Proof: RN-50 gives the exact boundary shell for each individual root
prefix. In detail, fix ANY Z in 3^L Z_3^x and let A,S_L be the fixed
prefix. The required normalized tail sum is

    u_tail = n - 2^A Z/3^L.

It is a ternary unit (n is divisible by 3), and RN-47 compiles this
exact unit by gaps in 2..7. The source, chronological phase, and
finite depth are unchanged. Conversely every continuation of this
root prefix has valuation L by RN-50 and the same chronological
phase through its actual first-hit terminal word. This proves (1).
The tail's boundary sum is determined by the joint mark but its
infinite history still has continuum multiplicity, by RN-47.

Within R_L the exact marked phases are injective: equality gives
the same non-dyadic infinite parity tape, hence the same Z_2
state by the parity cylinder theorem DG-08/128 (or decode the
identical finite prefix and terminal anchor). The mark can be
decoded exactly by integer inverse branches, not numerical
trigonometry. Therefore for EVERY point of a shell the marked
phase set is identical. There is no residual selection of a
specific source by the value Z alone. The only coupling in this
set-theoretic image is the shared clock L; (1) does not prescribe
a probability law, nor is it physical entanglement.

If one permits arbitrary repetitions of the 1-cycle in the prefix,
depth L is a padded depth, not first-hit time. A root's single phase
then recurs in multiple depth shells. The first-hit restriction is
essential to disjointness of the phase layers.

### RN-56 — conductor alias is real; character resolution is exact

The following literal first-hit examples share a boundary shell and
even a cyclotomic conductor:

    n=69:  gaps (4,3,4), L=3, A=11, theta=1645/3072;
    n=75:  gaps (1,2,8), L=3, A=11, theta=2497/3072.

Both live in Phi_3072 with boundary shell 27 Z_3^x; the whole
shell is attainable for each. They are not the same phase. Even
adding the binary growth grade r=v2(n+1) can fail: n=261 and 273
both have L=8,A=21,r=1 and respective phases 1698541/3145728
and 2022637/3145728. These are positive terminating controls.
Equal shell, conductor and growth grade do not imply equal source.

Let F be any finite collection of distinct certified roots
inside one shell. Let M be a common multiple of their reduced
phase denominators (e.g. 3*2^max(A-1)). Represent each with a
distinct integer p_n mod M. The full harmonic bank has matrix

    V[h,n] = M^(-1/2) exp(2 pi i h p_n/M), 0<=h<M.

Then V* V=I, directly from the finite geometric sum. The diagonal
unitary U|n>=zeta(n)|n> has exact projector for the source n:

    P_n=(1/M) sum_(h=0)^(M-1) zeta(n)^(-h) U^h.

On the declared finite bank it is rank one; unattested labels are
not magically added. This is a marked cyclic-character decoder,
not a rational polynomial selecting one Galois conjugate. It avoids
the DG-129 irreducibility obstruction by using the marked complex
coefficient ring. The actual proof and implementation can work
with integer exponents modulo M rather than floating-point phases.

For any normalized weights w_n>=0 over F, define the SOURCE-MARKED
phase signal f_h=sum w_n zeta(n)^h. It obeys

    (1/M) sum_h |f_h|^2 = sum_n w_n^2.

Thus all distinct-source cross terms cancel in the *complete*
harmonic bank. The shell-only signal, treating every mark as one
label, instead has power 1. The reduction 1-sum w_n^2 measures
the pairs the coarse shell had conflated. This is a declared
finite-source contrast, not a probabilistic truth score, a
selected-source decay bound, or a proof of actual path connection.
For the pair 69/75 the exponent difference modulo 3072 has order
256, so a full period of 256 harmonics already separates them
orthogonally. One does not need a numerical approximation to
their complex coordinates to distinguish them.

### RN-57 — logarithmic first-hit conductor aperture from harmonic growth

A terminating source n in R_L has distinct odd states
x_0=n,...,x_(L-1)>1, x_L=1. Any repetition before first arrival
would prevent it by determinism. The exact winding balance is

    2^A = n * 3^L * product_(i=0)^(L-1)(1+1/(3 x_i)).

Since the preterminal states are distinct positive odd integers
>=3, their increasing rearrangement satisfies x_(i)>=2i+3.
Consequently

    0 < A-log2(n)-L log2(3)
      <= (1/(3 log 2)) sum_(j=1)^L 1/(2j+1)
      <= (1/6) log2(2L+1).

The first inequality uses log(1+t)<=t and the last integrates
the decreasing function 1/(2x+1) over [0,L]. Equivalently an
integer-only certificate for the upper bound is

    2^(6A) <= 3^(6L) n^6 (2L+1).                           (2)

This is a refinement of the trivial 2^A<=4^L n bound; no claim
of optimality of the logarithmic window. At a declared height
n<=H and shell L, all genuine first-hit phases lie in rings with

    A <= floor(log2 H + L log2 3 + (log2(2L+1))/6).
    conductor <= 3*2^(A_max-1).

A_max can be calculated by integer-power comparisons to avoid
rounding. The aperture is finite and complete for those n that
actually have first-hit depth L, without assuming universal
termination. With a specified n the permitted A values lie
in a window of length at most (1/6)log2(2L+1); for fixed L
and A there can still be many source aliases (RN-56).
This bounds phase resources, not the unknown depth L for n.

### RN-58 — source-selective finite bank and binary capture

Within n<=H at fixed shell L, compile a complete candidate
phase bank by finite words with L ones, total A<=A_max, last
chronological gap even >=4, and terminal anchor 1. Require all
arithmetic decodes to be positive odd multiples of three <=H
and first hit at L by literal replay. These guards matter: a
formal cyclotomic root may be fractional or have wrong sign.
The aperture (2) proves completeness FOR THE SPECIFIED DEPTH.
The filter is not a proof of existence at some depth for all n.

Given an authenticated candidate root q in this bank, take
b=ceil(log2(H+1)). Matching its first b chronological parity
bits with those of any positive n<=H forces q=n, since parity
cylinders agree exactly modulo 2^b. This is the inherited
DG-127 capture theorem specialized to integral bounded sources.
The first b bits are defined even after terminal entry (continue
the cycle). In phase coordinates, if a candidate has reduced
conductor 3*2^m, then at precision ell>=max(m,b) it lies at
distance at least 1/(3*2^ell) from every binary cylinder boundary.
A strict circular phase-distance comparison within this margin
also authenticates the same n. The source prefix test needs
only b literal T steps, but the generation of a sufficient
candidate bank or a bound on L remains a separate cost.

One can transport the identified bank into the arithmetic
character ring of modulus 2^b using the exact decoder's
source residue. Its finite sum of projectors reads

    indicator(n in bank) =
      sum_(q in bank) 2^(-b) sum_(h=0)^(2^b-1)
                             exp(2 pi i h(n-q)/2^b),

for n<=H. This is a binary source-ID projector, not the
cyclotomic phase itself; both are linked by exact decoding.
A forged source with the same depth, conductor, or boundary
cannot pass the equality. There is no complexity speedup claimed
over direct replay for a known n.

### RN-59 — fixed-boundary cyclotomic accumulation and reciprocal height

Join RN-54 to the earlier circle chart, and fix L>=r>=1 and
Z in 3^L Z_3^x. The RN-54 compiler can be chosen without padded
cycles: if h=L-r>0, start the prefix with inverse gap 4, since
1-Z=1 mod9 for L>=2 and gap 4 leaves a unit residual; compile
the other h-1 gaps >=2. This gives x_1=5>1 and each subsequent
prefix state grows. If h=0, take y=1. Fix the endpoint y=x_h
and prefix. Construct the final inverse whole block (r,s) as
in RN-54, varying s in its exponent class with increment
P=2*3^r. If h=0, integrality of the block forces s>=3 for r>=2
(s=1 cannot make 3^r divide 2^s+1), and s>=5 for r=1
(the root congruence). Thus the first backward gap s+1>=4
is not a padded terminal loop. Every constructed root has
*first* odd-hit depth L and the same normalized Z (compile
the appropriate new tail after changing s).

Write n_s=2^r(2^s y+1)/3^r-1 and n_*=2^r/3^r-1. The
chronological whole block from n_s is 1^r 0^s, with exact
shortened clock r+s, followed by y's actual phase. Hence

    theta(n_s) = 1-2^(-r) + 2^(-(r+s)) theta(y);
    n_s-n_* = 2^(r+s) y/3^r;
    (n_s-n_*)[theta(n_s)-(1-2^(-r))] = y theta(y)/3^r.    (3)

Also v2(n_s-n_*)=r+s. The dyadic phase theta_*=1-2^(-r)
with expansion 1^r then zeros is the actual marked rational
pole: T^r(n_*)=0, n_* has ternary denominator debt r. The
other dyadic expansion must not be substituted. We therefore
have a precise joint limit at the SAME Z shell:

    n_s -> n_* in Z_2;
    theta(n_s) -> theta_* from above;
    n_s -> +infinity in R;
    v3(n_*) = -r, although v3(n_s)>=1.

Every 2*3^r increase of s multiplies the real displacement
by 2^(2*3^r), divides the positive phase displacement by
that factor, and decreases the binary distance by that
factor. The phase label, though injective, gets arbitrarily
close to a nonintegral dyadic boundary in an unbounded
family of positive root sources. Equation (3) is exact
reciprocal winding/height geometry, no physical analogy
required. It does not give a uniform separation margin
without a real aperture, or any route to a separately
specified root n.

### RN-60 — verdict and next discriminator

SURVIVES (PROVED LOCAL): full marked roots of unity distinguish
sources sharing a boundary shell. The conductor does not.
The finite-height, fixed-depth bank is a complete exact
source discriminator, and the fixed-Z pole families give
an explicit obstruction to removing its precision/height
resource requirement. The joint image has exact product
structure at fixed first-hit depth (RN-55); no independent
source constraint is injected merely by specifying Z at
higher precision. The clock couples the two labels, not an
additional claim of quantum entanglement.

The open coverage assertion can now be isolated:

    for every positive odd ternary root n,
    its actual chronological phase lies in the D=3 tower
    with the SAME decoded source n.

Equivalent signed-boundary statement: there exist finite
L,A,w and a shell value Z, and the marked decoder returns
n with actual first-hit chronology. A first-hit root phase
already entails a finite terminal history, so using its
existence as a premise in a termination proof is circular.

The next probe must produce a finite root-phase candidate
for a held-out actual n, then satisfy RN-58's capture gate,
or a smaller authenticated common-future certificate.
Reject (i) equal conductor but wrong mark (69/75, 261/273),
(ii) depth padding, (iii) a fractional dyadic pole with
unbounded-height approximants, (iv) a wrong source with
an otherwise valid boundary, or (v) reference harmonic
cancellation with no selected-source estimate. A phase
match without source identity is AMBIGUOUS, not successful.
Full coverage OPEN.

## Reproduction

Run python3 shell_phase_probe.py with boundary_probe.py in the
same directory. See SHELL_PHASE_RECEIPT.md for exact output and
scope. No changes to earlier imported or canonical code/claims.
