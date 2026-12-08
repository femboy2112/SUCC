# Read the original π orbit from a quantized path that misses its digits

Use the zero-seeded four-tap BBP source, the positive two-loop packet, and its rational truncation V_n at grade M(n)=4n−floor(log₄ n). The homogeneous completed output is X_n=16^{n−1}π before taking the fractional part. Let B=4^j≤n<4B. The [critical packet proof](../ordinal_carrier/CRITICAL_PACKET.md) and the vanishing positive completion tail give, uniformly on each such annulus,

    E_n=X_n−V_n=D(n/B)^(−1/2)+o(1),     D=√π/16.

All comparisons use ordinary unwrapped representatives until a circle or a bin is specified. An input to the decoder is **only the symbol** d_n=floor(256 V_n) mod 256, two hexadecimal digits of the rational model at time n. The calculation below requires neither the full model state, the clock index, the forcing values, nor true π digits as inputs once the stated late-time range is reached.

## Individual digits can be wrong at positive density

If E_n>1/16 and E_n<1/2, the true phase and the approximate phase cannot have the same first hexadecimal digit. For n/B<π away from the endpoint, this follows since 16E_n→√(π/(n/B)). Thus the lower fraction of first-digit mismatches on complete annuli is at least (π−1)/3. This is also a lower bound on the natural lower density: the forced part of each annulus comes first, so partial annuli do not lower the asymptotic bound. Formally use n/B≤π−ε, aggregate the complete early segments, then let ε decrease to zero. At two-digit resolution their bins differ at every sufficiently late clock since D/2>1/256. These statements use no assumption about normality.

If π is hexadecimal normal the exact first-digit mismatch fraction on full annuli converges to (4√π−π−1)/3. Indeed the slow coordinate t=n/B and the completed phase have limiting law dt/3 times Haar on [1,4]×the circle: normality gives the Haar limit on every fixed positive-length subinterval by subtracting prefix counts. With a uniform phase the probability of a different digit after a shift e∈(0,1/2) is min(1,16e). Integrating min(1,√(π/t)) proves the formula. This prediction is separate from the unconditional lower bound.

## A two-symbol observation of the model defect

For analysis only, put v_n=floor(256 V_n)/256 and a_n=X_n−v_n. The number a_n is between E_n and E_n+1/256. The bounds D/2>7/128 and D+1/256<59/512 give the eventual strict enclosure

    7/128 < a_n < 59/512.                                      (1)

Write z_n=d_n/256. Because X_{n+1}=16X_n exactly,

    G_n=16a_n−a_{n+1}=v_{n+1}−16v_n ≡ z_{n+1}−16z_n  (mod 1).

The correct representative has a fixed interval at **every sufficiently late clock**:

    3/4 < G_n < 7/4.                                           (2)

Away from the last clock of an annulus, 16E_n−E_{n+1}=15D(n/B)^(−1/2)+o(1) uniformly. At n=4^{j+1}−1 it tends to 7D. The added quantization term is between −1/256 and 16/256. Both 7D−1/256>3/4 and 15D+16/256<7/4, with a strict margin. This proves (2), including every cutoff jump. The observed winding can therefore be read by integer arithmetic,

    256G_n = 192 + ((d_{n+1}−16d_n−192) mod 256).

For K≥0 form the rational partial reconstruction
    P(n,K)=z_n+Σ_{j=0}^{K−1} G_{n+j}/16^{j+1}.
Telescoping gives the exact identity on the circle
    {X_n} = {P(n,K)+a_{n+K}/16^K}.                             (3)

The only unresolved term is the bounded *last* offset. Every intermediate quantization error cancels. The infinite positive-time symbol record therefore recovers {16^{n−1}π} exactly. A length-L record uses K=L−1 in (3). From (1) its arc of possible true phases has length at most (31/512)16^{−(L−1)} < 16^{−L}. Thus it gives a list of **at most two adjacent true L-digit words**, including wraparound. This is a per-record guarantee, equally valid for a distribution concentrated on a single exceptional clock. In particular the conditional Shannon entropy of the true word given a same-length approximate report is at most one bit, for any sampling law supported at late clocks. Irrationality ensures any specified fixed true prefix is eventually identified uniquely by more symbols. An effective first clock for (1)–(2) is unnecessary for the limit theorem; the finite probe checks its instances directly.

