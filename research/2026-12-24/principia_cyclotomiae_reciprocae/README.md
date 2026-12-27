# PRINCIPIA CYCLOTOMIAE RECIPROCAE
## Literal BBP pole CRT, Frobenius–Möbius fold, and reciprocal finite Green transport

Research-only continuation stacked on PRINCIPIA REDISTRIBUTIONIS INFORMATIONIS (IR), draft #1019, head 791075402120fa3db21282d6bb0ee67360ccbb00, tree 4ad874da9152af5149b3d58e1381d901560eefd7. Its CT parent is #1015; main base 08c107e1c8d963841d947a23213c4764640798c1. This is an additive packet. No normality, physical EHHS, novel classical cyclotomic identities or source replacement claim.

## Hole contract

**Target.** Construct a source-native marked cyclotomic fold from the *literal* chronological four-pole fractions, including exact integer and binary carry, odd Frobenius permutations, primitive-order Möbius projectors, and a proof that their weighted Green budget agrees with the actual CT/BE folded observable on certified BBP rational charts. Preserve alias and conductor-refinement terms. Distinguish the four-root degree label from the true phase root of each rational source atom.

**Hypotheses and quantifiers:** all nonnegative chronological indices n, exact source lanes c/(8n+a) with a=1,4,5,6 and c=4,-2,-1,-1; integer grid D>=1 and divisors m,d; arbitrary finite nonempty phase population on that grid; raw integer deck retained. For completed source charts, finite tail horizon J with every n<=J and certified residual. No independence, Haar typicality, prime equidistribution, or physical clock assumption.

**Weakest sufficient form:** exact finite chart kernel identity and quantified completion error. This supplies a native bridge to prior global Bernoulli and transverse energies, but does not prove their decay. Novelty tax: classical finite cycle and Möbius formulas are reused; actual source-specific CRT and frame correction, explicit rational-chart bridge, and failure controls close an identification edge that a degree coincidence does not. In particular a locked rational carrier passes the finite algebra; it does not satisfy Haar typicality. No finite observations imply normality.

**Falsifiers:** phase-lane permutation preserving total, orientation mutation, 16-power collapse on fourth roots, unit weight permutation that changes Green, all primitive low-order sectors vanishing on the locked carrier as conductor expands, hidden refinement constant, exact rational rival from IR-07. Positive controls include uniform finite grid, all-divisor reconstruction and independent rational Laplacian. Fresh native addresses and chart horizons recorded in receipt. The remaining lamp is source-dependent near-full-conductor cancellation or an equivalent actual fixed-character bound, not generic cyclotomic trace positivity.

## Source and prior results

- [Duck BBP](../../../observational_succ/duck_bbp.py): canonical n=0 corresponds to j=1 in r(j), U_0=0. All here use unscaled forcing f(n)=r(n+1). The one-radix-scaled IG/RG/VC chart uses different time offset; use CT's declared n-1 transport when combining. No silent rescaling.
- [IR zero seed](../principia_redistributionis_informationis/POLE_CONSTRUCTION.md): four signed measures and constrained resolvent; marked numerator residue and offset remain native.
- [CT](../principia_consensus_tomographiae/README.md): exact tail receipts, bounded phase errors, coupling to global Bernoulli energy; CT-05 finite transverse kernel, CT-06 prepared-state spectral law; no identification of that spectral law with empirical phases yet.
- [EC](../../2026-12-23/principia_euleri_cyclotomica/probe.py) already supplies true odd prime atom charts and cyclotomic lag valuations. [BE](../../2026-12-23/principia_bernoulli_euler/probe.py) gives Green budget and Jordan-2 Euler fold ledger. This packet directly identifies an exact finite **whole-phase lattice** primitive-frequency budget with BE's transverse observable. It does not replace their cofinal chart/cross-history conditions.
- [CURRENT_FRONTIER](../../../docs/integration/main_xxxii/CURRENT_FRONTIER.md) notes the distinction between TARGET PS (normality equivalent) and the selected coherent Riesz inequality (sufficient for a consequence of normality, not the normality spine). No theorem promotion.

## CR-01 — Two different cyclotomic objects; do not conflate them

The degrees of Phi_4=x^2+1, Phi_2=x+1, Phi_1=x-1 in x^4-1 match the partition 4=2+1+1. More generally sum_{d|m} phi(d)=m by partitioning m-th roots by exact order. Möbius inversion extracts primitive factors via Phi_m(x)=product_{d|m}(x^d-1)^{mu(m/d)} (rational expression evaluates to polynomial). This is a model for the weights, not by itself a canonical source phase assignment.

