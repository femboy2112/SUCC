# PRINCIPIA SCUTI SCALARUM
## Bipolar chronological staircases, a one-excursion crossing theorem, and arbitrary finite suffix shielding

Additive child of FA-01–06, GB, OT, HF and RC signed reserve framework. Parent 46609a4bfd1c3ede82b21234f1a826e6148af429, draft #1138. Leah asks about chains of 8k+1 landing on further 8k+1 and continuing the fixed-source shield attack. At start of this child a search for SCALARUM BIPOLARIUM PR/branch returned no matching remote item; no claim to integrate an unlanded sister packet. Scope is the least-component minimum and shield geometry; HF already has the ground quotient, RC already has forward interval compiler and recharge examples. No imported source edited. Actual T(x)=(3x+1)/2^a, a=v2(3x+1), positive odds, root cut on first 1 (uncut atlas explicitly marked only). No universal Collatz proof.

## SS-01. Bipolar staircases and exact capacities

For x>1 odd, G(x)=(3x+1)/2 is actual iff x=3 mod4; D(x)=(3x+1)/4 is actual iff x=1 mod8. G fixes virtual -1; D fixes ground 1. Iterating the indicated affine branch gives

    G^h(x)=-1+(3/2)^h(x+1),
    D^r(x)= 1+(3/4)^r(x-1).

For nonroot x, h maximal consecutive G length is v2(x+1)-1, and r maximal consecutive D length is floor((v2(x-1)-1)/2). Proof: the signed distance to the respective pole after each step has exactly one or two fewer powers of 2. Operational admissibility of every step follows from the congruences, not just affine evaluation. Equivalently >=r consecutive D steps iff x=1 mod2^(2r+1), root exception: 1 has infinite uncut D loop, zero cut cost. >=h consecutive G iff x=-1 mod2^(h+1). Thus a staircase of r consecutive 8k+1 source states is not r+1 necessarily: terminal may leave the family. Examples 17->13, 33->25->19, 65->49->37, 129->97->73->55, 513->385->289->217->163.

On G, v2(x+1) falls by one and v3(x+1) grows by one, the prime-to-six core unchanged. On D, v2(x-1) falls by two and v3(x-1) grows by one, core unchanged. HF ground key (b+2m,q) exactly recovered on D; these are LOCAL modes about different origins, not one globally conserved charge. For fixed source floor m>1 and staircase beginning at x, last state decides non-descent along entire ground block: 3^r(x-1)>=4^r(m-1). This exact inequality includes floor/ceiling by integer comparison; no approximated logarithm needed. For a least exception m it is necessary at every such block, but later block can start far above m.

## SS-02. Switching words, exact unit equations and signed Gamma

If G-run is maximal with h>=1, write x+1=2^(h+1) q, q odd. Its peak p=2*3^h*q-1. D length r=floor(v2(3^h*q-1)/2), including r=0. Set t=(3^h*q-1)/4^r. Then

    3^h q -4^r t=1;
    z=1+2*3^r t.

v2(t) is 0 or 1 by maximality; t=2 mod3 because h>=1. If t odd, z=3 mod4 and next G length h'=v2(3^r t+1)>=1, with next odd q' defined by 3^r t+1=2^h' q'. If t even, it has v2=1, z=5 mod8 and next valuation >=3. With r=0 actual maximal G exit has t even. On an actual switch G->D, incoming p=2 mod3 (G output), so v3(p-1)=0, and outgoing v3(z-1)=r exactly. At actual D->G, outgoing z=1 mod3, so v3(z+1)=0. Neither ternary depth is an invariant through the switch. This is the exact reset, with both +/-1 present, not a projection or assumption of random regeneration.

Native Signal for w=1^h2^r:

    P=2^h4^r, H=3^(h+r);
    B=3^r(3^h-2^h), D=2^h(4^r-3^r);
    C=B+D=H+P-2^(h+1)3^r.

