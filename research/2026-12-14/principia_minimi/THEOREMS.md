# PRINCIPIA MINIMI — Oily-Macaroni as minimal coupled successor support

2026-12-14. Additive continuation of [GAMMAE / OILY-MACARONI](../principia_gammae/OILY_MACARONI.md) at ad01114fed8d7175fe70af87debc4ae6104aaccb, draft PR #929. User proposes Fibonacci transfer from two minimally coupled SUCCs with one forgetting step; "law of small numbers" interpreted as minimal binary incidence, not an assertion of Poisson approximation. Key distinction: support counted with unit multiplicity, actual source likelihood, and normalized geometric return are different. Source example drawn from the literal unaccelerated Collatz arithmetic, whose shortcut parity conjugacy is classical: [Bernstein–Lagarias, The 3x+1 conjugacy map](https://websites.umich.edu/lagarias/doc/bernstein.pdf). No Collatz convergence proof.

## MI-01 — binary minimal return selection (PROVED LOCAL)
Consider two live memory states E,O with transitions whose incidence is 0 or 1 (one possible edge, no multiplicity). Require both directed inter-state couplings, primitive incidence (arbitrarily long common return lengths), and a genuine forbidden transition. Then the off-diagonal entries are both 1 by mutual coupling; at least one diagonal is 1 by primitivity (otherwise period 2); not both by forbidden transition. Hence up to relabelling the unique incidence is

    F=[[1,1],[1,0]].

This is the smallest primitive two-state binary incidence with a nontrivial exclusion. Without primitivity the flip [[0,1],[1,0]] is a counterexample; without genuine exclusion all-ones is a counterexample (rank one, ratio 1); without binary multiplicity Pell-type matrices remain allowed. Off-diagonal zero makes any two-state incidence reducible. This proves selection under transparent conditions rather than importing a Fibonacci ansatz.

