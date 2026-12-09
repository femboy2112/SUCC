# PRINCIPIA REFLEXIONIS — successor wavefront, negative zeta jets, and observer birth

Date 2026-12-09. Research-only, additive. Parent #807 at ee4828601f7d38ee0f6c4253244c0d11e6bbbfa7, chosen for its primordial admission/selected origin work. Read-only siblings #808 at b035aa621c39b68854cebb95d3ddadc4c7febda5 and #805 at 7d4ba7c7328ba3f10abc4724ba2ce55d3f8f0d89. No merge, archive change, or source mutation. The actual zero-seed BBP problem remains open.

## Author's hypothesis and faithful formalization

The author proposes the primal rail 0+0+... -> 1+1+... -> 1+2+3+4+5+... as a successor wavefront; -1 is the reflected pre-observer clock, -2m refers to subsequent prime activation, and completing the infinitely backward rail is the birth of the embedded observer. In this proposal the carrier pre-exists the local observer, and the talisman gives lawful questions rather than the answers.

These are semantic hypotheses. Distinguish a finite successor clock, its regularized spectrum, the ordered LCM activation journal, the completed backward end, and a selected observer boundary. The first four can be defined and related by the following theorems; their identification with physical causal time or a material observer is not established.

Source continuity: the archived [one-step causal wavefront](../../2026-10-28/CAUSAL_WAVEFRONT_GAMMA_INFORMATION_DEFECT.md) separates temporary inaccessibility from event horizons; [prime-square wavefront](../../2026-11-20/prime_square_wavefront/WAVEFRONT_THEOREMS.md) separates ordered BBP prime-square events from their source marks and warns against equating macroscopic Haar with selected normality; [oriented rails](../principia_orientationis/RAILS.md) separates local Lorentzian rail conjugacy, source transport, and retained zero jets; [primordial admission](../principia_noetheris/ORIGIN.md) retains the hard zero seed and full prime-order interaction. The LCM journal here is a distinct native integer clock, not a replacement for BBP's lane-specific birth clock. Earlier negative-even derivative duality is credited as inherited in the author's October 6–10 research history; exact archival path for those original notes not recovered in this round. No world-literature priority claim.

