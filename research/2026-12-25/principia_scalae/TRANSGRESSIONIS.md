# PRINCIPIA TRANSGRESSIONIS PRIMARIAE — critical carry and return-conductor collision rigidity

2026-12-25, additive research supplement on the exact TRANSDUCTIONIS
parent `eb57a1b908c93f5c4d9c2a88137f1fede8b080ab`, draft PR #1061.
No canonical promotion. **Base-16 normality of π remains OPEN.**

## 0. Contract, provenance and notation

Use the actual zero-origin recurrence of TA-01 and PP-01:
α=π/16, U_0=0,

    U_n=16U_{n-1}+r(n),
    r(n)=Σ_{(b,c)∈{(7,4),(4,-2),(3,-1),(2,-1)}} c/(8n-b),
    T_n=16^n α-U_n,  0<T_n≤(8n+1)^(-2).

Let A_n=floor(16^n α), F_n=floor(U_n), x_n={16^n α},
ε_n=A_n-F_n∈{0,1} (also n=0 with ε_0=0).
TA-05B gives O(N/log(2+N)) transitions of ε, NOT a bound
on its active prevalence. All integer, rational, and analytic
objects below refer to this common history unless a countercontrol
is explicitly identified. A finite modular representation is a
compatible quotient of the history, not a substitute for it.

Steelman: cross the primary precision wall using a lawful quotient
that preserves the floor and the chronological word. Exploit fixed
return lags, but select the *whole* return conductor rather than
requiring a ternary modulus large enough to decode a word.
Crucible: low-order CRT mixing, uniform marginal prime charges,
and dense persistent floor errors do not give normality.
The new result is an exact reduction to a joint collision-energy
estimate, with rigorous transfer of the unknown carry. It does
not supply that estimate for the actual source.

## TG-01. Exact all-primary critical-depth transducer [PROVED LOCAL]

Use the monotone unreduced historical denominator

    L_0=1,
    L_n=lcm(L_{n-1},8n-7,8n-4,8n-3,8n-2).

Then L_n U_n is integral, even if signed cancellations lower the
reduced denominator. For every positive integer observation
modulus M keep the unique integer representative

    S_n(M)=L_n U_n mod (M L_n), 0≤S_n(M)<M L_n.
    S_0(M)=0.

With λ_n=L_n/L_{n-1}, its exact recurrence is

    S_n(M)=[16λ_n S_{n-1}(M)+L_n r(n)]_(M L_n).       (TG-1)

The omitted multiple of M L_{n-1} becomes a multiple of M L_n
upon multiplication by λ_n; induction proves this from the
zero origin. No analytic digit input or massive integer prefix
is required. The state splits by Euclidean division:

    S_n(M)=L_n f_n(M)+R_n,
    f_n(M)=F_n mod M,  R_n=L_n{U_n}, 0≤R_n<L_n.      (TG-2)

Indeed subtracting an integral multiple of M from U_n preserves
its fractional part and reduces its integer part modulo M.
The exact fractional remainder R_n is independent of M.
Recover the selected floor as A_n mod M=(f_n(M)+ε_n) mod M,
where ε is selected by the native analytic tail. The critic can
reconstruct U_n mod M (as a real rational class) exactly.

CRT factorization of M L_n exposes each p-primary state at
precision v_p(L_n)+v_p(M); its update is the reduction of
(TG-1) to this depth. The complementary prime states are still
present, even when p does not divide M. For M=3^m and shell
J_a of TA-03, v_3(L_n)=a, giving exactly depth a+m. In this
component S_n(3^m)=L_n U_n mod 3^{a+m}; divide by the unit
L_n/3^a to recover TA's 3^a U_n at critical depth. No assertion
that the whole CRT state is efficiently factorable is needed.

For M|M', reduction S_n(M')→S_n(M) commutes with the update:
the proof is the same lifted-modulus calculation. Euclidean
division sends this map to (f mod M,R), proving coherent
chronological transport and compatible refinements. This is
a commutative system of finite state maps, not an isomorphism
between the separate p-adic completions. The unquotiented
historical journal remains the witness. The implementation
uses integers and the four signed arrivals, independently of
the Fraction recurrence used in TRANSDUCTIONIS.

## TG-02. Critical-depth complementary fiber geometry [PROVED LOCAL]

Even reaching a+m does NOT in general recover the floor from
the primary component alone. Fix a prime p, a≥0, m≥1,
L=p^a K with (K,p)=1, M=p^m, and a primary representative
0≤c<p^{a+m}. The entire finite fiber over c is

    S_t=c+p^{a+m}t, 0≤t<K,
    f_t=floor(S_t/L)=floor(c/L+M t/K).                 (TG-3)

