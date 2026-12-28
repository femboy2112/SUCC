# PRINCIPIA CRESCENTIAE PASCALIANAE
## Integer Dirac zero, roots of unity and native carried second-moment growth

2026-12-28 · OPERATION TALISMAN round 10 · additive research only.
Direct parent [COHAERENTIAE LOGARITHMICAE #1173](https://github.com/femboy2112/SUCC/pull/1173),
commit 4c0298caddb57e69119af04a7428dcf2b721ee3d.
Read-only prior [CONVOLUTIONIS PASCALIANAE #1107](https://github.com/femboy2112/SUCC/pull/1107),
commit c8d6beca09e300656990b7253e279186f3dc34f3 (PCP-01–07).
[Claims](CLAIMS.md) · [Validation](VALIDATION.md).

## Author's premise and proof contract

Leah: the growth metric of the carried Pascal triangle is loadbearing.
"J*0 integer encoding. Its right ... there"; set J*0=0 and inspect the
infinite integer-indexed Dirac polynomial and roots of unity.

**Steelman:** the integer cut supplies an exact uniform *reference*
over positional paths, and the authentic PCP parity monoid supplies
a genuine bijection between full binary residue cuts and finite parity
words. Under this finite reference, Pascal rank weights really are
integer counts, not a probabilistic ansatz. Zero under an explicitly
declared character is a lawful balance condition; it is not erasure
of the marked object. The native selected occupation still requires a
source-to-reference comparison. Derive a second-moment criterion
that is exactly equivalent to the fixed OT-08 gate rather than quietly
strengthening it to untrimmed Rényi-2 exhaustion.

Fixed target: literal zero-origin U_n, four signed BBP taps, all large
X, full good-prime bank, N common starts asymptotic to order X,
d=floor((2/5)log_16 X), M=16^d, inherited CH/MT conditions. We retain
PE/LE/CL comparison, origin impulse, completion seam, paid time
interior and untransported terminal marks. No normality, RH, Collatz
termination or physical claim.

## CP-01 — Integer cut, roots and what J*0=0 can mean (PROVED LOCAL)

Distinguish the additive group algebra (delta_a * delta_b = delta_(a+b),
identity delta_0) from LE's multiplicative positive monoid algebra
(delta_a star delta_b = delta_(ab), identity delta_1). Literal
convolution with delta_0 does not kill an additive measure.
Multiplying by scalar zero kills the scalar report without giving
an inverse. The PE neutral difference delta_1-delta_0 has total mass
zero but is not the zero measure. Preserve which operation is meant.

The additive integer enumeration on 0,...,M-1 has formal polynomial
    J_M(z)=sum_(n=0..M-1) z^n=(z^M-1)/(z-1).
If "integers attached to deltas" means coefficients rather than labels,
the corresponding marked derivative is
    W_M(z)=sum_(n=0..M-1) n z^n=z J'_M(z).
They are different objects. For every nontrivial M-th root xi,
    J_M(xi)=0,       (xi-1) W_M(xi)=M.            (CP-01a)
Proof: multiply the sums by z-1 and telescope. Thus the integer
labels still produce a nonzero weighted trace on a zero of J_M.
The neutral character report never identifies all marked terms.

Evaluation is a ring homomorphism on the finite additive polynomial
algebra. The quotient by (J_M) imposes vanishing at all nontrivial
M-th roots, while quotient by (z^M-1) is the cyclic group algebra
recording residues. These are different quotients; lifting must
retain the integer quotient/winding. The finite cyclic Fourier
transform, using ALL M roots, is invertible. The nontrivial modes
alone omit the total mass, and a single root cannot recover the cut.

For the infinite series, J(z)=sum_(n>=0) z^n=1/(1-z) as a formal
series or analytic function on |z|<1; the weighted series is
z/(1-z)^2. A formal series is not a convergent evaluation at a
unit-modulus root. At xi !=1 the Abel radial limits are
1/(1-xi) and xi/(1-xi)^2, not zero. A normalized Cesaro average
M^-1 sum_(n<M) xi^n tends to zero for xi !=1, a different
operation. Starting at n=1 subtracts the identity from J; no
claim of zeros of the infinite Euler encoding from these finite
polynomials. Root evaluation of a Dirac label concerns the
declared additive character, not an identity of all arithmetic forms.

The multiplicative Euler log LE-01 still has the prime-power atoms
sum_(p,k) delta_(p^k)/k. The map n->z^n is not a multiplicative
character of that monoid. The valid returning character
2^(4h)->xi^h (or n->xi^v_2(n) on the multiplicative monoid)
gives LE-04/05's exact return generator:
    A_q(xi)= (1/8)log(1+c(2-xi-xi^-1)).
This is nonnegative and vanishes only at xi=1 on the root circle.
The full cut's cancellation at NONTRIVIAL roots and the generator's
kernel at the TRIVIAL root are distinct, dual facts. All prime
exits and three off-radix exponent rails are retained under LE.
No arbitrary additive/multiplicative character identification.

## CP-02 — Position-resolved Pascal polynomial from the actual integers (PROVED)

The free labelled cube polynomial is prod_(i<r)(1+x_i).
Two lawful substitutions of the SAME marked cube are:
    x_i -> z^(2^i)   gives J_(2^r)(z);
    x_i -> z         gives (1+z)^r.
The first encodes every ordered binary path as its unique integer.
The second forgets position, retaining only Hamming rank. By
uniqueness of positional expansion, the first has every coefficient
1; the second coefficient at k is binom(r,k). The two projections
are not invertibly identified. For radix 16 each four bits sew:
    J_(16^d)(z)=prod_(j<d) sum_(a=0..15) z^(a16^j)
                =prod_(i<4d)(1+z^(2^i)).         (CP-02a)
This is the integer-encoding coupling proposed by Leah. It supplies
the complete uniform reference law on the positional words.
The marked difference/autocorrelation polynomial J_M(z)J_M(z^-1)
has coefficient M-|h| at integer lag |h|<M; preserve the signed
unwrapped lag before any cyclic quotient. The rank projection's
collision probability is instead binom(2r,r)/4^r by Vandermonde,
whereas full path equality has probability 2^-r. Heavy endpoint
coalescence is not proof of heavy occupation of full paths.

### Native PCP integer-parity reference, not just a toy cube

For the shortened Collatz step T(x)=x/2 if x even, (3x+1)/2 if odd,
a binary parity word w of elapsed A and rank k has
    2^A T^A(x)=3^k x+C(w).
PCP-01 gives ordered mark (A,k,C), sewing
    (m,i,c) star (n,j,b)=(m+n,i+j,3^j c+2^m b).
Identity and associativity follow from affine composition;
01 vs 10 give different C. Keep each ordered mark and all seam
quotients (PCP-02), not merely the rank or terminal congruence.

Every A-word has exactly one start residue modulo 2^A.
Proof: by induction fixing length A prefix gives a residue class
x0 + t 2^A; after A steps its image differs by 3^k t, an odd
multiplier, so the two lifts modulo 2^(A+1) give the two next
parities. At A=0 the empty word has all residues mod1. The same
unique seed is -3^(-k) C(w) mod 2^A. This argument works on
all integer lifts (restrict to positive starts for positive orbits).
Hence uniform counting on ANY complete consecutive 2^A-cut of
integers yields exactly the binomial rank distribution and uniform
full paths. A longer consecutive interval has q full periods and
r leftover starts; counts q*binom(A,k) plus the explicitly counted
remainder. This is a genuinely integer-derived binomial law, not
an assumed stochastic law of a single integer orbit.

PCP-03's formal Gamma shape gamma_A(s)=(s)_A/A! multiplies every
length-A full marked word by the same weight in a uniform reference.
Its binomial convolution across graded cuts therefore retains the
same conditional rank weights for positive shapes with nonzero
mass. For signed shapes cancellation is algebraic; no probability
or deletion of signed cut terms. PCP-04's native raw denominator
transport and seam tape remain separate. LE's multiplicative
Euler Gamma, PCP's ordered parity Gamma and Talisman's native
signed BBP recurrence are different representations with explicit
maps; no assertion that actual chronological occupation equals
the uniform integer reference without a proof. A fixed source may
have all of its addresses in a proper subset despite being
generated by a known exact integer law (CL-03, CL-07).

## CP-03 — Two second-moment Pascal growth metrics (PROVED)

Use the same N marked starts at every level of a radix m=16 chart.
At parent prefix w at depth j let a_w be its positive count, and
c_(w,b) its child counts, summing to a_w. Occupation p_w=a_w/N,
conditional q_(w,b)=c_(w,b)/a_w. C_j=sum_w p_w^2.

    C_(j+1) = sum_w p_w^2 sum_b q_(w,b)^2
    g_j=m C_(j+1)/C_j = 1 + sum_w p_w^2 R_w / C_j,
    R_w=m sum_b q_(w,b)^2-1 in [0,m-1].
    m^d C_d=prod_(j<d) g_j.                      (CP-03a)

Every factor >=1; its log is the untrimmed collision growth debt.
The stronger sufficient OT gate is C_d <= M^(-1+o(1)), since
H(W_d)>=-log C_d by Jensen; no equality of this gate with Shannon
entropy in general.

**Critical correction:** actual statistical pressure is weighted
by parent MASS, not squared mass. Define native mass-weighted
Pascal growth
    B_j=sum_w p_w R_w = (1/N)sum_w (m sum_b c_(w,b)^2/a_w-a_w).
Then B_j=m*IO-02 quadratic bias. For a child probability q,
KL(q||u) between (1/2)||q-u||^2 and m||q-u||^2:
lower by convexity of x log x on [0,1], second derivative 1/x>=1
(extend by continuity); upper by log t<=t-1. Thus
    B_j/(2m) <= log m-H(E_j|W_j) <= B_j.          (CP-03b)
Chain rule on the raw nested word, or separately on the completed
nested word, proves the fixed selected OT-08 entropy equivalence
    (1/d)sum B_j ->0 iff (d log m-H(W_d))/d ->0.
LE-06 relates it to the log Green metric on the identical marks;
CL-04 distinguishes it from structural decoding. This criterion is
not stronger than the inherited gate. No control of the limit yet.

Countermodel to necessity of untrimmed collision: p=(1-e)u+e delta_0
on M=16^d words with e=1/d. Convexity of relative entropy gives
D(p||u)<=e log M=log16, so normalized Shannon defect ->0.
But C=(1-e^2)/M+e^2, and log(M C)/d ->log16 (maximal). All counts
are rational, realizable by a finite marked multiset. Even a tiny
overcrowded fiber can swamp the squared-mass growth measure. Do not
promote untrimmed second-moment sufficiency to equivalence or
silently delete exceptional occurrences. The mass-weighted native
metric assesses every occurrence, including this debt.

## CP-04 — Roots-of-unity balance as an exact native pair score (PROVED)

Let omega be a primitive m-th root. Each local counted polynomial
F_w(z)=sum_b c_(w,b) z^b has the exact identity
    sum_(ell=1..m-1) |F_w(omega^ell)|^2
        = m sum_b c_(w,b)^2-a_w^2.              (CP-04a)
This follows by the geometric root filter:
sum_(ell=0..m-1) omega^(ell(b-b'))=m if b=b', 0 otherwise.
All nontrivial modes vanish iff all child counts equal, i.e. the
cell polynomial is a scalar multiple of J_m. For nonnegative
integer counts this requires actual divisibility of a_w by m.
Approximate balance is quantified without asserting exact zero.

At radix m=16 all roots are powers of a primitive root with
cyclotomic polynomial z^8+1. The implementation uses exact
integer/rational coordinates in Z[z]/(z^8+1), multiplying a
root report by its conjugate, and checks the sum is a scalar.
Tests use other dyadic orders and independent pair-count formulas.
No floated complex phase or unstated sign.

From the root filter obtain an especially useful actual pair census:
    B_j=(1/N) sum_(n,k:W_j(n)=W_j(k))
          [m 1_(E_j(n)=E_j(k))-1]/a_(W_j(n)).   (CP-04b)
One can view it as first mark uniform on actual history and second
mark uniform within its already observed parent fiber. This is
a derived counting kernel, not independence of the underlying
BBP observations or an invented ensemble. The squared-mass metric
instead gives every colliding historical pair the same weight.
The 1/a_w is the exact compensation needed to make the pair
growth criterion equivalent to the entropy target. Self pairs
must remain in the sum. A signed character cancellation cannot
be replaced by absolute values without losing the criterion.

For lag h>0 let
    L_j(h)=(2/N) sum_(n,n+h in I, W_j(n)=W_j(n+h))
              [m 1_(E_j(n)=E_j(n+h))-1]/a_(W_j(n)).
Then EXACTLY B_j=D_j+sum_(h=1..N-1)L_j(h),
D_j=(m-1)#occupied_parents/N. Retain same/different child counts
by (lag,parent size) plus the original complete marks; this is a
replayable signed lag trace, not a guessed phase.

## CP-05 — A paid exceptional-lag theorem (PROVED)

For ANY set of positive lags E, at most |E| forward partners for
each mark in a parent with a_w marks. Thus
    |sum_(h in E)L_j(h)| <= 2(m-1)|E| K_j/N,
where K_j=#occupied parents<=m^j; also <=m-1 by bounding all pairs.
The absolute sum bound holds too, since we first bound each
absolute summand by m-1. Across the prescribed ladder:
    (1/d)sum D_j <= (M-1)/(Nd);
    (1/d)sum_j |sum_(h in E)L_j(h)|
           <= 2|E|(M-1)/(Nd).                   (CP-05a)
The constants m-1 cancel against the geometric sum denominator.
This pays self-pairs and any short-lag set of size O(N/M)
with vanishing normalized cost O(1/d). No need to assume mixing
at these lags. Counts remain in the receipt.

For actual native Talisman ports p, label=b_p(n)=4*16^(n-first)
mod p, a unit, and its change for lag h is
(16^h-1)b_p(n) mod p. Hence exact root filter
    (1/p)sum_(k=0..p-1) exp(2 pi i k (b_p(n+h)-b_p(n))/p)
      = 1_(ord_p(16) divides h).
The aggregate return incidence over positive h<N equals
sum_p floor((N-1)/ord_p(16)), by counting multiples. For
E_eta={h: at least eta fraction of bank ports return},
    |E_eta| <= (N-1)/(eta * min_p ord_p(16)).
This is valid for any nonempty bank. On the prescribed full
good-prime bank min order > sqrt(X)/log(5X/4). Take
eta=X^(-1/20); N of order X, M<=X^(2/5), d asymptotic
to constant log X. Then |E_eta|=O(X^(11/20)log X), and
its paid averaged growth contribution by CP-05a is
O(X^(-1/20)). Short lags union E_eta still cost o(1).
On the complement, all but a vanishing fraction of the prime
ports do NOT return. This is a rigorous reduction of the
native OT-08 pair problem to low-return long lags, with all
discarded-from-main-estimate components bounded, not erased.

Does this control the remaining signed sum? NO. Actual primary
nonreturns do not prohibit real closeness after complementary
translation. Their modular root factors are not the same
characters as the child root factors in CP-04. The important
missing coupling is an origin-sensitive long-lag signed estimate
    (1/d)sum_(j<d)sum_(h outside E_eta and short) L_j(h) ->0.
This is equivalent to OT-08 under the inherited conditions
after the paid terms. No need to prove per-lag uniformity,
nor untrimmed collision growth. The threshold choices here are
one sufficient construction, not asserted optimal.

## CP-06 — Native Gamma pair displacement and complete carry (PROVED LOCAL)

Use literal chart D=LQ, for n,n+h on common overlap,
    Z_(n+h)-Z_n = (16^h-1)Z_n + D sum_(i=1..h)
                    16^(h-i) sum_(a=1..4) tap_(n+i,a).
All four signed rational lanes and full entry are retained.
The scaled aggregate force is integer and multiple of Q.
If a candidate tape differs, retain the native PE residual and
origin error impulse G_-1. Mixed division of the unwrapped
difference gives (J,C,B) via
    difference=(L J+C) Q+B, 0<=C<L, 0<=B<Q.
Primary residue B and prime label changes sew with the same actual
native arrow, including winding. Reduction mod D or p is not
unwrapped equality. The port filter in CP-05 follows; nonreturn
is only absence of residue equality at that port.

For same raw d-word, wrapped displacement must have circular
distance < D/M (only a necessary condition). Exact same-bin census
also requires the oriented endpoints and seam. For completed
word, MT pays its endpoint floor, all unwrapped correction and
first changed threshold; no using raw rows as a manufactured
overlapping chronological stream. Raw local mass growth equals
16*LE log-Ward quadratic bias at each level, including actual
complement and primary seam. The inherited PE/LE/CL transport
and terminal costs remain, not recomputed after deleting a lane.
Wrong-entry and positive seam controls still obey literal
forward force and port clocks; they are distinguishable by
entry impulse, and all their collision scores are separate.
We make no assertion that they necessarily fail the asymptotic
metric. Probe computes exact raw/completed metrics on all marked
starts of each tested overlap and samples paid Gamma pair arrows;
full pair transport can be reconstructed from the original tape
and complete four signed force sequence.

## CP-07 — Fourier tower, prefix/suffix and the missing boundary (PROVED)

For p on m^j words define its discrete root transform
hat p(k)=sum_w p_w exp(2 pi i k w/m^j). Finite Parseval gives
    m^j C_j = sum_(k mod m^j)|hat p(k)|^2.
Changing order from M_j to m M_j, the characters at frequencies
multiple of m just see the residue modulo M_j, i.e. SUFFIX, not
the positional prefix W_j. Binary/positional factorization of
J_M does not license identifying those two directions.

On one certified completed overlapping digit tape, the length-j
suffix of the (j+1)-word at n equals the length-j prefix at n+1.
Thus suffix occupation is obtained from prefix occupation by
removing the first mark and adding the terminal suffix; keep
both. For prefix P_j=M_j C_j, suffix S_j=M_j C_j^suffix,
and fine P_(j+1), define new-order band A_j=P_(j+1)-S_j.
Then
    A_j=sum_(k mod m M_j, m does not divide k) |hat p_(j+1)(k)|^2
       >=0,
    P_(j+1)-P_j=A_j+(S_j-P_j),
    |S_j-P_j|<=2 M_j/N.                        (CP-07a)
Last inequality: a single replacement changes two integer
counts by +/-1, their sum of squares by at most 2N.
The complete boundary sum is <=2(M-1)/((m-1)N), not zero;
the exact signed correction is preserved in each depth card.
Thus the global untrimmed second-moment Fourier tower has a
positive new-character decomposition up to a paid terminal debt.
It is a sufficient stronger gate (CP-03), not substituted for
the mass-weighted exact gate. Raw words are not assumed to obey
the overlap relation, so the Fourier-order transport is only
asserted on the actual MT completed tape.

## CP-08 — Verdict and next discriminator

The reference integer encoding does indeed derive Pascal weights:
complete consecutive residue cohort -> ordered parity words ->
rank forgetting -> binomial coefficients. The positional Dirac
root filter gives a lawful finite J_M=0 report, retaining weighted
integer trace and full history. The native selected second-moment
tree is separately a marked empirical count. Its exact
mass-weighted pair criterion equals the entropy/conditional pressure
gate, and the paid exceptional-lag theorem removes (from the
unpaid estimate, not the record) self, short and high-return lags.
The full origin-sensitive long-lag signed sum remains OPEN.
Readout, complement, full force, entry and terminal carry cannot be
waived by a zero report, a binomial reference, or a root-of-unity
quotient. No random source assumption.

Next lamp: derive a character transport/occupation estimate for
the actual remaining long lags on which almost every native prime
clock is nonreturning, with the inverse parent occupancy weights
in CP-04b. Test against the full carried wrong-entry controls
before claiming the needed selected cancellation. This is a
precise source-specific problem: neither PCP's reference drift
nor the formal Euler log yields it automatically. OT-08 OPEN.
