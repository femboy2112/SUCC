# PRINCIPIA EULERI CYCLOTOMICA — native Euler-cyclotomic antiresonance

2026-12-23. Additive research-only child of PRINCIPIA PTOLEMAICA #997,
exact head 65e91f36a5c004f8020cefd5d4e5567af7006b60, tree
de08248ba5db22f73f05f15a1c239ef91e69a831. No edits to main,
consolidation, canonical ledgers or prior donors.

## 0. Steelman, source passport, hole contract

Target: the growing-frequency term in PT-04 inequality (6) and
the complete signed native complement of PT-05. The intuition is that
Euler describes the same chronological difference at the analytic
character place and the finite recurrent prime place. Resolve exact
cyclotomic layers on the authentic source, find a separation criterion
that survives the signed complement, and test hostile coherent models.
A proof of complete BBP cancellation would require an actual cofinal
source estimate, not divisibility by itself. This packet obtains an
exact coupled-prime vacuum cancellation, paired-endpoint evaluation
and a sharpened conditional cofinal bound, but NOT that estimate.

Pinned parent dependencies:
- [PTOLEMAICA PT-03--05](../principia_ptolemaica/PTOLEMAICA.md): matched
  marginal residual character, growing-frequency and signed coverage
  contracts; unchanged probe's certified character instrument.
- [COGITATIO CO-03/04](../principia_cogitationis/COGITATIO.md): realized
  common source lattice and exact signed marked transfer.
- [HOROLOGIA HP-02--05](../../2026-12-22/principia_horologii_polorum/HOROLOGIA.md):
  periodic exact-depth shell census, selected ternary birth and native
  chronological chart; compact-clock versus full phase volume.
- [UMBRA UM-01--06](../../2026-12-22/principia_umbrae/UMBRA.md): exact
  four-lane source, CRT real lift including signed integers, completed
  periodic shadows, native tail, homogeneous complement and hostile
  coherent graph, exact rational interval evaluator. UMBRA's
  no-go for fixed finite completion as purification remains in force.
- [SUSCEPTIBILITAS](../../2026-12-22/principia_susceptibilitatis/SUSCEPTIBILITAS.md),
  SS-04--05b native marked carry, selected shell and compensated current;
  no probabilistic independence.
- [CAMPUS](../../2026-12-22/principia_campi_latentis/CAMPUS.md), CL-01/02,
  spectral conditional carry and nested Green projection.
- [CUCC](../../../docs/CUCC.md), realized common marks, not independent
  Cartesian source construction. [METHOD](../../../docs/METHOD.md).
Classical elementary dependencies: cyclotomic product (root factorization
of X^k-1), odd-prime lifting-the-exponent (proved below in used form),
Euler order theorem, CRT, finite character orthogonality, Weyl criterion.
No external digit input, fitted parameters, or physical/network carrier.

Rivals: (A) high frequency requires exponentially precise earlier phase
even with access to both authentic endpoints; (B) Euler recurrence
annihilates all completed and uncompleted source histories; (C) fresh
clock marginals alone force actual antiresonance; (D) uniform complete
finite clocks are independent random draws; (E) selected finite
cancellation proves cofinal normality. Test exact finite cyclotomic
orders, actual isolated atoms of distinct odd primes, coherent controls
and native lag-character intervals. Preserve signed unknown carry.

## EC-01. Paired endpoint transport [PROVED LOCAL]

Use B=16, b_n=B^n*pi/256 mod 1 and e_h(x)=exp(2 pi i h x).
For all n>=0, M>=1, 0<=i<j, h nonzero integer,

    e_(h B^(Mi)(B^(M(j-i))-1))(b_n)
     = e_h(b_(n+Mj)-b_(n+Mi)).                          (1)

This follows by the exact homogeneous recurrence, not a stochastic
assumption or an arbitrary chronological phase alignment.
For k>=1 and finite interval I of N consecutive ticks, the average
of a character shifted by Mi differs from the corresponding unshifted
lag average by at most min(2,2Mi/N) (remove at most Mi terms from
each end). Thus absolute PT-04 correlations reduce to lag family
h(B^(Md)-1) with explicit chronological boundary cost; direct paired
evaluation needs no large multiplier of a single phase interval.

