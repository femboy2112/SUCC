# MH-06 — A compact every-tick positive lag gate and certified finite readings

This is a concrete smaller-constant refinement of #742 CH-07, with the same logical objective as #741's one-width translated window and related #743 centered branch excess. The positive tent kernel is classical. The new source-specific feature is that the actual double-return quotients at an every-tick lag-2 port have an exact lag-index binary clock (MH-01). No need to keep the earlier stride-four width 1/65536 and step 1024. This improves constants and feasible probes, not the known asymptotic selected-source cancellation exponent.

Let b=16, x=pi/16, C=b^2-1=255, n>=1, and
    Y_n=D_n^2/b=(U_(n+2)-U_n)/16,
    y_n=frac Y_n,
    s_n=frac(C b^(n-1) x).
By MH-02, Y_n differs in the real lift from C b^(n-1)x by (T_n-T_(n+2))/16; its magnitude is bounded by 2/(16 n^3), a deliberately loose bound (indeed the moment estimate gives 1/(256 n^3)). The completed y-clock shifts under b exactly, and the raw y-clock follows it with a paid vanishing error. For EVERY n, every pair of integer local lag indices k,l with allowed clocks and k!=l,
    v_2(Y_(n+2k)-Y_(n+2l))=v_2(k-l).                  (MH-11)
Thus these differences are 2-integral and exactly isometric in lag; individual Y_n need not be 2-integral. Their odd denominator conductor retains (6+o(1))n for sublinear span by MH-03. Neither condition implies their real circle distribution.

For real t modulo one let Lambda(t)=b(1-b ||t||)_+, the nonnegative normalized interval overlap of width 1/b. It has integral one and maximum b. For every probability measure mu on the circle,
    int int Lambda(x-y) dmu(x)dmu(y)
      = b^2 int mu([z,z+1/b))^2 dz >=1.
The identity is just integrating the overlap length and the bound is Jensen. Fourier coefficients of the kernel are sinc^2(pi h/b), with zeros exactly at the nonzero b-divisible integers. Define
    C_(B,L)=1/(B L^2) sum_(n=B)^(2B-1) sum_(i,j=0)^(L-1)
                    Lambda(Y_(n+2j)-Y_(n+2i)).
The exact diagonal is b/L. The lag decomposition is
    C_(B,L)=b/L+(2/L^2) sum_(k=1)^(L-1) sum_(j=0)^(L-1-k)
               E_(B) Lambda(Y_(n+2j+2k)-Y_(n+2j)).
Each inner term is in [0,b], so replacing the shifted shell by the unshifted one costs at most 2jb/B. Hence
    |C_(B,L)-[b/L+(2/L)sum_(k=1)^(L-1)(1-k/L)
                      E_B Lambda(Y_(n+2k)-Y_n)]|
        <= 2b (L-1)(L-2)/(3 B L).                    (MH-12)
This is the exact original mixed source lag, with actual end-of-shell samples retained, not an assumed independent collision model.

As in CH-07 there is an iterated-limit equivalence
    pi normal in base16
      iff limsup_(L->infinity) limsup_(B->infinity) C_(B,L)=1. (MH-F)
If pi is normal, the nonzero integer multipliers C(b^(2j)-b^(2i)) of the actual completed earlier phase are Haar in every fixed off-diagonal term; the paid tail goes to zero. Hence at every fixed L,
    lim_(B->infinity) C_(B,L)=1+(b-1)/L.               (MH-13)
This is a conditional benchmark, not an independence assumption.