A marked polynomial lift may use roots zeta^4=1 in the +4 aggregate, remove the primitive pair {i,-i} at t^3, the singleton +1 at t^4, and -1 at t^5 (parity of literal offset d=a-1 selects this convention). For h in Z/4 define

    P_h(t)=sum_{zeta^4=1} zeta^h
          - t^3(i^h+(-i)^h) - t^4 - t^5(-1)^h.

Thus P_0=4-2t^3-t^4-t^5 is the exact original source polynomial; P_1=P_3=-t^4+t^5; P_2=2t^3-t^4-t^5. P_h(1)=0 for all h. Swapping singleton labels preserves P_0 and flips odd traces, so the scalar source does not uniquely choose that convention. Record both possibilities or declare the convention; do not claim inferred unique orientation from weights alone. Primitive traces over a conjugate pair cannot distinguish its two orientations; the labeled pair can.

On fourth roots, an odd integer q acts by zeta->zeta^q: identity at q=1 mod4, conjugation at q=3 mod4. For an odd prime p this is the usual cyclotomic Frobenius; for odd composite q it is the product of the prime automorphisms with their multiplicities, not a claim that q is prime. Nonunit 16 acts on fourth roots by zeta->1, a ramified power map, NOT a Frobenius automorphism. In particular no injection of fourth roots into an odd-order rail can intertwine multiplication by 16 if the latter is invertible: all images would be equal after one step, hence already equal. A genuine lift must retain the binary fibers as separate marks.

## CR-02 — Native two-adic / odd-prime source carry and orientation

Write the literal source lane as x=c/D_a, D_a=8n+a=2^s m with m odd. Let q=2^s. Represent the two CRT roots by

    r2 = c*m^{-1} mod q      (0 when q=1),
    ro = c*q^{-1} mod m      (0 when m=1),
    x = k + r2/q + ro/m,    k in Z.

The inverses exist by coprimality, the CRT identity follows after multiplying by D_a, and k is recovered from the unreduced rational. The raw numerator and denominator marks are retained even if they reduce. This is not an arbitrary embedding: it is the unique CRT split at these denominator factors into canonical fractional residues plus a signed integer deck.

**Exact native binary law.** The four q values are 1,4,1,2 and the four m values are 8n+1,2n+1,8n+5,4n+3. Every c is a signed power of two. Therefore each odd component has exact order m (including trivial m=1). On the -2 lane r2=2 mod4 for all n; on the final -1 lane r2=1 mod2. The other r2 values vanish. Hence the exact binary fractions are (0,1/2,0,1/2). They add to an INTEGER 1, not zero arithmetic information:

    f(n) = 1 + sum_lanes(k_a + ro_a/m_a).

In particular the reduced denominator of f(n) is odd. The individual integer decks and the integer from the binary pair survive the fold. Neither negative lane can be discarded. This is a source-specific cancellation, not a degree analogy.

**Exact source-derived orientation marks.** The odd parts modulo four are (1, 2n+1 mod4,1,3). On the fourth-root label fiber the a=4 lane alternates identity/conjugation at adjacent chronological indices; the a=6 lane always conjugates; a=1,5 always act trivially. This uses actual source denominator data, not a fitted orientation. It is an action on the auxiliary fourth-root marked fiber via the odd denominator automorphism. It is not the assertion that the actual phase root of denominator m is a fourth root. On the labeled primitive pair one can record the permutation; a conjugation-invariant scalar trace cannot recover the choice.

**Native twist.** For each authenticated lane with age g>=0, multiply numerator by b^g, b=16. Its CRT coordinates become

    r2' = b^g r2 mod q,    ro' = b^g ro mod m,
    k' = b^g c/D_a - r2'/q - ro'/m.

The odd output is the 2^4g-power automorphism, the fourth power per tick of Frobenius at 2 on a prime-to-two cyclotomic group (in characteristic 2 the prime-to-2 roots are separable; over cyclotomic integers this is the unramified Frobenius automorphism). The binary output collapses to the identity for g>=1. The original marks and exact deck supply reversal of the lifted record, not inversion of the collapsed quotient. Its phase order is D_a/gcd(D_a,b^g c), odd order m unchanged. No loss of raw sign, chronology, or deck.

For raw U_n with null seed, U_{n+1}=bU_n+f(n). On the common odd conductor D_J=lcm of all lane odd parts up to j=J, every raw U_n, 0<=n<=J, lies on D_J grid, by the exact binary cancellation. Thus on marked cyclic phase positions

    x_{n+1}=b x_n + D_J f(n) mod D_J,

