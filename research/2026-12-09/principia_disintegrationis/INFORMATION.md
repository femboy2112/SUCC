# Hidden rails, recorded history, and the signed information balance

## Object, measure, provenance, and boundary

The object is the actual selected digit readout at the observer–talisman
vertex. All finite probabilities below mean **uniform sampling of a stated
finite clock window**, unless an explicit countermodel says otherwise.
A deterministic carrier is compatible with nonzero empirical entropy.
That entropy does not assign a random prior to pi or assert physical
indeterminism.

Read exact donor objects:

* INTERFERENTIAE #820, `3e936ce6e62020e7f18807d886cbf4ac4a0def4a`:
  `JOINING.md` J1–J3, `CHARTS.md` CH1–CH4, `INCREMENTS.md` CH5–CH6,
  and `OBSTRUCTION.md`.
* TALISMANIS #821, `bf9ab2675a7b0e3288a117328b7de50430cb2634`:
  `README.md` TL01–TL08.
* TRANSVERSALIS #822: literal current decoder and source-authenticated
  cross-scale gluing, read in the shared checkout. This packet does not
  alter those theorems.

The new algebra below is self-contained. Arithmetic applications explicitly
inherit the paid primary-uniformity hypothesis of J1; no new upper bound on
the selected source coupling is asserted. The stationary information theory
is not silently substituted for a theorem about the one authenticated
trajectory. This is a same-model separate derivation, not an external
referee or formal verification.

## RI-01. Exact signed information bookkeeping at the carry vertex

**PROVED LOCAL.** Fix a finite modulus M. Let A,F,Z take values in Z/MZ,
let C be a carry variable, and suppose

    Z = A+F+C (mod M).

Let T be any finite transcript, and G=(F,C). No independence assumptions
are made; T may be computed from the entire tape. Define the conditional
uniformity deficit and net information change

    delta_A(T)=log M-H(A|T),
    delta_Z(T)=log M-H(Z|T),
    Phi_G(T)=I(A;G|T)-I(Z;G|T).

Then exactly

    delta_Z(T)=delta_A(T)+Phi_G(T).                (RI-BALANCE)

**Proof.** Given G and T, translation by F+C is a bijection from A to Z,
so `H(A|G,T)=H(Z|G,T)`. Subtract this common conditional entropy in the
two mutual informations. This gives `Phi_G(T)=H(A|T)-H(Z|T)`, proving the
identity. In particular Phi_G is signed in general. It is nonnegative
only when an additional hypothesis, such as a conditionally uniform A,
makes that conclusion valid.

For the literal digit vertex `M=16^L`,

    A=floor(M P), F=floor(M F_phase),
    Z=floor(M {P+F_phase}),
    C=floor({MP}+{M F_phase}) in {0,1}.

Thus all assumptions are exact, including the single carry bit. If only
the complementary digit word is retained, set

    Phi_F(T)=I(A;F|T)-I(Z;F|T).

The carry changes the net information by at most one bit:

    |Phi_G(T)-Phi_F(T)| <= H(C|F,T) <= log 2.       (RI-CARRY)

Indeed the difference is
`I(A;C|F,T)-I(Z;C|F,T)`. Both terms lie between zero and the **same**
quantity `H(C|F,T)`, so their difference is bounded by that quantity,
not by twice that quantity. For s coordinated words, replace log2 by
`H(C_vector|F_vector,T)<=s log2`.

This strengthens the interpretation of the older sufficient premise
`I(A;F|T)=o(L)`: large total coupling need not be harmful. The part that
lowers output entropy is the **difference** between the information the
complement shares with the primary and the information it still shares
with the output. The identity is not a new source-specific decay estimate.

### Correcting for what the observer has already learned

The unconditional output deficit obeys the exact identity

    log M-H(Z)
      =delta_A(T)+Phi_G(T)-I(Z;T).                (RI-OBSERVER)

The last term cannot be dropped. Equivalently,

    Phi_G(T)=Phi_G(empty)+I(Z;T)-I(A;T).

Learning the output can increase primary/complement dependence after
conditioning, even when the unconditioned output is perfectly uniform.
That is information bookkeeping, not worsening of its temporal law.

If T is the complete source clock, all deterministic readouts are known:
`H(A|T)=H(Z|T)=0`, hence `Phi_G(T)=0` but
`delta_A(T)=delta_Z(T)=log M`. Conditional net information zero alone
therefore says nothing. A paid coarse transcript, or RI-OBSERVER with all
terms retained, is required.

