# Authentic current records make the two rails conditionally anticorrelated

## Provenance and status

New derivation using the exact bounded current and local decoder of #822,
commit `b176eb20da6843a4adcc360862988fed712c1a60` (`principia_transversalis/GLUING.md`, G-1/G-4), and the old-prime
bank and Bourgain–Chang input stated in #820, commit
`3e936ce6e62020e7f18807d886cbf4ac4a0def4a`
(`principia_interferentiae/ARITHMETIC.md`, AR-1;
`CHARTS.md`, CH-1). This file gives the stride-two exponential-sum argument and
all parameter inequalities explicitly. The classical input is Bourgain and Chang, *Exponential sum estimates over subgroups and almost subgroups of Z_q^*, where q is composite with few prime factors*, Theorem 4.1 (page 38), with equation (3.39) (page 37): https://math.ucr.edu/~mcc/paper/122%20NewExp.pdf . It does not assume pi normality,
independent prime phases, or a random original seed. It is a paper theorem
relative to the declared classical exponential-sum input; finite experimental
validation of the asymptotic exponent is not claimed.

The new point is conditioning on **the actual bounded-current records that
reconstruct the delayed output**. Accurate reconstruction does not make the
primary and complementary rails conditionally independent. In almost every
admissible prime chart it makes their dependence essentially maximal.

All logarithms are natural; e(x)=exp(2pi i x). Probabilities below mean uniform
sampling of a finite set of actual source clocks.

## RC-1. Source, actual record, and selected charts

Use b=16, beta=15pi/16 and the original zero-seed recurrence from #822. For a
large integer K put B=2K, N=4K+1. Sample k=K,...,2K-1 and let

    n=2k+1,  t=N-n=2(2K-k),  Y(k)={16^(2k+1) beta}.

Thus t runs through 2K,2K-2,...,2. Write R_N=A/q, Q=Q3 Q5 for its complete
3- and 5-primary divisor. Take the old-prime bank P from #820 AR-1 at shell
B=2K, with one fixed 0<gamma<1/2. Its primes p>2K are old, depth one in q,
have ord_p(16)>=(2K)^gamma, and number (10+o(1))K/log K.

For each p let H_p=Qp, E_p=q/H_p,

    c_p^*= [A E_p^(-1)]_(H_p),
    z_p = floor(R_N-c_p^*/H_p),
    w_p = [z_p+c_p^* H_p^(-1)]_(16^(2K)).

Define the actual primary and binary complement

    X_p(k)=[c_p^* 16^(-t)]_(H_p)/H_p,
    F_p(k)=[w_p]_(16^t)/16^t.

These satisfy exactly the CRT decomposition in CH-1, and

    ||X_p(k)+F_p(k)-Y(k)||_T <= (1+tau_N)16^(-t).

The source-specific current of #822 is D_j=z_(2j+3)-256z_(2j+1), where these
z's use the original Q3 Q5 split at their own clocks. Its alphabet is contained
in {-1,0,...,517}, of size 519. This is distinct from the chart-dependent z_p.
For a common record length L put

    T(k)=(D_k,...,D_(k+L-1)),
    s(T)=sum_(r=0)^(L-1) D_(k+r)/256^(r+1).

The record has at most 519^L values and is independent of the choice of p.
The exact local decoder proves

    ||Y(k)-s(T(k))||_T <= C0 256^(-L),   C0=2+tau_3.

These records require actual source data through clock 2k+2L+1, a lead of 2L
source steps beyond the displayed output. No predictor from inaccessible data
is asserted. At the largest sampled k the leader clock is 4K+2L-1. The finite
record can depend on the full selected source; the proof below pays its full
alphabet dimension.

At an integer digit resolution M>=2 define U_p=floor(MX_p), V_p=floor(MF_p).
For a real y let Round_M(y) be stochastic rounding modulo M: floor(My) plus a
Bernoulli bit with mean {My}. This is only a comparison-law definition.

## RC-2. Precise theorem and feasible aperture

Fix any 0<epsilon<1. There exists c>0 depending only on the inherited old-prime
bank and its classical exponential-sum input. Choose

    0<a<min(epsilon/4,c/4),
    L=floor(a log K/log 519),  r=2a,  R=floor(K^r),
    sigma=a log 256/log 519,  lambda=sigma/4.

For all sufficiently large K, except at most ceil(K^epsilon) primes p in P,
SIMULTANEOUSLY for every integer 2<=M<=K^lambda, the following joint-law bound
holds:

    TV( Law(T,U_p,V_p),
        Law(T,U_*, Round_M(s(T))-1-U_* mod M) ) <= delta_K,

