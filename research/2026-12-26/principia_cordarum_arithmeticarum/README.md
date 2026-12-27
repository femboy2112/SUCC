# PRINCIPIA CORDARUM ARITHMETICARUM
## Native marked modular-string carrier, Fibonacci word embedding, and exact phase/carry complement

2026-12-26. **Research only.** Additive child of PRINCIPIA RENORMALIZATIONIS FIBONACCIANAE (#1121, 5b57a7a86bb3c0b13624aa8d8516ddd5a7355159), hence GT #1118. No sister merge, changes to native implementations, main merge, or physical equivalence claim. The author's question is whether the Gaussian–Eisenstein/Fibonacci coupling and the SUCC circle vacuum can be made into a native modular string-shaped carrier. We distinguish exact classical modular geometry, a new marked arithmetic construction, and the still-open physical identification.

The controlling source contract is docs/CUCC.md (Main XXIX/XXX): SUCC reports legal chronology, FUCC reports a declared reciprocal view, CUCC is the realized common refinement, not an unrestricted Cartesian product. GANDALF GA-40–42 establishes marked partial-isometry forward/adjoint reports; UC-04 transports the original circle Hamiltonian and inverse trace. The accelerated PP/GT mark is a faithful, *ordered* integer codec; FR supplies the Fibonacci budgets, exact floor 13, quadratic residual, signed chronological Gamma and nonrational oily address. We use their actual code. The modular lift is a second representation of a word, not the physical action of the affine arrow on spacetime.

## CA-01 — The two elliptic clocks have an exact lifted eta character

Write a legal finite valuation word w=(a_0,...,a_(n-1)), all a_i>=1; include the empty word for composition. Native mark M(w)=(V,n,C), V=sum a_i, P=2^V, H=3^n. For w followed by v,

    M(w v)=(V+V', n+n', H' C+P C').
    P y=H x+C.

We use alpha=1+i, beta=1-omega, omega=exp(2 pi i/3); g=alpha^V, e=beta^n. Then g cross conjugate(e) has modulus sqrt(PH) and phase exp(i pi (3V+2n)/12). The native GT squared phase is tested in Q(i,omega); the unsquared sign is fixed by the declared principal arguments pi/4 and -pi/6 (not determined by a square alone).

On the upper half-plane use matrices

    S=(0,-1;1,0), T=(1,1;0,1), R=ST=(0,-1;1,1).

S fixes i and R fixes omega. Their projective orders are 2 and 3, SL2 orders 4 and 6. The classical presentation PSL2(Z)=C2*C3 gives the normal form of the projective elements. In the metaplectic double cover choose s=(S,sqrt(tau)), r=(R,sqrt(tau+1)), with holomorphic roots on the upper half-plane selected by the arguments in (0,pi). Multiplication is (A,f)(B,g)=(AB,(f o B)g). Direct evaluation at tau=i for s² and at tau=omega for r³ gives the same central element u=(-I,i); u has order four, u²=(I,-1). Thus s²=r³=u, s^8=r^12=1. Every lift reduces to u^c, 0<=c<4, followed by alternating nonzero syllables s and r or r². Projecting to PSL2 fixes the alternating syllables uniquely; projecting the remainder to the central four-element fiber fixes c. This proves the exact finite normal-form algorithm, including branch sign. It is not just a matrix or phase approximation.

The Dedekind eta transformations (classical; sources below) are

    eta(T tau)=exp(i pi/12) eta(tau),
    eta(S tau)=exp(-i pi/4) sqrt(tau) eta(tau).

Consequently chi(s)=exp(-3 i pi/12), chi(r)=exp(-2 i pi/12), chi(u)=exp(-6 i pi/12). The factors are multiplicative on the cover, since the roots compose; without the cover their chosen square roots may have a sign cocycle. Encode a turn a by r s^a and concatenate in the actual convention (later arrows multiply on the left). Thus

    A(w v)=A(v) A(w)
    chi(A(w))=exp(-i pi (3V+2n)/12)=conj(g) e/sqrt(PH).

This is an exact equality of transported characters, including sign, for every finite legal valuation word; it is not an equality of Möbius actions. The executable checks the lifted presentation and character, and projects every sampled lift against independent integer matrix multiplication. No floating phase identification is used.

**Hostile control:** w=(8,16), v=(16,8) have s^8=s^16=1, the same lift r², same (V,n)=(24,2), but C=259 versus 65539. Both have actual legal positive source cylinders. In particular even the full lift plus the unwrapped ranks fails to separate the whole carrier. This strengthens the smaller GT swap control. A joint representation (M(w), A(w), unwrapped ranks) is faithful because of GT's carry decoder. There is no inference from faithfulness of the joint representation to faithfulness of its modular projection.

## CA-02 — The full-word Fibonacci embedding (a native substitution, not an imposed rank)

On the free monoid of positive valuation labels define the substitution

    sigma(a) = (2, 1, ..., 1), with a-1 copies of 1.

Extend by chronological concatenation. The image consists exactly of the empty word and words over {1,2} starting with 2. Splitting at every 2 gives a unique inverse (each 2 plus following run of ones encodes their total length). Thus sigma is a faithful monoid endomorphism, not surjective. This is a genuine ordered lift of the Fibonacci rank map on *all* finite words, including arbitrary large valuations. A block with original letter a has exact new mark

    V'=a+1, n'=a, C'=5*3^(a-1)-2^(a+1).

Proof: the first step has carry 1; appending a-1 steps of valuation 1 gives 3^(a-1)+4(3^(a-1)-2^(a-1)). This also works at a=1. Compose the block marks using the full GT carry law; it agrees with explicit expanded word construction and inverse decode. There is no scalar-only carry recurrence.

Let v=(V,n)^t and F=(1,1;1,0). Then exactly

    rank(sigma(w))=F rank(w)=(V+n,V)^t.
    D_(k+1)(sigma(w))=-D_k(w),   k>=1,
    D_(k+j)(sigma^j(w))=(-1)^j D_k(w).
    E(sigma(w))=(1-phi) E(w), E(w)=V-phi*n.
    N(sigma(w))=-N(w), N(w)=V²-Vn-n².

These follow respectively by counting block lengths, Fibonacci recursion, phi²=phi+1, and direct expansion. In particular the 13n-8V debt is transported as a signed *changing-frame* component, not a scalar that automatically decreases along an original Collatz orbit. For a fixed nonempty word, F^j v approaches the golden direction in projective coordinates. Since lambda_13<phi from FR-02, some finite j makes the **renormalized** uniform shifted-height factor at floor 13 strictly less than 1; this has the original FR hypothesis that all output states of that newly realized word stay above 13. It says nothing about the valuation density of the input trajectory.

A coherent algebra of renormalized words is the semidirect monoid W ⋊_sigma N0, with (w,k)(v,j)=(w sigma^k(v),k+j). Associativity follows from the endomorphism identity. The depth is retained. The exact mark and decoder allow implementation on marks with no new independent source assumption.

**Source firewall:** the image word is realizable in a new PP cylinder; sigma is not an intertwiner of the original integer orbit with the same source. E.g. x=3 has a=1, whereas sigma(1)=(2) is not legal from 3. We must retain original and substituted addresses separately.

## CA-03 — Universal renormalization aperture at the oily address

With FR words w_1=(1), w_2=(2), w_(k+1)=w_k w_(k-1), sigma(w_1)=w_2 and sigma(w_2)=w_3, hence sigma(w_k)=w_(k+1). For every a>=1 and j>=1,

    sigma^j(a) = w_(j+1) followed by (a-1) copies of w_j.

Therefore every substituted nonempty finite word sigma^j(w) begins with the same w_(j+1). Every actual integer seed in that new word's PP cylinder shares the complete prefix cylinder of w_(j+1). Since its valuation sum is F_(j+2), the source lies at distance at most 2^(-1-F_(j+2)) from FR's unique odd 2-adic address x_* (in standard |2|_2=1/2 convention). Payload can vary arbitrarily. No continuity claim in the real topology follows.

FR-05 proves x_* nonrational by uniform carry compactness and irrational limiting itinerary density. Thus this renormalization has a universal 2-adic attracting address for newly generated finite cylinder families, while **no fixed rational seed** can realize arbitrarily deep members of those families. This follows even without postulating an integer divergent orbit. A family of new legal words is not a sequence of observed prefixes of one positive orbit. The limit does not provide integer stopping, and the competing real carry limits in FR-06 are not erased.

## CA-04 — Consecutive eta longitudes make a unimodular rank chart

The negative character exponent of A(w) is L=3V+2n (integer before reduction modulo 24). The negative exponent of the lifted substituted word A(sigma(w)) is

    L1=3(V+n)+2V=5V+3n.

The map [[3,2],[5,3]] has determinant -1, so

    V=-3L+2L1, n=5L-3L1.

This is the exact two-phase clock chart. It is invertible over Z and every Z/m. Its modular version recovers ranks modulo 24 only; to recover actual integers retain unwrapped L,L1. The inverse converts the two carried integers without dividing by 55 or rounding. The signed debt is

    13n-8V=89L-55L1.

This follows by substitution; the coefficients are themselves consecutive Fibonacci numbers, without dropping the conjugate residual. More generally D_k is recovered by the same integer inverse. The signed quadratic rank norm is also recoverable, but C is not.

Under sigma the longitude tape obeys L_(j+2)=L_(j+1)+L_j. Two consecutive observations reconstruct all ranks at the given modulus. Exact matrix multiplication gives F^24=I mod24 and F^d!=I mod24 for d=1,2,3,4,6,8,12. Hence the complete two-dimensional rank phase bank has order 24 (individual states may have shorter periods); the vector (L_j mod24)_{j=0}^{23} rotates one slot under sigma. A finite bank does not recover growing rank or chronology. The executable checks all 24² rank residues and their forward rotations.

The two-step Fibonacci rank matrix F²=(2,1;1,1) lies in SL2(Z), has trace 3, determinant 1, eigenvalues phi² and phi^(-2), and real boundary fixed points phi, psi. It is a hyperbolic element alongside the two elliptic ones. It factors as T S T^-1 S^-1 because S T^-1 S^-1=(1,0;1,1). The corresponding product lift is a commutator and its eta character equals 1. This is a **neutral monodromy**, not a claim that eta phase itself is invariant under Fibonacci substitution. For w=(1) the original L=5 and twice-substituted L=13. Multiplication or conjugation by that neutral lift cannot produce the changed character. Both operations can live in one common marked carrier, but they cannot be silently identified.

**Affine no-go.** The determinant-normalized actual single-turn Möbius matrix is (3,1;0,2^a)/sqrt(3*2^a). Its trace squared is (3+2^a)^2/(3*2^a), never integral (the numerator is nonzero mod 3). For a=1 it is 25/6. The trace squared of an SL2(Z) element is integral and invariant under real Möbius conjugation. Thus no simultaneous real Möbius change of coordinates identifies even a single such native turn with an integral modular transformation. This refutes a literal identification of the modular representation with native affine time. A marked product representation and its observed character remain consistent.

## CA-05 — Native SUCC × FUCC ~ CUCC: exact phase-and-carry complement

For a nonempty word, PP supplies U in [0,P), W in [0,H) such that

    H(2U+1)+C=P(2W+1),
    x=2(P q+U)+1, y=2(H q+W)+1, q>=0 integral.

Use one common mark (w,q). The two declared reports, one with the binary address and one with the ternary address, are

    S_report=(L,U,q),
    F_report=(L1,W,q).

These are proposed *native-source* reciprocal observations: the second uses the derived Fibonacci longitude and the original target aperture, not an independently measured or sampled string mode. Their common refinement is the actual image of (w,q) under these maps. Define an explicit inverse on that image:

1. Require a common q and compute (V,n) by CA-04; check 1<=n<=V and exact address bounds.
2. Recover C modulo P from -H(2U+1) and modulo H from P(2W+1). GT-04 supplies the strict bound 0<C<PH/2 and the stronger word-specific extrema. CRT yields at most one C in that interval. GT.recover_carry applies exact CRT, bounds and the faithful decoder; impossible candidates are rejected.
3. Recover w=GT.decode(V,n,C). Recompute canonical U,W; reject disagreement. Reconstruct x,y with q, and replay the literal positive accelerated steps. This is also independently checked via native observational_succ/cucc.py actual_word and word_map, not just symbol equality.

Hence the common report is injective on its declared marked carrier, including entire chronological word, actual source and endpoint, and unbounded payload. This is an exact lossless arithmetic codec, not a claim of a cheaper oracle. No information is extracted from a report known only up to phase residues: replace unwrapped L's by their residues and the inverse loses growing ranks. Nor can matching rank or q certify that a pair came from the same event. Use the actual CUCC CouplingSheet with one common event per row and an explicit law when probabilities are desired. Even a hybrid report that decodes to a legal word might be a different event.

There is no independence assumption. Both phases are determined from the input word with the declared transport; their complementary information is in the different coordinates and apertures. This is a complete refinement relative to these marked observations, not physical or global epistemic completeness.

## CA-06 — Chronological Gamma and Talisman retain the full carry

On each actual chronological prefix i store V_i,n_i,L_i,L1_i,C_i,F0_i=C_i+H_i-P_i and every coefficient of the four native cyclotomic clocks g,e,g*conj(e),g*e. For the inherited nilpotent chronological shift and Gamma G_s(rho)=(1-rho S)^(-s), the constant integer rank chart commutes with coefficientwise Gamma:

    G_s(V)=-3 G_s(L)+2 G_s(L1),
    G_s(n)=5 G_s(L)-3 G_s(L1).

All lanes are individually inverted by G_-s; decode after inversion, never from rounded/filtered residues. Also use GT's actual moving gauge B_i=diag(e_i,g_i) times the full upper-triangular prefix matrix, and its implemented covariant Gamma B G_s B^-1; invert through the same marked gauge. It retains the full shear C_i. FR's distinct block-index Gamma is replayed independently with its nonzero carry forcing; the original time step and the substitution index are not interchangeable.

For Talisman use a genuine inherited source row with conductor divisible by 3^4. Up to n=4 use native_word aperture GT.native_port, with exact V,n and bounds. For longer words use the declared fixed ternary modulus 81 and explicit adequate binary depth from the signed carry bound, exactly as FR does. Check the full carry and a separate signed root-defect reconstruction, including substituted words. The inherited seam test distinguishes the true 1,1,1 history from the fake 1,9,1 history: identical final mark, both root-stabilizing, same final seam zero, but fake prefix currents (0,32,0) rather than (0,0,0). The modular and endpoint projections cannot license the spoof. This is a tested source-faithful comparator, not a proof that a fixed depth independently emits arbitrary unknown carry; acquisition of native sources is not free. The payload is a separate exact lane.

## CA-07 — Circle oscillator determinant and the restricted neutrality theorem

The inherited UC-04 circle Hamiltonian on mean-zero periodic functions is Hhat=-1/2 d²/dx² with eigenvalues 2 pi² h², h nonzero integer; its inverse trace is 1/6. Choose its positive-frequency rail. The dimensionless positive frequency operator Nhat=sqrt(Hhat)/(sqrt(2)*pi) has spectrum h=1,2,... . Under ordinary symmetric bosonic Fock quantization of that **declared** rail, a single copy has oscillator trace product (1-q_tau^h)^(-1), where q_tau=exp(2 pi i tau), |q_tau|<1 (not the PP payload).

For regulator t>0,

    sum_{h>=1} h exp(-t h)=1/(exp(t)+exp(-t)-2)
                        =1/t² - 1/12 + O(t²).

The finite Laurent term is -1/12 (expand the denominator t²+t⁴/12+O(t⁶)). Thus half per harmonic oscillator gives E_vac=-1/24 = (1/2) zeta(-1) = -(1/4) Tr'(Hhat^-1) with this frequency/regularization convention. The latter equality uses the classical zeta values, not equality of unregularized traces. The single-copy chiral Fock trace including the regularized shift is eta(tau)^(-1); d copies give eta(tau)^(-d) and vacuum -d/24. Exact occupation-number DP and independent logarithmic-derivative recurrence verify coefficients a_n(d):

    n a_n = d sum_{k=1}^n sigma_1(k) a_(n-k), a_0=1.

This is a precise spectral reconstruction of the familiar oscillator determinant from the native frequency spectrum. It does not produce a stress tensor, worldsheet metric, vertex algebra, BRST charge, or spacetime dynamics.

**Restricted rank selection.** Suppose (i) each chiral oscillator copy contributes exactly the inverse eta character, (ii) the scalar character alone is required to be neutral under every encoded legal word, and (iii) no compensating character or antichiral sector is present. Since w=(1) has exponent -5 relatively prime to 24, neutrality is equivalent to d=0 mod24. Conversely 24 kills every eta character. The least positive such d is 24. Independently, demanding the chosen oscillator vacuum shift equal -1 also selects d=24. The latter normalization is an imposed physical comparison, not a prediction from the arithmetic.

At d=24, eta^24=Delta of modular weight 12 and eta^-24=1/Delta of weight -12; trivial character is NOT modular weight zero. In a nonchiral product, opposite character phases cancel for any d, so character neutrality cannot generally derive the physical dimension. Familiar critical bosonic D=26 follows in the *separate* standard matter/ghost model with c_matter=D, c_ghost=-26; light-cone removes two coordinates, yielding 24 transverse oscillators. It is not a derivation of the native worldsheet ghost algebra. The bc ghost formula -2(6 lambda²-6 lambda+1) at lambda=2 yields -2*13. This 13, the GT Fibonacci coefficient 13, and the FR floor 13 are separately derived. Their equality is not an established mechanistic equivalence.

Pairing 26 real coordinates into 13 complex coordinates is algebraic only. A Lorentzian signature with one negative direction has no metric-orthogonal complex structure J: for timelike v, g(Jv,Jv)=g(v,v)<0, and g(v,Jv)=0 by J²=-I and orthogonality, producing two independent negative directions. So a positive-Hermitian or pseudo-Hermitian complex interpretation cannot simply preserve that original target metric. Euclideanized or doubled auxiliary spaces need their own specified structure.

## CA-08 — A level-matching *and* source-matching toy carrier; obstruction and next lamp

The standard closed-string pair has a level-matching constraint L0-Lbar0=0 (for the noncompact free oscillator sector with matching other data). Native CUCC instead requires a common marked event, not two independent Fock configurations. To test the difference, attach d oscillator copies to each of the two reports of every event in a finite realized sheet E. Take the two Hilbert spaces to have a retained orthogonal event label as well as their Fock occupations. In their tensor product an auxiliary physical-looking subspace has both same world label and same oscillator level. Its degree-n dimension is |E| a_n(d)^2. Keeping only same level has dimension |E|² a_n(d)^2, including |E|(|E|-1) a_n(d)^2 cross-world states. With the equal-rank equal-lift carry collision (8,16),(16,8), the n=0 sector already differs (2 vs 4). Equality of spectral levels or characters cannot enforce CUCC's native common source.

The projector to the common-source diagonal commutes with the auxiliary level difference since both are diagonal on independent retained labels. This gives one elementary consistent marked Fock lift, not an equivalence of dynamics and not a claim that physical closed strings contain the PP marks. If marks are retained the arithmetic and oscillator observations can coexist; if dropped, exact tests refute faithfulness.

Likewise rank-phase neutrality cannot enforce an arithmetic descent inequality: choose n a multiple of 24, all-a=1 versus all-a=2. Both character exponents vanish, and all prefixes are legal for appropriate (distinct) source cylinders, but 13n-8V=5n versus -3n. This produces arbitrarily large positive and negative debt in the same neutral character class. No argument using that character alone closes Collatz.

**Next discriminator.** We need a source-derived worldsheet stress tensor or actual graded operator algebra (with domains, commutators, adjoints and a central extension) on the native marked carrier. It must reproduce the Virasoro algebra, specify the physical inner product/BRST or an alternative gauge consistency condition, and supply a nontrivial intertwiner between the *actual* native SUCC/FUCC chronology and chiral evolution. The affine trace obstruction requires this to be more than Möbius conjugacy. It must separate the explicit equal-lift equal-rank alias, recover canonical word/order, rule out spoofed seam histories, and survive independent source replays; the phase and oscillator determinant by themselves are insufficient. No dimension, physical string equivalence, M-theory dynamics, Collatz, pi normality or RH theorem has been closed.

## Sources (classical versus native)

* Native pinned sources and exact executable blob receipt: SOURCE_BLOBS.txt; controlling docs/CUCC.md, GANDALF SUCC_FUCC_ROTATION.md, CONIUNCTIONIS CORE.md and the FR, GT readmes/implementations at the declared parent.
* D. Tong, *Lectures on String Theory*, University of Cambridge, chapters 2, 4–6, https://www.damtp.cam.ac.uk/user/dt281/string.html — standard bosonic quantization, eta modular transformations, bc ghosts, normal ordering and one-loop determinant.
* D. Savitt, discussion of Dedekind eta multipliers, https://math.jhu.edu/~savitt/papers/pdfs/newman.pdf, §2 — eta S/T transformations and square-root sign cocycle.
* Standard modular group presentation PSL2(Z)=C2*C3, e.g. J.-P. Serre, *A Course in Arithmetic*, chapter VII, §1. The metaplectic normal form and character used here are derived above from it, not imported code.

No priority claim for classical eta, oscillator, modular presentation, CRT, Fibonacci or Hilbert-space facts. The contribution is the exact ordered substitution, integral two-longitude chart, marked native reconciliation with the actual source and its explicit failure controls.