## RI-02. Persistent signed bias forces a net information cost

**PROVED LOCAL; source application relative to J1.** Let z_t be a circle
tape, t=1,...,B, with the exact reverse radix relation
`b z_t=z_(t-1) mod1` wherever both sides are in the window. Let

    c=|B^(-1) sum_t e(z_t)|,
    M=b^L, Z=floor(M z_t), 1<=L<=B,
    zeta=(c-(L-1)/B-2pi/((b-1)L))_+.

For b=16 define the same finite-polygon rate as #820 J2,

    Lambda_b(u)=sup_(s>=0) [s u-log((1/b) sum_(j=0)^(b-1)
                                      exp(s cos(2pi j/b)))].

For every transcript T, even an expensive one,

    log M-H(Z|T) >= L Lambda_b(zeta).             (RI-OUTPUT)

**Proof.** Compare the actual joint law of (Z,T) with
`Unif_M tensor Law(T)`. Its relative entropy is the left side. Align
theta with the phase of the actual mean e(z_t), and use the statistic

    S(Z)=sum_(j=0)^(L-1) Re[e(-theta)e(b^j Z/M)].

Under the uniform reference, integrate the first base-b digit, then the
second, and so forth. At each step the term containing that digit is a
cosine over a rotated regular b-gon; later terms do not contain the digit.
The polygon's exponential average is at most the displayed zero-rotation
average. One direct proof expands exp(s cos x) into its absolutely
convergent Fourier series with nonnegative coefficients for s>=0; only
frequencies divisible by b remain after averaging, with maximum at zero.
Thus `log E exp(s S)<=L log M_b(s)`.

Replacing Z/M by z_t in the whole sum costs less than
`2pi sum_(j<L)b^j/M < 2pi/(b-1)`. A shift by j clocks changes an empirical
unit-phase average by at most `2j/B`. Therefore

    E_actual S >= L c-L(L-1)/B-2pi/(b-1).

Relative entropy to the exponentially tilted reference yields
`D>=s E S-log E_reference exp(sS)`. Optimize over s>=0. This proves the
claim, including atoms at digit seams. The single quantized output costs
`2pi/(b-1)`, instead of the `4pi/(b-1)` used when quantizing the two
input phases separately in J2. The leading rate remains the same.

Now assume the primary word at this vertex is conditionally within average
TV epsilon of uniform given T, as supplied at most sites by J1 in its
declared record/digit/horizon aperture. The entropy continuity bound gives

    delta_A(T)<=epsilon L log b+h_2(epsilon).

Combining RI-OUTPUT, RI-BALANCE and RI-CARRY gives

    Phi_F(T)/L >= Lambda_b(zeta)-epsilon log b
                         -(h_2(epsilon)+log2)/L.    (RI-NET-RATE)

This controls the **net** information change, a stronger quantity than a
lower bound on `I(A;F|T)` alone. It retains a possible extensive
`I(Z;F|T)` on the other side. The result is still a necessary cost of bias,
not the missing arithmetic upper bound on that cost.

For authentic shifted/echo columns of J1, apply the statement to
`z_t={h(b^d-a)(P(t)+F(t))}`, a=0 or 1. Both endpoints and the first d
samples are transported with J1/CM-05's stated error. The same common
transcript restriction and polynomial aperture remain load-bearing.

### A coordinated observer bank

For s chosen sites, let bold A,F,Z,C be the corresponding words and
G=(bold F,bold C). The exact vector identity is

    I(bold A;G|T)-I(bold Z;G|T)
                       =H(bold A|T)-H(bold Z|T).

If the sequential primary disclosures in J3 give
`H(bold A|T)>=sL log b-o(sL)`, subadditivity and RI-OUTPUT give

    I(bold A;bold F|T)-I(bold Z;bold F|T)
        >= L sum_i Lambda_b(zeta_i)-o(sL)-s log2.

The reference to J3 is the **sequential primary** record, not a sum of
individual costs each conditioned on all the other outputs. Adding the
latter would not be justified by a chain rule.

## RI-03. A fixed-depth-first net-information normality criterion

Use the original two-prime split and its exact grouped proxy Z_B(t), with
the original zero seed. Let A_(B,L),F_(B,L),Z_(B,L) be the depth-L digit
words and let

    Phi_(B,L)=I(A_(B,L);F_(B,L))-I(Z_(B,L);F_(B,L)).

