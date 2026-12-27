# PRINCIPIA GRADATIONIS ARITHMETICAE
## Totient-resolved Gamma depth, reciprocal chart exchange, affine-lift rigidity and Collatz branch grading

Research-only child of RESONANTIAE CONTINUATIONIS #1063. All states, signs and clocks are arithmetic; no physical spin, statistics, normality, RH or Collatz proof. The terms "even/odd sector" denote a Z/2 grading only.

### 0. Hole contract, common mark and novelty
Use the unchanged AP/AR/CC/RC zero-based source B=16, c_l=(4,-2,-1,-1) at l=(1,4,5,6),
\[
g_i=\sum_l c_l/(8i+l),\quad C_J=\tfrac{15}{16}\sum_{i<J}16^{-i}g_i+16^{-J}g_J,\quad
\Omega_j=m16^j C_{J_j},\quad m=16^k-1
\]
with J_j the actual maximal eligible cut, Γ_j=frac Ω_j, W_j=floor Ω_j, kicks f_j, raw recurrence Ω_(j+1)=16Ω_j-f_j. CC continuation/path and RC primary history are retained. GI's odd-deck affine comparisons act F_r(x)=16x-a_r on Z/Q with a_r cleared native kicks, and preserve their original orientation. Q is an odd finite aperture; dyadic noninvertible transitions require the prior separate expanding-cover mark. Do not identify this synchronized time-action with a change of clearing denominator or with prime multiplication in an exponent lattice.

**Proposed target:** decide whether the signed prime family determines actual anticommuting prime-transport operators. Strong version (a scalar -1 commutator of commuting native odd-deck operations) has a falsifying group-order probe. Weakest affirmative version: identify an oriented reciprocal sign in *authentic* clearing charts, lift it to a consistent graded exchange ledger with full overlap carry, and prove the authentic highest-primary charge realizes multiplicity parity. Dependency cut: full raw marks -> chart maps -> oriented quadratic responses -> graded comparison, separately fixed native time group -> central double lifts -> no exchange sign. Then connect a legal accelerated Collatz odd step to reciprocal exchange with its actual multiplier 3 and to dyadic totient depth. These are strictly weaker than selected phase cancellation or termination. Falsifiers: repeated prime power, dropped principal-unit term, same-place square, small-prime modular cancellation, pure affine deck, matching without chart domain, long negative Collatz runs, forbidden prime-3 inverse. All new claims below have exact proofs; tests do not perform an asymptotic lift. The classical reciprocity identity and parity-word congruences are not priority claims. Existing FQR-01–05 (2026-11-17/causal_clock_scrambling/FERMAT_QUADRATIC_RECIPROCITY_SELF_DUALITY_AND_RAMIFIED_CARRY.md) is a predecessor on the BBP prefix chart: mod-eight cofactor collapse and two BBP forms; RC-09 uses the different exact AP upper-reference endpoint coefficients. We use that latter chart and explicitly lift to arbitrary depths. Existing OILY MACARONI COLLATZ MOONSHOT and RECIPROCA COLLATZ give finite rail obstructions; our reciprocal-clearing sign identity is a local structural bridge, not a new termination bound.

### GAx-01 — Capacity, occupation and realized rotary depth
**Disclosed.** For odd p prime, set d_p=(p-1)/2 mod2, χ₄(p)=(-1)^d_p, ν_p=v₂(p-1). For p^e, φ(p^e)=p^(e-1)(p-1), so v₂φ(p^e)=ν_p. Capacity sign (-1)^(φ(p^e)/2) equals χ₄(p), but the **occupation sign** is χ₄(p^e)=(-1)^(e d_p). This differs for p≡3 mod4 and even e. The composite odd n label χ₄(n)=(-1)^((n-1)/2)=prod χ₄(p)^v_p(n) follows by multiplying odd residues mod4, without requiring a valuation oracle.