and the raw integer deck is still recoverable from U_{n+1}. The multiplier b is invertible on this common odd conductor, and source insertion is the affine translation. A chart extension J->K uses the inclusion of cyclic phases x/D_J, not re-randomization. This is the source-native Frobenius-affine history, distinct from completely folded finite residue observations.

On raw individual lanes retain original c,D_a, age, r2,ro,k and source address. On completed normalized IR source X_n, radix scaling can introduce dyadic denominators via finite tail partials. Use the full conductor below; do not apply the odd-conductor statement for raw U to those completed fractions. The probe checks both.

## CR-03 — Möbius primitive projector and exact fold/twist alias law

On G_D=Z/DZ with normalized counting measure, characters e_h(x)=exp(2 pi i h x/D) have order D/gcd(D,h) (h=0 has order 1). For e|D let A_e average over translations by multiples of e, i.e. over cosets of the subgroup eZ/DZ. Then A_e projects onto characters whose order divides e. Proof: averaging a geometric series yields one if D divides he, zero otherwise. Define

    P_d = sum_{e|d} mu(d/e) A_e,    d|D.

On each character, the divisor identity sum_{e|k}mu(e)=1[k=1] shows that P_d is the orthogonal projector onto exact order d. These projectors are mutually orthogonal with sum identity; no independent stochastic assumption.

For the power map F_b:x->b x, pullback acts on characters by h->bh mod D, template order d->d/gcd(d,b). If b invertible modulo D, this is a permutation preserving all P_d; if not, order sectors can merge. For f with Fourier coefficient vector a_h, exact transformed coefficients are

    a'_k = sum_{h: b h = k (mod D)} a_h.