Conversely write mu_B for the unshifted raw y_n shell law. By convexity of the squared window occupancy, C_(B,L) bounds below the tent energy of the mixture of the local windows, whose law differs in TV from mu_B by O(L/B). The kernel is bounded, so for each fixed L, limsup_B tent-energy(mu_B)<=limsup_B C_(B,L). This also holds along a growing L_B=o(B) with error tending to zero. MH-F forces the shell energies to tend to one. Every weak subsequential limit mu is b-invariant, because the actual completed y-clock shifts exactly and the real tail vanishes, with one endpoint per shell charged. The kernel is continuous, so the energy of mu is one. Its nonzero primitive Fourier coefficients vanish (use the exact sinc-squared Fourier coefficients of the window overlap and the nonnegative Parseval sum). Invariance transports each integer frequency h to b h; dividing out powers of b shows all nonzero Fourier coefficients vanish. Thus mu is Haar. The completed return is the fixed nonzero integer multiple C of the original one-clock-shifted phase. Integer multiplication preserves and reflects normality: if the pushforward of any b-invariant subsequential source law by C is Haar, the finite covering implies the original law is absolutely continuous (the image of a circle null set under multiplication by C is null); invariance and Riemann–Lebesgue then imply Haar. This is the same rational multiplier argument as #725 RO-04. All shell laws Haar imply prefix normality by dyadic subdivision. Therefore the displayed equivalence holds with the stated order of limits. A particular growing schedule achieving C->1 is sufficient, not claimed necessary under arbitrary slow normality convergence.

## Certified compact experiments

compact_probe.py was executed locally with integer and Fraction arithmetic plus NumPy int64 arrays. No pi digit file, random digits or externally supplied pi value is used. The original signed four-pole series is enclosed by flooring each of its first N=66072 terms at scale 16^(N+4). The interval rounding charge is 4N+ceil(16^4/15)=268658 integer units (positive monotone original remainder, r(N+1)<1). Multiplying by C and extracting the earlier completed phase at the actual clock gives a 40-bit grid enclosure of width at most two grid units (asserted at every extracted clock). Paid raw/completed return error adds at most 2/(16 n^3). The tent is b^2-Lipschitz, so the exact integer-grid energy differs from the true rational energy by at most
    2 b^2 (2/2^40 + 2/(16 B^3)).
The entire calculation of the grid statistic uses integers and exact rational normalization. The largest NumPy partial sum is bounded above by (32768+510)*16*2^40<2^60, below the signed 64-bit limit; final weighted sums are Python integers. The direct lag expansion includes shifted windows, so no further boundary approximation is applied in these reported energies.

The small independent Fraction recurrence evaluates raw return states through 99, checks 89 phase intervals and independently integrates interval occupancy for 162 windows at B=17,37 and L=2,4,8. The finite uniform-grid and lock controls give exact energy 1 and 16; the deterministic periodic cycle 0123456789abcdef has uniform one-digit frequencies but tent energy 10986060915009244073/9838263505978427528 >1. These controls concern the instrument, not independent evidence of pi normality.

The following intervals for L=256 are outward-rounded to nine decimal places from compact_receipt.json. The conditional Haar benchmark is 1+15/256=1.05859375.
| B | certified lower | certified upper |
|---:|---:|---:|
| 256 | 1.048092514 | 1.048100146 |
| 1024 | 1.062755480 | 1.062755602 |
| 4096 | 1.056594574 | 1.056594579 |
| 16384 | 1.055324954 | 1.055324957 |
| 32768 | 1.058285168 | 1.058285171 |

All 15 shell/window combinations with L=16,64,256 are in the receipt. Values are not monotone. The finite observations are compatible with the conditional benchmark but prove no limit and provide no upper bound on future shells. In particular the new source constraints are NOT a proof of MH-F. The genuinely missing estimate is the off-diagonal triangular average of the real mixed return quotients, not their binary valuation or exact rational distinctness.

Research recommendation: retain this compact instrument as a diagnostic and attack the old-state phase in MH-3 via its exact source prime-residue/CRT dependence. Any claimed estimate based only on all-order valuation, large denominator size or a smooth real tail must confront MH-04's opposite-truth enlarged-source control. Any proof attempting a source shadow correction must pay MH-05's fresh forcing budget and establish a noncircular lift from the actual statistical witness. A filter that cancels the old variable also cancels the relevant completed phase. No selected-source saving, normality proof or RH proof.

