# PRINCIPIA PHASIUM RECIPROCARUM — signed and fractional coupling of whole-block Collatz histories (RN-24–29)

2026-12-14 local date. Additive continuation on draft PR #930, preceding head 59f615ed5364f01083a2812b348a2f89606ef5ac, Main XXX base 4830c1eecf1cbe99955fafebd6b47a60b9930053. Author cue: pursue a source-conditioned whole-block certificate horizon; negative or fractional Collatz realized in phase with positive forward Collatz may inform arithmetic coupling across disconnected blocks. Steelman: keep actual positive roots, exact signed/rational companion words and place valuations; prove which same-phase histories cannot merge and which signed/fractional sectors competing positive inverse histories must occupy. Do not equate phase compatibility with physical coupling or positive graph connectivity.

Read AGENTS.md, [RN-22–23](BLOCK_ROOT_COMPILER.md), [RN-17–21](TERNARY_ROOTS.md), [RN-11–16](PHASE_TRANSITION.md), [NEGATIVORUM NV-01–05](../../2026-12-13/principia_negativorum/README.md), [NV-08–10](../../2026-12-13/principia_negativorum/PERIODIC_PARTITION.md), and [RADICIS RD-07–08](../../2026-12-13/principia_modulationis/radicis/README.md). Inherited: rational periodic parity compiler, signed shadows, mixed-place terminating representatives and negative-root graph-closure ghosts. New local targets: whole-block rational anchor as injective inverse-root address, exact competing-word denominator debt, the -5-to-Mersenne exit seam and unbounded literal block depth. The elementary affine and valuation methods are not claimed as new classical mathematics. No imported/archive changes, no literature-priority claim, no universal Collatz proof.

## RN-24 — rational periodic anchor of every complete block word [PROVED LOCAL]

Use the shortened map T(x)=(3x+1)/2 on odd x, x/2 on even x. Extend parity to rational numbers of odd reduced denominator by the parity of the numerator, equivalently to the localization Z_(2). A complete block is 1^r 0^s with r,s>=1, from odd to odd. RN-03's affine expression, on its legal domain, is

    B_(r,s)(x) = (3^r x + 3^r-2^r)/2^(r+s).

The inverse from any odd rational y is

    x=2^r(2^s y+1)/3^r-1.

This inverse is always a legal odd rational in Z_(2): 2^s y+1 is an odd unit at 2, so x+1 has valuation exactly r; after r shortened odd steps the state is 2^s y, which has valuation exactly s. This proves complete-block legality with no assumption of real integrality or positivity. The genuine B is the variable-time map when both runs are finite; the singular -1 and any other point failing to finish a run are not silently given a finite B value.

For a marked nonempty chronological block word w, put R=sum r, K=sum(r+s), Q=3^R, P=2^K. Composition gives B_w(x)=(Q x+D)/P. Start D=0,P=Q=1 and append each block by

    D_new=3^r D+(3^r-2^r)P, P_new=2^(r+s)P, Q_new=3^r Q.

The unique rational affine fixed point is

    c_w=D/(P-Q)=p/q in lowest terms, q>0.

Here D>0 is odd and a ternary unit, by the recurrence. P-Q is odd and a ternary unit (P and Q are distinct by unique factorization). Thus c_w is odd, q is coprime to 6, and p is a ternary unit. Inverting the marked word from c_w gives c_w; the preceding legal inverse proof shows it actually follows the complete blocks and returns. This is the whole-block specialization of NV-01, not a new proof of a rational-periodic point count. Its sign is negative when Q>P (expanding), positive when Q<P (contracting). Every legal positive realization of w satisfies, with the same reference and orientation,

    y-c_w=(Q/P)(x-c_w).

