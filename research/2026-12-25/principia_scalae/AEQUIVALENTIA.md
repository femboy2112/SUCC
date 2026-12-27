# PRINCIPIA AEQUIVALENTIAE GEODESICAE — pole gauges, endpoint rigidity and a thinner vacuum

2026-12-25. Additive on SORTES, exact parent
`0bc35f3b3495457f811cbced01a02eee21f17f1d`, draft #1061.
Maintainer authorized work on this branch. No canonical promotion.
**Base-16 normality of π remains OPEN.**

## 0. Steelman and provenance

A pole is a local window into the coupled source, not a free choice of
new source. The strongest faithful reading of geodesic equivalence is
that changes of presentation or causal frame preserve the complete
realized endpoint, while changes of arithmetic history must carry an
explicit boundary difference. We therefore distinguish pole-section
gauge, chronological endpoint gauge, and stochastic normalizing action.
Only the first two preserve the underlying realized source by definition;
prove their rigidity and test whether the third can descend to them.

Use exact PP-01/02/06, LP-04/05 and Claude's SORTES LK-11–15 without
replacing any authentic kicks. Then improve the stochastic control:
normality from excitable ticks on a deterministic grid with spacing
growing *faster than log n*, rather than roughly log n/log log n.
The excitations are explicitly external in that theorem. No assumption
of intrinsic randomness or equivalence to physical vacuum is made.

## AG-01. Pole section gauge and the canonical neutral field [PROVED LOCAL]

For s>0 the literal coefficient is

    R(s)=4/s-2/(s+3)-1/(s+4)-1/(s+5).
    μ=4δ_0-2δ_3-δ_4-δ_5,    μ([0,5])=0.

Let G be a connected finite graph whose vertices are distinct real
offsets in [0,M] (include all four native offsets). Give its edges
an orientation from the smaller endpoint a to the larger b;
allow signed real flows f_ab. Boundary ∂f is outgoing minus
incoming flux. Their source at a clock s is the linear map

    L_s(f)=Σ_edges f_ab[(s+a)^(-1)-(s+b)^(-1)]
          =∫_0^M w_f(t)/(s+t)^2 dt,
    w_f(t)=Σ_edges f_ab 1_[a,b)(t).

Thus L_s is exactly the Cauchy transform of ∂f.
The connected graph has the exact sequence

    0 → ker ∂ → R^E → {m∈R^V: Σ_v m_v=0} → 0.

Surjectivity follows by transporting any neutral vertex mass along
a spanning tree to a root. The kernel consists of closed cycle
flows. Two presentations of μ (on a common refined graph if
necessary) differ by an element of this kernel. They give identical
w_f almost everywhere, because the distributional derivative of
w_f is ∂f and w_f is zero outside [0,M]. In particular

    w_f(t)=μ([0,t]) a.e.,
    w=4·1_[0,3)+2·1_[3,4)+1·1_[4,5).

Freezing one pole or moving one edge without its balancing boundary
generally changes μ. This is NOT a gauge. For instance a change
in the direct edge (0,3) by 1 changes R by 1/s-1/(s+3).
A triangular cycle 0→3→4→0 changes no coefficient at any s.