Classical inputs: NIST DLMF [25.4](https://dlmf.nist.gov/25.4), [25.6](https://dlmf.nist.gov/25.6), [27.4](https://dlmf.nist.gov/27.4). These supply the functional equation, integer evaluations and Euler product; the applications and boundary distinction are proved below.

## RF-01 — The primal clock and its reflection (classical identities; declared interpretation)

At finite N, the successive discrete primitives of the zero difference law are a constant increment 1 and n=sum_(j=1)^n 1; the next primitive is T_N=N(N+1)/2. The displayed infinite strings are formal descriptions of sequences, not convergent numerical sums. The regulated natural clock and its first moment are

    G(t)=sum_(n>=1) exp(-nt)=1/(exp(t)-1), t>0,
    K(t)=-G'(t)=sum_(n>=1)n exp(-nt)=1/[4 sinh(t/2)^2].

Their meromorphic extensions satisfy G(-t)=-1-G(t) and K(-t)=K(t). Set C(t)=G(t)-1/t+1/2. This analytic germ at zero is odd; its Bernoulli series gives C^(k)(0)=(-1)^k zeta(-k) for k>=1. In particular C'(0)=1/12 and K(t)=1/t^2-1/12+O(t^2). Hence the finite part of K is zeta(-1), not the ordinary divergent sum of naturals, and zeta(-2m)=0 for m>=1 follows from the parity of C. This is an exact reflection cancellation of regularized successor jets; it does not distinguish primes by itself.

Write Lambda_c(s)=pi^(-s/2) Gamma(s/2) zeta(s), and xi(s)=s(s-1)Lambda_c(s)/2. Both are reflection-even under s -> 1-s (meromorphically for Lambda_c). The involution on functions is genuinely an operator with even and odd eigenspaces. Lambda_c(-1)=Lambda_c(2)=pi/6. The parity t -> -t, spectral involution s -> 1-s, and arithmetic rail x -> -x below are distinct maps; no causal identification is made without a transport theorem.

For the previous unit-circle H=-1/2 d^2/dx^2, on nonzero Fourier modes lambda_h=2pi^2 h^2. For every integer m>=1,

    Tr' H^(-m)=2 zeta(2m)/(2pi^2)^m
             =(-1)^m 2^m zeta(1-2m)/(2m-1)!.

This follows by substituting the functional equation at 1-2m and is an exact trace hierarchy, not an operator identification of H with the prime occupation Hamiltonian. On l2(N), L|n>=log(n)|n>, Tr exp(-s L)=zeta(s) for Re(s)>1, and unique factorization identifies the prime occupation basis. For positive integer k, zeta(s)^k counts ordered k-fold multiplicative decompositions by product. Arbitrary additive histories or chronological ordering need additional information. The trace at negative s is not a convergent positive partition function.

## RF-02 — Negative-even jets recover the ordered prime activation journal (paper proof)

Define L_N=lcm(1,...,N), L_0=L_1=1 and b_N=L_N/L_(N-1). The valuation maximum v_p(L_N)=max{k:p^k<=N} proves that b_N=p when N=p^k and b_N=1 otherwise. Prime birth is at p; further depth births occur at p^k. The chronology is the declared integer order, not a physical signal speed. The increments log b_N are von Mangoldt's function. Multiplicative combinations of activated primes generate composite labels, but composites with multiple distinct prime divisors give no new LCM increment.

For m>=1 differentiate DLMF 25.4.2 at s=-2m. Only the derivative of the sine survives, giving

    J_m = 2(-1)^m (2pi)^(2m) zeta'(-2m)/(2m)!
        = zeta(2m+1) > 1.
    D_m = log J_m
        = sum_(p,k>=1) 1/[k p^(k(2m+1))]
        = sum_(N>=2) [log b_N/log N] N^(-(2m+1)).

The p sum is over primes. The last identity follows from log b_N/log N=1/k at N=p^k, zero otherwise. These series converge absolutely. In particular the finite-clock increment of the truncated log Euler moment is exactly (log b_N/log N) N^(-(2m+1)), and its tail is bounded by N^( -2m)/(2m). The raw zero locations and raw zero values alone carry no such labels. The derivative normalization is inherited classical duality; the following explicit journal decoder and pointed operator are its application.

Let a_N=log b_N/log N and introduce the finite positive measure on [0,1/4]

    mu = sum_(N>=2) a_N N^(-3) delta_(N^(-2)).
    D_m = integral x^(m-1) dmu(x).

All D_m together uniquely determine mu, even among arbitrary finite positive measures on this compact interval: equality on polynomials extends by uniform polynomial approximation to all continuous functions, hence equality of measures. Every atom gives the original integer address N, its exponent weight a_N, and its prime-power mark. The mass at 0 is also fixed by the zeroth moment; the actual source has none.

There is an exact cyclic operator realization. Let H_birth=l2({N:a_N>0}), B|N>=N^(-2)|N>, and v_N=sqrt(a_N N^(-3)). Then D_m=<v,B^(m-1)v>. The eigenvalues are distinct, the vector has nonzero component in every eigenspace, and continuous functions of B approximate each isolated spectral projection by polynomials. Thus v is cyclic. The full moment sequence specifies this pointed operator up to unitary equivalence: map polynomials of B applied to v to the corresponding polynomials in another cyclic realization, preserve inner products by the moment identity, and extend the dense isometry. This gives an operator-level reconstruction of the prime-power clock, not a claim that B is the previous Green operator H^(-1). It uses the entire infinite family of exact jets.

### Ordered peeling and quantitative error

Suppose all event terms through a known cutoff have been subtracted from D_m. Put s=2m+1 and write the residual R_s=sum_(n>=q) a_n n^(-s), where q is its first remaining event. Then

    0 <= q^s R_s - a_q
         <= (q/(q+1))^s [1+(q+1)/(s-1)] = E(q,s).

Proof: 0<=a_n<=1 and the decreasing-function sum over n>=q+1 is at most (q+1)^(-s)+integral_(q+1)^infty x^(-s) dx. Therefore as m->infty,

    q = lim sqrt(R_s/R_(s+2)),
    a_q = lim q^s R_s.

The root ratio is at least q, strictly larger if a later event remains. It is at most q sqrt(1+E(q,s)/a_q). For fixed q it eventually lies in (q,q+1); floor recovers q, and scaling recovers a_q. Repeating finite times recovers any finite chronological prefix. This is a constructive inverse of the full reflected jet sequence, not a faster prime generator; precision and subtractive cancellation are paid. Given interval bounds [l_s,u_s], [l_(s+2),u_(s+2)], certify floor q only if q^2 u_(s+2)<l_s and (q+1)^2 l_(s+2)>u_s. The weight is enclosed by [q^s l_s-E(q,s), q^s u_s]. For an independently bounded set of exponent candidates, require that exactly one reciprocal 1/k is consistent. Otherwise return ambiguous. For genuine q, k<=log_2 q; the finite probe uses k<=8 for addresses <=128. Fixed finite precision cannot in general resolve arbitrarily late atoms; relative errors and prior subtraction uncertainty must be controlled.

The order is subtle: increasing m emphasizes the earliest remaining birth, not the next prime automatically. A single m is not a prime index. The earliest event 2 is increasingly dominant, and the next event is seen only after peeling it. A fake event at 6 and a deleted depth birth at 9 change the decoded journal. Merely permuting temporal labels while retaining spectral addresses leaves the moments unchanged; recovering chronology uses the declared N order. No conclusion about BBP's selected signed Weyl mean follows.

## RF-03 — Backward causal completion and the origin selection theorem (paper proof)

Let G_N=Z/L_N Z with reduction maps for M>=N; their inverse limit is the profinite integers G=Zhat, since every positive modulus divides some L_N. G is compact Hausdorff, with its cylinder topology. The carrier address of a signed integer j is its coherent residue family. Take the backward rail -d, d=1,2,..., and its end compactification as the closure of the pairs (1/d,[-d]) in [0,1] x G. The first coordinate is a declared compactified depth, not elapsed proper time.

**Theorem:** the entire fiber over depth coordinate zero is {0} x G. Indeed, for every a in G, choose increasing d_N>=N with d_N=-a_N mod L_N, possible by adding positive multiples of L_N. For any fixed M, all N>=M match a_M. Thus (1/d_N,[-d_N])->(0,a). Conversely every cluster lies in this product fiber. In particular -d does not converge in G (its parity alternates), and going backwards indefinitely alone does not select a unique observer birth. The same activation spectrum is compatible with different end points. Countercontrols: integer anchor 0 versus 1 and a genuinely noninteger CRT anchor (0 in Z_2, 1 in every odd Z_p).

However the rail reflection J:a->-a acts on the end fiber. Its pointwise fixed locus is exactly {0}. If 2a=0, then for each N, 2 L_N divides L_(2N) because every 2j<=2N for j<=N. A representative satisfying 2a_(2N)=0 mod L_(2N) must reduce to 0 mod L_N. Hence every component is zero. Equivalently, Zhat is torsion-free. Finite even stages have an apparent second fixed point L_N/2; it disappears under compatibility. The concrete zero subsequence d_N=L_N tends to infinity and converges to the zero address. At the end, reflection is defined on the full fiber, not a map of the finite negative rail into itself.

Thus a **declared birth boundary axiom** requiring a single, pointwise reflection-fixed completed address selects zero uniquely. More generally reflection about c, a->c-a, has a unique fixed point iff c lies in 2G. Reflection symmetry of an ensemble alone does NOT select a point: Haar measure and (delta_a+delta_-a)/2 are symmetric alternatives. Nor does spectral reflection of xi alone impose the boundary axiom. An equivariant source-preserving map from spectral data to the embedded observer's marked arithmetic completion remains to be constructed.

This is a rigorous way to instantiate the author's "observer is born at the completed backwards limit" without pretending an actual observer executes infinitely many operations. The completed end is a mathematical boundary state; identifying it with a physical observer and its talisman's original BBP seed requires an authenticated embedding and action. The same forcing and altered seeds in earlier SUCC work demonstrate why the prime journal by itself cannot certify the selected orbit. Even a profinite anchor is not by itself an authenticated real-phase state without the relevant carrier map.

## Claim ledger and next lamps

- RF-01: DISCLOSED within stated analytic regularization and spectral models, classical inputs. A negative spectral index meaning pre-observer causal time remains CONJECTURED; clock/reflection transport missing.
- RF-02: DISCLOSED paper derivation from classical zeta identities. Full exact normalized first-jet sequence determines the integer-labelled prime-depth journal and its cyclic moment operator. Finite precision decoder is conditional on certified intervals; no uniform recovery or new complexity claim. Raw trivial-zero values determining individual primes is REFUTED as the proposed pointwise readout (all zero).
- RF-03: DISCLOSED inverse-limit and pointwise fixed-locus theorem in the declared completion. Backward motion selecting a unique end without a boundary condition is REFUTED by distinct coherent subsequences. Birth as a physical phenomenon and selection of the authentic BBP state remain CONJECTURED/UNVERIFIED. No implication of RH, pi normality, or GR.
- Next discriminator: construct an authenticated map from the original selected carrier to this marked end and test its reflection equivariance and its effect on both quadratures of the selected signed current. Compare same LCM/jet data with changed homogeneous seeds; the map must distinguish them without importing the answer. An equality of traces or an invariant scalar cannot pay this source-map debt.

Validation: standalone exact integer probe and receipt in this directory. It independently obtains LCM ratios by gcd and prime-power marks by trial division; checks finite projections and coherent backward subsequences, then uses only rational outward-rounded bounds for the positive log Euler representation (not numeric differentiation of zeta) and decodes using paired moments. Synthetic mutation tapes match the authentic tape after cutoff; the same all-integer tail bound applies. No full root test/provenance/Lean or independent referee run is claimed. Initial naive CRT-search attempt timed out; final implementation uses Euclidean modular inverse. This packet is additive and remains draft pending required repository gates.
