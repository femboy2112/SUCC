# CAUSALIS I — surviving-driver cancellation, growing banks, and polynomial frames

Parent #778 pinned 5f02a4eb69fbef51e788fdaea178c21b1dc80593. Inherit #767 TC-01, #777 MP-01–06 and #778 RV-04–06, RV-10. All estimates use the actual zero-seeded four-pole recurrence R_n=15U_n unless explicitly labeled as a general finite chirp lemma or changed seed. No pi-normality proof. The new unconditional result is cancellation of a GROWING extracted primary bank, including polynomial twists, not cancellation of the complementary binary winding.

## CA-01. Protected driver lemma and a finite asymmetric certificate

Let b=16, e(x)=exp(2 pi i x). On an interval I of n<=B consecutive clocks take
    f(t)=e(P(t)) prod_(p in bank) e(c_p [b^-t]_(q_p)/q_p),
where q_p is a power of odd p (including 1, interpreted as a trivial port), c_p is a unit for a nontrivial port, and P is a real polynomial of degree <=k. The bank need not be from a source for this finite lemma. Choose a driver p0 in {3,5}, q0=p0^a0. Choose k positive strides L_i and H_i>=2. Suppose
    sum_i v_p(b^L_i-1) >= log_p q_p   (all nuisance p!=p0);
    sum_i [1+v_p0(L_i)+floor(log_p0(H_i-1))] <= a0-2.
For all positive gaps d_i=j_i L_i, 1<=j_i<H_i, the first condition kills the nuisance phases by exact multiplicative differencing; for p0, LTE gives v_p0(b^d_i-1)=1+v_p0(L_i)+v_p0(j_i), so the second preserves reduced conductor >=p0^2. The polynomial's k-fold difference is constant in t, including degree exactly k. All phases are in a declared common signed basis; no generic amplitude mixing is assumed.

For q=p^a, p=3 or 5, a>=2 and unit charge, RV-05 proves a zero-mean complete chirp of period q/p and max unnormalized complete DFT magnitude sqrt(q). Fourier inversion and the geometric progression bound give the uniform incomplete interval estimate
    |sum_I chirp| <= 2 sqrt(q) (2+log q).
The generous constant handles all short intervals; full periods cancel. Therefore each nondegenerate k-cube, on its actual interval of valid starts, has signed sum of modulus <=2 sqrt(q0)(2+log q0). Apply the heterogeneous repeated shift-CS inequality of MP-03, with n consecutive clocks zero-padded to M=n+sum_i(H_i-1)L_i. Degenerate choices have mass <=sum_i 1/H_i, and support overlap <=n. There is no wrap across the padded gap, because each edge length is at most the gap length, and two supported vertices crossing that gap would have distance at least gap+1. Thus the exact finite sufficient estimate is
    |sum_I f| <= M^(1-2^-k) [n sum_i 1/H_i + 2 sqrt(q0)(2+log q0)]^(2^-k).  (CA-CERT)
Also take the trivial bound n. This is a deterministic certificate based on the actual lag conductor ledger. It can be optimized over heterogeneous gap allocations (RV-01/03); a finite budget may fail and then the trivial bound must be retained. No assumption of a selected real-complement bound is used.

For the genuine terminal N=2B+1, Q_3,Q_5 are Theta(B) by TC-01/RV-04. For fixed nonzero driver harmonics h3,h5 their reduced q3,q5 are still Theta_h(B). Under any 1<=d<B, the exact lag conductors are
    q_(p,d)=p^max(0,log_p q_p-1-v_p(d)), p=3,5.
Consequently q_(3,d) q_(5,d) >= q3*q5/(15*3^v3(d)*5^v5(d)) >= q3*q5/(15*d).
At least one lag driver has conductor >=c_h sqrt(B), UNIFORMLY in d. This protection is specific to having two actual linearly deep primary ports; a lone deep port can be lost on high-valuation lags. Every other terminal primary conductor is <=8N, since the original denominator divides the lcm of active lane addresses. Reduction by a lag or any harmonic can only decrease it.

## CA-02. Growing-bank incomplete cancellation with polynomial phase