The complementary residue modulo K parametrizes t bijectively.
For every 0≤j<M, the t giving f_t=j lie in an interval of
length K/M. The interval is
[jK/M-c/p^{a+m},(j+1)K/M-c/p^{a+m}); intersect with integers. For j=0 the left
endpoint exceeds -1 and for j=M-1 the right endpoint is in
(K-1,K], so no integer is lost from t∈[0,K). Consequently
the number of lifts above each floor address is either
floor(K/M) or ceil(K/M). If t were uniform on the fiber,
the floor-address law would have TV distance at most M/(2K)
from uniform. More generally TV costs at most the deviation
of the complementary lift from uniform plus M/(2K).

This is a finite conditional counting statement, NOT a law of
the actual chronological lifts, which have changing L and a
selected t. It identifies the complementary carrier that a
critical primary observation still needs. E.g. L=3·7, M=3,
c=0 yields the sequence of floor addresses 0,0,0,1,1,2,2
for t=0,...,6. These are static alternative quotient states,
not alternate authentic BBP histories. Together with TA-05
this shows both the shallow precision gap and the residual
complementary gap after crossing the primary precision.
The authentic transducer TG-01 resolves both by retaining
the entire finite CRT state.

## TG-03. Full return conductors and chronological carry cancellation [PROVED LOCAL]

For length d≥1 set B=16^d and let M≥2 divide B-1. Define

    W_{n,d}=A_{n+d}-B A_n ∈ {0,...,B-1},
    W^U_{n,d}=F_{n+d}-B F_n,
    V_{n,d}(M)=[W^U_{n,d}]_M=[f_{n+d}(M)-f_n(M)]_M,
    Y_{n,d}(M)=[W_{n,d}]_M.

Here [·]_M means the representative in [0,M). The first
is a legal completed radix word; the second need not be.
Exact transport, not a statistical independence assumption:

    W_{n,d}-W^U_{n,d}=ε_{n+d}-B ε_n,
    Y_{n,d}(M)=[V_{n,d}(M)+ε_{n+d}-ε_n]_M.          (TG-4)

Thus the missing correction on the return conductor is a
*nearest-neighbor cyclic carry*, in {-1,0,1}, even when the
floor-correction bit is persistently active. Double counting
the transition set of TA-05B gives, for n=0,...,N-1,

    # {Y≠V} ≤ min(N, O(d(N+d)/log(2+N+d))).          (TG-5)

In particular for fixed d and even for d=o(log N), the two
empirical laws have vanishing TV discrepancy. The oriented
signed edge corrections telescope exactly:

    |Σ_{0≤n<N}(ε_{n+d}-ε_n)|≤min(d,N).                (TG-6)

