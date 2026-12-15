# PRINCIPIA TRANSITIONIS — patch birth, the 27/31 seam and reciprocal radix resonance (RN-11–16)

2026-12-14 local date. Continuation of [RN-01–08](README.md) and [RN-09–10](RECIPROCAL_CLOCKS.md) on PR #930, base Main XXX 4830c1eecf1cbe99955fafebd6b47a60b9930053, preceding research head 92db5ce16a17e5a96bc17d03c514f7cbdfb693f2. Author cue: 1 through 26 fill a local patch, 27 breaks out of it, 31 follows. Steelman: study the literal rooted forward patch under source activation in increasing integer order; distinguish a new patch from inherited amplification; identify an exact phase alignment mechanism and its general arithmetic family. This is a finite carrier-expansion transition and a congruence resonance, not a claim of a statistical-mechanical phase transition or physical field.

Provenance: read AGENTS.md and canonical docs/COLLATZ_FRONTIER.md lines 52–90 (the Main XXIX valuation obstruction for equal-height joins of long gap-one prefixes), RN-01–10, prior CONVOLUTIONIS, ROTATIONIS, MODULATIONIS and REDITUS as cited there. The latter's source firewall remains controlling. Classical antecedents: rooted functional graphs, elementary CRT and lifting of multiplicative orders, literal Collatz affine parity cylinders. No novelty priority claim. Main remained 4830c1e at the beginning of this continuation. No imported or archival files modified.

## RN-11 — forward patch birth and chronological ownership [PROVED LOCAL]

Use the ordinary map D(n)=3n+1 for odd n, n/2 for even n. For a seed that reaches 1 define its stopped orbit O(n), including n and 1 but no repeated 1 cycle. For a finite seed prefix all of whose members reach 1, put

    P_N = union_{1<=n<=N} O(n),
    d_N = |P_N|-|P_(N-1)|,
    P_0 = empty.

Every old patch P_N is forward closed except for the intentionally stopped edge at 1. For N>1, d_N is exactly the first hitting time of P_(N-1) by O(N), with zero if N is already in that patch. Proof: once the path meets any earlier orbit it has precisely the old deterministic suffix. Before that first hit, all states are distinct (the path terminates at 1). Consequently P_N minus P_(N-1) is a single simple directed path, not a disconnected set or a branching tree. For N=1 use d_1=1.

For an observed vertex v, define owner o(v) as the smallest positive seed in the certified prefix whose stopped orbit contains v. Later seeds cannot lower this owner. Along an edge v->D(v), o(D(v))<=o(v). The fiber o^(-1)(N) is the new path of seed N. In particular

    |P_N| = sum_{n<=N} d_n.

The patch is a rooted arborescence when edges point toward 1 (unique outgoing edge at each vertex except root, no other directed cycles). Its expansion is not the same observable as seed height, peak height or total stopping time. The owner reports use a declared source ordering, not an invariant ownership under arbitrary changes of that ordering.

An odd seed n divisible by 3 has no odd accelerated predecessor, and its only ordinary ancestors other than itself are 2^j n. Indeed 3x+1 is never divisible by 3, so every inverse step of a multiple of 3 must be doubling. No smaller seed can meet n. Thus for any certified prefix containing n, d_n>=1. This root birth statement does not imply a large d_n, nor does absence of a smaller predecessor exclude a later common future.

## RN-12 — exact 26/27/31 carrier-expansion census [PROVED-FINITE]

Literal ordinary path computation, stopped at first 1, gives

    P_26 = {1,2,...,26,28,29,32,34,35,38,40,44,46,52,53,
            58,64,70,76,80,88,106,160}.

There are 45 states, 16 odd, with maximum 160. The new path of 27 contains 95 states, 37 odd, before first joining P_26 at 46 on ordinary tick 95. The next tick reaches 23, its first state strictly below 27. Peak 9232 is obtained by activating odd state 3077; the full stopping time is 111 ordinary ticks. Thus |P_27|=140 and the maximum grows from 160 to 9232 (factor 57.7 exactly). The new path alone is larger than the entire old patch. Prior maximum nontrivial increment was 10 at seed 7. The prefix 1..26 is not a single path; it is a small merged rooted patch with multiple births.