The primary aperture implies `log(16^L)-H(A_(B,L))->0` for every fixed L.
The grouped proxy is continuously close in shell average to the completed
source by HO-08. Then

    pi normal in base16
      iff limsup_(L->infinity) limsup_(B->infinity) Phi_(B,L)/L = 0.

All dyadic shells are also permitted by the established endpoint theorem.
The limit order is essential.

**Proof of necessity.** Normality gives Haar convergence of the completed
shell phase law. Continuous transport gives the same limit for the grouped
proxy. At fixed L, Haar gives zero mass to every digit-bin boundary, so
the proxy's L-word law tends to uniform. Thus both unconditioned entropy
deficits tend to zero. RI-BALANCE and RI-CARRY give
`limsup_B |Phi_(B,L)|<=log2`, which vanishes after division by L and the
outer limit.

**Proof of sufficiency.** Let delta_(B,L) be the output word deficit. The
same identities give

    delta_(B,L)<=delta_A(B,L)+Phi_(B,L)+log2.

For a fixed short word length m, partition a length-L output word into
floor(L/m) disjoint m-subwords and a remainder. The subword at offset j is
the same exact radix tape at a clock shift j. With L fixed, its empirical
law differs from the unshifted m-word law by O(L/B) in TV. Entropy
continuity on the fixed alphabet and subadditivity therefore give

    delta_(B,L)>=floor(L/m) delta_(B,m)-o_(B->infinity)(1).

If the output is not Haar, a fixed harmonic has persistent bias along some
subsequence. Choose a fixed m fine enough that quantizing that harmonic
costs less than half the bias; the m-word law is then separated from
uniform, so strict entropy maximization gives a fixed positive deficit
on that subsequence. The last display forces a positive asymptotic
deficit per digit as L grows, contrary to the proposed criterion and
the vanishing fixed-L primary deficit. Hence every completed phase mode
cancels, and the inherited Weyl/shell criterion gives normality.

This criterion does not improve #820 CH2 by changing coordinates. In its
good-chart comparison `(U,V)=(U_uniform,S-1-U_uniform)`, the output S is
independent of V, so the subtracted term is zero and the net information
reduces exactly to `I(U;V)=log M-H(S)`. The new balance is useful for
general charts and observer conditioning; the final selected diagonal
still needs a source-specific estimate.

## RI-04. What 'maximally scrambling hidden rails' must mean quantitatively

**PROVED LOCAL conditional criterion.** For each finite context T=t let H
be a hidden rail and let the observed digit be `d=f_t(H)` in an alphabet
of size b. Declare a reference law q_t for that rail whose pushforward is
**exactly uniform** on the digit alphabet. Let p_t be its actual empirical
conditional law. Then

    log b-H(d|T)
        <= sum_t P(T=t) KL(p_t || q_t).           (RI-RAIL)

The usual convention assigns infinity if p_t is not absolutely continuous
with respect to q_t. This is a theorem about a specified comparison law,
not a statement that the actual hidden rail follows that law.

**Proof.** For each t, disintegrate both rail laws by the digit f_t(H).
The finite relative-entropy chain rule gives exactly

    KL(p_t||q_t)=KL(p_digit|t || Unif_b)
       + E_(d|t) KL(p_(H|d,t)||q_(H|d,t)).

The second term is nonnegative. Average t. This also shows what information
the output discards; reversibility of a larger carrier does not force the
first term to be small.

For a whole word `d_1,...,d_L`, use the causal contexts
`T_j=(T_0,d_1,...,d_(j-1))`. If the right side at step j is epsilon_j,
the chain rule gives

    L log b-H(d_1,...,d_L|T_0)<=sum_j epsilon_j.

Thus a sublinear total conditional cost supplies full entropy per digit.
If the total cost itself tends to zero, Pinsker additionally gives TV
at most `sqrt(sum epsilon_j/2)` from the uniform word conditional on T_0.
To turn an entropy-rate statement into normality of the literal orbit,
one must use the fixed-depth-first empirical limits or a proved
stationary-subsequence argument, as in RI-03 and the history-register
criterion. Mere existence of infinitely many rail encounters supplies
neither this conditional law nor its density along the actual walk.

The observed digit must be conditionally balanced under q_t. Large rail
entropy with an unbalanced readout can produce a constant digit. Uniform
individual rails reused from a common hidden seed can have zero fresh
entropy conditional on the past. An adversarial path can select an
exceptional fiber even when most rail values scramble. These are distinct
ways to fail the premise.