where U_* is uniform modulo M independently of the actual T, and the rounding
coin is independent of U_* conditional on T. Here delta_K=O(K^(-xi)) for some
xi>0. The same exceptional set works for all displayed M. It may depend on K
and L, and no distinguished prime is individually certified good.

More explicitly, the proof gives

    delta_K <= C [sqrt(R Gamma_K)+sqrt(M/R)
                  +M C0 256^(-L)+(log K)/K],
    Gamma_K=K^(a-epsilon)+K^(a/2-c).

The strict inequalities needed are

    a+r<epsilon,  a/2+r<c,  lambda<r,  lambda<sigma.

The chosen parameters satisfy all of them. Floor effects only change constants.
The exponent is not advertised as effective at any specific finite K.

## RC-3. Stride-two prime estimate, with the source phase retained

For an integer 0<|m|<R and distinct primes p,q in the bank, the old Q-primary
part cancels in X_p-X_q. Their empirical correlation is an exponential sum of

    e(256^k xi/(pq)),

where xi is a unit modulo pq. Indeed n=2k+1 gives 16^n=16*256^k; the terminal
inverse powers, the factor 16, the harmonic m and the actual local charges are
all units modulo p and q, since R<2K<p,q. This is the literal selected numerator;
it is not averaged or randomized.

Put H=floor(K^(gamma/4)) and X={256^i mod pq:1<=i<=H}. The identity

    ord_p(256)=ord_p(16)/gcd(ord_p(16),2)

shows that every prime projection of X is injective, because its order is at
least (2K)^gamma/2>H eventually. Thus |X|=H. With m0=pq in [(2K)^2,(16K)^2],
we have H>=m0^(gamma/16) for all sufficiently large K. All residue fibers have
size at most one. For example rho=gamma/1600 is positive, smaller than the
required dimension/25, and 1<m0^(-rho)|X| eventually.

Apply the SAME Bourgain–Chang Theorem 4.1 input used in #820 AR-1: for a fixed
number A of factors and eta>0, depending only on this dimension and rho,

    | E_(i_1,...,i_A in [1,H])
          e(xi 256^k 256^(i_1+...+i_A)/m0) | <= m0^(-eta).

The test coefficient xi*256^k is always a unit. Average this inequality over
k=K,...,2K-1. Translating a K-clock mean by i_1+...+i_A changes it by at most
2AH/K. Therefore

    | E_k e(m(X_p-X_q)) | <= m0^(-eta)+2AH/K <= C K^(-c)

for some fixed c>0, uniformly over p,q,m. This explicitly pays the base change,
the stride, the short power-set size, each prime fiber and the endpoint loss.
No general claim about arbitrary subsequences is being made.

## RC-4. Actual-record projection and the conditional chart law

Take any J=ceil(K^epsilon) distinct bank primes. For fixed m, put
f_p=e(mX_p) in the K-point empirical Hilbert space. Its Gram matrix has diagonal
one and off-diagonal entries bounded by zeta_K=C K^(-c). Projection Pi_T onto
functions of the actual record has rank at most Q_L=519^L<=K^a. The sum of the
largest Q_L Gram eigenvalues is at most Q_L+sqrt(Q_L)J zeta_K: subtract the
identity and use the Frobenius bound J zeta_K with Cauchy–Schwarz on the selected
eigenvalues. If Q_L exceeds J the weaker trace bound is sufficient; our aperture
eventually has Q_L<J. Hence

    (1/J)sum_p ||E(f_p|T)||_2^2 <= Q_L/J+sqrt(Q_L)zeta_K <= C Gamma_K.

This is valid even though T was computed from the entire authentic current and
can encode the target output. Its cost is the actual rank, not an assumption of
independence.

Add independent Fejer noise Z_R to X_p, with density
R^(-1)|sum_(j=0)^(R-1)e(jz)|^2. Its Fourier support is |m|<R. Conditional Parseval
and Cauchy–Schwarz give

    (1/J)sum_p TV(Law(T,X_p+Z_R),Law(T,Haar))
       <= C sqrt(R Gamma_K).

Rank all bank primes by this smoothed conditional TV and apply the inequality
to the worst J. Every prime outside this set has TV bounded by the same right
side. This exceptional set depends only on K,L,R, so it is valid for all M
considered below.

For a good p, couple (T,X_p+Z_R) to (T,X_*) with X_* conditionally Haar and the
same T, with failure probability at most that TV. The comparison output
s(T) is deterministic given T. Thus X_* and s(T)-X_* are both conditionally
Haar, and can be used together without assuming independence between them.

