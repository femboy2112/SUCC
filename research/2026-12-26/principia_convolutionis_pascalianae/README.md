# PRINCIPIA CONVOLUTIONIS PASCALIANAE
## Recursive carry-resolved Pascal convolution, Gamma cut states, and mixed apertures

2026-12-26 · research-only stack on POTESTATIS SPECTRALIS #1105.
The user observed that the rank convolution was literally adding
little Pascal triangles together, and requested native recursive
Pascal convolution coupled to Oily-Macaroni, Gamma and Talisman,
retaining all carry. All theorems are finite/local or explicitly
reference-ensemble statements. No claim that Collatz terminates.

### PCP-01. The warped Vandermonde convolution

Use the actual PTX/RX chronological mark (A,k,C), with A shortened
binary time steps, k odd transitions and affine law 2^A y=3^k x+C.
The two one-bit marks are (1,0,0),(1,1,1). First a then b:

    (m,i,c) star (n,j,d) = (m+n,i+j,3^j c+2^m d).

This is associative: for third (r,h,e), both cuts give
3^(j+h)c+2^m 3^h d+2^(m+n)e, with the same clocks. The identity is
(0,0,0). Ordered multiplication matters (01 gives C=2; 10 gives C=1).
The mark is injective on legal words by parent PTX binary replay,
not by rank alone. Define the exact polynomial

    F_(A,k)(u)=sum_(bits length A, rank k) u^C(bits),
    F_(0,0)=1, F_(A,k)=0 outside 0<=k<=A.

Convolution at ANY cut m+n yields

    F_(m+n,k)(u) =
      sum_(i+j=k) F_(m,i)(u^(3^j)) F_(n,j)(u^(2^m)).

Proof: the unique left/right time decomposition yields every word
once; the exponents combine by star. Thus the recursion is coherent
for every finite ordered binary parenthesization. Every coefficient
is 1 in a fixed rank shell since the full mark is injective, although
the projected rank coefficient is binomial. At u=1 it is precisely
Vandermonde; n=1 is PTX's causal Pascal recurrence.

At a declared uniform reference on all words of length m+n and
total rank k, the cut-rank i has hypergeometric mass

    binom(m,i) binom(n,k-i) / binom(m+n,k).

Given i,j, independent uniform words in the two shells sew bijectively
onto that cut class. The joint carry polynomial is the warped product,
not the product with both arguments u. Different parenthesizations
are the same ordered word, not new independent evidence. Code compares
the balanced hierarchy, all cuts, independent chronological enumeration
and inverse replay through total time 12.

### PCP-02. Exact two-place seam and overflow

Given a cut with left (m,i,c), right (n,j,d), write

    c = r2 + 2^m h2,     d = r3 + 3^j h3.

Then parent carry C=3^j c+2^m d obeys

    C = 3^j r2 + 2^m r3 + 2^m 3^j (h2+h3).
    r2 = 3^(-j) C mod 2^m,
    r3 = 2^(-m) C mod 3^j.

Let M=2^m 3^j and divide 3^j r2+2^m r3=M omega+r,
0<=r<M. Since both residues are canonical, omega is 0 or 1, and

    C=r+M(h2+h3+omega).

This is a genuine local binary-ternary CRT overlap carry. Preserve
h2 and h3 individually, omega, and both child marks: the sum alone is
not a general independent record of the seam. At m=4, i=j=2, prefix
1100 gives c=5, suffix 1010 gives d=7. The two residues produce
3^2*5+2^4*7=157=13+144, including omega=1.

At cut m=1, words 0001 and 0100 both have left rank 0, right rank 1,
binary residue 0 and ternary residue 1. They give C=8 and C=2:
same r=2 mod6 but different h3=1 and 0. Thus the local two-place residues
without high quotient are insufficient. No deletion justified.

Given full valid (A,k,C) and cut m, PTX's replay determines the exact
bits, hence both marks and seam. Given an actual integer starting lift
(or exact terminal), determine the actual middle and endpoint by replay.
Our tree retains integer source, terminal, quotient, full trajectory
and every node's mark; odd-sewn nodes are cross-checked against CCa
accelerated valuation words. Arbitrary time cuts may interrupt odd
segments: no silent odd sewing. The tree is a faithful representation
of finite chronological words; it does not itself yield a new
iteration rule or prove decrease.

### PCP-03. Gamma of the ordered Pascal hierarchy

Let mu=delta_(1,0,0)+delta_(1,1,1) in the chronological monoid algebra.
Complete by finite length grades; formal series have well-defined
coefficients at each total elapsed time. Define

    H_s(q)=sum_(N>=0) gamma_N(s) q^N mu^(*N),
    gamma_N(s)=(s)_N/N!.