For the literal BBP real lift X_n=sum_(j<=n) B^(n-j) f_j,
tau_n=(1/16) integral t^(8n) K(t) dt with positive K as UM-01,
C_n=X_n+tau_n=B^n*pi/256. Then

    C_(n+k)-C_n = (B^k-1)X_n
                 + sum_(n<j<=n+k) B^(n+k-j) f_j
                 + tau_(n+k)-tau_n.                   (2)

The middle signed source term is compulsory; never simply replace
the left side by (B^k-1)X_n. The tail difference is in [-tau_n,0]
and |tau_(n+k)-tau_n|<=tau_n<=1/[16(8n+1)(8n+2)] by UM-02.
A paired endpoint floor approximation with per-endpoint errors
eps_n and eps_(n+k) bounds fixed-h character error by
2 pi |h|(eps_n+eps_(n+k)), not B^k times eps_n. This is true
even at enormous difference frequencies, PROVIDED both endpoints are
lawfully evaluated. No free future oracle; the native exact source
computes those additional endpoints. The fixed 48-bit floor in
finite receipt is not a cofinal precision assertion. At moving
horizons precision must scale to keep 4n/SCALE small (or an explicit
alternative certified error), and both endpoint tails remain charged.

SUCC forward transport of the complete source, FUCC relative character
conjugation, CUCC same marked endpoint pair; the character is an effect
on the phase target, not a lossless reconstruction of X or integer
carry. Next lamp: uniform lag-character estimates with this error
budget, rather than high-frequency multiplication of a stale phase.

## EC-02. Euler-cyclotomic recurrence of completed shells [PROVED LOCAL]

For an odd prime p and d_p=ord_p(B), set a0=v_p(B^d_p-1)>=1.
For k>=1,

    v_p(B^k-1) = 0                        if d_p does not divide k
                 a0+v_p(k/d_p)            otherwise.   (3)

Proof: nondivisibility follows from order definition. Write B^d_p=1+u
with p|u. If m is coprime to p, binomial expansion of (1+u)^m-1
has leading term mu with valuation v_p(u); every later term has
larger valuation. Raising to p, leading term p u has valuation
v_p(u)+1, intermediate binomial terms higher, final u^p strictly
higher since p odd. Induct on p-power exponent. This proves (3) and
ord_(p^s)(B)=d_p p^max(0,s-a0). The p=2 case for B=16 is separate:
v_2(h B^(Mi)(B^k-1))=v_2(h)+4Mi. These count prime-clock recurrence
depths, not phase probabilities. All positive lag frequencies have
B^k-1=product_(r|k) Phi_r(B); roots of X^k-1 split by exact order.
Euclidean algorithm on the exponents gives
gcd(B^T-1,B^k-1)=B^gcd(T,k)-1.

From native UM-03 each completed odd exact-depth shell beta has
reduced denominator D|B^T-1, with T=d_p p^(2s). Its phase is
B^n beta mod 1. For the difference frequency h B^(Mi)(B^k-1),
its residual denominator is EXACTLY

    D' = D/gcd(D,h(B^k-1)).                           (4)

B coprime to D, beta reduced, so no other factor can disappear.
It vanishes from the character iff D'=1, equivalently
ord_(D/gcd(D,h))(B)|k, with order at modulus 1 defined as 1.
This is cyclotomic annihilation of a completed rational subbank,
not of its uncompleted individual primary pulses. For a bank S,
take M=lcm(16, shell T values, selected fresh prime orders). All
completed old shells cancel at every lag k=Md.
The test obtains minimal completed periods by checking divisors
of T, and exact denominators for several lags; examples p^s=3,5,9
give minimal periods 9,25,81 respectively. No general minimality
claim. Every discarded-looking term still has its marked real source
and shadow retained by UM-02. A finite bank cannot purify the
residual into normality: subtracting fixed rational phase seed
preserves base-16 normality iff original, as already proved UM-03.
Next discriminator: moving bank complement with original source
rather than a freely chosen rational phase.