Drop the actual clocks with t<t0=ceil(r log_16 K)+2. Their total mass is
O((log K)/K); on every other clock the CRT tail is at most C K^(-r).
The current decoder error is at most C0*256^(-L), uniformly. If additionally
||Z_R||_T<=q0, then X_p is within q0 of X_* and F_p is within
q0+C0*256^(-L)+C K^(-r) of s(T)-X_*. Each reference variable is uniform given
T, so crossing any M-bin boundary costs at most the respective 2M times these
distances. The Fejer tail obeys P(||Z_R||>q0)<=C/(R q0). Choose
q0=(MR)^(-1/2). A union bound proves

    pair TV <= C[sqrt(R Gamma_K)+sqrt(M/R)
                 +M C0 256^(-L)+M K^(-r)+(log K)/K].

The M K^(-r) term is absorbed by sqrt(M/R) on the paid aperture. No conditional
independence of X_p and the actual output was assumed; the deterministic current
decoder is exactly what lets us preserve T in the comparison.

Finally write MX_*=U_*+v and Ms(T)=j+u. The bin of s(T)-X_* is
j-1-U_*+1_(v<=u) modulo M. The fractional v is uniform independently of U_* and
T, proving RC-2 including the unit carry and sign. Equality v=u has probability
zero even when u=0.

## RC-5. Conditional rail dependence is almost maximal, without normality

Because s(T) is deterministic, Round_M(s(T)) has at most two possible values in
each T cell. In the comparison law both rails are uniform conditional on T,
and

    I(U_*; Round_M(s(T))-1-U_* |T)
       =log M-H(Round_M(s(T))|T) >= log M-log 2.

The actual and comparison laws have the SAME T marginal. A maximal coupling
inside each T cell, the error-bit entropy bound, and concavity of binary entropy
therefore give conditional entropy continuity WITHOUT a log |T| penalty.
For each marginal the error is at most delta_K log M+h_2(delta_K); for the joint
alphabet it is at most 2delta_K log M+h_2(delta_K). Consequently

    I(U_p;V_p|T) >= log M-log 2
                     -4delta_K log M-3h_2(delta_K).

Also

    I(U_p;T), I(V_p;T) <= delta_K log M+h_2(delta_K).

The full information balance is sharper than the lower bound. Write
S_*=Round_M(s(T)) for the comparison rounded output. The same conditional and
unconditional entropy continuity arguments give

    I(U_p;V_p)=log M-H(S_*)+O(delta_K log M+h_2(delta_K)),
    I(U_p;V_p|T)=log M-H(S_*|T)+O(delta_K log M+h_2(delta_K)).

Subtracting yields

    I(U_p;V_p|T)-I(U_p;V_p)
      =I(T;S_*)+O(delta_K log M+h_2(delta_K)).

Equivalently, the exact general identity
I(U;V|T)-I(U;V)=I(T;U,V)-I(T;U)-I(T;V), together with the marginal bounds,
shows that the additional conditional dependence is the source information
available only from the paired rails, up to the stated error. This quantifies
what the observer's record has reconstructed; it does not turn that information
into an unconditional digit-frequency defect.

These are unconditional source-specific asymptotic estimates on the authentic
records, in almost all paid prime charts. The actual record reveals almost no
information about either rail separately, while the pair must share essentially
log M nats once that output record is disclosed.

The result holds whether or not pi is normal. Under normality the unconditional
rail mutual information at every fixed M tends to zero by #820 CH-2; there is no
contradiction. Conditioning on an accurate common output record creates the
constraint that one rail must compensate the other. Cancellation needed for
normality concerns how the decoded sum varies ACROSS actual record values.
It cannot be proved by demanding that this conditional dependence vanish.

The same comparison gives a signed conditional character statement, in averaged
conditional L1 error at most 2delta_K:

    E[e((uU_p+vV_p)/M)|T]
      ≈ 1_(u=v mod M) e(-v/M) E[e(v Round_M(s(T))/M)|T].

Every off-diagonal character is suppressed; the diagonal carries the already
reconstructed output phase. No physical quantum decoherence or random source
model is asserted.

## Crucible and next obligation

1. Revealing a p-specific primary label would invalidate the common-record
   Gram/rank argument. Here T uses only the original p-independent D tape.
2. A common transcript that identifies every sampled k has rank K and lies
   outside the declared exponent aperture. Finite small-K tables may saturate.
3. Dropping the current decoder's 2L source-step lead is an access error.
4. Independent averaging of the two rails destroys the protected diagonal and
   computes a different source law.
5. The new theorem does NOT bound the unconditional diagonal or the frequency
   of current blocks. The target remains the actual signed current-block
   average of #822, with its full source numerator retained.
