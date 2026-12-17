# PRINCIPIA FIBRI NULLIUS
## Universal null-conductor saturation, stable holographic reconstruction, and successive arithmetic phase locking

2026-12-17. Additive continuation of WBT #938 at
`68574a105504d3f2fe635bc6969c23e9fa22c3ec`.
See the [archive upgrade map](ARCHIVE_UPGRADE.md), [validation](VALIDATION.md)
and [prior WBT](../principia_transportus_weil_bbp/MANUSCRIPT.md).
No imported archive rewritten; no digit fit, zeta-zero input, or RH, π
normality or Collatz promotion.

**Verdict.** The seven previously observed shell equalities upgrade
to a universal theorem, stronger than equality of the two reduced
conductors: every positive integer shell attains the *entire odd
conductor envelope*. A prefix does too, though individual clocks need
not. The native null observations give exact Galois reconstruction,
and even polynomial-resolution approximate observations suffice
because differences of successive reports recover local injections.
Sparse prime-power birth clocks give a linear-bit upper bound for the
prefix observation protocol. A hierarchy of genuine finite arithmetic
quotients yields exact conditional entropy, information debt and
phase-locking projectors. This is a finite, source-authenticated
reconstruction and stability theorem, not equidistribution. Exact or
finely resolved null-conditioning freezes the Galois selection; one
cannot average it away. The genuinely different common-additive history
fiber and the full selected carry target are retained.

## HNR-01 — Frodo: literal marked null, local and accumulated conductors
(PROVED LOCAL, prior source identities retained)

Use the P,Q forcings of CC-03, LC-01, RR-01 and WBT-02/03b.
For clock n≥1 write d_j=8n-8+j, 1≤j≤7. Then

    r_P(n)=4/d_1-2/d_4-1/d_5-1/d_6,
    r_Q(n)=4/d_2+2/d_3+2/d_4-1/(2d_7),
    U^P_0=U^Q_0=0, U^W_n=16U^W_(n-1)+r_W(n).
    Δ_n=U^P_n-U^Q_n, f_n=Δ_n-16Δ_(n-1).

The signed null forcing has every nonzero residue slot:

    f_n=4/d_1-4/d_2-2/d_3-4/d_4-1/d_5-1/d_6+(1/2)/d_7.

These coefficients are units at every odd prime. Regrouping each rail:

    r_P=4/(8n-7)-1/(8n-3)-(3n-1)/[(2n-1)(4n-1)],
    r_Q=2/(4n-3)+2/(8n-5)+3n/[(2n-1)(8n-1)].

Their denominators are odd. Set

    E_0=1, E_n=lcm{positive odd j≤8n-1},
    m_n=den(f_n),  J_n=lcm(oddpart(d_1),...,oddpart(d_7)).

Then m_n|J_n|E_n, den(U^P_n),den(U^Q_n),den(Δ_n)|E_n.
Moreover J_n≤(8n)^7. Work with reduced rational denominators positive
including den(0)=1. Observe Δ_n mod 1; the literal signed source and
zero origin remain part of the passport. The actual complementary
completion is identical (WBT-03c), so Δ_n=T^Q_n-T^P_n=O(n^-1),
but the tiny real value does not delete its rational denominator.

**Valuation isolation lemma.** For odd q=p^k≥9, suppose an active pole
address d_j is divisible by q. At most one multiple of q occurs in the
seven slots since q>6. Every other term of f_n has p-valuation >-k;
that term has valuation ≤-k because its coefficient is a p-unit.
Thus v_p(f_n)≤-k. In particular if q is the largest p-power ≤8n-1
then v_p(f_n)=-k. Negative sign does not affect valuation.
From Δ_n=16Δ_(n-1)+f_n and 16 a p-unit, at least one of the two
successive states has denominator divisible by q. This last conclusion
does not claim that every individual state has the maximal denominator.

## HNR-02 — Samwise: universal prefix and shell saturation (PROVED LOCAL)

**Prefix theorem.** For every N≥1,

    lcm_(1≤n≤N) den(f_n)
      = lcm_(1≤n≤N) den(Δ_n)
      = lcm_(1≤n≤N, W=P,Q) den(U^W_n)
      = E_N.

