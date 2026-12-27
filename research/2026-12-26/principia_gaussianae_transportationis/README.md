# PRINCIPIA GAUSSIANAE TRANSPORTATIONIS
## Ramified clock norms, split-complex boosts, Gauss shear, and an improved exact rank-debt gate

2026-12-26. **Research-only, Collatz OPEN.** Direct additive stack on TS #1115. PCC #1110 is an explicitly pinned read-only sister reference, not silently merged or imported. Native PP/LC/DB/GC/Talisman and CG (CYCLOTOMIAE GEMINAE) source paths are in SOURCE_BLOBS. The elementary Gaussian, Eisenstein, split-complex, triangular-matrix and projective constructions are standard; the results are their precise coupling to the declared SUCC carrier. No physical Lorentz or quantum-mechanical identification is asserted.

### GT-01 — Two ramified norms and the third, split, geometry

Work in K=Q(i,omega), i²=-1, omega²+omega+1=0, choosing i=exp(pi*i/2), omega=exp(2*pi*i/3), zeta=-i*omega=exp(pi*i/6). This is CG's C12 frame and PCC's ramified coefficient ring. Use simultaneous complex conjugation, not the degree-four absolute field norm. With alpha=1+i, beta=1-omega,

    alpha*conj(alpha)=2, beta*conj(beta)=3,
    2=-i*alpha², 3=-omega²*beta²,
    3*alpha²=2*zeta^5*beta².

For an authentic accelerated word a=(a_0,...,a_(n-1)), a_i=v2(3x_i+1), define V=sum a, P=2^V, H=3^n. The clocks

    g=alpha^V, e=beta^n, |g|²=P, |e|²=H

have unwrapped exponent labels. Their squared phase relation is exact:

    (g*e)/conj(g*e)=zeta^(3V-2n);
    (g*conj(e))/conj(g*conj(e))=zeta^(3V+2n).

With the declared embedding the unsquared phases of these two products are pi*(3V∓2n)/12; retain their sign and full integer exponents, not only the residue modulo 12. PCC's exact integer equation lifts using the corrective units (-i)^V,(-omega²)^n. No isomorphism between the residue characteristics is asserted. The code independently uses the basis (1,i,omega,i*omega), not PCC's powers of zeta.

Introduce a different algebra with j²=+1 (NOT i or omega). The idempotents e±=(1±j)/2 give the split-clock number

    Z=P e+ + H e- = (P+H)/2 + j(P-H)/2.
    Z*bar(Z)=PH=2^V3^n.

Multiplication retains P,H exactly in the two positive idempotent coordinates; conjugation swaps them. The b=(P-H)/(P+H) chart gives b=tanh(theta), theta=(V log2 - n log3)/2. Its composition is TS's b⊕d=(b+d)/(1+bd). This is hyperbolic, not an elliptic complex rotation law.

There is also an exact compact projective geometry. Use the nonzero clock spinor (g,e), with rank-one Hermitian projector

    Q = 1/(P+H) [[P, g*conj(e)], [conj(g)*e, H]].

It has trace one, determinant zero and Q²=Q. With xi=2*g*conj(e)/(P+H),

    b² + xi*conj(xi) = 1,    |xi|=sech(theta).

Proof by the norm identities, or expand (P-H)²+4PH=(P+H)². Thus the split boost's rapidity is exactly the latitude coordinate of a compact projective chart with independently carried cyclotomic longitude. Norm-squaring, taking projective phase, or passing to the spinor alone does not encode C; the complete state includes the affine carry and chronological word. This is a chosen arithmetic projective geometry, not a statement that the actual trajectory follows a geodesic or that it is a quantum state.

### GT-02 — Determinant-normalized Gauss transport, root frame and ordered shear

