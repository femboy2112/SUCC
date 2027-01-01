# PRINCIPIA RECYCLATIONIS HORIZONTIS
## Origin-sensitive co-terminal rewriting, silent secondary recharge, and the complementary clock

2026-12-30. Direct additive child of [RENORMALIZATIONIS HORIZONTIS BIPOLARIS #1193](https://github.com/femboy2112/SUCC/pull/1193), commit `61ec845aa6085e3cd9017cab2aa704dda66eb764`, retaining EA #1163, PP, native Gamma/Talisman and read-only Riemann–Zappa #1192 exactly as inherited. [Claim ledger](CLAIMS.md) · [implementation](recycling.py) · [validation](VALIDATION.md) · [receipt](RECEIPT.json).

**Target (Leah):** independently force sublinear fixed-source lag-one horizon recharge from the finite co-terminal correction budget, retaining all secondary carry.

**Verdict:** NOT YET PROVED. We find and prove a much sharper obstruction than primary exhaustion alone: for every requested recharge R≥1, an actual fixed-to-its-own-seed finite trajectory has a fresh recharge exactly R after exhaustion, while its complete capped co-terminal bank, including EVERY origin and EVERY admissible delay, has admitted nothing new. All observed branch labels, input depths and signed ternary loss are the same. Any fixed paid finite binary/ternary aperture can be identical across arbitrarily large R. This is not a hypothetical arbitrary pair; it is the same-source, lag-one carrier. Sources vary with R, so this refutes source-independent local payment, NOT a fixed-source global amortized estimate. We also derive a positive exact source-decreasing rewrite, characterize the entire corresponding dyadic rescaling family at the first switch, give a complete finite inverse-cone selector, and tighten the selected clock bound without assuming reciprocal summability. The new missing ingredient is explicit nonlocal, source-dependent control of repeated silent recycling, rather than more local event counts.

## RH-01. Marked chronological object and admission transport (PROVED)

Write T(x)=(3x+1)/2^a, a=v2(3x+1), x positive odd; m=(x-1)/2. PP words retain labels, V, P=2^V, H=3^n, odd carry C, half carry B=(C+H-P)/2, canonical U,W, and q. Their actual maps are

    m=P q+U,  m_n=H q+W,
    P x_n=H x+C,  P m_n=H m+B.

These are the marked arrow objects. Composition multiplies P,H and carries by C_(uv)=H_v C_u+P_u C_v and analogously B_(uv); an occurrence is (origin, elapsed word), not just x_n. A co-terminal seam is a pair of performed arrows landing at the same object, possibly at unequal depths; extending BOTH by the same actual suffix is a functorial transport of that seam. The normalized source comparison is A_seam q+B_seam as in EA-07, not an independently mutable label.

For fixed x and cut n define the full capped admission section (odd coordinates)

    S_n={(z,d): 1≤z≤x odd, 0≤d≤n, T^(n-d)(z)=x_n}.

The delay is d=n-j; extending the actual arrows gives S_n⊆S_(n+1). Origin projection O_n={z:(z,d)∈S_n} is nondecreasing and has at most (x+1)/2 members. Minimum source credit is E_n=(x-min O_n)/2, a nondecreasing integer ≤m. This preserves all admitted source IDs, not only the minimum. If the trajectory is injective, a given admitted z has at most one delay globally: unequal d,d' lead, by continuing the two actual realizations to the same rival clock, to equal states at two different original clocks. Hence S_n stabilizes as well on an injective trajectory. For an eventual period h, equality of phases is only modulo h on the recurrent tail, and raw delay marks can proliferate. No phase is dropped from the recorded finite census. Root and nonroot periods must not be conflated.

For a strictly smaller source z<x, any common INITIAL word prefix of rank V satisfies 2^V | (x-z)/2 by PP cylinder uniqueness. In particular 2^V≤m, and common rank is at most bit_length(m)-1. When the primary quotient of x is zero, its full performed prefix's canonical lower source is m itself. Rewriting only a later suffix while retaining that exact initial word cannot produce a strictly smaller origin, even when the new branch is legal at the local endpoint. If the rival word ends earlier, extend its actual chronology: it must still disagree within the exhausted prefix once the two full words are long enough. All new strict admissions after exhaustion necessarily cross early source cylinders. This is a global origin-contact condition, not a pointwise expenditure condition.

The checked co-terminal marks use BOTH actual words, quotients, C,B, and exact residuals:

    P_v(H_w x+C_w)-P_w(H_v z+C_v)=0,
    P_v(H_w m+B_w)-P_w(H_v (z-1)/2+B_v)=0.

The first equals twice the second. No common rank is assumed. Both raw integer carries remain in the receipt even when the residual is zero. The paid RHB aperture remains a separate read, not authorization to identify different origin IDs.

## RH-02. Complete inverse-cone selector (PROVED / EXECUTABLE)

For every performed odd arrow, T(x)+1≤(3/2)(x+1). If a positive odd state y can be reached from some z≤M in at most d turns, necessarily

    2^d(y+1)≤3^d(M+1).

At a reverse node y, with d≥1 remaining turns, a predecessor is z=(2^a y-1)/3, with y a unit at 3 and parity a even for y=1 mod 3, odd for y=2 mod 3. A necessary condition for z to have an ancestor under cap M within d-1 turns is

    2^(d-1)(2^a y+2)≤3^d(M+1).           (IC)

This bounds the otherwise infinite valuation alphabet. Enumerate precisely those exponents; verify the actual PP inverse, and recurse. At each depth accept every positive odd source ≤M. Depth zero is included; multiples of 3 have no positive odd inverse. By induction on d, no allowed ancestor is lost to the envelope; every returned word is actually replayed. A finite exact inverse cone enumerates all arrivals, including repeated arrivals on cycles. This is an alternative to enumerating the capped seeds forward, not a polynomial-time complexity claim. Worst-case size may still be exponential; never infer emptiness from an incomplete search. `inverse_census` and `bank_cut` return the canonical PP words, q and common-target seam. Independent literal forward censuses check completeness.

A supplementary exact rank gate, useful to cut candidate words: a word v of depth j, rank V', applied to z, has

    T^j(z) = (3^j/2^V') z+b_v,
    0≤b_v≤(3/2)^j-1.                    (ENV)

The additive bound follows by induction from a≥1, or summing each actual positive additive term. If y>((3/2)^j-1) and z≤M,

    2^V'≤3^j M/[y-((3/2)^j-1)].          (RG)

This is a necessary gate, never a sufficient admission. Use exact rationals. For strict smaller origins use M=x-2; for every origin including x use M=x. The hostile proof below uses the joint rank/depth/transverse ternary cylinder constraint rather than a marginal valuation law.

## RH-03. A positive origin-decreasing horizon rewrite (PROVED)

Take x with initial all-one rail of length L≥1. Exactly x=2^(L+1)u-1 with u positive odd. Let a≥2 be its first non-one letter. Consider the entire family of reduced origins

    z_d=(x+1)/2^d-1,   1≤d≤L.

Demand a same-clock co-terminal word v of rank V_v=V_w-d. This is an actual source-dependent dyadic rescaling, not merely an endpoint analogy. The common-terminal identity forces

    C_v=(C_w+(2^d-1)H)/2^d.              (DR)

If the rank/carry is admissible, the full ordered word is uniquely determined by AX1 / EA.labels_from_carry (recover successive first valuations from the carry after subtracting 3^(length-1), final letter from the declared rank). Check positivity, canonical source/target, and actual replay. The implemented selector enumerates all these d; it does NOT claim to enumerate rivals outside this specified family.

**First-switch completeness within this family.** At depth L+1 the original word is 1^L a, C_w=3^(L+1)-2^(L+1), V_w=L+a. The source z_d has initial rail 1^(L-d). The remaining rival word t must have length d+1, rank a, carry

    C_t=3^(d+1)-2.                       (DR1)

For d=1, the prefix-carry formula gives C_t=7=3+2^2, so t=(2,a-2). This is admissible exactly if a≥3. The actual source z_1=(x-1)/2 is positive odd and its initial L-1 ones realize the required coordinate. At the last two arrows, if x_* is the original state there, the sibling z_*=(x_*-1)/2 is odd and its 2-letter map is exactly

    2^(a+1) y=9 x_*+5,
    2^a y=9 z_*+7.

Its first valuation is exactly 2: a≥3 on the original second letter forces x_*=3 mod 16, hence (3x_*-1)/2 has v2=2. The second valuation is a-2 by the actual endpoint equality and its oddness. All intermediate states are positive. Thus

    1^L a  and  1^(L-1) 2 (a-2)

are actual co-terminal presentations of two distinct origins with rank drop one; the half-index source credit is (x+1)/4. This excludes all such x as least counterexamples. The rule has no finite cap and is not a fitted observation.

For d≥2, the first letter of t must have valuation e=1+v2(3^d-1)≥2. The remaining d-letter carry is at most 2(3^d-1)/4=(3^d-1)/2. But the minimum possible carry of ANY d-letter positive valuation word is 3^d-2^d (attained by all ones, with last label not affecting C). For d≥2, (3^d-1)/2 <3^d-2^d because 3^d+1>2^(d+1). Contradiction. When a=2, d=1 is also impossible, because the final label would be zero. This rules out the entire specified dyadic target family at this cut, not every conceivable co-terminal rewrite. In particular the difficult a=2 boundary is not concealed by postulating another rescaling.

The positive rule shows some secondary switches genuinely admit smaller sources; it does NOT say every switch must. Proving that some admissible nonlocal rewrite MUST eventually occur on every least-source path remains the selective problem.

## RH-04. Unbounded fresh secondary recharge under COMPLETE silence (PROVED FAMILY)

This is the decisive adversarial control. Fix R≥1. Choose an even L≥4 satisfying

    3^(L+2) = 2^(R+4)-7 mod 2^(R+5).     (S0)

Such L always exists. For k≥3, powers of 3 modulo 2^k have order 2^(k-2): v2(3^(2^j)-1)=j+2 for j≥1 follows by successive squaring (the next factor is 2 mod 4). They are precisely the units congruent to 1 or 3 mod 8 by order and cardinality. The right side of S0 is 1 mod 8. Lift its even exponent by the previous order at each additional bit, then add a whole period 2^(R+3) if needed to enforce L≥4. No large integer seed is needed to certify the modular existence.

Set x=2^(L+1)-1, m=2^L-1. The actual first L letters are 1, and the primary q becomes zero at cut L (previous cut q=1). In half coordinates m_L=3^L-1. From S0,

    v2(3^(L+2)+7)=R+4,
    3^(L+2)-9 = (3^(L+2)+7)-16,
    v2(3^L-1)=4.

Consequently the next TWO letters are exactly 2 (m maps to 3m/4 on the legal gate), and then

    m_(L+1)=3(3^L-1)/4,
    m_(L+2)=9(3^L-1)/16,
    m_(L+2)+1=(3^(L+2)+7)/16.

The all-one rail starting at this positive index has exact length v2(m_(L+2)+1)=R. Thus the real performed word, to N=L+2+R, is

    w=1^L 2 2 1^R.                       (S1)

The subsequent letter is not 1. All primary q and binary births are zero after L. At the lag-one comparison edge i=L+1, one label is 2 and the other 1. The before/after depths and signed loss are

    (a,b,u,v,U,V,t)=(2,1,1,1,R,0,2).

Indeed x_(L+1)=(3^(L+1)-1)/2, x_(L+2)=(3^(L+2)-1)/8, x_(L+3)=(3 x_(L+2)+1)/2. The second separation is -(x_(L+2)+1)/2, with v2=R, v3=0; the first separation is m_(L+1)/2, with v2=1, v3=1. RHB's switch law therefore deposits exactly R freshly recharged binary levels and signed ternary loss 2, strictly AFTER primary exhaustion. Both raw pair histories already have zero primary quotient at this absolute cut on the same chronology; there is no moved origin budget.

### Entire bank silence through N, including every delay

Let y=x_N. Its final two 2-letters' output states y_1,y_2 (at cuts L+1,L+2) are both 1 mod 3, and the preceding state x_L+1=2*3^L. The R trailing ones give v3(y+1)=R.

For any rival word with depth j≤N and source z≤x, put e=V'-j≥0 (excess rank). Its linear coefficient is (3/2)^j 2^-e. Classify the low-excess words that could reach y, using actual inverse positivity, not only their slopes:

- e=0: all ones. Their length is at most R by v3(y+1).
- e=1: one 2, all other letters 1. Its trailing ones must number R because the output of a 2-letter is 1 mod 3. The next inverse step (2) arrives at y_1=1 mod 3, so no preceding 1-letter is possible. Length R+1.
- e=2, one 3: let t be its trailing-one count. Output of a 3-letter is 2 mod 3, so t≤R-1. If t≤R-2, the state z' just before that 3 has z'+1=(8/3)(z''+1)-2, where z'' is the output of the 3 and v3(z''+1)≥2. Then v3(z'+1)=0: no preceding ones. If t=R-1, z''+1=(3/2)(y_2+1), hence z'+1=4y_2+2=3(y_1+1) has v3=1. At most one preceding 1. In either case j≤R+1.
- e=2, two 2s: the last 2 must immediately follow the earlier 2 with R trailing ones, since y_1=1 mod 3 admits no preceding 1. After reversing both, at most L leading 1s by v3(x_L+1)=L. At length N the word is precisely w; its affine inverse has unique source x. Any shorter candidate has coefficient ≤(3/2)^N/6.
- e≥3: coefficient ≤(3/2)^N/8.

For short low-excess words (j≤R+1), L≥4 gives (3/2)^(j-N)≤(2/3)^(L+1)<1/6. Thus EVERY candidate other than the actual full word has linear coefficient ≤(3/2)^N/6. All carry remains positive and the additive term is bounded above by (3/2)^j-1 via ENV, hence

    rival endpoint ≤ (3/2)^N (x/6+1)-1
                   < (3/2)^N x/4 ≤ y

because x≥31>12, and the actual w has total rank N+2. This rules out not just smaller sources but even the same source at a shorter clock. Exactly ONE arrival in the full capped cone through N: (x,N). If any earlier cut had a different admitted origin/delay, extending the same actual suffix to N would produce a second arrival. Therefore S_j={(x,0)} at EVERY cut 0≤j≤N. Total minimum credit E_j=0, and zero new origin/phase admissions after the initial mark. This proof is uniform for each finite family member and includes arbitrary competing inverse letters; no rank cap was imposed without the slope/carry bound.

**Consequence.** No source-independent bounded function of the local labels, exact input binary/ternary depths, signed ternary loss, zero primary quotient, and new capped co-terminal origin/delay credits can upper-bound fresh secondary recharge. Its input signature here is fixed, but R is arbitrary. In particular any inequality charging each recharge to new bank credits, with a uniform constant subsidy, is refuted even if it counts ALL admitted origins and delay innovations rather than just decreases in the minimum. The proof does not contradict an x-dependent initial subsidy: x grows with L. This family is not a fixed-source infinite counterexample, and does not refute Collatz.

### Full signed carry on the family

With P_L=2^L and H_L=3^L, the prefix C at cut L is H_L-P_L. For j=0,1,2 after the 2-rail,

    C_(L+j)=H_(L+j)+P_(L+j)-2*3^j P_L.

For 0≤s≤R through the subsequent 1-rail,

    C_(L+2+s)=H_(L+2+s)+14*3^s P_L-P_(L+2+s).

Retain B=(C+H-P)/2 and all signed C/B impulses with the actual PP rows; native Gamma is triangular and inverted on each lane (order 1, rate 3). The right-hand prefix is independently rebased at the next actual state; its P/H/C/B compose exactly with the anchor, and both signed differential lanes and impulses are retained and Gamma-inverted. No loss of raw secondary information is presumed from the zero admission current. Compact receipts hash full exact frames/rows/impulses; full mode emits them. This is arithmetic carry transport, not a quantum or thermodynamic energy claim.

## RH-05. Finite aperture blindness on the actual lag-one carrier (PROVED / TESTED)

At any fixed binary depth b and ternary depth t, choose R≥b and L≥max(4,t), possible by adding whole periods to S0. In the switch above write X=x_(L+2), Y=x_(L+3), x_*=x_(L+1), y_*=X. Then

    X=-1 mod 2^(b+1),   x_*=-5/3 mod 2^b,   Y=-1 mod 2^b,
    x_*=-1/2 mod 3^t,   X=-1/8 mod 3^t,   Y=5/16 mod 3^t.

All denominators in these displayed modular expressions are units at the indicated place. K=-2X for the (2,1) switch, so every raw operand in RHB.paid_aperture (both states, endpoints, signed differences, switch carry) has a fixed residue at these apertures. Actual outputs are not merged and the true positive binary recharge is R. A fixed paid Talisman epoch for (3,t) and independent binary reference report precisely the same clipped currents; finite zero binary difference is censored. This strengthens the prior arbitrary-pair alias to a real origin-conditioned self-lag family after primary exhaustion with complete bank silence. Two R values at b=t=4 are compared in the receipt with actual `masked_family` and underpayment/mutation controls. Unbounded R can be resolved by increased paid precision; the obstruction is fixed aperture and local factorization, not logical indistinguishability under all possible instruments.

## RH-06. Completed run recharge and the complementary clock (PROVED)

Let a_i be the actual valuation sequence on a fixed source, x_i and x_(i+1) distinct. A lag-one switch at edge i enters a maximal next rail with label b=a_(i+1), length ell≥1 and subsequent label c≠b. On a persistently distinct comparison the next rail cannot be infinite: the equality-letter transfer consumes at least one unit of finite u at every shared turn. At its terminal switch u=min(b,c), so the exact recharge at its entry is

    r_i=b(ell-1)+min(b,c).               (RUN)

This recovers the *entire* fresh recharge from an actually completed future run including the terminal cliff. In a finite tape that has not witnessed the next switch, that run decomposition is censored, although the actual raw delta gives its exact current depth. Do not infer a completed run or zero recharge from the censor. The final merger edge remains separate (its finite next depth does not exist).

For nonmerging prefix N write V_N=sum_(i<N)a_i, J_N=sum_(i<N) max(a_i-a_(i+1),0), and u_N=v2(x_N-x_(N+1)). These are native ranks, not random variables. With A_N the RHB recharge, exactly

    C_rank=V_N-J_N,
    A_N+J_N+u_0-u_N=V_N,
    2^(A_N+J_N+u_0-u_N)*x_N=3^N x_0 L_N,
    L_N=prod_(i<N)(1+1/(3x_i)).

Here C_rank is NOT the affine C. For nonroot lag-one x_N, 2^u_N≤|x_N-x_(N+1)|<x_N. Thus strict

    2^(A_N+J_N+u_0)<3^N x_0 L_N.         (CC)

This jointly budgets recharge and downward valuation variation, improving the separate upper bound when J_N is large. The code preserves both decompositions, actual C, B, real correction, and signed records. On a nonperiodic infinite fixed trajectory, integer determinism implies all x_i are distinct, so x_i→∞; by Cesàro, log L_N=o(N), without needing an independent proof that sum 1/x_i converges. This alone gives

    limsup (A_N+J_N)/N ≤ log_2 3,
    limsup J_N/N ≤ log_2 3-1

by RHB's A_N≥N-u_0+u_N. The exact finite identity also retains log_2 x_N-u_N, providing a tighter explicit trade-off with real growth. These are necessary rates on a hypothetical injective path, not independent termination bounds. For a hypothetical cycle the real correction has a different rate; do not apply Cesàro-to-zero to it. RHB's unconditioned stopped Dirichlet dichotomy still covers both.

## RH-07. The remaining fixed-source lamp (OPEN, not a wall)

The desired RHB-R is still A_N=o(N) on each fixed original source. It is equivalent to root capture at lag one. There are three precise obstructions to trying to derive it from the existing finite source bank by itself:

1. After q=0, a smaller-origin witness MUST disagree within the initial finite source prefix. It cannot be constructed by a later same-prefix local rewrite. This is a structural nonlocality in the exact PP cylinder, not just an implementation difficulty.
2. The fixed bank's minimum credit is bounded, and on an injective path ALL admitted origins/delays stabilize as proved in RH-01. A fresh RHB charge can nonetheless be arbitrarily large with zero new credit and the same local two-place signature, by RH-04/05. Hence no local factorization through this quotient supplies the desired estimate. Discarding the secondary carry to make the bookkeeping telescope would erase the actual hostile witness.
3. A fixed-source estimate may have source-dependent slack or depend on the full ordered secondary return history. Our hostile family changes x; it does NOT show repeated large silent recharge on any one nonterminating integer. There is a path/probe gap here, not a proved impossibility of finding a global argument.

A concrete sufficient new selector is the following: find an independently derived nonnegative source-specific secondary reserve P_x, and a time error e_x(N)=o(N), with

    A_N≤ K_x E_N + P_x + e_x(N),

or the analogous bound using all genuinely new source admissions, for the actual same-origin chronology. K_x and P_x may depend on x but must NOT be defined from the unknown stopping time, total recharge, or future orbit maximum. Equivalently prove a bounded/sublinear aggregate cost of completed silent renewal blocks RUN after the last genuinely new co-terminal admission, with full carry. For a least counterexample E_N=0 always, so any such independent bound kills it. A weaker constructive route sufficient for induction: show every positive cap-minimal path eventually admits at least one strict smaller-origin witness; RH-03 proves one class and RH-02 supplies the full exact witness selector. Need a universal origin-sensitive argument for the remaining class, not an assertion that a sufficiently large finite inverse search finds a witness.

**Next verdict-changing probe:** use the exact inverse-cone rank gate (IC/RG) and the ordered carry decoder (DR) on the original finite-prefix competing source cylinders over multiple secondary renewals. Test whether a fully retained compound block can be charged to a *new crossing of those origin cylinders* rather than to a fresh local recharge. Require a global source-index bound on total unpaid completed-run mass, with explicit distinct-cycle handling. Hostile 1^L 2^2 1^R blocks MUST survive without false correction, and actual late releases (27 and larger sources) MUST resolve with exact earlier rival arrival clocks. Any claimed selector that excludes the hostile prefix by a uniform silent-block bound is refuted. Source-dependent slack is allowed; it still needs proof and must not be silently replenished from the latest local endpoint.

No universal Collatz proof, no Riemann hypothesis or BBP normality conclusion, no probability law for branch weights, no claim of infinite observed work. This round turns the earlier speculation about secondary recycling into a disclosed failure of local budget factorization and supplies exact admissible alternatives/probes. RHB-R remains open.