Hence ||F_b^* f||^2 = sum_k |sum_{h:bh=k}a_h|^2. Preserve the signed complex preimages; their cross terms are generally nonzero. The pushed measure obeys hat(F_b)_*mu(h)=hat mu(bh), a distinct dual map. No unitary claim for the ramified power map. A retained mark (h,order,h',preimage coefficient) with the full unwrapped lane record permits reconstruction of inputs, whereas a composite summed output need not. Example D=4,b=16: all four Fourier labels merge to zero. On D odd, b=16 is invertible, but preserving order is not preserving an arbitrary *weighted* Green norm (see CR-05).

## CR-04 — Exact cyclotomic reciprocal Green kernel, not just a trace

Let zeta_D=exp(2 pi i/D), D>=1, and define

    w_D(h)=2/[D^2 |1-zeta_D^h|^2],   1<=h<D,
    K_D(i)=sum_{h=1}^{D-1} w_D(h) zeta_D^(hi).

Empty sum for D=1. This is the appropriately normalized pseudoinverse of the cycle Laplacian after the invariant mode is excluded. **The exact identity for every grid point is**

    K_D(i) = B_2({i/D}) - 1/(6D^2).

Proof: both sides have discrete mean zero (Bernoulli polynomial sums give sum_i B_2(i/D)=1/(6D)). Apply L f(i)=2 f(i)-f(i-1)-f(i+1). On K_D the eigenvalue |1-zeta_D^h|^2 cancels, yielding 2 D^{-2}(D delta_{i0}-1). The right side has the same wrapped second difference, by quadratic B_2 on 0<=i<D (at boundary i=0 the jump gives 2(D-1)/D^2). For D=1 both sides zero; for D>=2 kernel of L consists of constants, and mean zero fixes the solution. The independent probe integrates discrete slopes and centers the result, then compares directly to B_2. No numerical roots used.

At i=0 we recover

    sum w_D(h)=(1-D^-2)/6,
    sum_{h=1}^{D-1} |1-zeta_D^h|^(-2)=(D^2-1)/12.

The continuum limit is 1/6 = zeta(2)/pi^2 = -2 zeta(-1) under the standard zeta evaluations. Here it is the entire reciprocal kernel, not just the trace, that is matched on the discrete grid.

For any empirical probability mu on G_D let J(mu)=mean_{i,j} B_2((x_i-x_j)/D), and E_D=mean K_D(x_i-x_j). Then

    E_D=J(mu)-1/(6D^2)
       =sum_{h=1}^{D-1} w_D(h)|hat mu(h)|^2.

Thus E_D>=0, and E_D=0 iff mu equals uniform on the entire grid. J(mu) differs by a necessary constant; uniform finite grid has J=1/(6D^2), not zero. At a locked grid point E_D=(1-D^-2)/6. There is no proof here that actual source empirical phases are uniform.

**Primitive reciprocal masses.** For d|D define

    E_{D,d}=sum_{ord(h)=d, h!=0} w_D(h)|hat mu(h)|^2,
    E_{D,1}=0.

Cumulative order-divisor mass for e|D is

    C_{D,e}=sum_{d|e} E_{D,d}=(e/D)^2 E_e(mu mod e).

Proof: h=(D/e)j and j=1,...,e-1, with weights scaled by (e/D)^2. Then

    E_{D,d}=sum_{e|d} mu_arith(d/e) C_{D,e}.

This supplies *exact rational* evaluation of a primitively split cyclotomic energy without computing complex roots. Independent method: apply inversion directly to the kernels before averaging. By inversion of the total trace, for d>1,

    sum_{ord(h)=d} w_D(h)=J_2(d)/(6D^2),

where J_2(d)=sum_{e|d}mu_arith(d/e)e^2. Thus 0<=E_{D,d}<=J_2(d)/(6D^2). These primitive masses are not normalized cyclotomic degrees. Example at D=4, locked point: order 2 energy=1/32, order 4 energy=1/8. Their ratio differs from degree partition; distinguish the state trace, degree and normalized weight.

## CR-05 — Native fold equality, Frobenius transport, and refinement carry

For m|D, define the fold x/D->m x/D=(x mod (D/m))/(D/m). The retained nonzero characters h divisible by m are exactly the orders d dividing D/m. The weighted budget decomposes:

    total E_D = C_{D,D/m} + sum_{d|D, d not dividing D/m} E_{D,d},
    C_{D,D/m}= E_{D/m}(fold mu)/m^2.

Using CR-04, the constant 1/(6D^2) cancels from the difference. Therefore the exact transverse cyclotomic mass equals the **actual BE/CT transverse Bernoulli expression**

    sum_{d not dividing D/m} E_{D,d}
      = J(mu) - J(fold mu)/m^2.

This proves the finite rational-grid joining without replacing the empirical phases with a vacuum. No cross-term between divisor Fourier projectors before folding; arbitrary nonunit aliasing cannot be treated the same way (CR-03).

**Unit twist.** For a coprime to D, pushforward by x->a x gives hat mu'(h)=hat mu(a h), still same order. A weight-transport identity for each d is

    sum_{ord(h)=d} w_D(a h)|hat mu'(h)|^2 = E_{D,d}(mu).

Proof by relabeling h. The reciprocal kernel's weights must be transported along with the phase. Keeping the weights fixed generally changes the energy: D=7,a=16 mod7=2, phase population {0,1} moves to {0,2}, with distinct exact rational E_7 values (receipt). Frobenius is a label permutation, not an unconditional energy invariance. This is a precise fold/twist intertwiner only when the conjugated weights are included. On the actual chronological affine trajectory the force translation is also retained. No such transport is silently applied to a physical stress tensor.

**Conductor refinement.** If D'=L D and points x/D are represented by Lx/D', the finite kernel restriction is

    K_{LD}(L i)=K_D(i)+ (1-L^-2)/(6D^2).

Consequently E_{LD}(embedded mu)=E_D(mu)+ (1-L^-2)/(6D^2), while J is exactly unchanged. This positive finite scalar is not source entropy; it comes from newly admitted frequencies congruent to zero modulo D. Taking the discrete Fourier transform of the kernel restriction shows for h!=0 mod D:

    sum_{j=0}^{L-1} w_{LD}(h+jD)=w_D(h);

for h=0 the sum omitting index zero equals the correction above. Thus refinement maps multiple lifted character orders to the same coarse frequency, but the complete *weighted* alias class is exact. Individual order sectors need not keep their values when the denominator grid is embedded; retain conductor and index marks. This is a source-chart refinement consistency law, not a license to discard fine sectors.

## CR-06 — Apply to the actual BBP completed phases with all tail/coverage carry

For J finite and n<=J let S_J=sum_{k=1}^J16^-k r(k), X_{n,J}=16^n S_J. Use the unreduced common marked conductor

    D=16^J lcm_{0<=i<J, a in {1,4,5,6}}(8i+a).

Every X_{n,J} belongs to (1/D)Z. Store exact rational raw X, integer deck, residue x, address n, J, D and positive omitted error

    0 <= X_n-X_{n,J} < e_n=16^{n-J} r(J+1)/15.

The finite rows co-transport X_{n+1,J}=16 X_{n,J} and e_{n+1}=16 e_n within the fixed horizon. This is literal CT/IR source grammar, not a rationalized approximation used as a replacement source. A common conductor is a chart choice, not an intrinsic phase order; CR-05 corrects chart refinement. The rational lattice has finite primitive orders; completed X_n is irrational, so the component decomposition belongs to the marked finite chart, not a claimed finite-order root for pi itself.

For a finite chronological subset N0, average the original completed phases, not a product distribution. Let J_true be the Bernoulli pair energy of exact X_n, E_D the finite center energy above. B_2 on the circle is 1-Lipschitz, so

    |J_true - (E_D+1/(6D^2))| <= 2 mean(e_n).

Likewise K_m=B_2-m^-2 B_2(m .) is (1-1/m)-Lipschitz, continuous through the cut (CT-05). For m|D,

    |T_m(true) - sum_{d not dividing D/m} E_{D,d}(center)|
      <= 2(1-1/m) mean(e_n).

Both are actual interval transports for native source subsets and any finite horizon; intersect nonnegative and trace bounds. The probe uses BE's exact rational budget as an independent route and preserves its valid (possibly wider) bounds. It computes selected primitive sectors and the remaining aggregate E_D-minus-selected, explicitly nonnegative. Large D need not be factored exhaustively to preserve the remainder. For a complete cofinal schedule, coverage and signed coherent chart coupling still have to be shown; small example charts are not VC's entire immense schedule.

### A crucial no-go and the next quantitative target

On expanding conductor D, fixed primitive order d has E_{D,d}<=J_2(d)/(6D^2). In particular every fixed order sector tends to zero for EVERY phase law, even a locked point with limiting total energy 1/6. This is a decisive countermodel to interpreting mode-by-mode primitive-order decay as Haar typicality. It is not an admissible substitute for the literal BBP source. Also IR-07's positive nonnormal near-source rival preserves the generic rational-grid Green algebra, so these identities alone cannot prove normality.

The actual fixed circle character h is typically of **growing primitive order** D/gcd(D,h). To quantify the unresolved region, write k=min(h,D-h) for wrapped frequency. Then sin(pi k/D)>=2k/D for k<=D/2 by concavity of sine, and w_D(h)<=1/(8k^2). At most two h per k. Hence for integer H>=1

    sum_{min(h,D-h)>H} w_D(h)|hat mu(h)|^2 <= 1/(4H).

If d<=D/(H+1), all frequencies of that exact order have wrapped k>=D/d>=H+1. Consequently the aggregate of *all* orders d<=D/(H+1) is <=1/(4H), uniformly in the conductor, phase law and number of divisors. This supplies a sharper moving primitive-order aperture: only the near-full conductor sector can support persistent low-frequency debt as H increases. Conversely, proving that for each fixed H the aggregate of orders d>D/(H+1) on authentic cofinal charts tends to zero, plus coverage and shrinking source error, suffices for E_D->0. This criterion over every H is equivalent to E_D->0 on the charts (necessity by nonnegativity); it is not a new proof of the required decay. At fixed H it is stronger than just cancelling the first H harmonics (those sectors contain some high frequencies too). The uniform tail estimate and exact source-grid bridge are the established transfer, not a new normality proof. No inference from averaging over artificial rotations of the primitive pair.

The next proof cut is a source-specific estimate on literal fixed h, or the synchronized near-full order layer, using actual born odd denominator marks, source carries and signed reciprocal action. It must exclude the coherent near-source rational rivals / locked generic controls for a stated grammar-dependent reason. CT's exact Gamma spectral identifiability does not already provide this estimate, nor a common-state generator. No unstated physical interpretation of the finite cycle Green weight is made.

## Retention and verdict

Maintain (1) raw source pole addresses and signs, dyadic and odd CRT coordinates, deck, chronological age, actual odd denominator automorphism, (2) fourth-root orientation convention and both possible singleton refinements (not uniquely inferable from scalar source), (3) finite marked conductor, full raw phase, residual bounds, primitive projector ledger and unresolved sector aggregate, (4) signed aliases and carry on conductor refinement, (5) separate unproved goal and source-map assumptions. A finite interval covers a mathematically specified omitted future; it does not enumerate all unknown-unknowns. Proof debt remains explicit rather than being set to zero.

This packet provides a rigorous source-to-grid fold/primitive budget, exact reciprocal kernel and carry treatment, not a proof of the typicality of the selected native chronology. [CLAIMS.md](CLAIMS.md), [VALIDATION.md](VALIDATION.md), [receipt.json](receipt.json).
