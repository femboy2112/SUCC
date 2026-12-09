# Integrated carry and registration audit

Same-model separate-derivation review, not an external referee or formal
certification. Read `GLUING.md` and
`REGISTRATION.md`, and inspected `registration_probe.py`.
The complementary registration work is based on #818 at
`8ff7af641e65c45b4503fa99e7cefb8444503dc2`; this review does not modify that
archived packet.

## 1. Carry gluing: verdict

G-1 through G-6 survive algebraic review in their stated domains.

1. The CRT fields `a_n,e_n` lie in `[0,1)` and their subtraction from the
   selected source gives an integer `z_n`. This retains the full omitted
   denominator and its selected numerator. Dropping `e_n` would change the
   current and invalidate the source identification.
2. In the transition from aperture `16^B` to `16^(B+1)`, multiplying an
   unknown old lift by `16^2` makes it divisible by `16^(B+2)` and hence
   invisible at the new aperture. The map really is well defined.
3. The strongest elementary current bound in the draft is correct. Writing
   `s_n=a_n+e_n` gives

       D_B=256 s_(2B+1)+16 g(2B+2)+g(2B+3)-s_(2B+3).

   The positive integral for `g` proves monotonicity. Exact independent
   Fraction arithmetic verifies the displayed gamma_3 and gamma_9 values.
   Hence `D_B` is in `[-1,517]` for all B and `[-1,512]` for B>=4.
4. The forgetting threshold is exact. The symbol `v_16` is explicitly
   defined as `floor(v_2/4)`, rather than assumed to be a prime valuation.
   Replacing any intermediate error by a different residue representative
   changes its later contribution by a multiple of the final modulus.
5. The surviving-memory lower index `floor(B/2)` is correct for both even
   and odd B. The oldest extra half-step in the odd case contributes zero
   modulo the aperture. The memory window has linear size.
6. The real normalized screen obeys an expanding map with multiplier 16.
   Its closeness to `y_(B+1)` is exponential because the full source lift is
   divided by `16^B`. The energy comparison has the correct factor two and
   index range: `j=B,...,2B-1` matches `y_(B+1),...,y_(2B)`.
7. For dyadic seeds, the odd-denominator readout must be used only after the
   seed's denominator has cleared (`n>=r` for seed `k/16^r`). This is the
   domain of the displayed gluing comparison, not a claim about an
   undefined binary residue of an even-denominator terminal.

The same authenticated current forces finite agreement of initial-register
variants. That is not an upper estimate on the selected current itself.
Different currents obey the same finite-forgetting rule and can produce
different real statistical laws.

### Parity-local decoder and exact tail (additional reviewed formulas)

The later parity formulas supplied by the root and carry agent also check:

    V_(2k)={sum_(r=0)^(k-1) D_(k+r) 256^(-r-1)},
    V_(2k+1)={16 sum_(r=0)^k D_(k+r) 256^(-r-1)}.

The convergent infinite series

    X_k=sum_(r>=0) D_(k+r) 256^(-r-1)

telescopes to `a_(2k+1)+e_(2k+1)+T_(2k+1)`. In particular its remainder
after L terms is exactly `256^(-L) X_(k+L)`, is positive, and is at most
`(2+tau_(2k+2L+1))256^(-L)`. The odd decoder multiplies the circle-error
bound by 16. Thus a fixed precision requires only a fixed number of nearby
current records, despite the exact growing register's longer memory.

There is also a useful exact finite carry relation. Let
`m_k=floor(X_k)` in `{0,1,2}`, `x_k={X_k}=y_(2k+1)`, and
`c_k=floor(256 x_k)` in `{0,...,255}`. Then

    D_k=c_k+256 m_k-m_(k+1),
    x_(k+1)={256 x_k}.

This identifies the current's bounded lift as a finite carry coboundary of
the actual digit source. It does not prove a distribution for the current
or for its digit factor.

## 2. Aperiodic bounded current still does not force normality

This is a stronger hostile control than a constant zero current.
Let `t(n)` be binary popcount parity, and let the hexadecimal digits of
`alpha` be `a_n=t(n-1)`, so every digit is zero or one. Define

    z_n=floor(16^n alpha),
    D_B=16 a_(2B+2)+a_(2B+3).

Then `D_B` takes values in `{0,1,16,17}`, the same moving-aperture gluing
and finite-forgetting theorems hold, and `alpha` is nonnormal since digits
2 through 15 never occur. The current is not eventually periodic.

For completeness, the nonperiodicity is elementary. Binary increment gives

    t(n+1)-t(n) = 1+v_2(n+1) (mod 2).

If the digit sequence had eventual period P, its first differences would
also. Choose k larger than `v_2(P)` with opposite parity, and
`n=2^k-1` beyond the alleged onset. Then
`v_2(n+1)=k`, whereas `v_2(n+P+1)=v_2(P)`, contradicting periodicity of
the first differences. Eventual periodicity of the paired current would
imply eventual periodicity of the digit tape, since each current uniquely
decodes its two digits. This is a countermodel to inferring normality from
boundedness, aperiodicity and adic forgetting. It is explicitly a
**different source**, not a counterexample to any authentic-source theorem.

Conversely, eventual periodicity of the *authentic* current is excluded:

    beta=z_(2B0+1)/16^(2B0+1)
           +sum_(j>=B0) D_j/16^(2j+3).

The series converges absolutely by the current bound. An eventually
periodic D gives a rational geometric sum and would make beta rational.
This uses irrationality only and supplies no positive-density or signed
cancellation estimate.

## 3. Registration census: verdict and one repaired claim