## RI-05. The history register and the finite clock budget

The root's natural-extension construction writes each realized hexadecimal
digit into the low end of a 2-adic history register. Its low-L-word reading
is the trailing L-digit block. This identifies the relevant entropy
criterion: the next digit's conditional law given a **fixed finite** past
block, followed by the time-sample limit, must approach uniform. It is not
the entropy of the entire hidden state conditional on the complete clock.

For empirical clock n in a B-point window, let d_n be the newest digit and
R_(n-1,L) the preceding L-digit register. The exact conditional innovation
deficit is

    kappa_(B,L)=log16-H(d_n|R_(n-1,L))
      =sum_r P(R=r) KL(Law(d_n|R=r)||Unif_16).

It is nonnegative and nondecreasing in L at each finite B, because the
contexts are nested. For fixed L the finite-window difference between
the entropy laws at clocks n and n-1 is paid by their one-endpoint TV
distance. Thus the standard entropy-chain criterion connects these
fixed-aperture deficits to the stationary entropy rate. Taking L too
large before B can identify individual sampled clocks and drive the
conditional entropy to zero even on a normal tape. This is the same
sampling-limit obstruction exhibited by #820 CH5, now in the exact
history register.

There is also an exact information capacity limit on any simultaneous
empirical rail claim. If A_1,...,A_s are deterministic functions of the
uniform B-valued source clock, then

    H(A_1,...,A_s)<=log B.

If each conditional rail word supplies at least `L log16-epsilon_i` nats
given the preceding rail words, the chain rule forces

    s L log16-sum_i epsilon_i<=log B.

Consequently infinitely many observed labels are not independent fresh
information at a fixed finite sample. J1/J3's disclosure aperture pays
this issue explicitly. Nothing in this bound limits the deterministic
carrier's actual state size; it limits the asserted empirical joint law.

## RI-06. Exact controls and the remaining source obligation

1. **Full lock despite a uniform primary.** A uniform on Z/MZ,
   F=-A, C=0 gives Z=0. The net information is log M.
2. **Extensive coupling with uniform output.** For M=16^L take A uniform,
   F=2A and C=0. Then Z=3A is uniform because 3 is a unit modulo M.
   Both `I(A;F)` and `I(Z;F)` equal `log(M/2)`, while their difference is
   zero. Large coupling alone is not the obstruction.
3. **Learning output creates conditional coupling.** Let A and S be
   independent uniform residues, and F=S-A. Unconditionally A,F are
   independent and Z=S is uniform. Conditioning on T=S gives
   `I(A;F|S)=log M`. RI-OBSERVER subtracts the known `I(S;T)=log M`
   and recovers zero output deficit. This is the clean test of an
   observer's information bookkeeping.
4. **Arbitrarily many hidden bits, no output change.** Append any
   independent hidden register to one of these fixtures. Its entropy can
   grow without bound without altering the displayed output law. In
   TALISMANIS the actual native blind fiber H_2 is an even sharper
   structural example: the real-phase readout factors through the
   quotient and is invariant under the hidden-fiber perturbation at every
   forward clock. Repaired probes can reveal that fiber; its mere
   existence is not a source of real-phase scrambling.
5. **Infinite encounters with zero density.** Arbitrarily rich finite
   word enumerations inserted at an increasing zero-density set of clock
   intervals can coexist with a tape whose zero digit has frequency one.
   Infinity of encounters without coverage and conditional balance does
   not imply normality.

The target left OPEN is a bound on the authentic, selected conditional
rail laws or signed information balance. #821 repairs access to a hidden
coordinate. #820 proves that many primary views scramble conditionally
within a paid aperture. #822 authenticates which current and phase those
views belong to. None supplies the final selected-diagonal upper bound.
The bookkeeping above states precisely how those obligations differ.

## RI-07. Actual current records force conditional compensation

**PROVED LOCAL relative to RC-2 and its pinned arithmetic input.** The
carry agent's `CURRENT_CHART.md` has been read against #820 AR1/CH1.
Its proof keeps the base-256 stride, unit selected numerators, the common
actual-current transcript, the source lead, and the exceptional-prime set
explicit. The root independently checked its Bourgain–Chang input against
the primary paper. This section uses the resulting statement rather than
replacing it by an independence assumption.

Let `T=(D_k,...,D_(k+L-1))` be the authenticated finite current record and
let U,V be the two M-bin readings in a good actual one-prime chart. RC-2
gives total variation at most delta between their joint law with T and

    (T,U_uniform,S_T-1-U_uniform),