E is receptive, O records a recent marked activation; after O the next state must E (one-step reset). This is the golden-mean binary language (no OO); the two live states are distinguishable by whether O is a legal next symbol, hence one bit of live memory is minimal for this exclusion (a full recognizing DFA also has rejecting sink). The count vector c_m=(# histories ending E,# ending O) with empty prefix receptive c_0=(1,0) evolves c_(m+1)=F c_m, i.e. (A+B,A). Fibonacci ratio F_m/F_(m+1) -> r=1/phi. The word counts F_(m+2) and capacity per raw event log phi follow. The signed subdominant eigenvalue -1/phi gives alternating forgetting; normalized projective perturbations decay as phi^(-2m), not irreversible physical heat. F is a nonnegative incidence transfer, NOT a unitary or stochastic matrix. A primitive two-state model without the binary support and reset axioms is not forced to produce r.

## MI-02 — actual arithmetic selects the exclusion in raw Collatz (PROVED LOCAL, known shortcut ingredients)
Define raw T(n)=n/2 for even n, 3n+1 for odd n, n>=1, with iterations continuing through 1 (do not truncate at stopping time). Define shortcut C(n)=n/2 for even, (3n+1)/2 for odd. Every odd raw step gives an even value, so no OO occurs.

Conversely every finite no-OO word occurs in positive integers. Classical parity-cylinder proof included: for k shortcut decisions, n in a fixed residue mod 2^k has the same first k parities; C^k(n+2^k)=C^k(n)+3^s with s the number of odd decisions. Inductively next parity flips on the two lifts modulo 2^(k+1) since 3^s odd. Therefore every binary shortcut word of length k has exactly one residue class mod 2^k; any class has infinitely many positive representatives. Replace each even shortcut decision by raw E, each odd decision by raw OE. Any raw no-OO finite prefix parses uniquely into E and OE, with a possible final incomplete O (append E to complete). Hence each allowed raw parity prefix occurs, forbidden OO never occurs. Distinct symbolic support grows **exactly** by F, not by a fitted matrix. This realizes the arithmetic marked activation/reset mechanism from MI-01 in the actual Collatz sector.

The result holds for raw T_{a,b}(n)=n/2 even, an+b odd, for positive odd a,b; the shortcut multiplier a^s is odd and odd branch raw output even. Thus it is not unique to 3x+1; fake odd affine controls reproduce support. Ordinary successor n->n+1 has alternating parity only and is a period-2 null control; unrestricted shortcut Collatz has all binary words (all-ones adjacency) and does not have this raw-step Fibonacci geometry. The choice of raw versus shortcut clock is load-bearing. None of these finite prefix claims forces an infinite positive integer to realize a given infinite parity sequence or proves descent, recurrence or convergence.

## MI-03 — exact arithmetic likelihood versus golden support (PROVED LOCAL; REFUTED identification)
If raw word w has length m, o odd symbols, and e=1 iff final symbol O, its parsed shortcut decisions are k=m-o+e. Its exact natural density (and Haar measure on Z_2) is 2^-k by MI-02. The density is not uniform across m-word support. At each raw time, E->E and E->O have conditional probabilities 1/2, while O->E forced; initial parity is fair. This follows from disjoint fair shortcut decision bits and deterministic token insertion. The row-stochastic Markov matrix is

    P_H=[[1/2,1/2],[1,0]], stationary pi_H=(2/3,1/3).

So the event likelihood ratio O/E tends 1/2, **not** 1/phi. The count-return ratio does tend 1/phi. The support rate log phi is topological entropy; actual Haar event entropy rate is (2/3) log 2. This is an exact law of time dilation: average shortcut token length 3/2, one fair bit per token, information rate 2/3 bit per raw event.

For comparison the normalized maximum-entropy (Parry) chain of the same support has h=(phi,1), Q_ij=F_ij h_j/(phi h_i):

    Q=[[r,r²],[1,0]], pi_Q=(1,r²)/(1+r²).

The stationary odds r² differ from both the end-word count ratio r and Haar odds 1/2. For any stationary Markov chain R supported on F, per-step relative entropy versus Q equals log phi minus its entropy rate: log Q_ij=log h_j-log h_i-log phi on allowed edges; stationarity cancels endpoint log h terms. Thus Q is entropy maximizing (unique for irreducible full support; equality demands its transition probabilities on all positive-mass rows, and stationary support then all states). Haar deficit exactly

    log phi - (2/3) log 2 > 0

since phi^3=2phi+1>4. This is a separate source-derived rate, not r-gamma. It distinguishes arithmetic activation frequency from combinatorial capacity and prevents promotion of unit incidence to physical probability. Rare-event Poisson independence does not imply hard refractory exclusion; if Bernoulli event odds z weight each O, the weighted count matrix is [[1,1],[z,0]], ratio (sqrt(1+4z)-1)/2, equal to r iff z=1. As z->0 ratio goes to 0. "Law of small numbers" here is minimal edges, not probabilistic small-parameter universality.

## MI-03b — exact source pressure interpolates the two observers (PROVED LOCAL)
For q>=0 tilt the actual raw parity-cylinder measure by its qth power, counting only admissible words (q=0 means unit support weight). The weighted row transition matrix is entrywise power on allowed edges

    P(q)=[[2^-q,2^-q],[1,0]].

Initial weights both 2^-q. Thus Z_m(q)=sum_(allowed length m words) mu(w)^q=2^-q (1,1) P(q)^(m-1) (1,1)^T. Perron root lambda(q)=(2^-q+sqrt(2^(-2q)+4*2^-q))/2 gives limit m^-1 log Z_m(q)=log lambda(q); no analytic continuation of a zero entry. At q=0 lambda=phi, q=1 lambda=1 and Z_m(1)=1. Differentiating lambda²=2^-q(lambda+1) at 1 gives -(log lambda)'(1)=(2/3)log2. Endpoint tilted O/E ratio tends 2^-q/lambda(q), connecting unit-support r to natural Haar odds 1/2; this q tilt is distinct from OM-03's gamma tangent and from MI-04's independent weighting. It provides an explicit family of source-defined observer measures and demonstrates why the exact choice of arithmetic count frame matters. No arbitrary fitting observable is required, but q=0 is an explicit selection of support rather than likelihood.

## MI-04 — robustness under adjacent arithmetic Gibbs weighting (PROVED LOCAL conditional model)
If the excluded-word transfer counts current E with weight 1 and current O with relative positive weight z_n, then c_n=[[1,1],[z_n,0]] c_(n-1); the ratio satisfies r_n=z_n/(1+r_(n-1)). For ANY finite r_0>=0 and z_n->z>0, r_n->(sqrt(1+4z)-1)/2. Proof: r_n bounded eventually; the liminf m and limsup M obey m=z/(1+M), M=z/(1+m) since the maps are decreasing and z_n->z. Subtract equations m(1+M)=M(1+m) -> m=M. Hence fixed point. In particular using actual adjacent MEMORIAE Gibbs weight ratio (even/odd) z_n=[(2n-1)/(2n)]^beta ->1 for any fixed beta>1 gives golden ratio limit, even with transient nonuniform weights. This is a chosen tensor product rule on the raw exclusion histories, NOT the actual weighted Collatz parity-prefix law of MI-03, nor an independent derivation of this weighting from joint state.

More precise: for z_n=1-beta/(2n)+O(n^-2) and r=1/phi,

    r_n = r - beta*r/[2(1+r²)n] + O(n^-2).

After convergence, the derivative magnitude of r↦z_n/(1+r) is bounded away from 1 near r (limit r²<1). Trial sequence s_n=r+c/n with c=-beta*r/(2(1+r²)) satisfies residual s_n-z_n/(1+s_(n-1))=O(n^-2) by Taylor; uniform local contraction implies r_n-s_n=O(n^-2) via geometric convolution (earlier finite errors exponentially small). Thus the original r_n-gamma partial Oily-Macaroni difference with D_n=H_n-log(n+1) has leading correction [1/2-beta*r/(2(1+r²))]/n (D_n=gamma-1/(2n)+O(n^-2)), whose sign depends on beta; no universal finite-resolution sign. Exact golden ratio limit robust to asymptotic unit multiplicity, but arbitrary normalized likelihood changes limit. Distinguish empirical density and selected weighted support.

## MI-04b — actual MEMORIAE Gibbs pushforward, not a fictitious product (PROVED LOCAL)
At beta>1 let N be positive integer with Pr(N=n)=n^-beta/zeta(beta). For raw prefix w its shortcut cylinder is n≡a mod 2^k (unique representative 1<=a<=2^k); hence exact probability

    Pr_beta(w)=2^(-k beta) zeta(beta,a/2^k)/zeta(beta),

with Hurwitz zeta. Positive for every allowed prefix, so support still Fibonacci. Unlike Haar, residue probability depends on actual arithmetic class, and shortcut parity bits are not fair independent in general. The source entropy H_beta(N)=log zeta(beta)+beta sum n^-beta log n/zeta(beta) finite, so H_beta(raw prefix of length m)<=H_beta(N) and entropy rate H/m ->0 at fixed beta>1. This counts the entropy of deterministic histories sampled from one Gibbs label, not thermodynamic or Kolmogorov complexity. At fixed finite cylinder, beta->1+ yields Pr_beta(w)->2^-k: integral comparison of (a+j2^k)^-beta gives leading 1/[2^k(beta-1)] and zeta(beta) leading 1/(beta-1). Thus the Haar/Markov law appears in a fixed-resolution pole limit, with noncommuting limits of entropy rate (beta->1 first gives (2/3)log2, m->infinity first gives 0). This is a concrete source-side warning against treating MI-04's independent adjacent weights as the real Gibbs trajectory law. It also supplies a genuine interaction between arithmetic capacity and the earlier Gibbs pole without invoking zeta zeros.

## MI-05 — Oily-Macaroni selection partially paid (HYPOTHESIS)
The source's raw parity activation now supplies the Fibonacci incidence without inserting Fibonacci values as parameters. Combining its unit-count endpoint ratio and unit-origin harmonic tangent gives exactly OM-03's candidate. The arithmetic source has a well-defined dimensionless paired observable under these declared clocks and normalizations. However: actual probability flow does not select the same ratio, raw vs shortcut clock alters incidence, and tangent origin still matters. A universal carrier-level or physical heat interpretation is unpaid. To promote it, derive from the authentic SUCC/FUCC activating wavefront why the raw unaccelerated unit-count support rather than likelihood or shortcut is the correct observable, and why the tangent origin/normalization is fixed or canceled by the marked quarter. Check independent arithmetic systems; generalized odd affine controls rule out Collatz-specific predictions from support alone. No conjecture proof.