RG-01's Fourier signs and normalization are correct:

    r_s=sum_k Ahat_(-k) Fhat_k e(ks/B),
    mean_s |r_s|²=sum_k |Ahat_(-k)|² |Fhat_k|².

The nonnegative observer-bank weights need no independence assumption or
union factor. The same common shift is used across the bank. The even-B
chirp control is exactly periodic and has a perfect selected registration
with flat marginal Fourier powers, as claimed. RG-05 correctly distinguishes
authenticated joint time transport from changing only one tape's index.
The one-bit carry recurrence in RG-06 is algebraically exact.

One initial RG-03 sentence required repair. The omitted bank's *absolute
weight* tau bounds its contribution pointwise, so for any probability p,

    ||G_full||_(L2(p)) <= sqrt(B ||p||_infinity) Delta/6 + tau.

Only the census-controlled term needs the density amplification. The
stronger condition multiplying tau by the same factor would be sufficient
but was incorrectly presented as necessary. The source-probes agent
accepted the correction and changed the draft. Its code also parenthesizes
`-(B//3)` so the tested power-preserving rotation matches the declared
floor(B/3) shift rather than Python's floor division of a negative integer.

These corrections do not supply the missing selected-registration bound:
the authentic source still chooses the one distinguished registration.

## 4. Probe arithmetic and reproducibility

The separate audit probe is `audit_probe.py`, with the actual
executed output preserved as `audit_receipt.json`. It uses
Python integers and Fraction throughout. It passed:

* 66 literal Fraction source steps;
* 2 independent exact gamma evaluations and 2 gamma bounds;
* 32 decharging identities;
* 31 comparisons of direct integer current with the independent rational
  current formula;
* 31 authentic gluing identities and 31 finite-memory identities;
* 643 exact instances of the sharp forgetting threshold;
* 127 finite Thue-Morse current controls;
* 64 exact valuation witnesses from the nonperiodicity proof.

Wrong current sign and wrong shell multiplier each failed on all 31 tested
authentic transitions. These are finite calibration results and do not
promote an asymptotic source claim.

The source-probes census uses exact integer Bernoulli values on a 2^48 grid.
It rounds the two phases *after* forming the stated harmonic, so the
uniform phase-error bound really is `2/2^48` per pairing; it does not need
an extra harmonic multiplier. Threshold counts compare exact integers and
retain ambiguity. The independently summed lock formula is valid for
ell=1,15 because `(ell c/Q)/16^t<1` for all t>=1. The squared-mean error
bound follows from `|B2|<=1/6` and is conservative. Floating FFT diagnostics
remain separately labeled. I inspected these calculations but did not
independently rerun their entire large census.

No remote state or shared repository file was edited by this review. The
full root test suite, CI and source-specific asymptotic decay are outside
this audit's claim.

## 5. Final focused review: current authentication, diffuse trap, target limits

Read the assembled `principia_transversalis/GLUING.md`, `COUNTERMODELS.md`,
and `README.md` after the final additions. The following three claims
survive separate derivation; no further broad test run was performed.

**Tail-current authentication (G-5).** For rational seeds s,s', after their
finite powers of two clear, equality of their eventual *integer* currents
implies an exact homogeneous difference of the odd-clock z lifts. Dividing
by `16^(2B+1)` and using each fractional remainder's bound `[0,2)` gives

    s'-s=(z_(2B0+1)(s')-z_(2B0+1)(s))/16^(2B0+1).

Thus the difference is dyadic. Conversely, a dyadic homogeneous difference
is an integer at all sufficiently late clocks. Adding an integer preserves
the reduced denominator and both selected CRT fractional residues, so the
late currents agree. The reasoning is valid for negative rational seeds
as well. It identifies an eventual current modulo the stated radix gauge;
it does not identify a seed from finite observations or establish a
statistical law.

**Diffuse full-support trapped mode (M-1/M-2).** The iid digit probabilities
`p_0=2/17`, `p_j=1/17` for `1<=j<=15` define a nonatomic full-support
mixing invariant law. Its first characteristic factor is exactly `1/17`.
The tail product bound is correct because

    sum_(k>=2) 16^(-2k)=1/65280,
    (1/17)(1-4500/65280)=1013/18496.

All lower factors are positive, so the finite-product inequality followed
by a limit gives the stated nonzero Fourier amplitude. The Green/DC lower
bound is `(1/10)(1013/18496)^2`, not the unsquared Fourier amplitude.
The joint construction with independent Haar U and biased Y, then V=Y-U,
has two Haar marginals and the prescribed biased sum. Its invariant joining
is valid. These controls exclude neither the actual source nor the exact
current theorem; they expose what weaker mixing and marginal statements
fail to determine.

**T-CURRENT double limit.** Write Q_K(h) for the actual odd-clock shell
mean and epsilon_L for the uniform decoder error, tending to zero. Then

    |limsup_K |A_(K,L)(h)| - limsup_K |Q_K(h)|| <= epsilon_L.

Consequently the outer L limit exists and equals the actual nonnegative
limsup; no unproved exchange of limits occurs. Its vanishing is precisely
Weyl cancellation of the odd-clock radix-256 orbit. The conversion to
base-16 normality can also be seen without an uncontrolled subsequence
inference: cancellation of odd phases gives Haar on the even phases by
the map x->16x, hence on the full orbit; conversely, if the full orbit is
Haar, any odd-clock subsequential law is dominated by twice Haar and is
invariant under x->256x, which forces Haar by Fourier invariance and
Riemann-Lebesgue. The shell-to-prefix step is the established invariant
orbit endpoint lemma. Finally `Q_K(256h)-Q_K(h)` consists of two endpoint
terms, so fixed harmonics not divisible by 256 suffice. The target remains
equivalent and OPEN, rather than an obtained decay estimate.
