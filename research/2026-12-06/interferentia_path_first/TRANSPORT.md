# PF-03/04 — two authentic pi paths, complementary prime ports and descent of the critical window

Use the exact path grammar in PATHS.md and parent #705/#704's HARMONICA critical window. Original d=16,p=4,a=0 remains canonical, p=1 calibration. No independent random prime clocks, no replacement of canonical BBP recurrence.

## PF-03. Same period, opposite fresh-prime channels

Set Q=P-Z/2, i.e.

    Q=(0,4,2,2,0,0,-1/2,0) in eight tap coordinates.

This is half the classical second 2pi source in #499/#504's notation. Both original P and Q have I=pi/16, both have zero seed, and their exact unwrapped trajectories satisfy 2(U^P_n-U^Q_n)=U^Z_n=-T^Z_n (for avoidance of ambiguity, the final equality is for U^Z_n). Thus 2(U^P-U^Q)=U^Z and U^Z=-T^Z, not an equality of finite forcing histories. Q is positive on (0,1] since 4t-(1/2)t^6>0. Q has a larger O(1/n) tail, so do not silently transfer P's O(1/n^2) individual tail bound.

For fixed B,d and genuine prime ell with 8(B+d)<ell<=8(2B-1+d)-7, ell odd, ell not dividing 16^d-1, every denominator in the eight-lane calculation through 2B-1+d is <2ell. Hence precisely one eligible denominator ell can occur, in lane j=ell mod8 at source time t=(ell-j)/8+1. The coefficient is nonzero in exactly one of P or Q: P for ell=1 mod4 (coefficients 4,-1); Q for ell=3 mod4 (2,-1/2). The other chart is ell-integral throughout. For the active chart W, the actual return difference D_n^W=U^W_(n+d)-U^W_n has fresh primary residue

    ell D_n^W = 0 modulo ell if n<t-d,
              = w_j 16^(n+d-t) if t-d<=n<t,
              = w_j (16^d-1)16^(n-t) if n>=t.

These are residues after multiplying an ell-integral product; rational half coefficient is a unit at odd ell. This is BC-02's genuine source formula applied to two distinct exact pi algorithms. The corresponding Z null chart carries the compensating residues. It is not independent evidence: both computations are constrained by an exact linear source path relation.

At the SAME original fixed prime-birth mesh H=H_B and block partition, write V_n^W=frac D_n^W and completed return R_n={(16^d-1)16^n pi/16}. Both charts converge to R_n in circular distance at rate O_d(B^-2) for fixed Q (P has the stronger inherited rate). For every i<j in the shell, the signed difference of the two unwrapped return differences is exactly

    (D_i^P-D_j^P)-(D_i^Q-D_j^Q)
    = (1/2) integral_0^1 t^(8i)(1-t^(8d))(1-t^(8(j-i))) Z(t)/D(t) dt.

Consequently the difference of circular pair distances is bounded by

    delta_pair = 64*33*d*(j-i) / [15*(8i+1)*(8i+2)*(8i+3)].

Indeed sum of absolute coefficients of Z is 33, D>=15, 1-t^k<=k(1-t), and integral t^(8i)(1-t)^2=2/[(8i+1)(8i+2)(8i+3)]. In particular the bound is O_d(B^-2) for the whole shell; H<=N<=B so H delta_pair tends to zero. A close-pair verdict may change only inside the corresponding thin annulus around radius 1/H. This is an exact cost of changing computational paths, not a proof that the annulus has small selected mass.

## PF-04. The complete positive critical-window field descends through genuine path rewrites

Fix the original chronological mesh and comparison partition of #704, with block length bound M and HM<=N<2HM. For any FIXED rational lambda write W=P+lambda Z; all these paths compute precisely the same I(P). Their completed return phases R_n are identical, while the pair-distance transport error is O_(d,lambda)(B^-2). Let c_n^W be the actual earlier distinct-block nearpair count at radius 1/H. Define the HARMONICA charge S_B^W and exponent X_n^W=log(1+c_n^W/M)/ell, ell=log H, as in #705 ZS-06. These are calculated on each true path, without inventing its own prime-birth partition.

Let m=ceil(log_b(2H)), q=b^m, p_w be the common completed-return m-cell distribution and r_n=1+# earlier points in the same completed cell. For sufficiently large B, any same-cell completed pair is strictly close in every fixed chart W under comparison; hence r_n<=M+c_n^W. Define the common nonnegative rank exponent

    Y_n=max(0,log(r_n/M))/ell <= X_n^W.

Since ranks in a cell of size L run from 1 through L,

    (1/N) sum_n log r_n = (1/N) sum_w log(L_w!).
    (1/N) sum_n log(r_n/M) >= D_m - log(q M/N)-1
                            >= D_m-log(2b)-1.

The first bound uses log(L!)>=L log L-L for L>=1, the second q<2bH and HM<=N. On the other hand, #704 HA-03's local-neighbor Jensen argument holds for any such chart: a raw nearpair has completed distance <3/(2H) for large B, so the neighborhood consists of at most 6b+3 cells. The same bound gives mean log(1+c_n^W/M)<=D_m+log(6b+4) (one may also use its slightly looser harmonic upper bound). Thus

    (1/N) sum_n |X_n^W-Y_n|
       <= [1+log(2b)+log(6b+4)]/ell.

For two fixed path choices W,W' this gives a common-index coupling with mean absolute exponent difference <=2 C_b/ell, C_b=1+log(2b)+log(6b+4). In particular the Wasserstein-1 distance of their empirical exponent laws is O_b(1/log H). This is stronger than equality of a single fixed-frequency statistic.

By #705 ZS-06 the critical-window function has uniform-on-compacts approximation

    F_B^W(u) = (1/N) sum_n int_0^(X_n^W) exp(-u v) dv
                     + O_K(1/(M log H))

for compact complex u set K. Each primitive has uniformly bounded Lipschitz constant in its real upper endpoint on [0,log(1+2H)/log H], since c_n<=N. The shared-rank coupling therefore proves

    sup_(u in K) |F_B^W(u)-F_B^W'(u)| = O_(K,b)(1/log H).

The onset of the asymptotic bound can depend on fixed d and the two gauges. No claim of uniformity over gauge parameters growing with B. All subsequential limit functions and the HA vanishing verdict are INVARIANT under the entire period-preserving rational eight-lane quotient, with one common fixed original comparison mesh. This pays path descent for the actual normality-sufficient instrument; it does NOT prove its value zero.

## Next arithmetic task

Use the canonical original path P and its complementary exact path Q simultaneously to derive a bound on the COMMON rank or on the common critical-window limit, retaining the actual zero-seeded unwrapped arithmetic, signed null bridge U^Z and common chronological pairing. A proof may use the uniquely summable original normalization and the complementary prime ports, but may not count their deterministic relationship as independent evidence, or infer mixing from identification of the angular period. The null carrier Z itself computes zero, has fresh prime denominator activity, and is a concrete rejection control for pure denominator arguments. The #706 compact twins are controls for the enlarged source class only; they do not satisfy the full path grammar. The target is the original period's digit dynamics, not the already solved period identity.

No source-selected all-shell bound has been established. TARGET HA, G_B=o(1), R0, pi normality and RH remain open. The important change in strategy is to prove path-invariant claims using source-native computational rewrites rather than seek more generic observation fingerprints.