Pure G increments only B's raw lane and pure D only D's; the other still transported by homogeneous 3. This follows from native Signal.then, no lost compensating carry. Normalized B/H freezes through D, D/H freezes through G, both nonnegative within alphabet {1,2}. Full chronology and cumulative binary grade remain; h odd/even is the pair grade since all D edges even. Higher valuations can change the signed B lane, not modeled as ground. Use native GB gamma_receipt and its graded signed lanes, exact inverse, phases and actual word; 54 paid ternary Talisman reads (q,t,h,r,B,D across 9 switched histories) at actual admitted depth 2. They report residues, not full operands/lengths. Retain raw charges; do not claim binary conductor from historical odd-prime Talisman. Binary valuations read directly. Examples: 27 G1 ->41 D1 ->31 G4 ->161 D2 ->91 G1; all transitions actual. This is the two-pole regeneration seam, not a claimed seven-seam or Klein-quartic integration.

## SS-03. A one-excursion coefficient-crossing theorem (genuine new scoped descent)

Take a lawful prefix consisting of h>=1 consecutive G followed by ANY nonempty block v with each a>=2. Let P=2^V, H=3^n with n=h+len(v). Write R=3^len(v)/2^sum(v). For each a>=2

    T_a(x)-1=(3/2^a)(x-1)+(4-2^a)/2^a <= (3/2^a)(x-1).

Hence after initial growth and the rest of prefix,

    y-1 <= R * ((3/2)^h*(x+1)-2)
         = (H/P)(x+1)-2R.

If P>H then y-1 < x+1 (strict, since x+1>0 and R>0), so y<x+2. Odd integrality gives y<=x. Thus homogeneous contraction is sufficient for NON-INCREASE for this entire word family. If y=x, the actual word closes a cycle; injective orbit forces strict descent. This proves a restricted RC/CSTC-style crossing implication, not all words. Once another G occurs after the first non-growth block, the sign of the shifted carry changes and this specific domination need not hold. In particular a hypothetical least source in an injective escape channel must either never have a coefficient crossing or already have >=2 growth bursts before its first such crossing. The initial source must begin with G (if a>=2 it descends). In cycles, no assertion that least component source itself lies on cycle; equality does supply an actual closed witness. Later excursions begin at potentially higher x than the original floor m, so local descent below x alone is not a contradiction.

For pure pair v=2^r one has sharper full sign law. Write x=2^(h+1)q-1, z=1+2*3^r t and 3^h q-4^r t=1 (q,t integers; on actual switch q odd). Then

    (z-x)/2=1-delta,
    delta=2^h q-3^r t=((P-H)q+3^r)/4^r, an integer.

P>H -> delta>=1 -> z<=x. P<H -> delta<1 -> z>x. P=H impossible for h,r positive. The full carry is essential to this integer sign inference, and actual binary domain is essential to delta's integrality. An equality in contracting two-block form is possible iff gap=P-H divides BOTH 4^r-3^r and 3^h-2^h: solve the two equations

    3^h q-4^r t=1, 2^h q-3^r t=1;

    q=(4^r-3^r)/gap, t=(3^h-2^h)/gap.

If integral, positive odd q,t (odd numerator and denominator), giving genuine exact h G and r D, then cycle. Conversely equality yields these. In particular a two-block cycle requires 0<gap<=min(4^r-3^r,3^h-2^h) and divisibility, not merely near-rank resonance. No proof that all such pairs fail. Exact finite scan h=1..40,r=1..80 checks 3200 pairs: 2064 contracting, 1136 growing, zero cycle forms in that aperture. For each pair replay literal source deck at least via direct Signal, test two q values and sign. Separately 1700 actual arbitrary non-growth suffixes of lengths 1..4, initial h=1..5, labels 2..5 check the theorem and exact real bound. These are not universal cycle exclusion.

## SS-04. Real preload barrier and arbitrary finite suffix shields

The FA virtual-zero theorem gives protection for the first h all-one steps of a source m=-1 mod2^(h+1), m=0 mod3^d. The protection extends past that block, in a quite different way, by a real bound.

For every actual step,

    T_a(x)+1=(3/2^a)(x+1)+(2^a-2)/2^a,
    (3/2^a)(x+1)<=T_a(x)+1<=(3/2)(x+1).

