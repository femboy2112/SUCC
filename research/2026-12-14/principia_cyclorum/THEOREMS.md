# Cyclorum — complete path ledger and other-prime phase cancellation
14 December 2026. This is an additive audit and extension of [PYRAMIDIS](../principia_pyramidis/THEOREMS.md), not a replacement of its source/receipt. Main object: shortcut S(x)=x/2 if even, (3x+1)/2 if odd. Raw Collatz omits the immediate division in the odd branch. Words chronological with bits b_j, n shortcut steps, k odd activations, c=sum_i 2^j_i 3^(k-i) for ordered odd positions j_i, slope 3^k/2^n. The fixed (n,k) node has N=binomial(n,k) distinct offsets and distinct least seed residues mod2^n (PY-03). We use e(z)=exp(2pi i z). Primary external inputs: [Böhm–Sontacchi–Lagarias rational parity-cycle formula and denominator strata, section 2 of 3x+1 dynamics on rationals with fixed denominator](https://citeseerx.ist.psu.edu/document?doi=8d82ff52f741af800edeb8c0c350c2da8ffdac5e&repid=rep1&type=pdf); [Baker–Wüstholz, Logarithmic forms and group varieties, J. reine angew. Math. 442 (1993), 19–62](https://doi.org/10.1515/crll.1993.442.19) for the fixed-logarithm power lower bound. PYRAMIDIS already cites Tao's Syracuse Fourier result. New elementary paired-bit bound below does not require Tao or a continuous flow; we do not claim priority over all existing Collatz literature.

> **Status update — PRINCIPIA ORBITARUM:** [OR-01](../principia_orbitarum/THEOREMS.md#or-01-universal-central-descent-and-the-trivial-cycle-discount-proved-local) now proves the central exact-two non-descent statement at every positive central depth, with sharp 5/6 contraction for all other positive integer starts. The finite-only and universal-central-open wording below records the earlier research state and is superseded on that point. Global cycle exclusion and all-seed convergence remain open; all earlier receipts are preserved.

## CY-01. Fable's correction: exponential rarity beats the central-node descent corollary (PROVED LOCAL)
For D=2^n-3^k>0, strict descent of a positive seed x is equivalent to D x>c. PY-03 proves c_max=2^(n-k)(3^k-2^k) and injectivity of the least positive seed lifts in the node. At n=2k,
    c_max/D = ((3/2)^k-1)/(1-(3/4)^k).
Thus failure count <= floor(c_max/D)=O((3/2)^k), and by Stirling the failure fraction is O(sqrt(k) (3/8)^k). This dominates the *descent-fraction* corollary in PY-07b, which was only super-polynomial. No Fourier theorem is needed for the elementary bound. The PY-07b conditional seed-lift/discrepancy theorem itself is not refuted or implied by this counting estimate; retain it as a spectral/conditional result, not as the best rarity proof.

For 0<t=k/n<=alpha=log2/log3 bounded away from zero, the same estimate is exponential in n on compact t<alpha. Up to alpha (with D>0), the Baker lower bound in CY-05 supplies at most a polynomial factor in c_max/D. Also H(t)>t log(3/2) for t<=alpha: H(t)/t >= -log t >= -log alpha > log(3/2), using alpha<2/3. Hence failure fraction is exponentially small with uniform exponent on any closed subrange t>=eta>0, allowing the polynomial factor. This does not bound the number by 2.

Exact controls: independently enumerate every word through n=20; all ten central nodes have precisely the two least failing positive seeds 1,2. Independently scan only seeds <=floor(c_max/D) for the central nodes through n=80 using central_threshold.cpp: each failure must be in that finite interval, verify actual parity weight and endpoint, and stop simulating a seed >2 once it reaches 1 (its later orbit stays under the seed). The threshold is monotone on the scanned heights, verified exactly, so one pass over seeds up to the largest threshold suffices. At n=80 the threshold floor is 11,057,442; 11,057,440 seeds >2 tested using 827,423,992 exact shortcut updates and again only 1,2 fail at every central height. This is a finite exact exhaustion of central failures at those heights, not of every noncentral word at n=80 or of arbitrary heights. Use unsigned 128-bit arithmetic; the documented cap <=88 gives numerator and worst-path update bounds far below 2^128 (e.g. shortcut x+1 grows by at most 3/2). Reproduced receipts, no universal central theorem.

## CY-02. Odd-run resonance and compressed carry map (PROVED LOCAL)
For positive odd x let m=v_2(x+1)>=1, u=(x+1)/2^m odd. The odd shortcut branch is centered at -1, distinct from the 3x+1 center -1/3 studied in PY-01. Iterating it while odd gives
    S^j(x)=3^j 2^(m-j) u - 1, 0<=j<=m.
For j<m this is odd, and at j=m it is even: hence m is EXACTLY the length of the odd run. The crest is z=3^m u-1. Let b=v_2(z)>=1. The next odd state is
    y=(3^m u-1)/2^b.
Thus the entire odd/even macroblock takes m+b shortcut steps. Its real affine slope is 3^m/2^(m+b), with exact log displacement
    log(y/x)=m log3-(m+b)log2+log((1+1/x)(1-1/(3^m u))).
Find b by resolving how deeply the outgoing odd unit 3^m u matches 1 in Z_2; find the next odd run m' by resolving another center:
    v_2(3^m u-1)=b,
    v_2(3^m u+2^b-1)=b+m'.
The latter follows from y+1=(3^m u+2^b-1)/2^b, m'=v_2(y+1). Exact 3-adic memory pin:
    2^b y = -1 mod3^m.
The m odd activations leave an address of depth at least m in Z_3, whereas the b halvings remove the acquired binary zeros. The state y itself remains a 3-adic unit, consistent with PY-02's distinction between point valuations and deformation.

For u=1 (x=2^m-1), LTE or elementary factoring gives b=1 when m odd, and b=2+v_2(m) when m even. Proof for odd m, 3^m=-1 mod4; for even m=2^s t (t odd), odd multiplier t does not change v_2(3^m-1); factor 3^(2^s)-1 into (3-1)(3+1) and s-1 later sums each 2 mod4. The exact crest 3^m-1 is ~x^(log_2 3), making the amplification ratio unbounded over this family. This proves no uniform bounded forward amplification ratio for all integer starts; it does not show any member diverges.

Haar baseline on odd Z_2 (not actual seed probability): given m,b>=1, inverse macroblock over all odd y is
    x=2^m 3^-m(2^b y+1)-1.
It maps odd Haar to the unique cylinder of relative measure 2^-(m+b): the two prescribed runs and the next odd are exact, by the valuation formulas. The images for (m,b) partition odd Z_2 except Haar-null singular infinite-run cases. The conditional output is Haar odd since affine slope with unit odd part gives uniform pushforward. Thus successive pairs (m,b) under that Haar model are iid, each coordinate independent Geom(1/2) on positive integers, and expected log-slope per pair is 2 log3-4 log2<0. On an individual seed the pair record is an exact deterministic function of the input and iterates; the Haar claim cannot replace that record.

## CY-03. Complete 31 path and the cause of its excursion (PROVED finite, exact and numerical ledger distinguished)
31=2^5-1=11111_2. The first five shortcut steps are forced odds, reaching 3^5-1=242, then only one even shortcut step returns to odd 121 because 3^5-1 has valuation 1. This is the first growing resonance, not the whole excursion.
All maximal odd/even blocks below, columns start shortcut time, x, m, crest z, b, next y:
    0   31   5  242   1  121
    6   121  1  182   1  91
    8   91   2  206   1  103
    11  103  3  350   1  175
    15  175  4  890   1  445
    20  445  1  668   2  167
    23  167  3  566   1  283
    27  283  2  638   1  319
    30  319  6  3644  2  911
    38  911  4  4616  3  577
    45  577  1  866   1  433
    47  433  1  650   1  325
    49  325  1  488   3  61
    53  61   1  92    2  23
    56  23   3  80    4  5
    63  5    1  8     3  1.
Two later resonances matter: 319+1=2^6*5, giving crest 3^6*5-1=3644, then only b=2; 911+1=2^4*57, giving crest 3^4*57-1=4616, then b=3. The raw crest is 9232=16*577, one extra factor 2 before the compulsory odd-branch halving; maximum raw occurs at step 72, max shortcut at step 42. Initial odd bursts (m=5,2,3,4) followed later by m=3,2,6,4 drive cumulative odd count unusually high. At the crest k=31 of n=42 shortcut steps, density 31/42 > log2/log3. For the *fixed observed word* the affine calculation is
    S^42(31)=(3^31*31+1153507410453707)/2^42=4616.
Its slope is about 140.4426703, normalized offset about 262.2772196. Log2 relative amplification ~7.2182312 bits = 7.1338375 slope bits + 0.0843937 additive-defect bits. Most of the increase in the logarithmic ledger comes from the parity imbalance, not the +1 magnitude. This separation is an affine calculation for the actual word; deleting +1 from the dynamical rule would alter the word, so it is NOT a counterfactual orbit prediction.

First strict descent occurs at shortcut n=56,k=35, value 23 (raw step 91); it is also the first prefix with 2^n>3^k, checked by exact integers. Before that, the slope >=1 and c>0 certify non-descent at every prefix. At 56, c=106346764803351611, threshold c/(2^56-3^35)~4.82823<31, slope~0.694327. The remaining path reaches 1 at shortcut step 67 (39 odd activations), raw step 106. It is a suffix of the 27 orbit (27→41→62→31 in the shortcut clock). All path values and affine ledgers, binary strings, exact prime factorizations and point v_2,v_3 are included in probes/path31_raw.csv, path31_shortcut.csv, path31_blocks.csv. Logarithmic decimal fields are ordinary numerical evaluations and checked against the exact affine ledger; not certified interval calculations.

The reason for this excursion is therefore a finite chain of alternating center-resolution resonances: several long runs near the odd shortcut center -1 in Z_2 produce large gains, followed by short zero-strip runs (b=1 or 2). Long enough draining runs later make E>Theta and pay the translation. No appeal to external information or random noise is required. Local finite-prefix control: every positive seed 31+2^42 t, t>=0, follows the same first 42 shortcut bits, with S^42(x)=4616+3^31 t. For t large the amplification ratio tends to the same slope, not to a bounded trivial cycle. This is a whole 2-adic cylinder, not a uniqueness of 31's excursion. Extending such words to infinite persistent positive integer lifts remains the Collatz difficulty.

## CY-04. The cycle modulus, rational periodic carrier and rotation law (PROVED LOCAL; classical core)
Given n>=1,1<=k<=n define D=2^n-3^k!=0. It is odd and coprime to 3. Every word produces a rational fixed point
    x_w=c(w)/D
in Z_2 (and also Z_3, with unit norm there). Indeed reducing the fixed-point identity mod2^n forces exactly r_w, hence the parity word is genuinely followed in Q∩Z_2. It is positive iff D>0. It is a positive INTEGER cycle iff D>0 and D divides c(w); require primitive word length for a primitive cycle. This is the classical Böhm–Sontacchi–Lagarias formula, independently recovered. k=0 is the zero word and fixed point 0; expanding words with k>0 yield negative rational cycles. All-odd word yields -1, not a positive integer. The reduced positive denominator is |D|/gcd(c,D), so all nontrivial denominator content is at primes other than 2 and 3.

The rotation formula is exact, not merely modulo D. If the first bit is b in {0,1}, and w' rotates it to the end,
    2 c(w') = 3^b c(w) + b D.
Proof write w=b followed by tail with offset c_tail, so c(w)=b 3^(k-b)+2 c_tail, and c(w')=3^b c_tail+b2^(n-1). Thus c(w')≡(3^b/2)c(w) modD, gcd(c(w'),D)=gcd(c(w),D), and x_(w')=S(x_w). A full rational cycle is confined to one denominator class, and prime-primary cycle defects rotate by explicit units. Tracking only 2,3,real slope may miss precisely these denominators. Neither q-adic valuation data nor this identity alone excludes denominator 1.

If v length m, odd count l, repeated r times then n=rm,k=rl and
    c(v^r)=c(v) sum_{j=0}^{r-1} 2^(mj) 3^(l(r-1-j))
          = c(v) (2^n-3^k)/(2^m-3^l).
Thus rational fixed point and reduced denominator are unchanged under repetition. A word is primitive iff its fixed point has least period n (one direction by parity repeat; other by the unique affine fixed point of the shorter word). Let Z_(n,k) count all words with D>0 and D|c, P_(n,k) count primitive such words. Then
    Z_(n,k)=sum_{r|gcd(n,k)} P_(n/r,k/r),
    P_(n,k)=sum_{r|gcd(n,k)} mu(r) Z_(n/r,k/r).
P_(n,k) is divisible by n: rotations of a primitive word are distinct and all in its denominator-1 class. Number of primitive positive cycles at that node is P/n. This suggests the strict zero-residue target P<n (not a marginal "small correlation" heuristic). A bound Z<n rules out primitive cycles even with repetitions. Finite exact enumeration through n=20 found only the trivial cycle (two words at each even central node, none elsewhere); not a novelty claim in external literature.

The real log ledger of a positive cycle also gives delta=n log2-k log3=sum_{odd} log(1+1/(3x_j))>0. If m is its minimum positive state, then delta<=k/(3m), so m<=k/(3delta). A Diophantine lower bound on delta restricts the min state to polynomial n, rather than forbidding the word. This is a standard linear-forms cycle constraint and illustrates where precision enters.

## CY-05. Full-modulus equidistribution obstruction and the real-offset law (PROVED with declared classical input)
Fable correctly identified D and possible finite near-critical nodes where there are more routes than residues. For example n=8,k=5 has D=13<N=56; n=27,k=17 has D=5,077,565<N=8,436,285. The exact histograms of the former and all critical nodes through 20 are in the receipt. However this cannot persist along arbitrarily large near-critical nodes. Apply Baker–Wüstholz's fixed-logarithm theorem to linear form delta=n log2-k log3>0 for contracting nodes. Because 0<=k<=n and the linear form is nonzero by prime factorization, there exist absolute effective C,c>0 with delta>=c n^-C for n>=2 (k=0 elementary). Thus
    D=2^n(1-e^-delta)>=c' 2^n n^-C.
We do not need to optimize C or claim it yields practical finite thresholds.

Let mu_(n,k) be the uniform-node distribution of c modD. A distribution supported on <=N=binomial(n,k) residues satisfies TV(mu,Haar_Z/D)>=1-N/D. At k/n->alpha=log2/log3 !=1/2, N<=exp(n H(k/n)) where H(alpha)<log2. Thus N/D decreases exponentially, up to the polynomial from Baker; TV tends to ONE, not zero. Uniformly over all contracting nodes, split t<=t0=(1/2+alpha)/2 (then D/2^n->1 uniformly and N/2^n=O(n^-1/2)) and t>t0 (then H(t)<=H(t0)<log2 and Baker applies). Hence
    inf_{contracting k} TV(mu_(n,k), Haar_Z/D) -> 1.
This is a structural refutation of strong equidistribution on the actual full cycle modulus. It is NOT a refutation of normalized interval equidistribution, primitive character cancellation, or sieve pseudorandomness on small divisors. Sparse supported sets can have excellent coarse distribution. Finite exceptions where D<N do not contradict the asymptotic theorem.

The real circle view of that modulus is also exact:
    c/D mod1 = { R_n/(1-3^k/2^n) }, R_n=c/2^n.
For fixed subcritical density t in (0,alpha), PY-05's real limiting R gives Fourier limit E e(hR) for each fixed integer h, since slope tends exponentially to zero and R_n is tight, e continuous bounded. The full-cycle-modulus normalized character is not the ternary Syracuse high frequency, and no exact transfer of Tao's character theorem here is licensed. E.g. for t<1/2, E R=t/(1-2t), from the geometric expected term sum; |E e(R)-1|<=2pi t/(1-2t). For t<1/(2pi+2) this guarantees a nonzero FIRST normalized Fourier limit, another counterexample to weak uniformity in general. At central t=1/2 the expectation is infinite but the series is finite a.s.; at the critical endpoint t=alpha the compact subcritical limit argument does not apply. Fable's strongest near-critical question must be asked as a zero-residue or multiscale cancellation problem, not total variation to uniform.

## CY-06. Other-prime conditional pair-phase theorem (PROVED LOCAL)
This addresses a real part of the unpaid other-prime rail problem without claiming cancellation at modulus D itself. Fix any eta in (0,1/2), eta<=k/n<=1-eta. Let q>=2 be any integer coprime to 6. On the uniform (n,k) node, condition on weights a_j=b_(2j)+b_(2j+1) in adjacent time-bit pairs (j=0,...,floor(n/2)-1), and if n odd the last unpaired bit. Conditional splits of mixed pairs (weight 1) are independent fair choices 10 vs 01, because each split preserves total k and all words equiprobable. Let A_j=sum_{i<j}a_i. In a mixed pair j, the offset difference between those two choices is exactly
    d_j=2^(2j) 3^(k-A_j-1).
Other pairs contribute fixed terms. For any nonzero frequency h mod q, conditional characteristic modulus is
    product_{j:mixed} |cos(pi h d_j/q)|.
This is the literal adjacent-bit Pascal interferometer, distinct from the paired-geometric gaps of Tao. The finite probe independently convolves the two-choice histograms and compares them to literal offset enumerations for six moduli. Factors are valid for composite q including primes with multiplicity because 2,3 are units.

A simple white-block lemma makes the Fourier estimate strong at growing q. Fix d>=1 and r=ceil(log_3 q)+1. Partition consecutive pairs into blocks of dr pairs, each with r subblocks of d pairs; a block is GOOD if every subblock contains a mixed pair. Choose one mixed pair in each subblock in order. At any two chosen consecutive indices i<j, j-i<2d and 1<=A_j-A_i<=2(j-i)<4d. Let z_i be the centered integer residue of h d_i mod q, nonzero since d_i is a unit. Then
    3^(A_j-A_i) z_j ≡ 2^(2(j-i)) z_i mod q.
Set eps_d=1/[2(3^(4d)+2^(4d))]. If every chosen phase had |z_i|<=eps_d q, each congruence would be an integer equality because lhs minus rhs has absolute value <q. Chaining would imply 3^(A_last-A_first) divides the first z_i by coprimality with 2. But A_last-A_first>=r-1, hence 3^(r-1)>=q, contradicting 0<|z_first|<q. Thus every good block contains a white mixed pair with factor <=rho_d=cos(pi eps_d)<1. This is a deterministic arithmetic statement, uniform in all frequencies, including nonprimitive h. It relies on the actual phase orientation from the offset coefficients, not an assigned stochastic phase.

Probabilistic averaging is only over the exact finite node. Realize that node by iid Bernoulli(t), t=k/n, conditioned on total k. Its probability is >=c_eta/sqrt(n) via Stirling. Before conditioning, pair weights are independent and mixed probability p=2t(1-t)>=p0=2eta(1-eta). A block's success probability is P=[1-(1-p)^d]^r, bounded below by [1-(1-p0)^d]^r. Disjoint block success indicators are independent BEFORE conditioning. The phase product modulus is pointwise <=rho_d^(number of good blocks); dividing the nonnegative expectation by the node mass establishes
    E_node |E_node[e(h c/q)|pair weights,tail]| 
    <= C_eta sqrt(n) exp(-(1-rho_d) [1-(1-p0)^d]^r floor(floor(n/2)/(dr))).
There is no claim of independent pair weights after the conditioning. The bound is also a uniform bound for Fourier correlations against arbitrary bounded weights measurable in the disclosed record.

Consequences:
1. For any fixed B>0 choose fixed d so gamma_d=-log(1-(1-p0)^d)/log3 <1/(2B) (for B small any suitable d). Then [1-(1-p0)^d]^r >= const_d q^-gamma_d. For all 2<=q<=n^B coprime to 6, the exponent grows >=c n^(1/2)/log(n+1). Fourier inversion gives expected conditional TV from uniform <= (q-1)/2 times the Fourier bound, hence O_A(n^-A) for every A. In particular joint CRT residues at any collection of pairwise coprime odd prime powers other than 3 with product <=n^B are genuinely uniform asymptotically, even given the pair weights in the expected conditional sense. Counts of residue zero are N/q*(1+o(1)) uniformly here. It is not appropriate to substitute simultaneous marginals for CRT product beyond the proven modulus budget.
2. A simple explicit stretched-exponential extension for t in [1/4,3/4]: choose d=ceil((log n)/16) with natural logs and 2<=q<=exp(n^(1/50)). Then p0=3/8, (1-p0)^d <= n^-lambda/16 with lambda=log(8/5)>0.32, so lambda/16>1/50. Since r=O(n^(1/50)), the block success probability is >=1/2 for all large n (union bound). Also 1-rho_d>=c 3^(-8d)>=c' n^(-log3/2); the number of blocks is >=c n^(49/50)/log n. The exponent is >=c n^(49/50-log3/2)/log n, with exponent ~0.43069. Fourier inversion over q<=exp(n^.02) still leaves expected conditional TV O_A(n^-A) for any A. More generally choose d proportional to log n and beta satisfying beta<c lambda and 2beta+8c log3<1 to obtain the same for q<=exp(n^beta). Constants can be impractically small; no finite numerical mixing rate asserted from this asymptotic alone.

This is an elementary growing-modulus result for the ACTUAL uniform offset ensemble, not for the arithmetic time orbit from a fixed seed. It is stronger than one-rail mixing, and supplies a conditional other-prime lamp. It does not extend to q exponential in n with this block proof; Baker shows precisely that the full D is at least that large up to polynomial loss. The deterministic lemma needs O(log q) selected phases per witness, and the good-block guarantee loses strength as q increases. No unearned uniform-full-modulus generalization is made.

## CY-07. Implications and the next unpaid test (PROVED reductions; central conjecture and full-modulus zero gate OPEN)
For q|D within the paid modulus range, q is coprime to 6. Every integer cycle offset must satisfy c≡0 modq; the previous theorem gives an other-prime sieve bound Z_(n,k)<=N/q*(1+o(1)) at fixed interior densities, with quantitative absolute Fourier error super-polynomial (indeed faster than the q growth in the explicit stretched range). Primitive positive cycle count is <=Z/n. This is a valid improvement over relying on only 2,3-place readout but leaves exponentially many candidates at near-critical nodes. No factorization of D into suitable small primes is assumed, and even if D has many small factors the theorem's simultaneous product budget is essential. Equidistribution modulo any q would NOT itself imply zero offsets never occur; for D the full distribution is necessarily sparse. A rare count alone is not a no-cycle proof.

The sharper target is the primitive zero-residue count P_(n,k)=0 for all nontrivial nodes, or a rigorous P<n criterion, after eliminating the repetition contributions by CY-04. For nonperiodic escape use exact pathwise seed/offset descent constraints, not merely negative average slope. The new block coordinates identify growing resonance strings and 3-adic pins but do not restrict all allowed infinite parity sequences on the positive integers; every finite allowed shortcut word is a nonempty 2-adic cylinder with arbitrarily large positive integer lifts. A theorem on whole-orbit escape must involve the fixed integer lift, and cannot follow just from a local finite forbidden-word argument.

The new phase product is a concrete analog of PY-07's nonnegative conditional interference. For other-prime cycle factors it is proved directly from binary pair swaps; for BBP's harmonic-prefix forcing the same pair-split independence and coefficient relations are *unproved*. A common mathematical design is not a common source theorem. Next probes: characterize the primitive offset-zero set via rotation and cyclotomic factors of D, improve near-critical sparse exponential-modulus Fourier bounds with signed cyclic rotations (or find a hostile family), and use complete fixed-lift trajectory constraints rather than repeating the weaker ensemble rarity estimate. On the 31 side, extend odd/even block studies to comparative families and attempt to constrain persistent resonance chains by actual positive units u, not a Haar law substituted for their values.

No Collatz convergence, RH, pi-normality, or physical dissipation is asserted. The empirical central exact-two observation through 80 remains Observed, not a universal theorem. Root repository suite unavailable in this connector-only checkout; standalone exact probes and decimal trajectory ledgers are independently replayed.