The displacement, not a fitted phase, is transported. If x!=c_w, with q fixed, Delta=q*x-p and Delta'=q*y-p, then

    Delta'=3^R Delta/2^K,
    v2(Delta')=v2(Delta)-K,
    v3(Delta')=v3(Delta)+R.

Both endpoints odd imply v2(Delta)>=K+1. Conversely this binary congruence implies the exact marked parity word and odd endpoint, since differences evolve as 3^b/2 until the last shortened tick. The real/2-adic/3-adic displacement ratios multiply to one, the inherited place ledger. No physical heat or force is inferred. In particular for a fixed reference word and actual x!=c_w, the largest number of complete repetitions is exactly floor((v2(Delta)-1)/K). This is a source-conditioned finite *phase-lock* budget, not a bound on subsequent phases or actual termination.

Fractional control: w=(1,2) has c=1/5; B(13)=5 and 5*13-1=64, 5*5-1=24=3*64/8. Both 13 and 5 are genuine positive integers, while their periodic reference is not. The reference is a legal rational clock, not a positive integer ancestor.

## RN-25 — ternary-root phase address is injective across inverse depths [PROVED LOCAL]

If x is a positive odd multiple of 3, then v3(x-c_w)=0 since c_w is a ternary unit. The terminal phase label obeys

    v3(q*y-p)=R.

This is an exact accumulation clock recovered from the endpoint and the rational periodic reference. It does not hold with zero initial valuation for arbitrary interior unit sources.

**Root inverse-address theorem.** Fix a positive odd unit endpoint y. Among all actual marked whole-block histories from positive ternary roots x to y, the pair (y,c_w) identifies at most one source and word, even allowing unequal block depths.

Proof: if c_w=c_v=c, the deterministic B orbit of c has a finite primitive period. Both marked words are whole repetitions starting at the same phase c. Since the terminal valuations both equal v3(y-c), their total growth R is equal. Each primitive period has strictly positive total growth, so the repetition counts are identical. The words, total K and inverse source are identical. No assumption of positive-integer convergence enters this argument. Conversely, given a rational periodic reference c with known primitive block word (R0,K0), compute R=v3(y-c). An address is admissible only if y!=c, R is a positive multiple of R0, and the candidate

    x=c+(2^K/3^R)(y-c), K=K0*(R/R0),

is a positive odd multiple of 3 with v2(x-c)>=K+1. These conditions suffice by RN-24, so the address is an exact decoder with a legality test, not a promise that an arbitrary rational c has known period. To restrict to the sufficient lane require x=3 mod4 as well.

A related same-phase statement holds for distinct starting phases of one known primitive periodic reference: if two root histories both follow that reference and end at the SAME reference phase c, then R=v3(y-c) is fixed. Read the periodic blocks backward from that phase until their cumulative positive growth reaches R. This uniquely determines the word if it exists, and hence the root. Distinct roots cannot merge while keeping the same reference and terminal phase. This is a phase-sector obstruction to reconnection, not disconnection of their true positive futures.

For two distinct candidate anchors c,d at a shared endpoint y, with root growth R,S respectively, the ultrametric gives

    v3(c-d)=min(R,S) if R!=S,
    v3(c-d)>=R if R=S.

Thus the anchors of competing histories have a necessary ternary phase compatibility. In rational coordinates c=p/q,d=u/v the test uses pv-uq (q,v ternary units). It can prune candidate anchor pairs inconsistent with a declared endpoint. It supplies a nontrivial cross-history constraint even when the histories have different block clocks. It does not supply an upper bound on the possible competing anchors.

## RN-26 — exact signed reciprocal companion and denominator debt [PROVED LOCAL]

Let x be a positive ternary root, w any actual finite complete block word leading to y, and choose a negative odd INTEGER reference endpoint c (not necessarily the periodic anchor c_w). Invert the SAME word from c to z. This is a legal rational negative path to c, since each inverse maps negative odd rationals to negative odd rationals. Write R,K for w. Then

    z=x-(2^K/3^R)(y-c).

The reduced denominator of z is exactly

    3^max(0,R-v3(y-c)).

Proof: the inverse formula has only powers of 3 in its denominator, and x is integral. Subtracting an integer cannot cancel a nonintegral reduced denominator. If V=v3(y-c)<R, the valuation is V-R<0 and z is genuinely fractional. If V=R then z is an integer ternary unit, since x is a root and the correction is a ternary unit. If V>R then z is an integer multiple of 3, a negative causal root. These are exact disjoint cases:

    R<V: negative integer root
    R=V: negative integer unit
    R>V: negative rational, denominator 3^(R-V).

This is an explicit operational meaning of negative/fractional arithmetic realized in phase with positive Collatz. It applies even to histories that are not repetitions of a periodic word. It is related to the NV-05 denominator gate but derives a new endpoint-relative classification of competing whole-block histories.

In particular the signed sector is not universally integral: for x=3,w its whole block (2,2), y=1 and c=-5, V=v3(6)=1<R=2, so z=3-(16/9)*6=-23/3. The marked rational path ends at -5. This refutes replacing every fractional companion by a negative integer without changing the word or terminal phase.

The companion is not an additional independent witness. It is an exact affine transport of the original marked word with a deliberately different endpoint. No negative trajectory crosses into positive states. A negative or fractional certificate cannot be substituted for a positive source certificate without exact inverse arithmetic and the original source mark.

## RN-27 — the -5 reference and the 27/31 phase seam [PROVED LOCAL]

The negative integer orbit -5 -> -7 -> -10 -> -5 in shortened time gives one complete block (2,1). Its block fixed point is -5:

    B_(2,1)(n)=(9n+5)/8,
    B_(2,1)(n)+5=(9/8)(n+5).

A positive odd n follows this block iff n=11 mod16, equivalently v2(n+5)>=4. Put d=v2(n+5), h=floor((d-1)/3). Then its first h blocks are exactly (2,1), with

    B^j(n)+5=(9/8)^j(n+5), 0<=j<=h,

and it exits that reference at block h+1. If n is a ternary root then v3(B^j(n)+5)=2j. This is a concrete source-dependent phase horizon. Each block spends three binary digits of displacement precision, adds two ternary digits and expands the actual real displacement by 9/8. A finite real source cannot remain in this fixed reference sector forever.

If d=3h+2 with h>=1, write n+5=2^d u, u positive odd. At the exit,

    m=B^h(n)=4*9^h u-5,
    r_next=v2(m+1)=2+v2(9^h u-1).

In particular the family n_h=4*8^h-5 has exactly h repetitions and then growth depth 5+v2(h), because v2(9^h-1)=3+v2(h) (factorization and the even-power lifting identity). For odd h, n_h is a positive ternary root in the sufficient lane; for even h it is not a root. h=1 is exactly 27 -> 31, with next growth depth 5. For odd h=3,5,7,9 the roots are 2043,131067,8388603,536870907 respectively. The family has arbitrarily long negative-phase block prefixes and unbounded real amplification along them, but eventual termination of these particular general n_h is not asserted.

At the literal 27 seam:
- 27+5=32, 31+5=36, exact -5 displacement ratio 9/8;
- 31's (5,1) block has expanding negative fractional anchor -211/179;
- the complete two-block word from 27 to 121 has anchor -2903/1675, since P=512,Q=2187,D=2903;
- its initial numerator displacement is 1675*27+2903=512*94, its terminal numerator displacement 1675*121+2903=2187*94. The ternary phase clock reads exactly 7, and v2(512*94)=10. The two-block reference differs from -5 by 5472/1675, with v3=2 and v2=5. These are exact arithmetic compatibilities, not a claim that a negative state physically drove the transition.

Now take a root n shadowing -5 through k blocks, with endpoint y. Any competing positive root x with arbitrary whole-block word w to y has a legal signed companion z terminating at -5, and RN-26 specializes to

    z negative root if R<2k;
    z negative unit if R=2k;
    z fractional with denominator 3^(R-2k) if R>2k.

Moreover

    x=z+lambda*(n+5),
    lambda=2^(K-3k)*3^(2k-R).

A strictly smaller source exists for this word exactly when

    (lambda-1)*(n+5)<-z-5,

together with the positive root/lane legality guard. This is a signed, source-marked alternative to comparing raw heights. E.g. if lambda>=1 and z>=-5 it cannot be a strict descent certificate. The formula does not rule out all other words. The three signed sectors partition potential reconnection histories by accumulated odd count, not by the number of whole blocks.

## RN-28 — unbounded actual block termination depth, despite finite signed-phase exits [PROVED LOCAL]

RN-21's arbitrarily deep accelerated witnesses collapse in one block. The following different construction proves that actual FIRST-HIT whole-block depth itself is unbounded, even on terminating members of the sufficient lane with arbitrary ternary divisibility.

For any h,H>=1 choose a positive root repunit y=G^t(1)=(4^(t+1)-1)/3, t>=1, satisfying

    8^h(y+5)=5*9^h mod 3^(2h+H).

Such t exists in one class modulo 3^(2h+H) by the FO-01 ternary odometer. Increase t by a period until the following n is positive:

    n=8^h(y+5)/9^h-5.

Then n is an integer divisible by 3^H, odd and 3 mod4. Since y=1 mod4, v2(y+5)=1, so v2(n+5)=3h+1. The actual first h blocks are precisely (2,1), by RN-27, and their endpoint is y>1. The repunit y has a single whole block to 1. Thus

    tau_B(n)=h+1.

Every intermediate source is >1: the first h blocks are strictly expanding on positive n, and y>1. Arbitrarily increasing t yields infinitely many distinct terminating witnesses for every h,H. These are explicit finite certificates, not presumed terminating arbitrary inputs. In particular no fixed maximum direct inverse block depth from 1, and no bounded number of actual whole blocks to the terminal state, covers the lane even among known terminating sources. This is distinct from RN-21's accelerated-clock common-future obstruction.

The exact phase-lock length is unbounded across roots; consequently a bounded function cannot drop by a uniform positive constant at each whole block of every positive trajectory (telescope along these prefixes). This is a restriction on bounded correctors, not on unbounded or source-dependent ranks. Crucial firewall: RN-25 excludes same-reference/phase rivals, but another signed/fractional reference may give a smaller source before h. Therefore RN-28 does NOT refute a uniformly bounded asynchronous whole-block minimum. That general question remains OPEN.

## RN-29 — exact finite whole-block horizon for 27 and source-conditioned next lamp [PROVED-FINITE]

For lane n=27, only 3 and 15 are strictly smaller positive lane roots. Their complete block histories are 3->1 and 15->5->1. RN-12 gives the exact 27 block history; its first hit of 5 is at block 16, and of 1 at block 17. No other endpoint in either smaller history occurs earlier. Hence RN-23's lane aperture satisfies

    K_h(27)=27 for 1<=h<=15,
    K_16(27)=15,
    K_h(27)=3 for h>=17.

This is an exact obstruction to any lane-only asynchronous certificate horizon <=15. It does not require testing or assuming any source larger than 27. The all-odd, all-root, accelerated and lane-block clocks give different certificates; never pool these without declaring the domain.

Finite census: all positive lane sources <=131071, including base 3, were replayed for twelve block clocks without assuming subsequent termination. For n>3 the number retaining K_h(n)=n is as follows (larger sources cannot improve a minimum below n):

    h :  1     2    3    4    5   6   7   8   9  10  11  12
    live:10835 7984 3980 2254 1393 903 600 435 308 220 167 126

No extrapolation to universal coverage or universal failure at fixed h. At h=12 the smallest survivor is 27, followed by 1407,2151,2751,3639 in this bank. The raw marked endpoints were computed with exact integer arithmetic and the census records the surviving source count and first five labels, not complete individual path certificates.

**Next lamp.** Use RN-25 to enumerate distinct periodic anchor addresses for an endpoint, RN-26 to split competitors by signed denominator debt, and RN-27's exact strict inequality as a source-conditioned filter. A successful general theorem must bound the required cross-reference transfer for actual selected roots, or prove a well-founded rank that decreases across phase exits. It is not enough to bound the residence time at any fixed reference: infinitely many reference changes or re-entries remain possible. In particular, a finite signed dictionary is not exhaustive over all rational anchors. A proposed uniform block-clock asynchronous horizon needs either a complete proof or a new analytic counterfamily with ALL competing reference sectors excluded. The new direct-depth counterfamily is not that counterfamily. Test against fractional -23/3, 27, long -5 shadows, previous -1 ghosts and 5n+1 mutants. Keep source, legal word, anchor, accumulated R,K, exact denominator and endpoint in a CUCC record.

## Ledger

| Result | Status and boundary |
|---|---|
| RN-24 rational periodic anchor / exact phase residence | PROVED LOCAL; inherited periodic compiler with explicit whole-block transport |
| RN-25 injective inverse-root address / cross-anchor valuation | PROVED LOCAL; known finite period and actual phase required |
| RN-26 signed companion and denominator debt | PROVED LOCAL; negative/fractional path is not positive termination |
| RN-27 -5 shadow / exact exit and competing-sector gate | PROVED LOCAL; fixed-phase, not global dynamics |
| RN-28 explicit arbitrarily deep terminating block paths | PROVED LOCAL; bounded direct depth REFUTED; uniform asynchronous bound OPEN |
| RN-29 exact 27 horizon and finite lane census | PROVED-FINITE; no uniform extrapolation |

## Executed validation

- signed_phase_probe.mjs: exact BigInt function executed in JS isolate, serialized remote source byte-matched blob 2086e489d7f697d5959d5d33ba47a5b9dd66e352. 5,461 ternary roots through 32767, 27,305 actual block words at depths 1..5 and injective endpoint/anchor checks, 81,915 rational reference block replays, 60,147 cross-anchor valuation comparisons (up to four previous distinct anchors per endpoint), 65,536 positive odd -5 shadow lengths, 2,341 exit identities, 40 explicit n_h controls, five materialized RN-28 witnesses with H=2, twelve exact finite lane census rows. Raw signed_phase_receipt.json. Standalone wrapper not independently run in a local full checkout.
- signed_oracle.py: separate Python stdlib Fraction and literal shortened parity implementation; disjoint root slab 32769..65535, 21,848 marked words, distinct endpoint/anchor pairs, independent inverse from -5 and denominator/valuation tests. Counts: 541 negative-root, 2,861 negative-unit, 18,446 fractional companions for this declared bank only. Exact 27 horizon and four independently replayed terminal-shadow witnesses. Executed Git blob b0f9d2f119bc0d0ad681d6eeb10128611cd2d0be matched remote. First run hit a too-short 10000 even-step safety guard on the fourth witness; widened to 100000 and reran the entire test successfully. Raw signed_oracle_receipt.json retains that limitation. Different method and holdout, not blind independent human review.
- Full checkout/provenance/root test suite/foundations/ordinal/Lean/hosted CI not established by this session. Draft review only; no main/sibling/archive changes or physical inference.