## EC-03. Multi-prime native vacuum and folding modulus [PROVED LOCAL]

Fix finite old completed shell bank S and distinct fresh odd primes
p (each selected depth s_p>=1, (p,s_p) not in S). Use a native
isolated lane-0 primary atom at j_p. Explicit existence:
q=p^s, choose positive c with q c=1 mod 8 and p not dividing c
(add 8 until possible), j=(qc+7)/8. At tick j the native unreduced
lane denominator is 16 q c, numerator 4. Exact CRT atom is
u/q, u=[4(16c)^(-1)]_q a unit, as UM-02; no arbitrary new force.
This is an isolated actual mark, not necessarily the first global
encounter of that shell. All remaining events of its shell,
other lanes and integer terms stay in R. Choose common stride M
divisible by old shell periods and each d_p; start n0>=max j_p.

Let a_p=v_p(B^M-1), g_p=p^min(a_p,s_p), L_p=q/g_p.
On n=n0+Mi, W_p(n)=(u B^(n-j_p) mod q)/q. By (3),
ord_q(B^M)=L_p. The orbit is contained in the unit coset modulo
g_p, and it has exactly the size L_p of that coset. Thus it is
exactly that coset once per period (including L_p=1).
Write W_p(n)=omega_p+x_p(i)/L_p with x_p in Z/L_p.
Because distinct p give pairwise coprime L_p, the actual map
i mod L -> (x_p(i)) for L=product L_p is bijective: each component
is a bijection of i mod L_p and CRT combines those residues.
The uniform finite chronology therefore realizes the full product
GRID of labels, not independence of R or of the BBP phase.
Orientation i is retained, with actual inverse map, not a freely
chosen permutation of histories.

For fixed nonzero h, lag d>=1, ell=h(B^(Md)-1), the pure vacuum
lag character on this grid is

    E_i e_h(sum_p [W_p(n+Md)-W_p(n)])
       = product_p e_ell(omega_p)
                   [L_p^(-1) sum_x e_ell(x/L_p)].     (5)

The equality uses the orbit recurrence modulo each q and actual
CRT bijection. Each factor is zero iff L_p does not divide ell,
else a unit phase. By (3), v_p(ell)=v_p(h)+a_p+v_p(d).
Hence the p factor is nonzero iff

    D_p | d,   D_p=p^max(0,s_p-2 a_p-v_p(h)).

This includes s_p<=a_p: L_p=1 and D_p=1. Combining distinct p gives

    D=product_p D_p,
    pure vacuum lag average = 0 iff D does not divide d, else modulus 1.

These are exact growing-frequency cancellations for the selected
native isolated prime atoms, not the full BBP phase. Power factor
B^(Mi) in the PT frequency does not change odd-prime valuation or
folding. For K>=2, among unordered pairs 0<=i<j<K, the fraction
of folded lags is exactly

    F(K,D)=[2 m K-D m(m+1)]/[K(K-1)],
    m=floor((K-1)/D),                                  (6)

and F<=1/D. Proof count K-rD for r=1,...,m. For inequality write
K-1=mD+r, 0<=r<D. The difference
K(K-1)-D(2mK-Dm(m+1))=m D(D-1)+r(r+1)>=0
after substituting K=mD+r+1 (or direct residue count).
If K<=D, no folded lag in this window. For D=1 all fold.
This counts candidate lag pairs, not empirical probabilities of
normality. Next lamp: actual residual mixed projection estimate in
nonfolded directions; CRT alone cannot determine that projection.

## EC-04. The complete residual interaction and cofinal bound [PROVED CONDITIONAL]

Take the actual full analytic phase on the SAME chronological
complete CRT cohort as EC-03. Write real-lifted completed source as
old bank + isolated selected atoms + exact complement; reduce only
the resulting target phases mod 1. Denote complement R_n. It
includes all unselected past and future forms, signed integer and
binary terms, and recurrence of selected shells outside those isolated
atoms. The full real source is the pinned UM-02 generating law and
tail bounds; finite circle samples do NOT reconstruct all those
integer coordinates. On stride M the old completed bank is constant
mod 1, and R_(n+M)=B^M R_n mod 1 since every completed seed evolves
homogeneously after specifying its full history.

