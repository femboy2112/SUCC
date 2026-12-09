# APX-01–05. Old-charge block capacity and a calibrated causal-screen obstruction

## Scope and provenance

Pin parent #790 838f3ce1dccb4233ec5d6ad54e18f6a2ae5854cb, especially NU-09–12 in ../principia_nucleationis/SELECTION.md. Inherit the original four-pole source, b=16, R_n=15U_n, R_0=0, R_n=bR_(n-1)+g(n), g(n)=60/(8n-7)-30/(8n-4)-15/(8n-3)-15/(8n-2). Retain the actual denominator saturation from PF-05 as used in NU-09; it is not reproved here. #789 at 84c5bd79bc81ef5b4c898f68fc05f92c8a1d867b (read-only sibling) supplies the responsive compass concept and immutable calibration distinction. #788 (read-only) supplies the causal interface discipline. This new packet closes a quantitative REFERENCE counting problem, not the selected Weyl estimate.

Fix N=2B+1, R_N=A/q in lowest terms, q odd. Take q=QE, coprime, with Q the retained complete prime-power bank containing 3 and 5, log Q=o(B). Let D_j be the lcm of reduced forcing denominators through j, E0=gcd(E,D_floor(lambda B)), 0<lambda<=1 fixed. NU-09 proves log E0=(6lambda+o(1))B. Let u=[A Q^-1]_E and C=b^N E/E0. Alternative seeds s=k/E0, 0<=k<E0, produce R_n(s)=R_n+b^n s. They retain the exact original terminal denominator q iff gcd(u+Ck,E)=1. For every prime p dividing E with full depth v_p(E0)=v_p(E)>0, exactly one class k mod p is forbidden; partial-depth primes impose no restriction. Denote this set of full-depth primes by P, m=|P|, rho=prod_(p in P)(1-1/p)>0. All allowed k are already active on the native grid from floor(lambda B) onward and preserve the terminal Q-charge and elapsed binary register. They do NOT preserve the full pre-onset history, literal zero seed, or omitted charge/winding. In particular do not claim to preserve a screen that already includes the output word.

## APX-01. Truncated Bonferroni sieve on arbitrary intervals (PROVED PAPER)

For 0<=j define e_j to be the elementary symmetric function of degree j of (1/p)_(p in P), with e_0=1, e_j=0 for j>m. Let M_k=sum_(0<=j<=k) binom(m,j). Fix positive even k. For every half-open real interval I within [0,1), let x=E0 |I| and C_I be the number of allowed grid seeds in I. Then

    |C_I-rho x| <= e_k x+M_k.                              (APX-SIEVE)

Proof: for any j-element subset of P, the simultaneous forbidden congruences form a single residue class modulo its product by CRT. Its count in I differs from x/product by at most one, including nonintegral endpoints. The alternating sums through k-1 and k bound the permitted count below and above by Bonferroni. The corresponding density sums bound rho below and above, and their difference is e_k. Each truncated sum incurs at most M_k total lattice error. Subtract the exact density rho x. This argument does not rely on independence of source states, only CRT for the comparison seed congruences. If k>m, e_k=0 and M_k=2^m, recovering the old estimate. Optimizing over fixed even orders uses only the actual conductors, not the chosen seed or bias. In computations use the exact coefficients of prod_(p in P)(p+z) and rho's numerator prod_(p in P)(p-1), with common denominator prod p. There is no floating-point decision of positivity.

This is a standard elementary sieve principle specialized to the literal native conductor and full-depth restrictions. The improvement is the explicit finite application to the old-charge aperture, not a claim of novelty for Bonferroni.

## APX-02. A uniform relative count of completed words on every coarse cylinder (PROVED PAPER)

Write beta=15 pi/16, the completed source limit, and y_n(s)={b^n(beta+s)}. Choose integers 1<=d<=B and 0<=L<=B, and ANY seed cylinder I=[l/b^L,(l+1)/b^L), 0<=l<b^L. Set S=b^d, N_d=B+1+d. The d-digit word at native start B+1 is

    Z_d(s)=[floor(b^N_d (beta+s))]_S.