For 3,5,7 use Δ_1=f_1=4/105, from U^P_1=47/15 and U^Q_1=65/21.
Every odd maximal prime power q≥9 enters first at j=floor(q/8)+1.
Then f_j has denominator divisible by q by HNR-01. The earlier
Δ_(j-1) has denominator dividing E_(j-1), which does not contain
q, so Δ_j has the same full q-depth. This also proves the local
birth witness without assuming a limiting distribution. All LCMs
divide E_N, completing the equalities.

**Shell theorem.** For every integer B≥1, put I_B=[B,2B)∩Z and N=2B-1.
Then

    D_B := lcm_(n∈I_B) den(Δ_n)
      = L_B := lcm_(n∈I_B,W=P,Q) den(U^W_n)
      = E_(2B-1).

This strengthens the previous seven-shell experiment. In particular
the equality is with the whole odd LCM through 16B-9, not only
equality of two possibly unsaturated observed conductors.

Proof for B≥4: for every odd prime p≤16B-9 let q be its maximal
power at that endpoint. Since 16B-9≥55, the maxima for 3,5,7 are
at least 27,25,49, respectively; every such q is ≥9. For n>B, the
active addresses through N are all integers in [8B+1,16B-9] except
multiples of 8. Seek an active multiple of q in this interval.

* q≤4B-5: the interval contains 8B-9 integers, at least 2q.
  It contains two consecutive multiples of q, not both multiples of 8
  since q is odd.
* q=4B-3 or 4B-1: take 3q, an odd address inside the interval.
* 4B+1≤q≤8B-5: take 2q, inside the interval and nonzero mod 8.
* q=8B-3 or 8B-1: these are the two endpoint exceptions. Here q first
  appears in clock B, and f_B has full q-depth by HNR-01. The previous
  state cannot contain q. Thus Δ_B itself has q-depth.
* q≥8B+1: take q directly.

All odd q fall in exactly one case. The ordinary interior witnesses
HNR-01 give q in Δ_n or Δ_(n-1), both in the shell. The exceptional
ones already occur at its initial clock. Thus every maximal prime-power
factor of E_N divides D_B. The opposite inclusion is HNR-01;
D_B|L_B|E_N proves the theorem. For B=1,2,3 direct rational recurrence
gives D_B=E_N respectively 105, 334639305, 166966608033225; the
independent executable checks all three against the odd LCM.

**Interior conductor corollary.** Put
F_B=lcm_(B<n<2B) m_n, with empty lcm 1. For B≥4 every maximal prime
power of E_N occurs in F_B except possibly q=8B-3 or 8B-1, so

    K_B=E_N/F_B | (8B-3)(8B-1) < 64 B².

In fact for B≥4 this debt is exact:

    K_B = ∏ p over maximal p^k ∈ {8B-3,8B-1}.

Both exception addresses are congruent to 5 or 7 mod 8. If such q
is a nontrivial power, its exponent is odd and its prime p≡5 or 7
mod 8, so k≥3 and q/p≥25. Also q/p≤(8B-1)/5≤4B-5.
The first case in the interval proof therefore isolates q/p
inside the shell. No interior active address can contain q,
since q<8B+1 and 2q>16B-9. Hence its exact residual debt is
one p-factor (if k=1, the same conclusion is immediate).
The two exceptional addresses differ by 2 so cannot share an
odd prime. All other top powers were recovered in the interior.
This proves the product, and the displayed loose upper bound
suffices for the stable decoder. F_B is the actual reduced
injection conductor, not a fabricated product. For B=1,2,3 the same divisibility need not be
imposed (B=1 has F_B=1); use exact finite conductors K_1=105, K_2=13, K_3=23. All three cases
are checked by the same rational calculation.

**Crucible: instantaneous saturation is false.** At n=20 the
literal den(Δ_20)=E_20/13; v_13(Δ_18),...,v_13(Δ_22)
are -1,-1,0,0,-2, the final clock admitting 13². Therefore the
theorem is about retained observations, not a perpetual one-clock
state invariant. More generally after a q≥9 birth, the non-eight
multiples of q are spaced by at most 2q in address space. Hence their
clock spacing is ≤ceil(q/4); every such active clock forces visibility
at one of its two adjacent state clocks. Over an arbitrarily long
history the denominator may disappear locally and reappear; the
marked prefix cannot forget its quantum of resolution. No assumption
that positive real tails forbid p-adic cancellations.