The first block and ordinary path are

    27 -> 82 -> 41 -> 124 -> 62 -> 31.

Thus 31 is first reached at ordinary tick 5, its complete stopped orbit is the suffix of 27's, its ordinary stopping time is 106, and owner(31)=27. No source through 26 reached it. Seed 31 contributes zero new states. So 31 is timid *as a new source*, not as a forward amplifier. Its actual first whole block has large gain (RN-13).

The block-clock path is

    27,31,121,91,103,175,445,167,283,319,911,577,
    433,325,61,23,5,1.

There are 17 whole blocks and 41 odd activations. The first 15 blocks reach the old odd patch at 23; the ordinary path meets it one tick earlier at 46. The peak occurs INSIDE the block 911->577, not at its endpoint. The 319->911 block already has growth depth 6; the next one activates 3077 before compression. Thus the first two-block resonance opens the excursion but does not itself explain the entire maximum or the delayed return. Full marked r,q,s,m table and the 95-state path are preserved in phase_receipt.json. The patch expansion at 27 is a finite record, not unique globally: the same finite census through 1000 gives d_447=63, d_703=132, d_871=56.

## RN-13 — the exact two-block resonance aperture [PROVED LOCAL]

Use B, r=v2(n+1), q=(n+1)/2^r, s=v2(3^r q-1) as in RN-03. At 27:

    n+1=4*7, 3^2*7=63=2^6-1,
    B(27)=(63-1)/2=31,
    31+1=2^5*1,
    B(31)=(3^5-1)/2=121.

In digit-polynomial terms,

    N((1+z)^2 D_7(z)-1)=z D_31(z),
    N((1+z)^5-1)=z D_121(z).

The first convolution creates a binary all-ones payload, rather than destroying the growth coordinate. Minimal even-run compression s=1 leaves a deeper trailing-ones run in the next block. For comparison, B(15)=5 with r=4,q=1,s=4 and B(23)=5 with r=3,q=3,s=4. The latter strong compression gates return directly into the old patch. The first 27 block has affine linear gain 9/8; the second 243/64; their product is 2187/512 >4. The true two-block affine output retains its nonzero boundary term.

Exact phase cylinder: for positive odd n,

    (r_0,s_0,r_1,s_1)=(2,1,5,1) iff n=27 mod1024.

Proof: r_0=2 means n=4q-1 with q odd. s_0=1 gives q=3 mod4 and m=(9q-1)/2. The next r_1=5 and s_1=1 are equivalent to m+1=32u with u=1 mod4, i.e. 9q+1=64 mod256. As 9 is a unit mod256 this means q=7 mod256; this already enforces s_0=1 and odd q. Substituting gives the asserted n cylinder, both directions. Therefore 27 is its least positive seed and

    n=27+1024t,
    B(n)=31+1152t,
    B^2(n)=121+4374t=(2187n+2903)/512, t>=0.

This is a literal phase alignment in the residue character basis: the indicator is the finite Fourier projector (1/1024) sum_{j=0}^{1023} exp(2 pi i j(n-27)/1024). Under odd Haar reference the cylinder mass is 1/512, consistent with RN-07's total shortened length 9. It is NOT an independence theorem for selected integer trajectories. The cylinder identifies the first two chronological blocks only, not the entire future excursion.

Hostile control: in an auxiliary ordinary path census through 5199, the seeds 1051,2075,3099,4123,5147 in exactly the same cylinder have novelty increments 30,0,30,22,0 respectively. For example 2075 has peak 95956 but adds zero vertices. The phase cylinder alone does not force a patch birth or large novelty. Reproduce by accumulating a set of ordinary stopped path vertices in seed order and computing len(set(path)-patch) before patch.update(path); phase_oracle.py supplies the literal orbit routine. This auxiliary run is finite and separate from the main holdout receipt.

## RN-14 — arbitrary second growth depth from pure powers of three [PROVED LOCAL]