THEOREM. Fix constants c0,C0>0, A>0, 0<kappa<1. Let 2<=m<=kappa log_2(log B), and let a bank of at most m odd primes have max p<= (log B)^A, each q_p<=C0 B. Suppose some driver p0 in {3,5} has q0>=c0 sqrt(B). Uniformly in all unit charges, all real polynomials of degree <=m (coefficients may depend on B), and every consecutive interval I of length <=B,
    |sum_I f|/B <= eps_(B,m) := 2 exp(-log B/(6 m 2^m))                 (CA-GROW)
for all sufficiently large B depending only on the fixed constants. This is an asymptotic upper bound; no explicit numerical onset claimed. In particular eps_(B,m) tends to zero uniformly in the allowed range and faster than any inverse fixed power of log B. For fixed m it gives a power saving. The prime bank may be selected using the actual source, since the estimate is uniform; no random charges. Primes in the bank with q_p=1 can be omitted.

Proof: use k=m cuts. Let D0=lcm(ord_p(16): nuisance p with q_p>1) (empty lcm=1), and
    L=D0 prod_(nuisance p) p^max(0,ceil(log_p(q_p)/m)-v_p(16^D0-1)).
Take all L_i=L, H_i=H=floor(B^(1/(4m))). LTE gives m*v_p(16^L-1)>=log_p(q_p) at each nuisance p. The base orders are <=p-1, so
    log L <= ((m-1)/m) log(C0 B)+O(m log(max p+1)).
Hence log(m H L/B) <= -3 log B/(4m)+O(m log(max p+1)+log m+1) -> -infinity uniformly. M<= (1+o(1))B.

The driver p0 is absent from the prime multiplier in L, so p0^v_p0(L)=p0^v_p0(D0)<=max p (if empty D0 use 1). For positive j_i<H, the surviving driver has reduced conductor
    q'_0 >= q0 / [(p0*max p)^m H^m] >= c0 B^(1/4) exp(-O(m log(max p+1))).
It exceeds p0^2 uniformly for large B. This is the key difference from erasing every port. The sole surviving driver remains oscillatory. The polynomial phase becomes constant after m differences. Apply CA-CERT:
    |sum_I f|/B <= (1+o(1)) [m/H+O_(C0)(B^-1/2 log(2B))]^(2^-m).
Uniformly m<=kappa log_2 log B, the bracket is <=exp(-log B/(6m)) for sufficiently large B, proving the stated bound. The root cost 2^m is paid: m2^m<=O(log log B * (log B)^kappa), so eps->0 with the stated log-scale margin.

This extends the #778 two-port result in bank size, polynomial twist, and adaptive driver choice, not in its optimized two-port exponent (RV-05 is stronger for just two ports). It is an elementary repeated-differencing argument, not a claim of scholarly priority.

## CA-03. Selected growing-bank conditional aperture and adaptive clocks

At N=2B+1 take the actual reduced primary conductors and charges of R_N. Bank P_B contains 3,5 with fixed nonzero integer harmonics h3,h5; any other harmonics are arbitrary integers, even B-dependent (reduce their conductors). The size and max-prime budget is CA-02. Put A(t)=the product of these actual reciprocal primary characters. For any real polynomial P(t) of degree <=m+1 put f(t)=A(t)e(P(t)). A chronological lag gives a polynomial of degree <=m and primary conductors <=C0 B. CA-01 ensures a driver with conductor >=c_h sqrt(B) for EVERY 1<=d<B. Thus CA-GROW bounds EVERY incomplete autocorrelation sum on its actual interval by B eps_(B,m), without completing the whole bank period, independent of h_p outside {3,5}.

For J<=B/2, conditional on t mod J, each cell has >=B/(2J) visits. Group same-label pairs by their positive chronological gap:
    ||Pi_J f||_2^2 <= 2J/B + (4J/B^2) sum_(d positive multiple J<B) |sum_(t<=B-d) f(t+d)conj f(t)|
                   <= 2J/B + 4 eps_(B,m).                         (CA-APERTURE)
For J>B/2 use trivial 1. Therefore every J=o(B) is allowed, including arbitrarily high 3- and 5-valuations. The polynomial may be fast, with unbounded coefficients; it must be one global polynomial for this estimate. If also conditioning on K contiguous intervals, apply the argument to each interval of length n, retaining the GLOBAL B eps bound; intervals with n<2J cost at most 2J/n. Weight by n/B to obtain
    ||Pi_(J,K) f||^2 <= 2JK/B+4K eps.