Let L_(p,e)=ord_(p^e)(16); for every odd p,
\[
L_{p,e}=\frac{\operatorname{ord}_{p^e}(2)}{\gcd(4,\operatorname{ord}_{p^e}(2))},\quad
L_{p,e}=L_{p,1}\,p^{\max(0,e-w_p)},\quad w_p=v_p(16^{L_{p,1}}-1).
\]
The first identity is the order of a fourth power. The second follows from the binomial expansion v_p((1+u)^p-1)=v_p(u)+1 for v_p(u)>=1 and odd p, and v_p((1+u)^h-1)=v_p(u) for h coprime p; any lift order is a multiple of L_(p,1). Thus v₂L independent of e and <=max(0,ν_p-2). For p≡3 mod4, the entire radix rotor has odd order; p≡5 mod8 also has odd order. Even for p≡1 mod8 available dyadic capacity need not be realized (p=17: L=2; p=41: L=5). Euler's sign s_p=2^((p-1)/2) mod p is - for p≡3,5 mod8, + for 1,7, by RC-09's signed-representative product. The order-four rotation exists in the full unit field iff 4|p-1; an elementary proof uses cyclicity of the finite prime field multiplicative group (or the square criterion for -1 by Euler's criterion). Existence of a modular order-four unit is not a claim that it is produced by 16. This corrects the possible identification of capacity, occupation and observed rotor.

### GAx-02 — Full prime-power Gamma lift and deepest signed shadow
**Disclosed.** Fix p>5 (prime), J>=0 and E=max_(i<=J,l) v_p(8i+l) >=1. Let s_p in {±1} be the RC-09 sign and H_p=s_p 2^((p-1)/2), an integer ≡1 mod p. For each contact 8i+l=p^e t, e>=1, p∤t, put S_e=1+p+...+p^(e-1), a_i=15/16 if i<J and 1 if i=J. Since B^{-i}=2^{-(p^e t-l)/2}, the following is an exact identity of rational units:
\[
16^{-i}=s_p^{e t}H_p^{-S_e t}2^{(l-t)/2}.
\]
Indeed p^e-1=(p-1)S_e, S_e≡e mod2. Thus the complete p^E-cleared native potential, modulo p^E, is
\[
R_{p,E}(J)=[p^E C_J]_{p^E}
=\sum_{i,l:e\ge1} p^{E-e}a_i c_l\,t^{-1}
s_p^{e t} H_p^{-S_e t} 2^{(l-t)/2}\pmod {p^E}.
\]
All displayed rational factors have denominators prime to p; this formula uses rungs e of their actual valuation, not all multiples with multiplicity duplicates. Non-p contacts vanish; a_i and raw denominators retained. In implementation evaluate each summand modulo p^e before multiplication by p^(E-e). The principal unit H_p usually cannot be discarded modulo p^e, even though H_p≡1 modp. Equality is proved termwise and requires no prime-distribution input. Actual raw residue is [p^E Ω_j]=m16^j R_(p,E)(J_j) mod p^E. The raw denominator exponent is max(0,E-v_p(m)-min(E,v_p(R))), with v_p(0) truncated at E. Nonnegative valuations beyond this denominator question require the raw state, not the truncated report.

In reduction modulo p only the deepest e=E terms survive. Their rational shadow is
\[
Q_{p,E}(J)=\sum_{i,l:v_p(8i+l)=E} a_i\,c_l\,s_p^{E t} 2^{(l-t)/2}/t .
\]
Here l=p^E t mod8. When E odd, the table is RC-09's two mod-four families. When E even, p^E≡1 mod8 and s_p^E=+1, so the table is exactly the positive family regardless of p. More generally for u=p^E the first eight cofactor slots are:

| u mod4 | t=1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 4 | — | — | -1/2 | -1/5 | -1/6 | — | — |
| 3 | — | -2 | -2/3 | -1/2 | — | — | 1/14 | — |

The entries in subsequent blocks t=t₀+8n are multiplied by 16^-n t₀/(t₀+8n), and slots p|t are omitted (they belong to a higher valuation, not to depth E). The first contact at t=1 or 2 cannot be omitted; p>5 ensures cofactor order is actual source order and any nonempty top depth includes its first contact. The endpoint coefficients are between 15/16 and 1. As in RC-09, the positive first term contributes at least 15/4 versus total negative magnitude <=(1/2+1/5+1/6)16/15<1, or the negative first term contributes magnitude >=15/8 versus total positive magnitude <=(1/14)16/15<1/10. Deleting later slots cannot defeat dominance. Thus for every *nonempty* deepest primary rung
\[
\boxed{\operatorname{sgn} Q_{p,E}(J)=\chi_4(p)^E=\chi_4(p^E).}
\]
This is an endogenous occupation grading of the leading rational Gamma charge, not just a convention on prime labels. Its numeric rational sign is not a sign of a residue class modulo p. The higher principal-unit and lower-contact carry is in R, not in Q. If Q reduces to zero mod p, lower digits of R determine the denominator loss; no unconditional nonzero modular claim. QED.

**Hostile deep controls.** At p=7, J=6, E=2 the deepest shadow is +4 and the full normalized residue mod49 is 18. Dropping every principal-unit factor incorrectly gives 46. At p=7,J=25,E=2 the shadow is +105/32 but R=21 mod49, so the top reduction vanishes mod7 and the normalized potential retains only valuation -1. Positive rational sign did not imply modular persistence at this small p. The executable packet retains all such controls instead of excluding them.

### GAx-03 — Uniform-height primary persistence above moving cofactor threshold
**Disclosed.** Fix η>0 and k>=1, X sufficiently large, X<=j<2X. Let p>5 prime, e>=1 with p^e>ηX and with a contact p^e | 8i+l for i<=J_j. If p>17/η then p^(e+1)>17X>8J_j+6 for sufficiently large X by CC's cut law, so e=E. All cofactors <=K=ceil(17/η)+1. For either sign family and all heights the shadow Q has denominator dividing D_K=16·2^K·lcm(1,...,K) and absolute value <6 by the same geometric estimate. If p>6D_K, p∤m, the nonzero rational shadow remains nonzero modulo p (numerator absolute value <6D_K). Hence
\[
\boxed{v_p(\Omega_j)=-e.}
\]
This extends RC-09's valuation-one result to arbitrary e uniformly with the displayed prime threshold, even if e varies with shell. The prime need not be comparable to j, but its primary power must be. For bounded p no uniform height claim follows: at small moduli reduction can vanish even with a nonzero rational sign. Before birth no such deepest contact is assumed. At a later birth a higher e changes the family according to the occupation sign, and lower rungs remain in R. Fixed-prime capacity and top-level sign are not interchangeable.

### GAx-04 — No scalar fermionic exchange from the native affine clock alone
**Disclosed obstruction.** At fixed odd clearing modulus Q, take any subgroup G of the native affine time group x↦16^h x+a, with translations N=G∩Z/Q cyclic of odd order and G/N cyclic (image in <16>). A scalar sign character G→{±1} kills N (odd order); it factors through common multiplier, not the prime label parity. In particular every native Wilson commutator is a translation (GI-03), and no such character gives sign -1 there. RC's p≡3 mod4 rotor even has odd return order, so an invertible projective lift U with U^L scalar cannot anticommute with another invertible operator: UV=-VU would give U^L V=-V U^L for odd L. Disjoint prime-local translation lifts of coprime orders p^a,q^b are more rigid: if UV=λ VU and both returns are scalar, λ^(p^a)=λ^(q^b)=1 ⇒ λ=1, even for arbitrary U(1) scalar. Distinguish this obstruction from an adjoined graded operator algebra.

Stronger, let 1→{±1}→G~→G→1 be **any central double extension**. Preimage of N is generated by a lift of its generator and the central sign. Since |N| is odd there is a unique odd-order subgroup N~ projecting isomorphically onto N (if lift's |N|-th power is -1, flip lift). This subgroup is unique and normal in G~. The quotient G~/N~ is a central extension of the cyclic G/N, hence abelian (indeed generated by one lift and the central sign, not necessarily cyclic). Every commutator of G~ belongs to N~. A commutator with trivial projected translation is therefore 1, and a nontrivial mark has precisely its canonical odd-order lift, never an additional - sign. This proves that even a central double cover of the synchronized affine deck cannot supply the desired scalar exchange among commuting native operations.

For the full group T_Q ⋊ <16>, L=ord_Q(16), choose the above canonical lift of translations and one multiplier lift. Only the return B~^L=±1 remains, with sign removable by flipping B~ iff L odd. These presentations exist via pullback from a central extension of the cyclic multiplier: generators τ,z,B~, τ^Q=z²=1, z central, B~τB~^-1=τ^16, B~^L=z^ε. Thus one equivalence class if L odd, two if even; this is a return sign, not an exchange sign. No claim about noninvertible dyadic chart or an arbitrary enlarged history-dependent group. The affine no-go is a proved boundary of the selected mechanism, not an argument against an enriched carrier.

### GAx-05 — Authentic cross-primary clearing charts have reciprocal quadratic exchange
**Disclosed at common raw mark.** Let x=N/D be any native rational raw state in lowest terms. Suppose odd P,Q are coprime complete factors of D (each contains its full primary depths, and D=PQR, gcd(P,Q)=gcd(P,R)=gcd(Q,R)=1). For the P-cleared local chart, r_P=[P x]_P=N(D/P)^-1 mod P is a unit. Change clearing to PQ at the **same** mark:
\[
r_{P|PQ}=[PQ x]_P=Q r_P\pmod P .
\]
Similarly r_(Q|PQ)=P r_Q. These are literal denominator changes, not counterfactual time ticks. The full affine-kick and Γ/W records remain separate. Even if a factor is not present at some mark the certified chart transition Q acts on the coordinate; a zero/nonunit raw reading then does not supply a unit ratio and must be marked unavailable, not treated as a measured sign.

Use the Jacobi character J_P(u)=prod_(p^a||P) (u/p)^a. Each primary factor is computed by Euler half-totient character of its residue modulo p^a (mod p the exponent differs from (p-1)/2 by odd multiplier, and the two roots of unity lifting ±1 are unique for odd p). Counting the a layers matters: one half-totient test at p^a yields (u/p), not (u/p)^a. Exact ratio of oriented unit reports
\[
\frac{J_P(r_{P|PQ})}{J_P(r_P)}=\left(\frac QP\right),\qquad
\frac{J_Q(r_{Q|PQ})}{J_Q(r_Q)}=\left(\frac PQ\right).
\]
These are source-derived common-cut charts and their declared operational quadratic readout, not a new raw sampling law. Their **reciprocal comparison**, not the permutation commutator, is
\[
\boxed{ \mathcal E(P,Q)=
\frac{(Q/P)}{(P/Q)}
=(-1)^{d(P)d(Q)},\quad d(P)=(P-1)/2\bmod2.}
\]

For completeness prove the classical reciprocity relation. For distinct odd primes p,q, multiplication by q on i=1,...,(p-1)/2 reduces to signed representatives permuting absolute values. Gauss lemma gives (q/p)=(-1)^N with N the negative count. Write qi=p k_i+r_i with 0<r_i<p, replace by unsigned signed representatives min(r_i,p-r_i). Reducing sums modulo2 (p,q odd), Σk_i≡N. The sum of floors Σ floor(q i/p) counts lattice points j<qi/p in the rectangle 1<=i<=(p-1)/2, 1<=j<=(q-1)/2; the reversed sum counts its exact complement, with no equality for distinct primes. Their sum is (p-1)(q-1)/4. Multiply signs. Multiplicativity over disjoint primary factors yields the Jacobi formula above; d adds because χ₄ is multiplicative. QED.

**Actual example:** AP level k=1, clock j=37, cut J=33 has complete factors P=19,Q=23. The two local residues are r_P=r_Q=12, joint residues 10 mod19 and 21 mod23. Their directed ratios have characters +1 and -1 respectively, hence reciprocal sign -1. These are witnessed common-mark data, not an imaginary chronological swap.

The two directed reports are both computable from actual raw chart data. Ordinary multiplications Q then P still commute; their relative readouts are distinct. A different origin, nonunit factor, absent prime, or actual time evolution between the two reports must not pass as a common-mark exchange. At a fixed p, every native radix 16^h is a square and hence has quadratic character +1. A nontrivial (Q/p) probes additional cross-place unit rechart, not a phase hidden in a pure radix rotor. The reciprocal sign thus pays the new transport cost that GAx-04 proved necessary.

### GAx-06 — Canonical directed pairing cocycle and exact overlap correction
**Disclosed construction, not intrinsic physical algebra.** On a finite marked prime bank P_i, retain the full exponent vector a∈Z^s (nonnegative a for denominators; negative exponents algebraic reciprocal marks) and define directed pairing
\[
\kappa(a,b)=\prod_{i\ne j}\left(\frac{p_j}{p_i}\right)^{a_i b_j}.
\]
The diagonal is 1: a same-prime insertion cannot be a unit transport at its own place, and its depth is retained separately. Bicharacter property implies κ(a,b)κ(a+b,c)=κ(b,c)κ(a,b+c); hence U_a|x>=κ(a,x)|a+x> on the labeled exponent lattice is unitary and U_a U_b=κ(a,b)U_(a+b). The algebraic exchange factor is
\[
U_a U_b=\mathcal E(a,b) U_b U_a,\quad
\boxed{\mathcal E(a,b)=(-1)^{d(a)d(b)-\sum_i d_{p_i}a_i b_i}},
\quad d(a)=\sum_i d_{p_i}a_i\bmod2 .
\]
Proof by prime reciprocal sign; expand the full parity product, remove diagonal. For disjoint supports this is exactly the super sign. For overlapping supports the extra diagonal term is indispensable. A universal super sign with U_p^2=0 at an odd prime would destroy the actual p² state; our U_p²=U_(2p exponent) is nonzero and invertible. In particular ordinary natural-number multiplication, directed chart comparison and twisted exchange algebra are three distinct things. This cocycle is built from the directed native rechart evaluation, but implementing operators on lattice histories is a declared extension and is not a central lift of the original affine time group.

The commutator form over F₂ has zero rows/columns for even-sector primes. On n odd-sector primes it is J+I (all off-diagonal entries 1): its kernel is zero if n even and the span of the all-ones vector if n odd. Indeed Kx=x+(Σx)1; Kx=0 ⇒ x constant, and constant 1 solves iff n odd. Rank=2 floor(n/2). The finite parity quotient has minimal nonzero complex projective representation dimension 2^floor(n/2) with this commutator and scalar squares when the central sign acts as -1. To see it, inductively choose one nondegenerate pair, subtract its orthogonal projections from remaining vectors to extract s=rank/2 symplectic pairs. After phase normalization their lifts have squares 1. Simultaneously diagonalize first member of each pair; second members flip independent eigenvalues and produce 2^s orthogonal eigenvectors. A tensor product of s two-dimensional X/Z pairs realizes the bound, with radicals by scalars. This is a finite parity representation dimension, NOT dimension of the full raw historical carrier. The parity quotient erases exponent magnitudes; actual implementation keeps them in the lattice/primary tower and integer deck. No claim of fermionic particles, exchange of indistinguishable physical particles, quantum speedup or Hilbert space dimensions of nature.

### GAx-07 — Collatz is an exact exchange-sign branch selector
**Disclosed.** Accelerated odd positive convention T(n)=(3n+1)/2^a, a=v₂(3n+1), for positive odd n. Directed edge n→T(n). Exclude n=1 from strict descent (T(1)=1). For every n>1:
\[
\chi_4(n)=-1\iff n\equiv3\bmod4\iff a=1\iff T(n)>n;
\qquad
\chi_4(n)=+1\iff a\ge2\iff T(n)<n .
\]
For a=1, (3n+1)/2>n; for a>=2, (3n+1)/4<n iff n>1. If gcd(n,3)=1, GAx-05's reciprocal evaluation at the actual multiplier 3 gives
\[
\boxed{\mathcal E(3,n)=\frac{(n/3)}{(3/n)}=\chi_4(n).}
\]
Thus the arithmetic graded exchange sign is exactly the growth/decline selector (not the magnitude of the drift). This is a bridge using the same reciprocity as native Gamma clearing, not identity of the two chronologies. For n=3^b u, gcd(u,3)=1, exchange of 3 and u omits the overlapping primary and χ₄(n)=(-1)^b E(3,u); the diagonal correction of GAx-06 recovers precisely the missing factor. Jacobi symbol with overlap is 0, never a usable sign. Every T(n) is coprime to 3, since numerator≡1 mod3 and division by 2 a unit mod3. So after at most one odd step the reciprocal exchange test applies directly at every subsequent actual step. Ultimate convergence is not a consequence of this local identity.

### GAx-08 — Totient depth and the two centered Collatz slippage rails
For n>1 odd let ν=v₂(n-1) (for prime n=p this equals v₂φ(p), **not** for general composites). Write n=1+2^ν u with u odd.
- ν=1: a=1 (growth). T(n)=2+3u, so new v₂(T(n)-1)=v₂(3u+1).
- ν=2: a=2+v₂(3u+1)>=3. Exact **same successor** T(n)=T(u), with u positive; this is a merging of two legal edges, not a claim that n visits u.
- ν>=3: a=2, T(n)-1=3·2^(ν-2)u, so new centered depth ν-2 exactly while odd core multiplies by 3.
For n=1 keep a separate root mark ν=∞. Thus capacity at primes p≡3 mod4 controls growth; p≡5 mod8 has ν=2 and deeper division; p≡1 mod8 has ν>=3 and exactly a=2. In the latter rail repeated a=2 steps (until depth falls below 3) take the exact form T^r(n)=1+3^r 2^(ν-2r)u. Even ν eventually reaches depth2 (deeper division), odd ν reaches depth1 (growth); the number of consecutive guaranteed a2 steps is floor((ν-1)/2). These are local rail formulas, not a bound on all subsequent switches.

For pure powers n=p^e the relevant ν=v₂(p^e-1) equals ν_p for odd e, and ν_p+v₂(p+1)+v₂(e)-1 for even e. Factor successive differences of squares; for odd powers the geometric sum is odd, and after first squaring the sum of the squared base plus one has valuation1. In contrast v₂φ(p^e)=ν_p at every e. Thus p≡3 mod4 with odd e grows and with even e descends with a2; if p≡1 mod4 and e even or ν_p>=3, a2; p≡5 mod8 with odd e has a>=3. Exactly the Gamma leading occupation parity from GAx-02, not the fixed capacity parity, distinguishes these powers in the Collatz branch split.

On the negative sector write n+1=2^μ u (μ>=2, u odd). As long as a=1, T(n)+1=(3/2)(n+1), so μ decreases by 1 and odd core multiplies by 3. The **entire maximal increasing run** is exactly μ-1 steps, ending at n'=2·3^(μ-1)u-1≡1 mod4; next ν'=1+v₂(3^(μ-1)u-1), with root case separate. Growth runs are always finite but arbitrarily long and can be followed by later growing runs. For any Q odd and any r choose n=2^(r+1)u-1 with odd u divisible by Q. Then at least r increasing odd steps, all n_i≡-1 mod Q, and n_r=2·3^r u-1. This proves against bounded finite odd-primary readout implying a uniformly short growth run (known Oily rail obstruction recovered exactly). Does not supply an infinite exceptional positive orbit.

A stronger paired-block hostile rail: for any r>=1 choose odd u with 3^r u≡5 mod8 and n=2^(r+1)u-1. After r growing steps, the positive exit has ν'=3, so exactly one a2 step sends it back to the negative sector at N=(3^(r+1)u-1)/2. Since 3^(r+1)>2^(r+2) for r>=1, N>n. The congruence on u is compatible with any fixed odd residue condition by CRT. Thus even an entire negative run followed by a genuine positive-family step can have arbitrarily large net growth. This rules out a universal contraction argument based solely on paired sector changes. It does not show that the actual forward orbit repeats that block indefinitely.

The standard finite accelerated valuation-word lemma follows by induction: a specified a>=1 requires unique congruence 3n+1≡2^a mod2^(a+1). For a finite word with total A, the legal positive odd seeds form one residue class mod2^(A+1); varying by that modulus varies endpoint by 2·3^r. Extend by another valuation using 3^r odd and invertible mod powers of two. Pick positive representative and CRT with any fixed odd modulus. Hence any finite pattern of exchange signs (choose a1 or a2) is realizable in any prescribed finite odd residue class. No finite sign certificate, even combined with those residue apertures, can force universal termination. This recovers, not supersedes, repo parity-word results.

### GAx-09 — Primary slope signature of legal Collatz words, with ternary carry
**Disclosed.** At any p>3 and height e>=1, legal accelerated step with known exponent a has affine local map C_a(x)=3·2^-a x+2^-a mod p^e. Legality is imposed at the actual positive integer, not from the odd-primary quotient. Quadratic character of its slope is
\[
\boxed{\left(\frac{3\cdot2^{-a}}p\right)
=\chi_4(p)\left(\frac p3\right)s_p^{a}.}
\]
Use GAx-05 reciprocity and RC's s_p. For r successive legal exponents totaling A, slope=3^r2^-A and character=[χ₄(p)(p/3)]^r s_p^A. Higher p-depth Euler half-exponent gives same primitive character; layer-counted Jacobi raises it to e. Simultaneously T(n) mod3 is 2^-a=(-1)^a. Thus when s_p=-1, the extra local slope sign is precisely the new ternary unit residue; for s_p=+1 it disappears. The multiplier 16 on the BBP carrier always has primary character +1; this distinction explains why a temporal sign from 3 is not automatically a sign from BBP affine time. On p=3 the slope is not invertible, and the exact ternary residue is retained as a separate report; p=2 has branch divisibility carry. Two local affine maps have commutator of slope 1, even if their slopes have nontrivial quadratic signs. A legal cycle can have a fixed point of an affine map with slope not 1, so no cycle obstruction inferred from these character identities alone.

### 10. Next dependency cut and carry ledger
Source contact (κ) is actual AP finite raw state and literal source factors, not citation of a matching pole. GAx-02/03 close a higher-depth denominator persistence gap in the moving, height-qualified aperture. GAx-04 kills the naive native-time fermionic lift. GAx-05 derives cross-place unit-sign *comparison* and GAx-06 constructs a cocycle on explicitly extended exponent marks; it does not magically alter raw multiplication. Φ-discrimination is between capacity, occupation, principal-unit carry, crossing sign and clock rotor; σ/source-map requires labeled primary depth, common mark, exact raw denominator, and transported units. Rho/commitment includes origin, orientation and endpoint weight. Unknown future denominator support, arbitrary chart paths and deeper residue limbs, full phase correlations, integer deck and CC analytic continuation boundary remain either exact ledger variables or open. Never treat absent unit observation as a zero sign. No common-clock statistical independence assumed.

For BBP, the next lamp is a phase-sensitive estimate on the actual CRT product with rotating unit parts and all deep/moving powers, not summing the parity signs. For Collatz, the exact orientation split yields two centered rails; the missing theorem is a quantitative recurrence/descent bound for **actual switching histories** (not a finite-state recurrence, assumed return, inverse coverage or negative mean prior). Our local rail/cocycle identities neither rule out nontrivial cycles nor divergent trajectories. All finite prefix obstructions and same-prime overlaps retained. No impossibility claimed outside these typed groups and charts.

### Provenance
RC #1063 remote 32bc22e294ebfbfdf3a9ebcabf96ee2b3d7c87ea (local 4c17fffc636221145fce276e1ce60785c33166f6, equal tree 519ce0253e7fb47d0e272490ada9c304ac90cb0d), RC-08/09, CC-07/09, AR-01/03/06/08, GI-01/02/03, AP.Native and docs/CUCC.md read as native scope. FQR-01–03 prior mod-eight prefix identity read; OILY MACARONI COLLATZ MOONSHOT, RECIPROCA COLLATZ's odd-run control and CURRENT_FRONTIER §3 distinguish exact rails from termination. No imported source edited. The classical quadratic reciprocity, CRT and order-lifting arguments are derived in the displayed boundary; no outside result about density or normality assumed.
