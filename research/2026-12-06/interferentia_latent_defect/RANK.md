# LD-04–05 — Arbitrary fixed-rank source-address mixing

This is a new selected-clock theorem for individual genuine source-address contributions. It does not replace the full-depth fixed-prime strand theorems in #720/#722, which retain much more of each p-primary history and condition on a different bank of local readouts. The point here is arbitrary finite rank and no assumption of a bounded valuation loss for the complete prime state. Keep the literal four-pole source and zero seed.

## LD-04. Source-native strand bank and mixed polynomial conductor

Use shell I_B={B<=n<2B, n=0 mod4}, fixed d=16, b=16^4, V_n=frac(U_(n+d)-U_n), and write e(x)=exp(2 pi i x). Fix any finite bank of distinct primes p_i=1 mod4, i=1,...,m. Such banks can be chosen nested as m increases. For each define K_i=floor(log_(p_i)(8B)), Q_i=p_i^K_i, t_i=ceil(Q_i/8). For large B all K_i>=1. The odd source address Q_i has residue 1 or 5 modulo 8, so its literal BBP tap w_i is 4 or -1, a p_i-unit. Its birth t_i<=B. Addresses are distinct because the primes are distinct. The exact contribution of that single address to U_n is 16^(n-t_i)w_i/Q_i for all n>=B. Therefore its return strand is
    X_i(n)=frac((16^d-1)16^(n-t_i)w_i/Q_i).
If Y=frac(V_n-sum_i X_i), then
    V_n=frac(sum_i X_i+Y)                               (LD-4)
exactly on the original source. Y includes all omitted denominator addresses, including possibly more contributions at the selected primes. No independence is assumed. The exact recursion from a nested bank of size m to size m+1 simply multiplies the residual phasor by e(-h X_(m+1)); no new seed or source is introduced.

Let k=m+1, choose theta=(2k+1)/(2k(k+1)), so 1/(k+1)<theta<1/k, and delta=1-k theta=1/(2(k+1))>0. Let M=lcm(4,ord_(p_i)(16):i=1,...,m) (constant for the fixed bank), c_i=v_(p_i)(16^M-1), s_i=floor(theta log_(p_i) B), and
    Delta=M product_i p_i^(s_i-c_i).
Eventually s_i>=c_i. By LTE, v_(p_i)(16^Delta-1)=s_i, regardless of other prime factors of M. Use the single finite retained address Lambda=n mod Delta. Delta is a multiple of four, Delta asymptotic in order to B^(m theta), and each nonempty fiber on I_B has length L asymptotic in order to B^(1-m theta), uniformly, since m theta<1. This is a real chronological restriction, not artificial mixing of clocks.

Write nu_i=v_(p_i)(16^d-1) (fixed), r_i=K_i-nu_i, D_i=p_i^r_i, and on one actual fiber n=n_0+Delta t write X_i(n)=a_i g_i^t/D_i mod1, where a_i is a p_i-unit and g_i=16^Delta mod D_i. For large B, k s_i<r_i<=(k+1)s_i. Then for each integer t>=0,
    g_i^t = sum_(j=0)^k binom(t,j)(g_i-1)^j mod D_i.
The discarded terms vanish modulo D_i, since the binomial coefficients are integers on integer arguments. No approximation to the whole source has been made.

For h=(h_i) nonzero, |h_i|<=B^eta, eta=delta/2, represent sum_i h_i X_i by the real polynomial whose coefficient of t^k is
    alpha_k = sum_i h_i a_i (g_i-1)^k/(k! D_i).
When p_i>k, the leading denominator proof can use modular factorial inverses. The more general rational proof handles even p_i dividing k!. If h_i!=0, its own summand has p_i-valuation
    -(r_i-k s_i-v_(p_i)(h_i)+v_(p_i)(k!)).
Every other summand has valuation at least -v_(p_i)(k!), and r_i-k s_i-v_(p_i)(h_i) grows at least (delta-eta) log_(p_i) B-O(1). Hence the own summand has strictly smallest p_i-valuation; it cannot be canceled in the sum. For primes outside the active bank the denominator divides k!. Thus the reduced denominator Q_h of alpha_k satisfies
    B^(delta-eta) << Q_h << B^(m delta).                (LD-5)
Constants may depend on m, the bank and d. This extends the result to a genuinely nested bank without discarding small p as k increases.

## LD-05. Conditional joint real-place mixing and growing bin entropy

Use classical Weyl's inequality (e.g. Vaughan, The Hardy–Littlewood Method, 2nd ed., Lemma 2.4): for a degree-k polynomial with exact reduced rational leading coefficient a/Q,
    |sum_(t=0)^(L-1) e(P(t))|/L
       <<_epsilon L^epsilon (1/Q+1/L+Q/L^k)^(2^(1-k)).
Here Q_h/L^k << B^(m delta-k(1-m theta))=B^(m-k)=B^-1. Also 1/L decays faster than B^(-delta/2) and 1/Q_h << B^(-delta/2). Choose epsilon=delta/2^(k+1). Uniformly on every actual address fiber and all the above nonzero h,
    |E[e(sum h_i X_i)|Lambda]| << B^-sigma,
    sigma=delta/2^(k+1)>0.                            (LD-6)
In fact an arbitrary real polynomial modulation of degree at most k-1 on each fiber leaves the leading coefficient unchanged, so the same bound holds. For each fixed bank this is an all-sufficiently-large-natural-shell statement. It has NO uniform-in-m estimate; m must be fixed before taking B large. No assumption about the full-prime denominator loss, equidistribution of a prime order, or random forcing has entered this proof.

The classical multidimensional Erdos–Turan–Koksma discrepancy inequality (e.g. Kuipers and Niederreiter, Uniform Distribution of Sequences, Ch. 2) applied with H=floor(B^eta) gives joint box discrepancy O(B^-sigma(log B)^m) on each fiber: the weighted frequency sum is O((log H)^m), and H^-1 is smaller. Put c=sigma/(2m), J=floor(c log_b B), q=b^J. For sufficiently large B, J>=1. The TV distance t_B between the empirical conditional joint q-bin law of A_i=floor(q X_i) and the uniform product on (Z/q)^m is bounded, uniformly on every fiber, by
    t_B=O(B^(-sigma/2)(log B)^m).
Indeed sum the box error over q^m bins. Finite alphabet entropy continuity gives
    H(A_1,...,A_m|Lambda)=m log q-o(1),
    H(A_i|Lambda,A_(-i))>=log q-o(1).
This is a theorem for joint leading REAL bins of arbitrarily many fixed literal source-address strands on their shared chronological sample. The word budget shrinks as the fixed rank grows. It is not a claim of mixing of their actual sum with Y, nor of independence of entire primes.

The exact atom probe replays the original source with and without the selected addresses; the omitted terms reconstruct the literal residual. At enormous clocks only the known one-address contribution is evaluated using modular exponentiation, not the whole zero-seeded history. The rank extension uses the same source addresses and checks exact rational factorial denominators, including p=5 when k>=5. Nonapplicable finite depth cases are retained in the receipts. The classical asymptotic inequality, not those probes, supplies LD-6.