## HNR-03 — Sméagol: exact reconstruction of the embedding, not every arbitrary source
(PROVED LOCAL)

Fix N and A_N=(Z/E_N)^× (E_0=1 with singleton group). For a∈A_N
the finite cyclotomic transform acts on the genuine rational phase by
σ_a(e(t))=e(at) for t∈E_N^-1 Z/Z, e(t)=exp(2π i t).
For any set S of observed clocks ≤N, D(S)=lcm_(n∈S)den(Δ_n).
Two embeddings a,b give identical signed null phases on S iff

    (a-b)Δ_n ∈ Z for all n∈S
    iff a≡b mod D(S).

The reduction A_N→(Z/D(S))^× is onto: choose unit lifts independently
prime power by prime power by CRT. Therefore all report fibers have
exact cardinality φ(E_N)/φ(D(S)). In particular for I_B at N=2B-1
and the full prefix, HNR-02 makes the map injective, even though
the individual real phase values approach zero on the true trajectory.
This is an exact finite holographic recovery theorem on the
Galois orbit of one **authenticated source**, not on arbitrary pairs.

Explicit decoding: if t=v/m in lowest terms and a t mod 1=y, then
my is integral and a≡(my)v^-1 mod m. Use generalized CRT over all
observed denominators m. Compatibility checks overlapping prime
powers; incompatible reports are rejected rather than nearest-fit
accepted. For the new q=p^k at its birth j, p^k Δ_j is p-integral
and a unit locally. Thus the q-primary residue of the observed phase
recovers a mod q by multiplication by the inverse of the authenticated
coefficient. If using only f_j, the same isolation applies;
at j=1 f_1=4/105 gives all 3,5,7. These are exact arithmetic
phase operations on classical distinguished labels. They require
the rational source coefficients (Sam's marked register), not an
unknown continuous wave from which arbitrary integer data magically
appear.

### The three different fibers (the prior CC/LC construction is essential)

Do not equate this Galois fiber with the larger set of arbitrary
rational P/Q pairs. The accumulated lane envelopes of CC-03 have
intersection G_n=lcm(odd≤4n-1). Given a literal null at n, the
admissible **additive** P phases on those endpoint lattices form an
affine torsor of size G_n. Its common translation changes both P
and Q. LC-01's instantaneous shared conductor g_n=lcm(3,2n-1)
and LC-04's full-history common conductor
H_n=lcm(3,odd≤2n-1) restrict the zero-seeded compatible common
differences to the smaller affine torsor of size H_n. Indeed a
common injection change lies in g_n^-1 Z/Z, and since 16 is a unit
on odd conductors, successor images generate exactly H_n by lcm.
H_n|G_n|E_n. These unconstrained common shifts preserve the null but
are generally NOT Galois transforms of the literal pair. They can
violate local amplitude, numerator or origin contracts.

LC-02/03 adds the local real forcing interval 0<r_P(n)<1/g_n,
n≥2, to choose the literal source from its recovered CRT coset.
The first-clock unwrapped integer correction is 3; the authentic
zero seed and phase reconstruction require retaining that mark.
See the formula in LC-02 and the proof spine. The new result leaves
this prior reconstruction intact and supplies its Galois analogue;
it does not erase the actual selected carry k_n of LC-04.

This distinction is crucial. Log-cardinality scales are ∼8n
for the full envelope (and φ(E_n)), ∼4n for endpoint common pairs,
∼2n for the causal-history common fiber. The last exact source
selection is a *different* operation than fixing the Galois orbit.
All asymptotics use the classical prime number theorem for odd prime
powers. No cardinality law implies selected phase mixing.

## HNR-04 — Stable holographic null decoder, polynomial aperture (PROVED LOCAL)

The naive spacing of Δ_n alone is exponential in n. Use the native
temporal innovation f_n instead. For real/circle reports y_n of
aΔ_n mod 1 with circle error ≤ε, take y_0=0 when using a prefix.
Then y_n-16y_(n-1) has circle error ≤17ε relative to a f_n.
This is the ordinary circle triangle inequality and multiplication
is 16-Lipschitz. Since a f_n has known denominator dividing m_n,
nearest-grid rounding in m_n^-1 Z/Z recovers it exactly if

    17 ε < 1/(2m_n).

No assumption of independent measurement errors. The resulting
innovation phase is inverted mod m_n as in HNR-03. For a prefix
through N all innovations identify a uniquely by HNR-02. On a
shell n>B, they first give a mod F_B. Attach the initial observation
y_B: within an innovation fiber write a=a_0+F_B t mod E_N.
Its initial phase differences are multiples of 1/K_B because
F_B Δ_B can be written as an integer / K_B. The anchor is injective
on that fiber: equality of Δ_B and all innovations gives equality of
all observed null phases by the recurrence, so HNR-02 forces same a.
Distinct initial phases in the fiber are separated by ≥1/K_B.
If ε<1/(2K_B), round to the uniquely closest anchor image. There
is a direct modular implementation: solve the one linear congruence
for t mod K_B using the increment (necessarily invertible if K_B>1).
Specifically gcd(E_N Δ_B,K_B)=1 follows from
lcm(den Δ_B,F_B)=E_N, the lcm form of the shell theorem.
For K_B=1 no extra information is needed.

In both cases, a uniform sufficient shell precision for all B≥4 is

    ε < 1/[34(16B)^7].

The injection bound m_n≤(16B)^7 and K_B<64B² ensure both tests.
For B≤3 the same (very conservative) precision works by direct
finite conductors and injection bounds. Prefix precision can use
ε<1/[34(8N)^7]. Thus logarithmic bits per clock are sufficient
to recover an embedding whose address has Θ(B) bits. The proof
also shows pairwise report separation: any distinct embeddings
cannot both lie within this aperture of the same observation vector.
This is a resolution guarantee **relative to actual recorded null
phases**, not conditioning on the vanishing real limit zero at
an incompatible width. It is sufficient, not claimed optimal.

**Sparse birth protocol.** For a prefix observe only clock j(q) and
its predecessor (zero known), for each odd prime power q≤8N-1.
Let C be this union of clocks, merging duplicates. The decoded f_j
contains each maximal q at its birth, so its modular residue suffices
to recover a, exactly as in HNR-02. The required precision is
O(log N) bits per observation while the number of distinct birth
clocks is at most the number of prime powers, O(N/log N) by the
classical prime number theorem (higher powers O(sqrt N log N)).
Hence O(N) bits suffice in total, assuming known birth schedule,
pole passport and ordinary uniform fixed-length binary quantization.
For example m=ceil(log2(68(8N)^7)) bits of angle floor precision
has error <2^-m and meets the bound. Time/index labels are known
to both parties, not encoded anew per observation. Any injective
fixed-length binary observation protocol needs at least
log2 φ(E_N)=Θ(N) bits, since there are that many possible embeddings.
Thus the order of observation bits is optimal on this class; not
a statement of runtime, bit-optimal constants, efficient state
preparation or solving π normality. Calculating local forcings and
prime-power schedules is a separate, explicit finite task.

**Erasure robustness.** On I_B remove s clocks arbitrarily.
Decode only innovations whose two endpoint reports remain. Let
F_C be lcm of their actual m_n. At most 2s interior innovations
are lost. Divisibility shows

    E_N/F_C | (E_N/F_B) * ∏_(lost n) m_n,
    log(E_N/F_C) ≤ log K_B + 14 s log(16B).

The divisibility follows primewise from lcm after deletion
(lost powers may overcount, safe bound). Therefore the partial
observation leaves at most E_N/F_C possible full addresses;
actual anchors may shrink the fiber further. With s=o(B/log B)
the residual log-size bound is o(B). This is an upper bound on
unresolved capacity, not evidence that discarded phases are
statistically independent. Mutating the denominator marks or
forgetting the local recurrence invalidates the decoder. The
old LC-02 rational rounding and SOR finite tomography are material
antecedents; their stable input is now implemented by temporal
differences of native null phase reports.

## HNR-05 — Successive arithmetic resolutions and exact phase-locking law
(PROVED LOCAL finite Hilbert model)

The sequence E_n is nested. At birth of a new odd prime p,
the quotient of unit-group sizes contributes p-1; at birth of
another power of an already present p it contributes p. Thus

    R_n=φ(E_n)/φ(E_(n-1))
       = ∏_(p first born at n) (p-1)
         ∏_(p^k,k≥2 born at n) p.

Products over no births equal one. At n=1, R_1=(3-1)(5-1)(7-1)=48.
The actual report prefix is equivalent to the reduction a mod E_n.
The maps q_(N,n):A_N→A_n are the genuine surjective reductions
with constant fiber size; they compose exactly. Uniform counting
laws on these finite groups push forward to uniform counting laws.
This is a projectively consistent reference field (its inverse
limit is the odd-prime unit product), not a sampling law of the
selected integer history. Uniform entropy of the retained label
is log φ(E_n), conditional remaining entropy log φ(E_N)-log φ(E_n).
Each stage resolves log R_n; no double counting. By prime
factorization log E_n=ψ(8n-1)-floor(log_2(8n-1))log 2,
so log φ(E_n)∼8n using PNT and the elementary bound
sum_(p≤x)|log(1-1/p)|=O(log x).

Put the same fine Hilbert space ℋ_N=ℓ²(A_N) throughout.
Let V_n|a>=e((a-1) f_n)|a>. The phase-sensitive group average

    Q_n = m_n^-1 Σ_(j=0)^(m_n-1) V_n^j

is a genuine orthogonal projector onto a≡1 mod m_n,
by finite character orthogonality. It uses local period m_n
(polynomial), not the exponentially large full conductor.
Here a=1 is the declared source label; change the anchor to b
by replacing a-1 by a-b if appropriate. The projectors commute.
Define P_0=I, P_n=Q_n P_(n-1). HNR-02 implies

    P_n|a> = 1_(a≡1 mod E_n)|a>,
    rank P_n = φ(E_N)/φ(E_n),
    P_m P_n = P_max(m,n).

For normalized uniform |Ω_N>=φ(E_N)^-1/2 Σ|a>, the
conditional success probability at each retained seam is exactly

    ||Q_n P_(n-1)Ω_N||² / ||P_(n-1)Ω_N||²
       = 1/R_n.

The product telescopes to 1/φ(E_N), and normalized P_NΩ_N=|1>.
This is an exact arithmetic phase-locking law for a declared
postselection/filter, not dynamics proving that a physical
system samples that path for free. Keeping the complement
records all rejected fibers; ∑log R_n=log φ(E_N) precisely
pays the selection cost. The deterministic decoder in HNR-04
instead carries the actual measurement information and does not
assume probability of selecting it. In the shell use interior
innovation projector P_F (indicator a≡1 mod F_B) and apply
the anchor average of period K_B **on that subspace**:
P_F K_B^-1 Σ_(j<K_B) e(-jΔ_B) M_(Δ_B)^j equals |1><1|,
where M_(Δ_B)|a>=e(aΔ_B)|a>. Outside P_F the anchor average
alone need not be a projector; charging that order is essential.
This pays only polynomial periods at each step. No spectral
shortcut or unattested phase alignment is claimed.

### The inherited Fourier/entropy debt becomes native to this tower

For q_(M,n) between A_M and A_n, lift ℓ²(A_n) isometrically into
ℓ²(A_M) by fiber-constant vectors divided by sqrt(fiber size).
Its adjoint is normalized fiber summation, as in archive DF1–DF3.
On the fine space the fiber-mean projection C_n is conditional
expectation onto a mod E_n, with C_n C_m=C_min(n,m).
All stages use the same source group. For any f,

    ||f||² = ||C_0 f||² + Σ_(n=1)^N ||(C_n-C_(n-1))f||².

Each summand is also exactly the character energy on newly visible
characters (finite abelian Fourier on the **unit group**, not the
additive cyclic group). No overlap or double-counted prime entropy.
The density representation by counting or normalized Haar gives the
same identities with corresponding inner products. These C_n (average
over all cosets) differ from P_n (retain one canonical coset).
Only under an additional selection law may averaging C_n be replaced
by the actual P_n. The uniform Haar projective family is fixed by
coarse reduction; the coherent full fine label is reconstructed by
conditioning or by the certified decoder, not by a free fixed point.

## HNR-06 — Gandalf: source-locked null Hamiltonian and explicit Green bound
(PROVED LOCAL)

For a finite shell and N=2B-1 use the following positive diagonal
operator on the above marked state space:

    L_B = (I-U_B)^*(I-U_B) +
          Σ_(B<n<2B) (I-V_n)^*(I-V_n),
    U_B|a>=e((a-1)Δ_B)|a>.

Its kernel is exactly span{|1>} by HNR-02; vanishing eigenvalue
means **all** actual shell null phases match, not merely mean
lock or small endpoint. If a≠1 fails some interior innovation,
then its nonzero mismatch is on an m_n-grid, so
|1-e((a-1)f_n)| ≥ 4/m_n (use |1-e(t)|≥4||t|| on the circle).
If all innovations match, a≡1 mod F_B and the initial mismatch
is on the K_B-grid, with nonzero modulus ≥4/K_B by the anchor
injectivity. Consequently

    λ_min^+(L_B) ≥ 16/max(K_B,max_(B<n<2B)m_n)^2
                ≥ 16/(16B)^14  (B≥4).

Use exact denominators for B≤3 and singleton trivially.
For normalized shell cost L_B/B, divide this gap by B.
Thus the inverse on the orthogonal complement exists, with
norm ≤(16B)^14/16, and
||ψ-<1|ψ>|1>||² ≤ (16B)^14 <ψ|L_B|ψ>/16.
This is Gandalf's explicit null rigidity/Green-energy estimate.
It is a finite source-marked diagonal Hamiltonian on Galois
addresses; it is not the circle free Hamiltonian, the Gaussian
physical field, or the completed Weil form.

Alternatively sum the complementary commuting projectors
I-Q_n (plus the exact ordered anchor projector described above)
or use I-P_N; the exact projector has a unit gap. This spends
polynomial local harmonic orders or the corresponding acquired
bits and is not a free spectral acceleration of the arithmetic
problem. The heat flow e^-tL_B converges to the canonical projector,
not a unitary time evolution and not a randomizing BBP flow.
Its underlying common-field notion is a rigorously identifiable
null state across arithmetic resolutions. The gap proves stability
of that identification, not statistical normality of the selected
phase.

## HNR-07 — Gollum and CUCC: what the new rigidity does and does not buy
(PROVED boundaries; conditional phase transport OPEN)

For the WBT Galois reference law, a fine shell aperture
A_ε={a: max_n||aΔ_n-Δ_n||≤ε} with ε satisfying HNR-04 has
only the canonical unit. Its probability under the full uniform
group is exactly 1/φ(E_N); on the fixed-complement fresh-prime
reference it is 1/∏_(p fresh)(p-1). Thus precise null-conditioning
costs Θ(B) log-mass. This is sharper than WBT-05b's obstruction
on unconditioned reference transport (its Ω(B/M_joint) lower
bound at constant null width). Approximate null relative to
the limiting value zero is different: at polynomial fine
aperture the actual Δ_n=O(n^-1) need not even lie inside that
event. Keep the actual finite null and two widths distinct.
A mean-square aperture on actual reports implies sup error
≤sqrt(B) times its RMS and hence also collapses when sufficiently
fine; coarse RMS conditions do not automatically reconstruct.

The exact null and all odd rail magnitudes are also insufficient
outside the Galois orbit of the fixed genuine source:
WBT-06's common dyadic alteration of P and Q preserves their
literal difference while locking the altered selected phase;
its forcing passport fails. It is not refuted by, and does not
refute, HNR-02/03. Likewise an arbitrary source with the same
one-clock conductor or incomplete coherent family can belong
to an entirely different orbit. The denominator/phase passport,
the allowed transformations and the zero seed are part of the
theorem. Neither arithmetic holographic reconstruction nor a
positive null Hamiltonian forces the actual transverse phase
to equidistribute.

**Next decisive construction:** Use the source-faithful
cofactor fiber of LC-04 (not pretend that exact Galois null
conditioning leaves a bath) and investigate WBT-05b's joint
conditioned transverse determinant in intermediate apertures
where the null has economic resolution but leaves a nontrivial
fiber. The erasure bound identifies precisely what a sparse
set of missing local marks can encode. Derive, not posit,
a two-sided cost for any selected persistent transverse defect,
and price the full source-preserving transport against the
conditional bias law. Check the common dyadic mutant, the
instantaneous 13 dropout and the exact stabilizer first. The
final selected inequality in the proof spine, RH positivity and
π normality all remain OPEN. See [ARCHIVE_UPGRADE.md](ARCHIVE_UPGRADE.md)
for the specific recovered machinery and scope of each upgrade.

## HNR-08 — The objective observable algebra resolves exactly by prime birth
(PROVED LOCAL; UA-01/02 and HB-03/04 upgraded)

Work on ℓ²(A_N). At resolution n≤N, write G=A_N, H=A_n,
K=ker(q_(N,n)). Declare the allowed reversible address transports
T_b|a>=|ba> for b∈G, and diagonal phase tests from the prefix null.
The latter generate all functions of the quotient label in H:
they separate distinct labels by HNR-03, and the finite spectral
projectors constructed in HNR-05 at any reference b realize the
fibre indicators. Let 𝒜_n be the unital finite *-algebra generated
by those tests and translations. These are virtual cyclotomic
address transformations, not assumed to be physically executable
operations or to preserve each observed phase value.

**Exact algebra resolution.** An operator S commuting with all
translations has entries S_(a,b)=s(a b^-1) because G is abelian and
the regular action is transitive; conversely such convolution
operators commute with translations. Commutation with all quotient
indicators requires S_(a,b)=0 unless q(a)=q(b), equivalently
a b^-1∈K. Therefore 𝒜_n' is convolution by functions supported
in K, i.e. the commutative group algebra of K in its regular
action on the fibers. Decompose by the characters of K; each
joint eigenspace has dimension |H|, one copy per quotient coset.
The finite-dimensional double commutant gives

    𝒜_n ≅ ⊕_(χ∈K^hat) M_(φ(E_n))(C).

Thus there are φ(E_N)/φ(E_n) unresolved superselection sectors,
each with visible matrix size φ(E_n). At a birth the block size
increases by R_n, and the number of sectors decreases by R_n.
The resolutions form a nested inclusion, not an asserted
noncanonical tensor-factor identity between sector labels.
At n=0 the translations alone generate an abelian algebra even
though they connect every address. At n=N the null separates
everything and the commutant is scalar; the matrix units are
E_a T_(a b^-1) E_b=|a><b|, yielding the full matrix algebra.
This is a source-native instance of UA-01's abstract one-point
projector condition. In particular geometric connectivity
and a unitary loop alone would not have supplied it.

**Erasure/coherence calibration.** Apply the HB-04 code lesson to
the exact finite null quotient. The isometry
|a>↦|a>_R |q(a)>_report is a classical label-recording code. If
the report is lost, the channel on R is dephasing by the quotient
projectors E_h: ρ↦Σ_h E_hρE_h. Its exact within-fiber algebra is the
direct sum of |H| matrix blocks of dimension |K|, not 𝒜_n above.
These are two distinct experiments: in the first the report
is available along with reversible address transports; in the
second the environment records the report and is inaccessible.
Every basis label can still be read from R, but inter-fiber
coherence cannot in general be recovered. The largest exact
quantum-correctable subspace has dimension |K|: a full fiber
attains it; any correctable subspace Q must satisfy
P_Q E_h P_Q=c_h P_Q (environment effect independent of input),
with some c_h>0. Rank then gives dim Q≤rank E_h=|K|.
For the full-space maximally-entangled input, optimal squared
entanglement fidelity after local recovery is 1/|H|: tracing
the report decomposes into |H| equally weighted reference
blocks, each of Schmidt rank |K|; projection onto each block
costs a factor |K|/|G|. Identity recovery attains the bound.
This is a classical mathematical code on the Galois labels,
not evidence of physical quantum dynamics, entanglement-mediated
normality or efficient implementation. It is a precise warning
against erasing the newly revealed marks while claiming to
retain arbitrary coherent combinations.