For any desired L>=1, there are infinitely many positive k such that n=3^k has first two blocks (r_0,s_0)=(2,1), (r_1,s_1)=(L,1). In particular k=3,L=5 gives the literal 27->31 seam.

Proof: for n=3^k with k=3 mod4, n=11 mod16, so first block r_0=2,s_0=1 and m=(9n+5)/8. To have m+1=2^L u with u odd and s_1=1 requires u=q0 mod4, with q0=1 if L odd, q0=3 if L even. Thus the exact condition is

    3^(k+2) = q0*2^(L+3)-13 mod 2^(L+5).

For d>=3, the group generated by 3 modulo 2^d has order 2^(d-2) and consists exactly of residues 1 or 3 modulo 8. Proof: v2(3^(2^j)-1)=j+2 for j>=1, by base 3^2-1=8 and repeated difference-of-squares with v2(3^(2^j)+1)=1. Every power is 1 or 3 mod8, a set of exactly that size. The target above is 3 mod8, hence has a unique exponent class e=k+2 modulo 2^(L+3). Modulo 16 the target is 3, so e=1 mod4 and k=3 mod4, as needed for the first block. All positive representatives of the class work. The class can be compiled by binary lifts, testing the two representatives at each higher modulus.

Thus there exist actual positive odd multiples of 3 with arbitrarily large two-block linear gain

    g_L=(9/8)*(3^L/2^(L+1))=(9/16)*(3/2)^L.

The true height ratio is strictly larger than g_L because both affine block offsets are positive. These seeds have no earlier upstream odd ancestor (RN-11); whenever their finite patch is certified, each is a genuine source birth. No uniform bound on the second growth depth or two-block height amplification follows from the first block (2,1), even on pure powers of 3. This is a universal counterfamily to that local-bound proposal, not a divergent orbit or proof that all the resulting vertices are new. The first phase mechanism is exact arithmetic; later source-specific recurrence and patch ownership remain separate.

The least positive k class representatives for L=1..8 are 15,11,51,99,3,195,323,1091. The period for L is 2^(L+3). For L=5: k=3 mod256. These values are obtained by modular lifts and independently by brute-force cyclic group checks, with materialized prime powers replayed through literal shortened steps.

## RN-15 — dual resonance: Mersenne endpoint and arbitrarily deep ternary source [PROVED LOCAL]

Let R>=5 with R=5 mod6, and M_R=2^R-1. Define

    n_R=(8 M_R-5)/9=(2^(R+3)-13)/9.

Then n_R is positive odd, n_R<M_R and n_R=11 mod16. Its first whole block is (2,1) and B(n_R)=M_R. The Mersenne endpoint has growth depth R and terminal s=1; B(M_R)=(3^R-1)/2. The condition R=5 mod6 is exactly the condition for an odd R to admit this r=2,s=1 predecessor, since 2^(R+3)=13 mod9 iff R+3=2 mod6. For odd R the maximal fixed-s=1 inverse growth grade is v3(2 M_R+1)=1+v3(R+1), by elementary LTE on 4^((R+1)/2)-1. The displayed predecessor is the fixed-s minimum when this valuation equals 2. For larger valuation RN-04 permits more transfers; do not identify the displayed predecessor with the global asynchronous minimum.

Now impose source depth h>=0. The additional condition 3^h divides n_R is exactly

    2^(R+3)=13 mod 3^(h+2).

By RN-05, 2 generates the units at every power of 3, so this has a unique R class modulo 2*3^(h+1), compatible with R=5 mod6. This yields, for every h and arbitrarily large R, an exact positive source with v3(n_R)>=h that feeds a Mersenne state of growth depth R in one small block. In particular h>=1 gives an odd root with no upstream odd predecessor. For h>=1, R=5 mod18, hence v3(R+1)=1 and the displayed r=2 predecessor is indeed minimal among s=1 predecessors. There is no claim of minimality across all s.

The same 27 seam is the first representative through h=3, since

    2^8-13=243=3^5,
    n_5=3^3=27, M_5=31.