Native complete word: P*y=H*x+C with C_{i+1}=3C_i+P_i, P_{i+1}=2^{a_i}P_i, H_{i+1}=3H_i, starting (1,1,0). The chronological product w then v is

    (P,H,C) ⋆ (P',H',C') = (PP',HH',H'C+PC').

Let A=[[H,C],[0,P]], M=A/sqrt(PH). Matrix application to [x:1] gives y; matrix multiplication is later times earlier. det(M)=1, and the exact positive Gauss decomposition in SL(2,R) is

    M = diag(exp(-theta),exp(theta)) * [[1,C/H],[0,1]].

The determinant square-root may be irrational; the executable stores A and its exact normalization square PH rather than approximated floats. P,H are coprime, so retaining the primitive rational projective matrix also determines its raw integer diagonal. Retain C and the labels explicitly nonetheless.

In a root frame t=x-1, the translated matrix has upper-right entry F0=C+H-P. Accordingly

    P(y-1)=H(x-1)+F0,
    u=C/H, u0=F0/H=u+1-P/H,
    u(w⋆v)=u(w)+(P/H)u(v),
    u0(w⋆v)=u0(w)+(P/H)u0(v).

These follow by substitution in the chronological product. Write R_i=P_i/H_i. Then

    u_{i+1}-u_i=R_i/3,
    (u0)_{i+1}-(u0)_i=R_i*(4-2^{a_i})/3.

This is exactly the signed kick tape of LC, with initial x-1 outside the latter sum. In particular R_i*(x_i-1)=x-1+(u0)_i, so the wrapped root residue and the Gauss shear are not independent quantities. GC.apply(1,1,impulses) recovers both complete shear histories; inverse GC.apply(-1,1,...) recovers the impulses.

Noncommutation is exact. Swap two neighboring valuations a,b inside common prefix p and suffix s. The carry difference in chronological orientation is

    C(p,a,b,s)-C(p,b,a,s)=P_p H_s (2^a-2^b).

Both sides have identical P,H, unwrapped Gaussian/Eisenstein counts and projective spinor. Proof: the middle two-turn carry is 3+2^a, versus 3+2^b; external multiplication transports the difference by P_p H_s. This is a useful exact signed chronology diagnostic, not a violation of either individual path's legality. A matrix spectrum or an independent phase bank cannot see this order.

The fixed finite projective line of a nonempty matrix with P!=H is f=C/(P-H). (The other eigenline is infinity.) In the shifted frame the root line is invariant iff F0=0. This condition characterizes a **root-stabilizing word**, not every word reaching the root. For instance the single a=4 word sends 5 to 1 but its fixed point is 1/13; it need not stabilize 1. GT-03 proves the exact root stabilizer.

### GT-03 — Faithful word codec and the exact root stabilizer

A major difference between the commutative clock norms and the complete triangular matrix: the exact primitive triple (P,H,C) is a faithful representation of the free monoid of positive valuation words. Let n=log_3 H, V=log_2 P (integer exponent labels). Expand

    C=3^(n-1)+2^(a_0) C_tail,
    C_tail=3^(n-2)+2^(a_1) C_tailtail, ...
    C_last=1.

All nonempty tail carries are odd, since their first term is odd and all later powers of 2 are even. For n>=2,

    a_0 = v2(C-3^(n-1)),
    C_tail=(C-3^(n-1))/2^a0.

Repeat until count 1; the final valuation is the unused binary budget V-sum earlier a. At each stage reject if valuation not positive, remaining budget too short, carry nonpositive, or final C not 1. Forward multiplication of the recovered word checks exactly the supplied mark. This is linear in the number of peeling stages, without enumeration of all words (integer bit complexity still grows with the input). The code uses integer arithmetic and compares every decoded result to forward PP. The last valuation would be lost if P were deleted. No claim to encode an infinite word in a fixed finite matrix.

PP gives canonical binary and ternary indices U,W with source x=2(Pq+U)+1 and target y=2(Hq+W)+1 (q>=0). The mark identity gives

    H(2U+1)+C = P(2W+1).
    C ≡ P-H(2U+1) (mod 2P).
    C ≡ P(2W+1) (mod H).

Since H odd and invertible mod 2P, every pair of positive odd endpoints satisfying the mark equality lies in the exact PP source cylinder, and hence is a genuine legal word. Indeed the congruence determines x=2U+1 mod2P, and positivity gives q>=0. This is also a direct closure criterion.

For F0=0, the endpoints x=y=1 solve the mark equation. The congruence proves the word must be legal from 1. Its only accelerated valuation is 2 at every step. Conversely all-a=2 words have C=P-H. Thus the root stabilizer in the actual free word monoid is exactly the submonoid generated by a=2, including the empty word. It is not a statement that all products representing arbitrary terminating trajectories lie in that submonoid.

### GT-04 — Full carry at the two ramified primary apertures

Inherited CC extrema (rederived by prefix powers) at fixed n>=1,V>=n:

    Cmin=3^n-2^n
    Cmax=3^(n-1)+2^(V-n+1)(3^(n-1)-2^(n-1)).

The min is attained by placing all surplus valuation in the last exponent; the max by placing it in the first. Proof: each proper prefix exponent total lies between its length and V minus the remaining length; the two extremizers attain all those bounds simultaneously in C=sum 3^(n-1-i)P_i. In particular Cmax<PH/2: the crude bound C<=P*sum_{i=0}^{n-1}3^i=P(H-1)/2 already suffices. Therefore C is uniquely reconstructible from its *binary* residue mod P and *ternary* residue mod H by CRT; even bounded signed decode applies because PH>2 Cmax. For any candidate residue pair decode the unique representative and verify the carry codec, rejecting spoofed pairs which do not represent legal words. The U and W addresses supply those residues as -H(2U+1) mod P and P(2W+1) mod H.

This is precisely ramified modulus depth 2V in the Gaussian alpha-adic ring and 2n in the Eisenstein beta-adic ring: alpha^(2V) is a unit times 2^V, beta^(2n) a unit times 3^n. Restricting these principal ideals to the rational integers gives (P) and (H) respectively (divisibility in the free integral quadratic basis), so the received integer residues agree. Both ramified rings retain their own characteristic; treating the two as a single field would invalidate the CRT construction.

Actual Talisman bridge: choose a native CC.talisman_rows source whose conductor D is divisible by H (CT.birth_bound(n) guarantees an actual such row). Feed C, Cmax, odd modulus H and binary depth V to DB.masked_seam. Its source-paired ternary difference and explicit binary residue reconstruct the same C in the signed interval. **No extra high bits are required for this particular bounded carry**. The original payload q is not bounded by Cmax and remains explicitly carried; signed endpoint/root margins can demand a larger binary aperture (TS's existing bound). Source birth grows with depth; no efficient uniform source-generation claim. Tests use actual native depth-4 source and all words of at most four turns, then separate adaptive binary Talisman capture of actual signed margins at larger histories. No assertion that unmodified source magically emits an unknown carry.

### GT-05 — Genuine cyclotomic-moving chronological Gamma, with all lanes

GC uses nilpotent causal shift S and G_s=(1-qS)^(-s). Every finite tape keeps exact scalars P,H,C, F0, u,u0, signed endpoint numerator/denominator, root residue, and PP's full quotient/extension marks. Also retain all coefficients of g,e,g*conj(e),g*e in the independent basis (1,i,omega,i*omega). Applying G_s coefficientwise and G_-s in reverse order exactly recovers them. Filtering a squared norm is NOT the squared norm of a filtered amplitude; e.g. g_0=1,g_1=1+i, shape one and q=1/2 give |g_1+g_0/2|²=13/4, but |g_1|²+|g_0|²/2=5/2.

For an exact coupled moving-frame Gamma, set B_i=diag(e_i,g_i) A_i over K, A_i=[[H_i,C_i],[0,P_i]] the complete prefix matrix. B_i is invertible; inverse uses conjugate clock over its positive rational norm, then triangular backsubstitution. These are unnormalized integer matrices (no square-root branch). Let B be the block diagonal gauge on finite two-component histories. The covariant chronological shift is L=B S B^-1, with (Lv)_i=B_i B_(i-1)^-1 v_(i-1) and zero at origin. Hence

    G_s^cov(q) = (I-q L)^(-s) = B G_s(q) B^-1,
    (G_s^cov v)_i = sum_{j<=i} c_(s,i-j) q^(i-j) B_i B_j^-1 v_j.

Proof: conjugate the nilpotent shift polynomial. All 2*4 exact component lanes transformed by the **inherited** GC; independent transported-lag sums verify the same values and inverse. The covariant semigroup changes frames, not the chronological physics or adjacency. Because invertible gauge and finite semigroup preserve information, they are not themselves a monotone entropy law. No independent clock or norm averaging is inserted into the actual path.

Read-only PCC seam bridge: given independently supplied legal local sources x_i and next prescribed x_(i+1), define actual local target y_i and difference delta_i=x_(i+1)-y_i. On one accelerated turn the exact current J obeys J_0=0, J_(i+1)=3 J_i+P_(i+1)delta_i. It equals P_i x_i-H_i x_0-C_i. Applying GC.apply(1,3,impulse) recovers all J_i, and coefficientwise G_-s inverts the filtered tape. Signed Talisman bound is sum of absolute transported seam terms. All J_i zero iff all deltas zero. Explicit fake-sewing control: sources [1,9], terminal 1, both local valuations 2. Delta=(8,-6), J=(0,32,0), squared prefix energy 1024. Endpoint zero, correct phases and even root-stabilizing *word* do NOT validate the supplied history. Faithful histories, INCLUDING any hypothetical genuine divergent integer orbit, have J_i=0. This does not exclude them; a separate inequality is necessary.

### GT-06 — Integer fixed-point obstruction, rotation-invariant denominator and cycle sieve

For any nonempty legal valuation word, C>0. A positive fixed point exists iff P>H; as a rational f=C/(P-H), its reduced denominator is

    d=(P-H)/gcd(P-H,C).

If d=1, f is automatically positive odd (C and P-H odd) and ternary unit (C mod3 = P_previous mod3, P-H nonzero mod3), so GT-03 proves the word genuinely closes on that integer. If d>1, that word cannot be an integer cycle. This test is derived rather than using a presumed Collatz result.

For the cyclic rotation moving a_0 to the end, let C' be the rotated carry, with the same P,H. Direct substitution, or conjugation by the first invertible affine arrow, yields

    2^{a_0} C' = 3C + P-H.

Because P-H is coprime to 6, gcd(C',P-H)=gcd(C,P-H). Thus the reduced fixed-point denominator is invariant under cyclic cuts. A single canonical necklace per rotation class suffices for the divisibility test. Its modulus P-H is at primes other than the ramified 2 and3, so a fixed small ramified phase cannot decide it. A complete Talisman reconstruction plus the codec can.

Adversarial control: (P,H,C)=(32,27,25) has candidate f=5, valid coarse carry interval [19,49], and a plausible split/cyclotomic diagonal. But the decoder begins v2(25-9)=4, leaving only one binary exponent for two positive remaining valuations. Impossible. This is a phantom word, not a Collatz cycle. The real possible 3-turn words with V=5 are all handled by the code.

Finite independent guard: any non-root positive odd accelerated cycle has minimum m>=5, since every image is a ternary unit and 1 fixes itself. For n turns, product of actual ratios gives 2^V=3^n prod(1+1/(3x_i)), hence 3^n<2^V<=(16/5)^n. For each finite n, enumerate all positive compositions of eligible V into n labels; choose lex least cyclic cut, compute C by independent raw Horner recurrence, test d=1. Check word counts via binomial coefficient and necklace counts via Burnside: a rotation by j fixes repeated words with block length gcd(n,j), repetition r=n/gcd(n,j); fixed count is binom(V/r-1,n/r-1) if r divides V, zero otherwise. This independently controls the finite enumeration's cardinalities. Run through 16 turns; this is an independent structural sieve, not a world-record bound or improvement on LC's stronger finite period guard. The open issue is an all-period denominator obstruction.

### GT-07 — Sharper native shifted-height coercivity (the next global-history gate)

This is a conditional quantitative improvement on PCC's read-only rank-debt route. It does not require stochastic drift or a false seam. For every accelerated arrow x→y with exponent a,

    (y+1)/(x+1) = (3/2^a) * (y+1)/(y+2^(1-a)).

Proof: 3(x+1)=2^a y+2. In particular a=1 contributes exactly 3/2: no further carry penalty. If all output odd states y of a word are >=m>=1, set B_m(a)=(m+1)/(m+2^(1-a)). The factor (y+1)/(y+2^(1-a)) is nonincreasing in y for a>=1. Multiplying actual ratios gives the exact grouped estimate

    (x_n+1)/(x_0+1) <= (H/P) prod_i B_m(a_i).

This grouped estimate is sharper than using one coarse bound for every even shortened division: the grouped correction has accounted for all even values 2^j*y on each return. There is a further uniform bound depending only on n,V. The discrete increments of log B_m(a) decrease in a: B_m(a+1)/B_m(a)=(m+t)/(m+t/2), t=2^(1-a), an increasing function of t, and t decreases. Thus balancing entries at fixed n,V maximizes the product; let l=floor(V/n), r=V-n*l. For n>0 the chain is

    prod_i B_m(a_i) <= B_m(l)^(n-r) B_m(l+1)^r
                     <= B_m(2)^(V-n).

The empty word has factor one. The second inequality follows by B_m(1)=1 and decreasing ratios. No log approximation is needed in the executable; all four estimates are exact rational. Since B_m(2)=2(m+1)/(2m+1),

    (x_n+1)/(x_0+1) <= (3/2)^n ((m+1)/(2m+1))^(V-n).

In particular for m>=11, define the **new integral rank debt E=13n-8V**. Then

    ((x_n+1)/(x_0+1))^8
      <= (6377292/6436343)^n (23/12)^E.

Proof: rewrite the eighth power of (3/2)^n(12/23)^(V-n) using 8(V-n)=5n-E. The contraction factor is exactly (3/2)^8(12/23)^5=6377292/6436343<1. PCC used 5K-3N on the shortened chronology; on accelerated prefix counts K=n,N=V. PCC's bounded-debt gate effectively asks for asymptotic V/n>=5/3, whereas this uniform gate asks for >=13/8 plus the stated bounded-debt (or sufficiently strong excess) control. 13/8<5/3, so the bounded-new-debt condition is weaker. For fixed m=11 and (V,n)=(13,8), the old per-division bound is 10024911/8388608>1; the new one is 6377292/6436343<1. Authentic example: x=27643 with valuations (1,2,1,2,1,2,2,2) ends at 22141. This is a positive control, not an unresolved start.

**Conditional descent theorem.** If every indefinitely surviving above-11 authentic accelerated orbit has E_n=13n-8V_n bounded above by a constant (depending on that initial seed), then Collatz holds. The right side tends to zero along the infinite odd chronology while left >=(12/(x_0+1))^8>0. An orbit entering the finite odd core below 11 reaches 1 by explicit replay (1,3,5,7,9), so no surviving orbit is lost. A weaker sufficient asymptotic hypothesis is limsup E_n/n < log(6436343/6377292)/log(23/12). Either is a real missing global-history theorem, not a result of frame changes. More generally a chosen large floor m gives the exact ratio threshold from (3/2)^n((m+1)/(2m+1))^(V-n); nonperiodic integer escapes eventually leave every finite floor, but that alone does not force a favorable valuation density.

The unwrapped cyclotomic longitude L=3V+2n and E determine the raw clocks by 55V=13L-2E and 55n=8L+3E. The finite longitude residue does not determine either. To close Collatz, seek a constructive bound on the growth of authentic E, perhaps using PP's exact source cylinders, signed shear, new CRT carry codec and PCC regeneration. A proof that E is bounded **if** all trajectories terminate would be circular. Arbitrarily long all-a=1 legal prefixes have E=5n>0; finite-window rank contraction is false. The bound does not say all histories have positive homogeneous contraction, or that failure of the inequality would give a counterexample.

### Final boundary

We have an exact coupled norm geometry, full carry and word inversion, ordered Gauss shear, source-bounded reconstruction, exact moving Gamma, a conditional improved rank inequality and an independent finite cycle sieve. No universal dynamical exclusion or all-period modular obstruction is claimed. The remaining load-bearing question is a well-founded complete-history bound on E (or a sufficiently good grouped estimate along every hypothetical survivor), not an assumption of mixing, scalar phase coherence or divergent seam inconsistency.
