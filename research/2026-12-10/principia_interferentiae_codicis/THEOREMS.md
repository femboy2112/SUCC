# IC-01–04 — Exact coherent evaluation and observational compression

## IC-01. Sparse exact cyclotomic zero certificate (DISCLOSED)

Let e(t)=exp(2pi i t). A coefficient is S=sum_i w_i e(theta_i), w_i rational, theta_i rational turns. Let C be any common multiple of the reduced denominators of theta_i, including C=1, and K=Q(zeta_C). Its normalized Galois trace energy is

    T(S) = (1/phi(C)) sum_(a in (Z/C)^*) |sum_i w_i e(a theta_i)|^2
         = sum_(i,j) w_i w_j R(ord(theta_i-theta_j)),
    R(q) = mu(q)/phi(q).

Here ord is reduced denominator, R(1)=1, and the trivial group convention applies at C=1. Proof: expand the squared modulus. The projection from units modulo C onto units modulo q is surjective for q|C (CRT on prime powers) with equal fibers. The mean of primitive q-th roots is mu(q)/phi(q), from inclusion-exclusion: sum_(a mod q, gcd(a,q)=1)e(a/q)=sum_(d|q)mu(d) sum_(d|a)e(a/q)=mu(q). Rational weights are Galois fixed. Each term of the embedding average is nonnegative. If S=0 in the specified embedding, S=0 as a field element and all its conjugates vanish; conversely T=0 implies in particular the specified amplitude vanishes. Thus **T(S)=0 iff S=0 exactly**, independent of common conductor refinement. T is a rational positive-definite squared norm on this field as a Q-vector space, not the selected amplitude squared. It is invariant under common root-of-unity phase rotation, and polarization gives a positive semidefinite Gram matrix for any finite family. Cross-kernel R(q)=0 whenever q has a squared prime factor, even for distinct paths sharing a charge.

Algorithm: group the sparse terms by input charge; for each pair compute the order of their phase difference with exact gcd; use a complete validated prime bank and compute R as zero if nonsquarefree or product -1/(p-1) otherwise. Sum rational pair contributions. O(s^2) pair evaluations for s paths, apart from integer/factoring costs; no polynomial of degree phi(C) need be allocated. In the implementation the prime bank uses exact trial primality checks up to a declared cap 10^6, complete-factor validation, and memoization by q. Factorization is a paid prerequisite, not hidden constant time. Reject an unaccounted denominator instead of calling it nonzero. Exact rational weights (including negative) and roots of unity only; a rational combination of roots can be expanded into these terms, arbitrary transcendental coefficients cannot. The coefficient list is not a unique polynomial normal form; equality is decided by applying T to its difference. This is elementary classical Ramanujan/cyclotomic algebra, used here as an executable compression instrument.

No near-zero threshold. A nonzero certificate does not imply a usable lower bound in one selected embedding. For example if D clears the weights' denominators and L=sum |w_i|>0, DS is a nonzero algebraic integer; its norm is a nonzero integer and every conjugate has modulus <=DL. Hence |S| >= D^-1(DL)^(-(phi(C)-1)), often catastrophically weak. Trace energy can remain large while the chosen conjugate is tiny. It is not a probability of truth or a statistical ensemble of actual sources.

## IC-02. Coherent, source-marked charge normal support (DISCLOSED)

Fix cyclic comparison register X=Z/MZ. Use Codicis CD-02's lawful affine pullback. A path has input/output reader, source passport, clock interval, conductor, phase reference and common output port, plus unique path mark. Each compiles to rational weight w_i, turn theta_i and input charge k_i, and

    A(x)=sum_i w_i e(theta_i) chi_(k_i)(x)
        =sum_(k mod M) C_k chi_k(x).
    C_k=sum_(i:k_i=k mod M) w_i e(theta_i).

The program requires shared boundary/reference/source/port and disallows duplicate path marks; the declared same port authorizes coherent addition, distinct retained path outputs do not. Header equality is a typed guard, not proof of physical erasure or cryptographic source authentication. Raw marks and canceled groups are retained as a witness; never erase the original source ledger. If paths are retained as orthogonal output channels, compute their separate amplitudes; translation-stabilizer support is union over channels, not support of an illicit scalar sum. More generally use a declared projection of output space before evaluating. Mark semantics can strengthen the required equivalence relation beyond scalar amplitude equality.

Apply IC-01 independently to each C_k. Character independence on X then proves minimal translation-equivariant quotient size

    L=M/gcd(M,{k:C_k != 0}).

Empty support gives L=1. A shift a preserves the whole amplitude function iff each surviving character is invariant under a, since Fourier coefficients are unique. With closure under all translations of the amplitude this is the exact observational quotient; without that closure a single aggregate can identify additional noncoset states (e.g. cos at x and -x). In a bank take the union of surviving supports of each admitted output. No universal claim about minimal arbitrary description, physical Hilbert dimension or source-only reachable family. Coefficients are constant in the declared input x: do not apply the theorem to unknown input-dependent weights.

## IC-03. Contextual decoding after additional interference (DISCLOSED)

Given Codicis evidence coset x=a+Lj mod M, L|M, g=M/L, j in Z/g, the restricted amplitude is

    A(a+Lj)=sum_(b mod g) D_b(a) e(bj/g),
    D_b(a)=sum_(k=b mod g) C_k e(ka/M).

Regroup exactly, including phase multipliers, and apply IC-01 again. Then A is known on the entire compatible coset iff D_b(a)=0 for every nonzero b. Its unique value is D_0(a), represented as a root sum. This is necessary and sufficient by character independence. It can decode an aggregate even if none of its component characters decodes individually. Example M=12, A=chi_1-chi_5, L=3, g=4: for a=0 both charges alias and cancel, for a=1 their coefficients differ by a nontrivial cube root. Exact refusal on the latter is required. This is stronger than demanding all surviving *global* charges divisible by g. The quotient for translations of the restricted function follows by the same gcd theorem; it need not be uniform across evidence offsets. A coherent measurement can yield a noncoset evidence set; this decoder deliberately accepts only lawful cosets, not an invented coset update for arbitrary observations.

## IC-04. Readout matters: intensity is another coherent compiler (DISCLOSED)

For the same scalar amplitude,

    I(x)=|A(x)|^2=sum_l J_l chi_l(x),
    J_l=sum_(k-k'=l) C_k conjugate(C_k').

Compute each J_l by the same exact root-sum reader (conjugate negates rational turn), then support/gcd. Intensity can forget phase information: A=chi_1 has L=M but I=1 has L=1; reference amplitude 1+chi_1 restores the fundamental charge in intensity (for M>=2). A second controlled quadrature can distinguish signs where one cosine cannot. A common unobservable global phase multiplies A but cancels from I; phase reference cannot be silently attached. If which-path output is retained, an incoherent sum of separate intensities is not |sum paths|^2. Sum, product, restriction and intensity are meaningful only for their declared reader. Kernel builds all pair terms for intensity (quadratic path expansion); no unbounded compactness claim.

**Adversarial receipts:** complete p-root polygons vanish even though no antipodal pair is necessary; deleting one vertex restores a nonzero coefficient. Exact independent oracle for small conductors constructs Phi_C by integer polynomial division and compares its remainder to zero, distinct from trace calculation. Exhaustively compare small translated functions and coset decodability with direct evaluation; mixed header/duplicate mark, unknown factors and fake prime rejected. Cancellation occurs only in the admitted common port. Future falsifier: a mismatch of the exact oracle or any unaccounted denominator invalidates a certificate, not a reason to fall back to floating precision.