This is the native binomial order kernel CCa.coefficients, now on the
full marked concatenation monoid rather than just a scalar count.
For arbitrary rational s,t:

    H_s star H_t=H_(s+t); H_s star H_-s=identity.

Proof: associativity gives mu^(*l) star mu^(*(N-l))=mu^(*N)
and binomial formal series multiplication gives
sum_l gamma_l(s) gamma_(N-l)(t)=gamma_N(s+t).
Each fixed word of elapsed N gets the same coefficient; each possible
chronological cut retains its own signed term. At s+t=0 all positive
degree sums cancel but the underlying signed cut terms need not vanish.
This is cancellation of an algebraic report, not erasure of realized
history. The formal operator is not the raw denominator Gamma;
that is treated separately in PCP-04.

For positive shapes s_1,...,s_h and fixed total N, cut composition
(n_1,...,n_h) has reference weight

    product gamma_(n_i)(s_i) / gamma_N(sum s_i).

Coarsening adjacent groups adds their shapes by the same binomial
identity. With total rank K, conditional cut ranks k_i have mass
product binom(n_i,k_i)/binom(N,K) (within their valid lengths). Summing
both gives the fully projected joint coefficient
q^N gamma_N(sum s_i) binom(N,K). The strong object before projection
is the ordered star product of marked factors with every cut recorded.
For individual fixed words the cut law is independent of its bits
under this reference distribution, not inferred for naturally selected
BBP or Collatz histories. For signed shapes it is not a probability.

### PCP-04. Native raw Gamma really sews across chronological cuts

In the actual RS/RX/PTX source chart with J>=0, denominators
d_(j,a)=8(J+j)+a, raw 4-vector x_j and normalized y_j=x_j/d_j,
Gamma acts on raw coefficients as

    x'_j=sum_(l<=j) gamma_(j-l)(s) q^(j-l) x_l.

Cut just before m. Applying Gamma separately in the two child
histories with a reset at the cut gives the wrong upper history.
The missing raw seam at j>=m is

    B_j=sum_(l<m) gamma_(j-l)(s) q^(j-l) x_l.

In normalized coordinates each such term has the exact native
d_(l,a)/d_(j,a) ratio; the Walsh form is the order-raised RX mixer.
The implementation retains all cross terms, original denominators,
full RX boundary/mixed output, visible force, origin and reciprocal
anchor, then compares to RX.order_raised and inverse raw Gamma.
The homogeneous 16^j contribution is not removed.

There is a special finite recursive *state* for integer order. For
s=p>0, cascade p raw vector integrators with zero initial state:

    u^0_j=x_j,
    u^h_j=u^(h-1)_j+q u^h_(j-1), 1<=h<=p.

Their transfer function is (1-qS)^(-p), because each is a geometric
series; passing the 4p raw state coordinates across a cut EXACTLY
replaces all earlier contributions for future raw output. For s=-p<0,
the finite impulse polynomial (1-qS)^p needs the previous p raw
vectors and binomial weights. Shape zero is identity. By induction on
each subtree, passing the terminal state into the next child produces
the same raw output, final state and per-age records for every ordered
parenthesization. This is an exact compression of the *future linear
response* of the earlier history, NOT an invertible compression of
the entire source word. The original chronological tape and anchors
remain in the faithful record.

For q!=0 these 4p dynamic scalar state dimensions are minimal among
linear time-invariant raw realizations of four independent lanes.
Scalar delayed Hankel H_{ij}=gamma_(i+j+1)(s) q^(i+j+1) (i,j>=0)
has rank p: for positive integer p the exponential-scaled entries
are a polynomial in i+j of degree p-1; its p-square coefficient
matrix in powers of i and j has nonzero anti-diagonal from the leading
coefficient and zeros above that total degree. Vandermonde evaluation
at p distinct i,j is invertible. For s=-p, entries vanish past lag p,
and a p-square anti-triangular block has nonzero lag-p coefficient.
Four independent lanes give the tensor product with I_4, rank 4p;
a linear state model's delayed Hankel factors through its state, so
needs at least that rank.

For noninteger rational s, no fixed-dimensional exact stationary
linear raw state exists at arbitrary length: such a realization has
rational transfer function. If (1-qz)^(-s) rational and s=a/b reduced
with b>1, raising to b would have integer pole/zero order divisible
by b at z=1/q, yet equals (1-qz)^(-a) of order -a, contradiction.
Finite windows can of course use the full seam tape. This is not a
lower bound on arbitrary nonlinear/time-varying encoders, and not a
claim that all finite fractional Hankel minors are nonzero. They were
probed through dimension eight for three fractional shapes. It also
does not excuse throwing away chronological history for integral s.