The left inequality uses a>=1; the right holds by T_a(x)<=(3x+1)/2. Thus for every alternate integer source z with T^l(z)=y, z+1 >= (2/3)^l(y+1). If y+1 >= (3/2)^d*(m+1), no alternate predecessor at any length l<=d is smaller than m. This is a virtual-free REAL protection, even though the earlier growth block required ternary-zero shielding.

Let v=(a_1,...,a_s) be ANY finite positive valuation suffix, W_j=sum_{k<=j}a_k, and p_j=3^j/2^W_j including p_0=1. Fix any d>=0. Choose h>=1 satisfying

    (3/2)^(h-d) * min_j p_j >=1.

Such h exists, computed by exact rational comparison. For instance h>=max(1,d+2*sum(a_j-1)) suffices, since (3/2)^2>2 and each p_j=(3/2)^j /2^(W_j-j). For suffix using only a=1,2, sharper h>=max(1,d+#of twos) suffices, because (3/2)*(3/4)=9/8>1. The complete word w=1^h v has one binary source cylinder m=2U+1 mod2^(V_total+1) by native deck. CRT with m=0 mod3^d gives a full arithmetic progression; its least positive m>=3 because word begins with G. Every member realizes actual w, first h steps meet FA shield, and for every suffix endpoint y_j,

    (y_j+1)/(m+1) >= (3/2)^h p_j >= (3/2)^d.

Thus **every finite valuation word can be embedded as an authentic suffix of a history surviving the entire FA forward/sideways rectangle**, after sufficient all-one preload. The proof is exact and retains all carries; numerical tests are validation. This extends FA's all-one hostile family: arbitrary alternating ground/growth stairs, arbitrary high-a drops and repeated switches can be financed by changing the initial source and preloading sufficiently much. No finite pattern exclusion that ignores source-relative history can prove termination just by forbidding these suffixes within arbitrary finite rectangles. Not every word can occur at a least global counterexample, and the theorem concerns finite horizons only. The new family does not contradict SS-03: with sufficient preload, homogeneous coefficient crossing is delayed at all shielded suffix prefixes.

Finite probe exhausts all suffix words length<=3 on 1..4 for d=0..3, two actual source witnesses per word. Additional long mixed examples include (2)^8 1; six D, four G, seven D, high exit; alternating pairs; high valuations 15,7. At d40 and d100 use exact CRT construction and literal forward replay only, not full reverse enumeration. All smaller-ancestor exclusion at these large depths follows from theorem, not a claimed numerical search. Full words, actual states, P,H,C,B,D, and real lower bound profiles retained.

## SS-05. Fixed-source reserve and remaining obstruction

For an actual fixed m, initial h<=v2(m+1)-1 and original ternary shield d<=v3(m); no arbitrary prepaid credit can be minted by choosing a different initial residue. After growth block, normalized real preload R_j=(3/2)^(h-d)*3^j/2^W_j supplies the sufficient real barrier whenever R_j>=1. A ground step scales by 3/4, a growth step by 3/2, any high letter by 3/2^a. This exact ledger is multiplicative and does not erase carry (real actual height >= homogeneous lower bound). But it is not a nonincreasing resource: growth steps can recharge R. Falling below 1 is failure of this sufficient real shield, not proof of contact or loss of all protection. The virtual-zero all-one family and arbitrary suffix theorem choose new m as horizon changes. We cannot infer fixed-source regeneration from that family, nor rule it out by the finite depletion of v2(m+1) and v3(m) in the ORIGINAL source. New switches change pole and generate valuations via the unit equations of SS-02, and source-specific bounds on their renewal remain open.

The next useful discriminator: bound the cumulative authentic switch supply (h,r,h',q,t,q') for a fixed least-component source, exploiting the minimum-source inverse competitors and the exact cycle equalities; do not replace the two unit carries by homogeneous clocks or assume statistical independence. Collatz still equivalent to fixed-source merger-minimum frontier divergence FA-03. Neither arbitrary injective escape nor nonroot cycles with multiple growth bursts are excluded. No claim of numerical or physical coercivity beyond stated domains.

Reproduce: python research/2026-12-27/principia_scuto_scalarum/probe.py; python -m unittest discover -s tests -p 'test_*.py'.