At h=4 the least R class jumps to 329; h=5 to 1301, h=6 to 2759, h=7 to 7133 (also h=8). These are exact class representatives, not simulated Collatz orbits of these huge sources. The modular lift probe verifies h=0..18 and materializes R<=10000. The two constructions RN-14 (fix pure ternary power, tune binary depth) and RN-15 (fix Mersenne payload, tune ternary source depth) are reciprocal in their use of cyclic unit groups, not equivalent statements. They explain why 27/31 is an unusually small exact intersection of both arithmetic phase gates.

## RN-16 — what is and is not explained; next discriminating lamp

RN-11–15 survive with the stated scope. RN-12 is a finite exact graph certificate. The strong claim that a fixed two-block phase pattern determines global patch novelty is REFUTED by 2075 and 5147. The claim that (2,1) forces a bounded subsequent growth depth is REFUTED by RN-14. The claim that ternary source depth prevents entry into a deep binary growth run is REFUTED by RN-15. None excludes eventual compression or demonstrates positive escape. The Main XXIX join-depth lower bound concerns equal forward endpoints and explicit gap-one prefixes; RN-15 provides a new hostile family but does not automatically extend that theorem across the first mixed block.

The deeper open problem is a bound on first entry into P_(n-1) for the genuine source (or a smaller certificate from a different clock). Define the finite-or-infinite lower-source join time without assuming Collatz: first ordinary time at which n's trajectory meets the forward closure of seeds <n. This is conceptually the same observable as d_n when all smaller seeds and n reach 1. A finite join for every n>1 implies convergence by induction; conversely Collatz implies finite joins. This equivalence is not a new proof. It emphasizes the distinction between forward growth and unowned growth.

Next lamp: derive source-marked ownership bounds across a family of phase cylinders, especially RN-14/15. Build an inverse compiler for the actual old patch or for a legal smaller-source path, retaining both clocks and exact source marks. Test whether a multiblock phase pattern plus terminal carry/ternary depth yields a genuine bound on the duration of unowned growth. Pass: explicit smaller seed, replayed common endpoint, finite height/time budget. Fail: a proved family with no such certificate within the stated budget. Ambiguous: phase coherence, a large peak, a finite census or Haar average alone. Include 2075/5147 as same-prefix ownership controls and negative root / 5n+1 mutants from earlier packets. No universal join bound established.

Frodo follows the literal forward prefix; Sam keeps the old patch, source order, carry fields and both clock labels; Smeagol finds compatible inverse routes; Gandalf requires exact phase cylinder and strict smaller-source witness; Gollum confuses inherited amplification with newly owned geometry. CUCC retains the common endpoint and the actual ownership mark.

## Reproducibility

- phase_probe.mjs: exact BigInt ordinary patch census for seeds 1..1000; 999 joins, 167 odd multiples of three all born; 65,536 positive odd sources through 131071, exactly 128 two-block cylinder hits; 64 modular prime-power class checks through L=16; 16 odd Mersenne upstream controls. Executed function in JS isolate, serialized source byte-matched to remote Git blob 3a5ed92832bd3e74174374bbcfabe2d0a27672d0. Raw phase_receipt.json.
- dual_resonance.mjs: exact BigInt ternary exponent classes h=0..18, executed then source byte-matched, blob 46317e74ded2da3e912dd200df43d700fc396d51. Raw dual_receipt.json.
- phase_oracle.py: separate Python standard-library ordinary path oracle and literal shortened clock. Executed in local container, fresh disjoint 65,536-odd-source slab 131073..262143; exactly 128 two-block cylinder hits, 8 independent brute-force prime-power exponent checks and literal materialized prime-power block replays. Actual executed Git blob fbe487a6b8e4abc7851bc6afe22e36bef5f7c31b matched remote file; raw phase_oracle_receipt.json. Same-model author; different implementation and holdout, not blind independent proof review.
- Full repository provenance, root tests, foundations/ordinal probes, Lean and hosted CI not run/verified here. Additive branch, draft PR only. No universal Collatz, RH, pi normality, quantum or gravitational conclusion.