A cell-dependent polynomial is not covered unless a separate dictionary/partition cost is paid.

For an adaptive partition whose cells are complete residue classes of various periods J in a type set S (e.g. MC-STOP), sum the positive conditional-energy contributions by type; each contribution <= full D_J. For a fixed bank and fixed polynomial this gives
    D_ad <= sum_(J in S) (2J/B+4 eps).
MC-STOP with threshold C_B->infty, C_B log C_B=o(B), gives O(log C_B) types with J in [C_B,6C_B), so D_ad->0 because eps decays faster than log^-1 B. Bank choices may depend on the shell, but distinct bank/polynomial types per leaf require an additional type cost. No unrestricted adaptive oracle is free.

For a fixed h!=0 on EVERY extracted port, MP-01 authentic no-floor transport holds uniformly in the bank:
    W_B(h)=mean_t A_(P_B,h)(t) F_(P_B,h)(t)+O_h(log B/B).
Here F=e(h w^(P_B)/16^t) with the ACTUAL complementary word, original binary winding, original source and zero seed. The displayed W is on the completed 15-times orbit, equivalent to pi base-16 normality by the inherited radix-invariant measure argument. CA-APERTURE at P=0 removes the predicted clock term:
    W_B(h)=<conj(A),(I-Pi_J)F> + O_h(sqrt(2J/B+4eps)+log B/B).    (CA-RESIDUAL)
For clarity, the omitted-charge phase is exactly sum_(p not in P_B)c_p/(Q_p 16^t) for the terminal R_N/16^t; the small completed tail adds 15T_N/16^t. This follows from CRT and inverse reciprocity. Summing the min(2,O_h(B)16^-t) cost gives O_h(log B/B), independently of bank size. Do not insert the mixed nuisance harmonics into this SAME-harmonic identity.

CA-RESIDUAL is a larger paid primary aperture, NOT proof of cancellation of the literal selected complement. MP-06 prohibits erasure of the full odd conductor within the original positive-gap shell. A growing bank of O(log log B) small primes leaves most of the source denominator and all the winding problem intact.

## CA-04. The frame dictionary and signed complexity obstruction

Let a predictor be a sum of terms
    g(t)=sum_nu G_nu(t mod J) e(P_nu(t)) prod_(p in P_nu) e(k_(nu,p) X_p(t)).
In pairing with the fixed 3–5 driver (or any extracted bank retaining both fixed driver harmonics), require union banks satisfy CA-02, P_nu degree <=m+1, and do NOT permit the predictor to alter either driver harmonic to zero. Nuisance harmonics may vary freely. Cauchy-Schwarz and CA-APERTURE give
    |mean A g| <= sqrt(2J/B+4eps) * sum_nu ||G_nu||_2.
Thus an actual complementary F with L2 approximation error delta incurs the bound
    |W_B(h)| <= delta + sqrt(2J/B+4eps)*dictionary_cost + paid source transport.
This is a new paid class of potentially rapidly oscillating frame/primary predictors; not a proof that the genuine complement has small cost or small error. Persistent bias eta requires delta+sqrt(2J/B+4eps)*cost >=eta-o(1). Fitting and then testing on the same shell is not blind prediction.

On the B-clock normalized DFT, CA-GROW with a linear twist gives sup_k |hat A(k)|<=eps. The normalized clock ket B^-1/2 sum A(t)|t> has a Fourier MEASUREMENT min-entropy >=max(0,-2log eps); this is not a mixed-state von Neumann entropy (the ket is pure). Any coordinate set of s Fourier modes contributes at most sqrt(s)*eps to the actual overlap with unit F. By Parseval, a persistent |mean A F|>=eta requires sum_k |hat F(k)|>=eta/eps, i.e. effective Fourier support (sum |hat F|)^2 >= eta^2/eps^2. This estimate is uniform over data-selected coordinate sets, not arbitrary low-rank subspaces. Previous one-port complete-period flat-spectrum bound may be sharper there; the new statement covers the growing bank on the literal incomplete window.

Next probe: connect the actual remaining signed phase alignment to chronological source charges and the binary winding using the vertex calculus in CAUSAL_PATHS.md. Do not optimize the full norm of F as a substitute for the signed estimate. See INTERACTION.md for actual same-envelope controls. All selected asymptotic complementary/PS/shuffle/purity/Abel bounds remain OPEN.