For a particular lag d and any shifted start n0+iM, write w(x) the
selected vacuum sum on the actual CRT labels, and let
G_d(x)=e_h(R_(n+Md)-R_n)=e_ell(R_n). Here n is the actual inverse
label chronology, not a synthetic pairing. Then

    A_d = E_x e_ell(w(x)) G_d(x).                     (7)

This is the exact native full lag character; up to constant coset
phase, the selected multidimensional Fourier coefficient of G_d.
Let active set A={p:L_p does not divide ell}. On the uniform
finite grid let E_p average the p coordinate conditional on all
others. These projections commute by finite sums, and
Q_A=product_(p in A)(I-E_p) is the orthogonal projection onto
functions centered along every active axis. For nonempty A,
the vacuum character is in range(Q_A) (conditional root sum zero)
and has norm 1. Hence

    A_d = E[e_ell(w) Q_A G_d],
    |A_d| <= ||Q_A G_d||_2 <= 1.                       (8)

Projection orientation uses complex conjugation in the Hilbert
pairing; the vacuum character and its conjugate are both centered.
This sharpens the single-coordinate sufficient insensitivity
criterion: only simultaneous residual interaction in ALL active
axes contributes. The product of centering maps is a mathematically
supplied finite report-space operation (SUCC transported grid,
FUCC adjoint, CUCC realized joint marks), not independent native
residual coordinates. For a general G, vanishing of one centered
component suffices; positive energy need not force this one
coefficient nonzero. There is an exact orthogonal complement budget
||G||²=||Q_A G||²+||(I-Q_A)G||², so neither complement is erased
by the estimate. Tests on additive vs signed product functions
distinguish true interaction from a sum of marginals.

**Hostile control.** On the exact same vacuum orbit, choose
counterfeit completed residual R_n=-sum W_p(n) mod 1 (constant old
phase allowed). It obeys homogeneous recurrence; all active vacuum
directions cancel individually in the pure grid average but
G_d is the conjugate of the vacuum lag character, Q_A G_d=G_d
and |A_d|=1. This is not another authentic BBP source. It proves
that even coupled CRT labels + homogeneous recurrence + arbitrary
prime depth do not imply antiresonance. Native seed constraints must
rule out such coherence. Our finite source tests see nonzero
full coefficients even in cases of exact vacuum cancellation.

**Cofinal quantitative contract.** On one complete cohort c of L
consecutive M-stride ticks let f_t=e_h(b_(n0+tM)). For K>=2
average g_t=K^(-1) sum_(j<K) f_(t+j). The difference between the
cohort averages of f and g is at most (K-1)/L by the same finite
end count (authentic continuation outside cohort is used,
not omitted). By Cauchy--Schwarz, |average g| <= sqrt(average |g|²).
The Gram expansion involves each lag d=j-i, with the shifted
authentic start n0+iM and same complete vacuum grid. On folded
pairs bound modulus by 1. On nonfolded pairs use (8) with that
shifted residual G_(i,j). Define

    U_c = (2/[K(K-1)]) sum_(i<j, D not dividing j-i)
                                ||Q_(A(j-i)) G_(i,j)||_2.

Then, for C_c=(1/L) sum_t f_t,

    |C_c| <= (K-1)/L
       + sqrt(1/K + (1-1/K)(F(K,D)+U_c)).              (9)