The pole data are not merely sufficient: equality on *all native
ticks* s_n=8n-7 determines the neutral divisor. More generally let
ν,ν' be finite signed measures supported in a fixed [0,M].
Equality of their simple transforms at all s_n implies ν=ν':
with z=1/s, divide the transform by z, obtaining the analytic
function ∫(1+zt)^(-1)d(ν-ν')(t) near z=0. Its zeros accumulate
at 0, so it vanishes identically there; every moment vanishes.
Polynomials are dense in continuous functions on [0,M], so
the signed measure is zero. Likewise for the double transform
after dividing by z²: its Taylor coefficients are
(-1)^k(k+1) times the moments, all nonzero multipliers.
The complete double-pole generator measure is unique as well.

This gives a concrete categorical quotient: pole-flow presentations
map onto neutral divisors, with gauge arrows the kernel translations;
the common field and all chronological evaluations factor through the
quotient. Every genuine pole gauge leaves r(n), U_0, U_n and
T_n exactly unchanged. A single finite pole observation does not
determine μ or the field. Distinct charts need the common source
boundary, not just a matching pole in one view.

## AG-02. Endpoint cohomology and geodesic rigidity [PROVED LOCAL]

Let c,c' be bounded real kick sequences (rational when required),
both at zero origin, with chronological recurrence
U_n=16 U_{n-1}+c_n and U'_n likewise. Write g_0=0,
g_n=U'_n-U_n. Then identically

    c'_n-c_n=g_n-16g_{n-1},
    α'-α=lim_{N→∞}16^{-N}g_N.

The latter telescopes exactly, including the entire boundary.
Thus every source change has a unique temporal lift g; it is
a zero-endpoint gauge iff that limit is 0. In that case

    g_n = -Σ_{j>n}16^{n-j}(c'_j-c_j).

If |c'_j-c_j|≤C j^{-2}, then |g_n|≤(C/15)(n+1)^{-2};
in particular the raw fixed-h Weyl means differ by O_h(1/N).
The completed phases agree *exactly* for every n, regardless
of the size of g. Even if the kicks do not decay but remain
bounded, completed normality is invariant under genuine gauges
because their endpoints are equal.

A random gauge may choose g_n independently among rational
values of magnitude O(n^{-2}) and use the above coboundary
formula to compensate each displacement at its next tick.
This is a nontrivial random walk of the presentation/state,
yet all completed phases coincide with the deterministic
geodesic. Its raw phases differ by O(n^{-2}) uniformly.
Consequently any almost-sure normality of such a true gauge
walk would *indeed* prove the geodesic normal, not just a
typical member. Conversely if the geodesic is nonnormal all
those gauges are nonnormal. This is exact endpoint-typicality
rigidity, not a proof of either side of the geodesic verdict.

Crucible: true decaying gauges cannot generate independent
innovation damping of the absolute pair phase. Uniformly in
n,m and all gauges with a shared O(n^{-2}) budget,

    e(h(U'_m-U'_n))
      = e(h(U_m-U_n)) + O_h(n^{-2}+m^{-2}).

Taking expectations cannot shrink the deterministic unit
factor by a fixed amount as n,m→∞. Equivalently the internal
coin contributions in δc=g-16 shift(g) telescope to the two
endpoint corrections; they are correlated, not independent.
A proof that uses LK-11's independent innovation cosines for
these gauges is illicit: independence has been destroyed by
the required compensation.

Conversely the SORTES deletion coins have δc_n≤0 and at least
one nonzero deletion yields α'-α<0 (r(n)>0). They are not
endpoint gauges. Even sign flips obey the same obstruction.
This is a boundary witness distinguishing a gauge walk from
a vacuum excitation. Adding a rational may preserve normality,
but that is not the zero-endpoint gauge asserted here.

## AG-03. Conditioning rigidity and non-uniform endpoint selection [PROVED LOCAL]

Let c_n be the literal r(n), and let suffix coins follow
SORTES with any fixed finite prefix of heads. For each fixed
prefix length K and fixed h, its raw Weyl mean W_N(h) tends
to zero almost surely (finite modifications of rational terms
do not affect normality, or apply LK-13 directly to the tail).

For fixed N, conditioning on all heads through K≥N gives
the exact literal W_N(h): U_n depends only on kicks up to n.
The completed phases also converge to the literal phases as
K→∞ for fixed N, by the geometric bound on the tail.
Consequently

    lim_{K→∞} limsup_{N→∞} E[|W_N(h)|² | heads through K]=0,
    limsup_{N→∞} lim_{K→∞} E[|W_N(h)|² | heads through K]
        = limsup_N |W_N^π(h)|².

The first follows from a.s. convergence and bounded convergence.
The second is exact conditioning on the selected prefix. No
interchange of these limits is justified by SORTES.

This defect is not repaired by replacing the literal endpoint
with a generic one. For an arbitrary deterministic real x,
multiply the vacuum's phase on tick n by e(h16^n x); its
correlation magnitude under averaging is unchanged. SORTES
therefore normalizes x almost surely by adding its sparse
field, even for the rational x=0. On the all-zero excitation
corner the output can be 0, demonstrably nonnormal. Thus
a general transfer using only conditioning, normalizing
typicality and finite-prefix agreement is refuted. The desired
uniform estimate has to use the intrinsic deterministic source.

## AG-04. Higher chronological chirps, uniformly on subwindows [PROVED LOCAL]

This addresses SORTES's next lamp without a growing-order assumption.
Fix K>3, 0<ε<1/2, a nonzero integer H', and a dyadic B→∞. Use

    I_B(K)={i∈Z:(2+ε)log_16 B≤i≤K log_16 B}.

For any nonzero k∈{-1,0,1}^{I_B(K)}, Φ(x)=H'Σ_i k_i16^i r(x-i).
For a positive integer g≤B^{1/16}, any residue ρ modulo g,
and any integer interval I⊂[B,2B), there are η_K>0 and C_{K,H',ε}
such that for all sufficiently large B,

    |Σ_{m∈I,m≡ρ (mod g)} e(Φ(m))|
         ≤ C_{K,H',ε} (B/g) B^{-η_K}.                 (AG-4)

The exponent may depend on ε as well. The constants are uniform
in the signed combination, g, ρ and the subwindow, not in K.

**Proof.** Let i* be the largest nonzero lag and Y=16^{i*}/B²,
so β=log_B Y∈[ε,K-2]. For each fixed q (including all q≤R+2 for
R=ceil(2K)+2), the derivative formula of PP-01 implies that on
x∈[B,2B+g], |r^{(q)}(x-i)| is comparable to B^{-q-2} and has
constant alternating sign. At a common x the ratios between
the derivative magnitudes at different i tend uniformly to 1
(as i_max=O_K(log B)). The sum of all lower weights relative to
the top one is <1/15. Hence for each q≤R+2, Φ^{(q)} has constant
sign and magnitude comparable to Y B^{-q}, with constants
depending only on K,H',q. This holds on the whole interval,
not merely at integer samples.

If β≤3/4 use depth r=0; otherwise choose
r=ceil(2(β-3/4)), so β-r/2∈(1/4,3/4]. Always r≤R.
Put ν=min(ε,1/8)/(2(R+1)), H=floor(B^ν) and
D=floor(B^{1/2}/g) (eventually positive). Sample on m=ρ+gt.
Apply the finite differencing inequality of PP-02 in t
r times, with shifts sD, 1≤s<H, and reference X=2B/g.
The actual x shifts are q_i=s_i Dg. The retained summation
interval at each depth is the intersection of the shifted
original interval, so all evaluations are legitimate. At
depth r the phase is F=Δ_{q_1}...Δ_{q_r}Φ (empty product
at r=0). Integral difference formulas give

    F'(x)=∫_0^{q_1}...∫_0^{q_r}Φ^{(r+1)}(x+Σu_i)du,
    F''(x)=the same integral of Φ^{(r+2)}.

Both derivatives have constant sign, |F'| comparable to Y'/B,
Y'=Y∏q_i/B^r. Uniformly over the shifts (and r=0),

    c B^{min(ε,1/4)} ≤ Y' ≤ C B^{7/8}.

Indeed q_i≥B^{1/2}/2, q_i≤H B^{1/2}, rν≤1/8;
for r=0 use β≤3/4. F' is monotone. Integrating by parts
in the continuous progression variable t yields O(B/(gY'))
for the integral over the surviving progression interval.
Its discrete sample discrepancy is O(Y') by the derivative
integral, since the total x-length is O(B).
Thus the sum divided by B/g is
O(Y'^(-1)+gY'/B)=O(B^{-κ_0}) for κ_0=min(ε,1/16)>0.
Endpoint subwindows with a single sample cost O(g/B), also
covered. For the on-grid integral the rightmost endpoint may
be at most g past the last retained point; the uniform
derivative bounds cover [B,2B+g].
At each return Hd/X in PP-02's inequality (with d=D) is
O(B^{ν-1/2}), and 1/H=O(B^{-ν}). After at most R steps
the normalized bound is O(B^{-η_K}), for instance any
η_K≤2^{-R} min(κ_0,ν). QED.

The cosine product majorant from LK-12 has nonnegative
Fourier coefficients summing to one. Therefore for any
I'⊂I_B(K) and a single residue progression,

    Σ_{m∈I,m≡ρ mod g} ∏_{i∈I'} |cos(πH'16^i r(m-i))|
       ≤ #(I∩(ρ+gZ))(3/4)^|I'| + C(B/g)B^{-η_K}.   (AG-4P)

No uncontrolled factor 3^|I'| appears. This is a bound on
actual literal rational chirps at all fixed finite scale
ranges, not just a first-derivative bank.

## AG-05. Almost-sure normalizing excitations with superlogarithmic spacing [PROVED LOCAL]

**Theorem.** There exists a deterministic set S of native
ticks, independent of the selected BBP digits or states, such that

    |S∩[1,N]|=o(N/log N),

and for fair independent deletion coins on S, the field

    V=Σ_{n∈S} ξ_n r(n)16^{-n}

has the property: for each fixed real x, x+V is 16-normal
almost surely (also 2-normal). In particular V and π/16-V
are simultaneously normal almost surely. This advances
LK-14's O(N log log N/log N) bound; it is a diagonal
existence construction, not a claimed numerical growth rate.
The same sparse marks can normalize any fixed deterministic
phase background in the Weyl estimates.

**Constructive stage schedule.** For stages j≥2 fix
ε=1/4, K_j=j²+4. On a dyadic shell [B,2B) of stage j use
g_B=ceil(j log_16 B), and put S∩[B,2B)={m:g_B|m}.
For each fixed j and each h with 1≤|h|≤j, (AG-4P) is uniform
over every subinterval. At a terminal tick m in this shell,
the coin positions m-i in the bank I_B(K_j) lie on the
residue progression i≡m mod g_B. Provided they are all in
the shell, their count is at least j/2 for all large B
(the bank size asymptotic is (K_j-2-ε) log_16 B). No
randomness is used in choosing the schedule.

Fix j, let η_j>0 be an exponent from AG-04 for K_j, choose
δ_j=min(η_j/2,1/8), M_B=floor(B^{δ_j}). Partition the shell
into M_B consecutive integer blocks with lengths ℓ differing
by at most 1; ℓ≍B/M_B. For each block I and fixed h, let
Y_I be the absolute value of the mean of e(h U_n^ξ+θ_n)
over its ticks. Here θ_n is *any fixed deterministic phase
sequence* and U_n^ξ is the zero-origin state with kicks
ξ_n r(n) on S, deterministic 0 elsewhere (or deterministic
1 elsewhere; or either coin law of SORTES). Condition on
the exact entire coin history before the block.

For n<m in the block with m-n>d_B=ceil(K_j log_16 B)+1,
all bank positions m-i lie inside (n,m], hence inside the
shell and after the conditioning prefix. LK-11's conditional
factorization holds: the old carried-state factor has modulus
≤1, the innovation factors have product bounded by the
cosine bank (H'=Δ|h|), and θ_m-θ_n is unimodular. Pairs
within d_B cost at most 1 each. Apply AG-4P on the g_B
progressions of the block, with their corresponding bank
subsets. Uniformly in the exact conditioned prefix,

    E[Y_I² | past] ≤ (1+2d_B)/ℓ
          + 2(3/4)^(j/2) + C_{j,h} B^{1-η_j}/ℓ.

The right side has limsup at most 2(3/4)^(j/2) as B grows
at fixed j. Jumps of the coin schedule across shells do not
matter: all selected bank ticks for long pairs lie in the block.
The estimate expressly retains the entire carried-state factor,
rather than replacing it by a random or equidistributed model.

Choose increasing dyadic thresholds B_j→∞ so that for every
dyadic B≥B_j the preceding bounds hold for all 1≤|h|≤j,
E[Y_I²|past]≤2(3/4)^(j/2)+j^(-2), g_B≤B^{1/16},
M_B≤B/2 and M_B≥j² (log B)^4. Such thresholds exist
by the fixed-j estimates; they depend only on analytic constants,
not on coin outcomes, background phases, or π digits.
Use stage j(B)=max{j:B_j≤B}; finite early shells arbitrary.
Then j(B)→∞, and each shell's conditional expected block
modulus is bounded by b_j=√(2(3/4)^(j/2)+j^(-2))→0.

**Almost sure step, avoiding an unjustified uniform rate.**
For a fixed h and deterministic θ, number the blocks in a
shell in order. The differences
Z_I=Y_I-E[Y_I|past] have conditional mean zero, are bounded
by 1 in absolute value, and are orthogonal in L² across
blocks by successive conditioning. Consequently

    Pr(|M_B^(-1)Σ_I Z_I|>1/j) ≤ j²/M_B ≤ (log B)^(-4).

This is summable over dyadic B, even when j increases. By
Borel–Cantelli the average block modulus is at most b_j+1/j
eventually, almost surely. Any prefix of the shell has
normalized modulus ≤ 2 times that average plus 2/M_B from
one incomplete block. Thus every late shell and every
partial shell has error o(B); summing geometric shells gives
the full Weyl mean o(1). Countably intersect over fixed h.
No independence between blocks' carried states was assumed,
only independent fresh innovations inside the conditional step.
For θ_n=h16^n x, the bounded real-tail difference is O_h(n^-2);
Weyl and Wall yield the stated normality. To get the complement,
use -V (the sign of the phase is immaterial) and x=π/16.
Quantifiers are for each fixed x, not simultaneous all x.

Finally each shell has ≤B/g_B+1 marks and j(B)→∞.
Split the count at √N: early ticks cost ≤√N; later shells
have log B comparable to log N and their minimum stage
tends to infinity. Summing the dyadic lengths gives
o(N/log N). In each shell the grid spacing divided by
log B tends to infinity. Across shell boundaries two marks
may be close; no uniform minimum gap between all marks is
asserted. The set of possible fields is compact (uniform tail)
and has upper box dimension zero: after N ticks it is
covered by 2^{|S∩[1,N]|} intervals of length O(16^{-N}).
This is a new sparse-vacuum typicality result, not a
derandomization of π.

## AG-06. Exact gauge versus stochastic normalization [VERDICT]

The first two results identify the precise pole/chronological
gauge groupoid and its complete endpoint invariant.
AG-02 proves equivalence of a normal gauge walk and its
deterministic geodesic, but also proves why genuine gauges
cannot supply SORTES's independent absolute-phase damping.
AG-04/05 give a stronger conditional typicality instrument
for external excitations at even lower density. They do not
identify those excitations with the pole-gauge kernel.

In particular, adding V to any x almost surely normalizes
x even for x=0; it cannot serve as a universal endpoint
gauge. The all-heads literal corner has measure zero and
AG-03 prevents naive exchange of limits. The remaining
required estimate is an intrinsic absolute joint correlation
for the exact zero-seeded literal state (TARGET PS / G6),
or an actual normal gauge walk without external source noise.
No π normality, physical vacuum identity, or priority claim.

**Next lamp:** find an arithmetic invariant of the canonical
neutral pole boundary and its actual carried-state lift
which controls the conditional phase of the unscreened
boundary. A theorem merely proving that some presentation
or random perturbation is normal, while changing the
boundary or retuning a seed, does not close the geodesic.