where, conditional on T, S_T is stochastic rounding of the deterministic
current-decoded output. It has at most two values. Set

    Z'=(U+V+1) mod M,
    e_delta=delta log M+h_2(delta).

The constant shift in Z' does not affect any entropy. The comparison has
U uniform conditional on T, and `H(S_T|T)<=log2`. Data processing does not
increase TV, and the two joint laws have the same T marginal. Conditional
entropy continuity within each T cell therefore gives

    H(U|T)>=log M-e_delta,
    H(Z'|T)<=log2+e_delta.

Apply RI-BALANCE with the exact bijection U<->Z' given V. It yields the
source-specific net-information lower bound

    I(U;V|T)-I(Z';V|T)
        >=log M-log2-2e_delta.                  (RI-CURRENT-NET)

Thus decoding the actual output does not make its two rails conditionally
independent. In the paid family of charts it forces essentially maximal
conditional net information. The compensation is exact readout arithmetic;
it persists whether or not the unconditioned output is normal.

The general interaction identity also gives, exactly,

    I(U;V|T)-I(U;V)
      =I((U,V);T)-I(U;T)-I(V;T).

RC-5 bounds each marginal record information by e_delta. Consequently

    I((U,V);T)-2e_delta
       <= I(U;V|T)-I(U;V)
       <= I((U,V);T).                          (RI-JOINT-RECORD)

This proves a precise information-bookkeeping statement for the authentic
source: the increase in conditional rail dependence is the information
that their joint reading provides about the record, up to the paid error.
Neither rail separately need reveal it.

Under pi normality, the unconditional good-chart coupling tends to zero
at every **fixed** M by CH2. The conditional coupling need not do so;
RI-OBSERVER explicitly subtracts the output information already present
in T. The unresolved upper bound concerns how decoded outputs vary across
the actual T values. Demanding conditional independence after revealing
this output-pinning T would target a property that the authentic source
theorem itself rules out as M grows within the aperture.

### Focused audit of RC-1–5

The source-clock substitution n=2k+1 changes the multiplicative base to
256. Since `ord_p(256)>=ord_p(16)/2`, the short set of powers used in AR1
is still injective modulo each relevant prime, with an explicitly smaller
positive exponent. The pairwise Gram estimate is uniform in the actual
unit residues and the harmonics below R. The rank cost is the genuine
alphabet `519^L`, and the feasible exponent choices make all four errors
power-small. Ranking the worst primes by the *smoothed* conditional TV
uses an M-independent score, giving the stated common exceptional set.
The Fejer coupling preserves T, and both reference rail phases are Haar
conditional on T even though their sum is fixed there. The current
decoder's last clock is beyond the chosen terminal by O(L); that access
is explicitly paid by the 2L-step leader gap. No missing conditional
independence premise or unclaimed finite Bourgain–Chang constant was
found in this focused audit.

## RI-08. Reconstruction removes within-record uncertainty, not the bias

The root's HISTORY H5/H6 makes a complementary quantitative distinction.
For the current record T, the actual completed phase lies in a known arc
of length `epsilon=(2+tau_3)256^(-L)`. If `m_T=E(Phi(Y)|T)` for the Green
feature with squared norm `1/6`, write

    R_T=E||Phi(Y)-m_T||²,
    V_T=E||m_T-E Phi(Y)||²,
    J=||E Phi(Y)||².

Conditional projection and Pythagoras give exactly

    1/6=R_T+V_T+J.

The feature distance squared is `2d(1-d)` at circle distance d. Two phases
from the same record have distance at most epsilon. The conditional
pairwise formula for variance therefore gives `R_T<=epsilon`.
For an individual harmonic, evaluating the phasor at the record interval's
midpoint gives the separate bound

    1-E|E(e(hY)|T)|² <= pi² h² epsilon².

Accurate records therefore make within-record uncertainty small without
assuming normality. As epsilon tends to zero, the source's Green bias
vanishes exactly when the between-record feature variance tends to 1/6.
The statistical question is how the accurately decoded records are
distributed along the actual clock.

This `R_T` is a conditional reconstruction variance for an output-pinning
record. It is **not** the signed primary/complement remainder in CM-06,
which uses a different projection and retains the selected bilinear
interaction. Reusing the word 'residual' cannot transfer a vanishing
theorem from one observable to the other. The entropy balance RI-OBSERVER
and this Hilbert balance make the same distinction in two different
mathematical languages.