The circular discrepancy alone has an exact ambiguity. Increasing every lifted G by one gives the same discrepancies modulo one and changes the reconstructed orbit by the fixed phase 1/15. Both orbits follow multiplication by 16. The packet's amplitude interval supplies the winding choice and z_n supplies the reference phase. Ordinary fixed-lag differences of the packet and authentic trajectories can instead agree in density while their actual states stay separated, as proved in the parent packet. The observation port matters.

## How much entropy the rational report carries

Consider any stationary subsequential empirical limit of the lengthening records on complete power-of-four annuli, keeping t=n/B, the true phase y={X_n}, and the forward 256-symbol reports. Compactness and telescoping make the limiting dynamics the identity on t, multiplication by 16 on y and shift on the reports. A bounded shift of n changes t by o(1); annulus ends cost o(1). Its t marginal is uniform on [1,4]. Conditional on t the phase law is invariant for almost every t, by testing against continuous functions of t and y. Atoms of an invariant probability for multiplication by 16 must be periodic (recurrence of a singleton of positive mass).

At any fixed tick the limiting report is exactly floor(256{y−D/√t}) almost surely. The only obstruction could be a bin seam. The candidate values y=D/√t+j/256 mod 1 can be periodic for at most countably many t since D/√t is strictly monotone and the periodic phases form a countable set. Hence the invariant conditional laws give zero mass to all such seams for almost every t. Stationarity handles every finite word. The true canonical digit partition may put an atom at the circle endpoint in a limit; define its words from y itself using the half-open convention. Formula (3) holds in the limit as a circle identity with closed terminal bounds, so its two-candidate conclusion still applies to those words.

Write Z^L for L model symbols, Y^L for L canonical true digits in this limit. One has

    H(Y^L | Z^L) ≤ 1,       H(Z^L | Y^L) ≤ log₂(C(256L+1)²)    (4)

with an absolute constant C. For the second estimate fix the true word, writing y=(m+u)/16^L for 0≤u<1. The only other variable needed to determine all L model symbols is the static offset E=D/√t. For 0≤i<L their boundaries in the (u,E) rectangle are straight lines from

    16^{i−L}(m+u)−E ∈ (1/256)ℤ.

Each tick supplies O(256) lines intersecting the rectangle since the coefficient of u is at most 1/16 and the range of E is bounded. An arrangement of N lines has O((N+1)²) faces of all dimensions, by adding lines one at a time. The word is constant on each face with the given bin convention. This bounds its conditional support and proves (4), without stochastic independence. Entropies are in bits.

Divide (4) by L and take the stationary word entropy rate. **Every such limit has h(Z)=h(y)≤4 bits per physical tick** despite the 256-symbol port. In particular π is hexadecimal normal exactly when every one of these rational-report limits has entropy rate four. For the reverse implication, h(y)=4 forces every true radix word uniform by subadditivity. Haar is ergodic for multiplication by 16 by the independent radix-digit representation. In a joint limit with marginal Haar, the invariant conditional measures given t must consequently be Haar almost everywhere (extremality). This gives convergence on every fixed positive-length portion of an annulus. An arbitrary sequence of partial endpoints has a subsequence whose n/B converges; a last portion of vanishing length contributes negligible mass, and earlier full annuli can be summed geometrically. Hence all prefix empirical measures converge to Haar. Forward implication follows from normality on annuli. No entropy-four estimate for the authentic report is proved by (4).

**Provenance and tests.** The packet asymptotic and fixed-lag equivalence are inherited from [OS-09/10](../../2026-12-06/interferentia_ordinal_strands/PACKETS.md) and [#721](../ordinal_carrier/CRITICAL_PACKET.md). The two-digit winding decoder, matched-length list bound and equality of limiting entropy rates above are deductions on that source. The [exact finite reconstruction](packet_decoder_probe.py) keeps only the two model digits in the decoder, then compares lists to independently enclosed BBP and Machin digits and checks the winding mutation. A different packet scale, unknown winding or nonstationary limit with extra coordinates calls for its own identifiability proof.