Moreover for ANY d,N,h∈Z (d,N≥1) and return conductor,

    |mean e(hY/M)-mean e(hV/M)|
        ≤ |e(h/M)-1| · (# {ε_{n+d}≠ε_n}/N)
        ≤ 2π min_{j∈Z}|h/M-j|.                      (TG-7)

Here e(t)=exp(2πit); the last bound is unconditional with
or without sparsity. For the full return M=B-1, at a fixed
harmonic this is exponentially small in d. It is transfer
of a floor-word observable, NOT a bound on either absolute
mean. A persistent bit changes nonreturn residues by
1-B; a nonreturn modulus generally cannot erase it.

Unlike the single ternary return of TA-05B, M=B-1 is
exponentially large: reduction of W modulo M identifies
only the two extreme words W=0 and W=B-1. Every other
word decodes uniquely. More generally if M=(B-1)/b with
integer b≥1, each residue has b or b+1 canonical words.
We retain the fiber label as unknown carry; its cardinality
is explicit. The completed pushforward under a uniform
B-word law has b+1 lifts at residue 0 and b elsewhere.
All signs and the tail bit are retained by (TG-4).

## TG-04. Collision-entropy transfer without sparsity or small lag [PROVED LOCAL]

Count all starts n=0,...,N-1. Write C(X)=Σ_j P(X=j)^2
for the empirical collision probability (two independent
uniform starts with replacement), and H(X) for Shannon
entropy in nats. For the variables V,Y,W of TG-03,

    C(W)≤C(Y)≤3 C(V),
    C(V)≤3 C(Y)≤3(b+1) C(W),                          (TG-8)
    |H(Y)-H(V)|≤log 3,
    H(Y)≤H(W)≤H(Y)+log(b+1).

Proof: a collision of W implies a collision of its residue.
A deterministic map with fibers at most b+1 increases collision
probability by at most b+1 by Cauchy-Schwarz. For the V↔Y
coupling supported on cyclic shifts {-1,0,1}, write joint
probabilities p_{ij}. Each j has at most three i with
p_{ij}>0, so Σ_j(Σ_i p_{ij})²≤3Σ_ij p_{ij}²≤3Σ_i P(V=i)².
The reverse argument also holds (if M=2, using three is safe).
Conditional entropies are at most the log of the number of
possible values; the chain rule proves the entropy inequalities.
No stationarity, independence across starts, or upper bound on
the prevalence of ε=1 is assumed. Unlike TG-5 this is useful
even at large d. It includes the locked active-bit seed.
In particular

    H(W)≥-log C(V)-log 3.                             (TG-9)

Use H(V)≥-log C(V) by Jensen and H(W)≥H(Y).
This constant loss, independent of d and N, is an exact
information-theoretic treatment of the unresolved floor carry.
No implication of small *absolute* collision probability follows.

## TG-05. From return collisions to actual normality [PROVED LOCAL, EQUIVALENT GATE]

Let p_{N,ℓ} be the true empirical ℓ-word law at N consecutive
starts, ℓ fixed. For d≥ℓ write s=floor(d/ℓ), r=d-sℓ.
Every d-word consists of s consecutive ℓ-words and a tail
of r digits. Subadditivity of entropy gives

    H(W_d)≤Σ_{j=0}^{s-1} H(p_{N,ℓ}^{(jℓ)})+r log16.

Here superscript denotes shifting the N starts by jℓ.
Their TV distance from p_{N,ℓ} is at most min(1,jℓ/N).
For d/N≤1/2, let Eℓ(δ)=h_2(δ)+δ log(16^ℓ),
h_2 binary entropy, continuous at zero. By coupling two
finite distributions and coding the disagreement flag,
|H(p)-H(q)|≤Eℓ(δ) for TV≤δ≤1/2. Thus

    ℓ log16-H(p_{N,ℓ})
      ≤ (d log16 - H(W_d))/s + Eℓ(d/N)
      ≤ (log(B C(V))+log3)/s + Eℓ(d/N).              (TG-10)

Entropy deficit is nonnegative and vanishes only at the
uniform law on the finite ℓ-word alphabet (strict concavity).
For fixed ℓ, deficit tending to zero implies convergence to
uniform by compactness.

**Theorem.** Take any unbounded sequence of word lengths d_j
and return conductors M_j≥2 dividing 16^{d_j}-1 such that
log((16^{d_j}-1)/M_j)=o(d_j). If, along this sequence,

    lim_{j→∞} (1/d_j) limsup_{N→∞} log(M_j C(V_{N,d_j}(M_j)))=0,  (TG-11)

then α (hence π) is normal in base16. It suffices to take a
subsequence on which the nonnegative expression tends to zero.
Indeed log(B/M_j)=o(d_j), let N→∞ in TG-10 at fixed d_j,
then j→∞. For every fixed ℓ the deficit limsup is zero.
Conversely if α is normal, for every fixed d,M the true word
law converges to uniform and TG-5 makes the raw residue law
converge to the same pushforward. Its collision probability is

    ((M-1)b²+(b+1)²)/B² = (M b²+2b+1)/B².

In particular M C→1 along d→∞ with M=(B-1)/b tending to
infinity, and in fact M C=1+(M-1)/B². TG-11 follows.
The equivalence is a new collision formulation of the target,
not a proof that the literal V satisfies it.

Alternative diagonal route: if d(N)→∞, d(N)=o(N), and
log(B C(V_{N,d(N)}(M(N))))=o(d(N)) on all sufficiently
large N, then TG-10 directly proves normality. The necessary
sample-size constraint C(V)≥1/N follows from the diagonal
pairs (so d≫log N cannot meet the gate in this form).
The two-limit formulation avoids this finite-sample issue.
A good fit on one subsequence of N is not a full normality
certificate. Conversely a normal orbit admits sufficiently
slow increasing d(N) by diagonal selection of the fixed-d
limits; no effective schedule inferred.

It is enough to prove *subexponential collision excess*, not
that each long word is exactly uniform. This permits much more collision excess
than requiring M C(V)→1, or uniform relative pointwise
word probabilities. It is not generally comparable to merely
TV→0 at a growing word length: the collision gate can tolerate
large TV, while TV→0 can conceal rare heavy cells.
At fixed d, the collision gate alone does not imply normality.
The result uses classical entropy inequalities plus the exact
native carry transfer; no priority claim.

## TG-06. Prime return conductors and native cross-primary collision budget [PROVED LOCAL]

For M=16^d-1, LTE gives for odd p∣M, with t_p=ord_p(16),

    v_p(M)=v_p(16^{t_p}-1)+v_p(d/t_p)
          =v_p(16^{t_p}-1)+v_p(d).

Here t_p∣p-1, t_p∣d and p∤t_p. Thus for each fixed finite
prime bank its contribution to log M is O(log d) (indeed
≤constant+log d). More generally primes p≤P contribute
at most log16·Σ_{p≤P}(p-1)+log d≤O(P²+log d).
In particular the 3-primary component has valuation
1+v_3(d); it carries only O(log d) nats. A bank capped at
P=o(√d) cannot carry a full rate d log16 even if all of
its charge coordinates are uniformly distributed.

**Prime-lag simplification.** Take d a prime ≥7. Then

    M=15 K_d, K_d=1+16+...+16^{d-1}, gcd(15,K_d)=1.

For p=3 or 5 the sum is d mod p, nonzero. If p|K_d,
16 has order dividing d but not 1 modulo p; p≠2 and
the order is d. Hence p≡1 mod 2d and p≥2d+1. Moreover
log K_d=d log16-O(1). The TG-11 criterion can therefore
be imposed solely on K_d along prime lengths. Each residue
lifts to at most 16 actual words (TG-04); all return
primes retained by K_d are larger than 2d. This is a
precise breadth shift, not a claim of randomness at new primes.

Factor any return bank into pairwise coprime prime powers
M=q_1...q_J, in any declared order. Filter **pairs of starts**
by equality of raw word residues in the first j components.
Let M_j=∏_{i≤j}q_i, M_0=1, and

    C_j=N^-2 #{(n,n'): V_{n,d}(M_j)=V_{n',d}(M_j)},
    C_0=1,  C_J=C(V).

Compatibility of TG-01 makes these genuine common-history
events, not independent products. With counts n_r in a
parent cell mod M_{j-1} and n_{r,b} in its q_j children,

    q_j C_j-C_{j-1}
      = (q_j/N²) Σ_{r,b}(n_{r,b}-n_r/q_j)² ≥0.       (TG-12)

The equality follows by expansion, and includes the diagonal.
Hence the ordered conditional excess η_j=q_j C_j/C_{j-1}-1≥0
satisfies

    log(M C(V))=Σ_{j=1}^J log(1+η_j).                 (TG-13)

This is the exact cross-primary criterion: along the
prime-lag K_d bank, total logarithmic conditional collision
excess o(d) in the TG-11 limits suffices for π normality;
for normality it is necessary along that ladder.
Neither marginal equidistribution nor independent treatment
of the primes controls this budget. It depends on order
componentwise but telescopes to an order-independent total.
Sufficient (stronger) is Σ_j η_j=o(d). The complement
information of TG-02 is retained by conditioning on the full
common previous collision event, not by assigning synthetic
independent charges.

Equivalent Fourier form by finite character orthogonality:

    M C(V)=Σ_{h=0}^{M-1}|mean_n e(h V_{n,d}(M)/M)|².

This positive energy is 1 plus the nonzero-character energy.
It is *return-word* energy, not the previous one-point real
Weyl energy, nor a physical gauge field. TG-13 supplies a
prime-by-prime, nonnegative decomposition of its logarithm.
At high harmonics TG-7 alone is not a useful absolute bound.

## 7. Controls, interpretation and next lamp

- Constant-digit α*=1/15 has perfectly uniform ternary
  absolute prefix addresses (TA-06) but all W_{n,d} identical.
  Its collision probability is 1, with excess log M ~d log16.
  The new criterion rejects this control.
- A locked real seed x=0 with ε=1 everywhere does NOT defeat
  TG-4 or TG-8. It demonstrates why no bound on the active
  bit can be used. A nonreturn M instead retains 1-B as a
  persistent correction. Test both with exact synthetic states.
- Uniform single-primary marginals do not imply conditional
  uniformity: on Z/3×Z/5 take 15 equally weighted rows with
  integer table [[3,2,0,0,0],[0,1,3,1,0],[0,0,0,2,3]].
  Row sums 5, column sums 3; conditional collision excess
  at the second prime is positive. This is a finite static
  control, not an alternative rational zero-origin history.
- The native carry is the signed ternary/other primary
  residue AND the Euclidean quotient; neither is physical
  QCD. The logarithmic collision budget measures survival of
  chronological word coincidences through the prime bank.
  It is a mathematically defined nonconcentration target.
- The arithmetic estimate (TG-11)/(TG-13) remains OPEN.
  TA-04 cannot bound it at critical depth: the entire
  complementary quotient and the lagged correlation enter.
  Next discriminator: a bound on conditional pair survival
  at the large primes p≡1 mod 2d of the prime-lag return
  conductor, keeping the exact joint prefix differences.
  Reject any bound reproduced by the constant-word control;
  account for the finite diagonal and denominator-lift
  selection, and do not assume a complete orbit lap.