For a target z in {0,...,S-1}, its preimage inside I has total length |I|/S: the pattern has period b^-(B+1), and I contains J=b^(B+1-L) whole periods in length. The shift by beta may split an interval at the ends of I, but there are at most J+1 pieces, all half-open. Apply APX-SIEVE to every piece and sum. The number C_z of allowed seeds in I with target z satisfies

    mu=rho E0 |I|/S,
    |C_z-mu|/mu <= epsilon_k(d),
    epsilon_k(d)=e_k/rho + 2 b^N_d M_k/(rho E0).             (APX-WORD)

Indeed (J+1)S/|I| <= 2 b^N_d. This bound is uniform over every target word and cylinder position. If epsilon_k<1 all target counts are strictly positive and I is nonempty. Under the uniform reference measure on the allowed seeds in I, the probabilities satisfy

    (1-epsilon_k)/[(1+epsilon_k) S] <= Pr(Z_d=z)
         <= (1+epsilon_k)/[(1-epsilon_k) S].

The total variation distance to uniform is at most min(1,epsilon_k/(1-epsilon_k)), by bounding the absolute deviation of each probability from 1/S by 2epsilon_k/((1-epsilon_k)S). This is not a limiting fixed-block test: the entire word length may grow linearly in B. No sample from the literal zero seed has been discarded or used as a uniform prior.

## APX-03. Sharp activation/capacity threshold (PROVED PAPER under inherited saturation)

Let d/B -> delta in (0,1]. If 6lambda>(1+delta)log b, then APX-WORD gives epsilon->0 exponentially, uniformly for every L<=B and all positions: use any even k>m, m=O(B/log B), log(1/rho)=o(B) from NU-09. Thus every word occurs and its reference count is asymptotically the same relatively, with uniform relative error exp(-(6lambda-(1+delta)log b+o(1))B). The finite truncated sieve is MUCH stronger at moderate B, where full 2^m lattice error may be vacuous.

Conversely if 6lambda<(1+delta)log b, choose L=B. Even before removing any forbidden residue, the cylinder has at most E0/b^B+1 grid seeds. Hence its supported word fraction is at most

    min(1,(E0/b^B+1)/b^d),

which tends to zero exponentially when delta>0. If a cylinder is empty, it certainly does not support every word; the conditional law is not defined there. Every nonempty such cylinder has TV from uniform at least one minus this fraction. The particular zero cylinder contains the authentic seed. This proves a sharp first-order threshold (away from equality) lambda_c(delta)=(1+delta)log(16)/6, independent of beta, for the worst allowed coarse prefix. At delta=1, lambda_c=log(16)/3 ~ 0.924196. Critical equality and subleading scaling require additional conductor estimates. This is a capacity law for a comparison screen under activation, not a cosmological threshold or a mechanism selecting the true seed.

## APX-04. Interior realizations and exact source controls (PROVED PAPER and EXACT REPLAY)

An even stronger constructive variant avoids using pi or knowing an arbitrary word's true digits. For d=B, set S=b^B, K=b^N. Given z and a prefix I, pick an integer j so that the interval

    z+j S+1/4 <= R_N+K s < z+j S+3/4

lies fully inside I in the s coordinate. Such a j exists: left endpoints are spaced S/K=b^-(B+1), the interval length is 1/(2K), and |I|>=b^-B=b S/K. More explicitly take the first left endpoint >= the left edge of I. The new interval has expected allowed count rho E0/(2K), and by APX-SIEVE its relative count error is <=epsilon_k(B). For epsilon_k<1 at least one old-charge seed exists in EVERY such interval. This gives at least (1-epsilon_k)rho E0/(2K) seeds per interior realization (the count is an integer).

The source completion satisfies 0<K beta-R_N<=15/(8N+1)^2<1/4: use Q(x)<=15x in the source Laplace formula, g(n)<=225/(8n-7)^2, and sum the positive geometric tail. Thus floor(K(beta+s)) agrees with floor(R_N+K s) throughout these interior intervals. It follows that the completed word is exactly z. This supplies all-zero, all-F, periodic and arbitrary patterned block controls even when pi's own selected digits are unknown. For other d<=B use the raw value at N_d and the same completion bound; the terminal denominator restriction remains at N, not N_d.