This may be >1, not a claim of a useful bound in every finite regime.
Use min(1,RHS) if desired. No independent residual draws. On a
disjoint family of such cohorts covering part of first N actual
ticks, discarded fraction delta_N, triangle inequality gives
|C_h(N)| <= delta_N+sum_c (L_c/N) RHS_c. If delta_N->0 and
the COUNTING-WEIGHTED means of (K_c-1)/L_c, 1/K_c, 1/D_c, U_c
all tend to zero for every fixed h nonzero, (6), Cauchy--Schwarz
and Weyl imply base-16 normality. One may design K_c<=D_c to
avoid folding altogether, but this proves neither coverage nor
a small U_c. Absolute interaction control is stronger than
necessary signed cancellation of PT-05. It isolates one
sufficient, authentic and testable residue geometry obligation.
No proof of existence of such cofinal covers, no decay of U_c,
and no proof of pi normality. Next falsifier: a genuine source
bound on conditional residual interaction in the active
Euler-cyclotomic axes, or a counterexample for a proposed bound,
with source-valid coverage and true moving-clock limits.

## EC-05. Exact and certified finite receipt [TESTED MODEL]

Source generator, HZ/UM lineage and inherited certified character
instrument imported unchanged through pinned PTOLEMAICA. Tests
of cyclotomic factorization, odd LTE against direct valuations,
multiplicative order, CRT native atoms, completed rational periods,
full jointly realized labels, folded pair counts and incomplete
grid, overlap and duplicated prime rejection. Heldout native
chart q=27,25 with no old bank (not in main result cells) and
synthetic additive/product interaction controls. All exact finite
arithmetic via Fraction and integer modular pow. Native phase
enclosures use UMBRA's modular floors, signed analytic tail, Machin
pi and rational Taylor character boxes at FIXED h=1 on two endpoints;
the full difference interval uses sum of endpoint uncertainties.
Raw n,t, both coordinate tuples, floors, errors recorded; algebraic
w+r=delta identity independently checked per row and character
box. No approximate spectral sign assertion from decimal display.

Predeclared cases: M=16, old odd bank empty, actual isolated
q=27,125 atoms at ticks 38,204; L=9*25=225, D=3*5=15.
At K=16, F=1/120, hence 119/120 of pure vacuum pairs vanish.
Second: old bank (3,1), M=144, isolated q=81,125 at ticks 11,204;
L=3*25=75, D=5. The exact active axes and native lag modulus:

| M | d | active primes | pure vacuum | actual modulus (rounded) |
|---:|---:|---|---|---:|
|16|1|3,5|0|0.103034|
|16|3|5|0|0.058212|
|16|5|3|0|0.124088|
|16|15|none|unit|0.035814|
|144|1|5|0|0.292917|
|144|5|none|unit|0.211034|

Every actual box excludes zero, INCLUDING the four nonfolded
lag cases. Thus exact cancellation of the selected source atoms
does not force full native lag cancellation even at these finite
apertures; the complement is loadbearing. The two folded cases
also do not force a unit actual coefficient. No monotone or
asymptotic rate inferred. Main samples share the same deterministic
source and partly overlapping apertures; not independent trials.
The old bank case demonstrates annihilation by exact period,
not reusing the earlier ternary-only histogram as an independent
source. All finite receipt rows, source metadata and error bars
are preserved in compressed FULL_RECEIPT.json.gz with byte hash in
RESULTS.json; row-array hashes repeated for each lag. Beyond these
horizons the exact full source and signed complement remain
specified symbolically, not empirically enumerated.

## EC-06. Claim ledger and frontier

PROVED LOCAL: EC-01 paired transport and explicit error/boundary
account; EC-02 valuation and actual rational-shell denominator;
EC-03 coupled-prime native exact folding; EC-04 projection and
inequality (9) with conditional cofinal criterion. TESTED MODEL
EC-05 exact finite arithmetic and rigorous native interval
measurements. REFUTED: Euler divisibility forces full lag
antiresonance (coherent counterfeit and finite native nonzero
boxes); CRT label product realizes independence of residual;
fixed earlier precision must be multiplied by exponential lag
even when both authentic endpoints can be evaluated.
UNVERIFIED/OPEN: source-faithful moving bank U_c cancellation,
cofinal coverage, general cofinal signed antiresonance,
base-16 pi normality. No RH/Collatz or physical claim.
The loadbearing difference is not how many fresh clocks are
available, but whether their joint residual interaction is
controlled by the literal BBP source. Do not replace that
unknown-unknown carry by a guessed distribution.