### PCP-05. Opposite aperture recursion and a mixed Talisman port

At a split C=3^j c+2^m d, to recover C mod3^r it suffices to retain
c mod3^max(r-j,0) and d mod3^r; to recover C mod2^e retain
c mod2^e and d mod2^max(e-m,0). This follows from divisibility
and invertibility of the other prime's factor. Recursively apply
these aperture laws down the child tree. An observer seeing the
prefix vanish modulo3^r when j>=r is not entitled to delete its
higher carry; our records keep quotients even at aperture zero.
The binary recursion is an algebraic calculation on known marks:
intermediate local residues are not asserted naturally observed.

PTX's exact interval for fixed A,k is

    L=3^k-2^k, U=2^(A-k)(3^k-2^k), W=U-L.

A binary observer with partial seed x mod2^e for 0<=e<=A
gets C=-3^k x mod2^e from the affine mark. An explicit Talisman
comparison supplies C mod3^r. Let T=2^e 3^r. If T>W, CRT gives
unique C in [L,U], validated by binary replay. Choose the smallest
nonnegative r with T>W. r=0 needs no ternary port at all. This is
a sufficient bound based on an interval, not globally minimal
on the sparse legal carry set. When e=A the seed already determines
the parity word; do not present a ternary comparison as recovering
new independent information in that case.

For r>0 use RX.source_port(r), actual R=15P_n and D divisible by
3^r from CCa/CT, checked against the inherited Duck recurrence.
At every internal node use the SAME source R and the declared
mask C or the scaled child masks 3^j c, 2^m d, so the masked character
addition is exact modulo3^r. The children can report at the reduced
depths above. Source R,D,M and raw lanes, supplied masks, per-node
residue and high quotient are all retained. This is a declared
same-source comparator; no unmodified BBP inference.

Concrete comparison:
  word 11001010 (A=8,k=4,C=157), binary depth 4. Interval is
  [65,1040], width 975. Ternary-only sufficient depth 7; mixed
  depth 4 since 16*81=1296>975. Actual CT birth bound changes
  from clock 821 to 92.
  word 10001000 (A=8,k=2,C=19), binary depth 5. Ternary-only
  depth 6 -> mixed depth 3, actual clocks 821 -> 11.
The clocks are guaranteed birth-bound choices, not minimal clocks
or proved available selected paths. In an end-to-end test the
native multi-hot Gamma decoder supplies the blocks, recursive tree
supplies all arithmetic seams, partial binary seed plus masked
Talisman recovers the carry, and full terminal recovers the source.
No comparator mask or rank discarded.

### PCP-06. Reference drift of the recursive Pascal law

On the uniform finite binary parity-word reference, each of the
2^A words is equally weighted (equivalently uniform binary source
residue modulo2^A, not a fixed integer orbit). The normalized
multiplicative part M=3^K/2^A and additive intercept B=C/2^A obey

    E M=1,    E B=A/4.

First follows from sum binom(A,k)3^k=4^A. Second follows by
B_(j+1)=(3^b/2) B_j+b/2 with next reference bit independent
and fair, giving E B_(j+1)=E B_j+1/4. The mean log multiplier is
A(log3/2-log2)<0 although the arithmetic mean multiplier is one.
More generally, for 0<theta<1,

    E M^theta = m_theta^A,
    m_theta=(1+3^theta)/2^(1+theta)<1,

by strict concavity applied to 1/2 and 3/2. Carry is not zero:
subadditivity of t^theta gives
E B_A^theta <= 2^(-1-theta)(1-m_theta^A)/(1-m_theta).
This is a reference-law bound, not pointwise decrease. Under the
normalized arithmetic multiplier tilt, rank K has binomial law
with parameter 3/4, so the arithmetic mean is supported by a
different reference weighting than typical fair parity words.
A fixed positive integer determines its entire future parity path;
independence across its successive blocks is not proved here.
Do not infer universal stopping, finite-information exhaustion,
or selected Gamma dissipation from these reference moment identities.

### PCP-07. Frontier

Proved: warped Pascal sewing and exact seam carry, Gamma shape
coherence and native integer-state transport, mixed-aperture
comparator, reference moments. Countercontrols: same low seam
residues but different quotient; Gamma split/reset omits real
cross terms; zero total Gamma order may cancel signed cuts without
erasing them; reference mean multiplier is critical.
Next discriminator: prove actual admissible selected arithmetic
paths have a coercive *joint* carry/anchor budget across growing
windows, rather than relying on the reference rank law, an
unobserved mask, or per-place loss of residue information. The
arithmetic carry and child states can reappear; no global monotone
quantity for the ping-pong conjecture or full Collatz is established.