For every found seed, A'=A+(q/E0)b^N k, gcd(A',q)=1, A'-A divisible by Q and b^N; hence both authenticated retained registers and denominator agree. For every n>=floor(lambda B), E0 divides D_n, and b^n s preserves the elapsed binary register at native precision. The old-charge alternative starts with a different initial condition. The all-zero target is an especially strong coherent-bias falsifier for any claim based only on this fixed screen: its completed Weyl mean at h fixed is within 2pi |h|/[B(b-1)] of 1, by the terminal-word representation below. This falsifies the universal screen-only cancellation inference, NOT the actual zero-seed normality conjecture.

## APX-05. Finite reference concentration and a compass communication aperture (PROVED PAPER)

For d=B, the completed harmonic W_B(h;s) over n=B+1,...,2B satisfies

    V_h(z)=B^-1 sum_(t=1)^B exp(2 pi i h z/b^t),
    |W_B(h;s)-V_h(Z_B(s))| <= 2 pi |h|/[B(b-1)].

This follows from b^N(beta+s)=integer+fraction, and the integer may be reduced modulo b^B in every term. Thus the approximation is uniformly valid including digit boundaries, without deleting samples. Under uniform continuous seed in any I, Z_B is uniform by the periodic preimage argument. The reference reverse martingale proof NU-11 gives Pr(|W_B(h)|>=a)<=4 exp(-B a^2/4) for fixed integer h!=0 (remove maximal b-power in h as in NU-11). Comparing the actual allowed seed word law to the continuous uniform word law via APX-WORD costs only a multiplicative ratio. Two terminal approximations cost at most 4pi |h|/[B(b-1)]<|h|/B for b=16. For eta>|h|/B and epsilon=epsilon_k(B)<1,

    Pr_allowed,I(|W_B(h)|>=eta)
      <= min(1, ((1+epsilon)/(1-epsilon))
                    4 exp(-B(eta-|h|/B)^2/4)).             (APX-CONC)

Unlike the parent additive Lipschitz bound this uses a uniform word law; no exponential number of words is enumerated. For the exact finite certificate at eta=1/4,h=1, replace exp(-v) by 2^-floor(v), v=B(1/4-1/B)^2/4. Nontriviality is decided entirely with integers. This bound is conservative; it is not a numerical estimate of actual event frequency. Its uniformity includes the near-zero prefix and retains every allowed seed, including zero.

Causal compass consequence. Under the same reference law for d digits, let a deterministic reactive observer-talisman protocol start with the specified common screen and prefix, and receive a total of at most C bits of additional distinguishing transcript (binary decision tree, including query-dependent reply lengths via a prefix-free encoding). Assume its output is fixed by that transcript and common calibration, with no hidden joint-input oracle. Each leaf can give at most one target word; at most 2^C leaves yield

    Pr(correct complete d-word forecast)
       <= min(1,2^C ((1+epsilon)/(1-epsilon)) b^-d).

Abstentions count as not correct. If it is correct on all allowed states (or on a fraction bounded below independent of B), it needs C>=d log_2 b-O(1) when epsilon->0. A protocol with shared random coins independent of the hidden state obeys the same bound after conditioning on those coins; if the coins contain carrier information their cost must instead be paid. Queries to the immutable calibrated source that distinguish the altered histories must be included in the transcript or excluded from the comparison; the full zero-seed history is not a common input. The theorem concerns recovery of the whole word, not one bit or a claim that the literal observer must spend this many bits computing pi from its full mathematical definition. The compass may respond dynamically to actual boundary precursors, but cannot infer a word shared by none of its observational fibers. The necessary next lamp is source-specific constraints from the pre-onset zero activation, not a larger reference ensemble or a seed-independent energy assignment.

## Claim ledger

APX-01–05 are paper deductions with explicit comparison hypotheses, exact finite source and sieve controls, and inherited saturation/reference-martingale inputs. The selected residual is OPEN. The finite word controls disprove any universal normality argument on the stated terminal screen alone, even with prior activation and an extensive coarse seed prefix; they do not falsify a proof using the full distinguished causal history. No independent physical GR, entropy/area, or particle interaction identification is made. The deeper-vacuum picture gains a precise information-capacity transition but no cosmological dynamics from this arithmetic result.
