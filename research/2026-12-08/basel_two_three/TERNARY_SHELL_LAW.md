# The chronological binary radix equidistributes every free ternary digit

Use the zero-seeded four-lane rational prefix U_n from [the leading-digit theorem](TERNARY_LEADING_DIGITS.md). In a complete shell let A=⌊log₃(8n)⌋, x=8n/3ᴬ∈[1,3), and sample the integers n in that shell with equal weight. Write H₁ for multiplicative Haar probability on 1+3ℤ₃, and H₂ for its translate to 2+3ℤ₃. As A increases through either parity, the full laws of 3ᴬ U_n converge weakly in ℤ₃ as follows.

| Parity of A | Complete limiting distribution |
| --- | --- |
| Even | H₁ |
| Odd | ½ H₁ + ⅙ (3H₁) + ⅙ (3H₂) + ⅙ (9H₂) |

Here kH means the image of the probability measure under multiplication by k. Thus after fixing the valuation and first unit digit supplied by the active lane weights, all higher ternary digits become jointly uniform under the shell average. The chronological power 16ⁿ traverses the unit residues. The measure concerns locally normalized rational numerators at the ternary place. It supplies no theorem equating their Haar law to the real circle distribution of the projected rational prefixes.

## An explicit map from a real significand to the local numerator

For each active j∈{1,4,5,6}, let c_j=16^((j−8)/8) in 1+3ℤ₃, well-defined by continuous exponentiation because 8 is a ternary unit. For integer s let e(s)=1 if s is even and e(s)=3 otherwise. For a∈{0,1} define

    F_a(x) = Σ_(d≥0) 3ᵈ Σ_(1≤u≤3ᵈx, 3∤u, j active) w_j c_j / u,
    j ≡ u e(a−d) mod 8.

Uniform convergence follows from the ternary divisibility of the d-th summand. At precision 3ʰ only d<h contribute, so F_a mod 3ʰ is constant on the half-open grid cells of width 3^(1−h). The first h leading base-three digits of x (using the terminating expansion at ternary rationals) determine its value there.

**Exact chronological approximation.** For all n≥1,

    3ᴬ 16^(−n) U_n ≡ F_(A mod 2)(8n/3ᴬ)   mod 3^(A+1).

Write each actual address as b=3^(A−d)u with 3∤u. Its time is t=(b+8−j)/8, so 16^(−t)=c_j 16^(−b/8). The latter factor 16^(−b/8) belongs to 1+3^(A−d+1)ℤ₃ by continuous exponentiation (or LTE). Multiplied by 3ᵈ w_j/u, every resulting error belongs to 3^(A+1)ℤ₃. The extra chart terms d>A also vanish at this precision. The formula retains all digits down to the constant ternary digit of U_n after undoing the prescribed scaling.

At an interior reduced triadic point u/3ᵈ, the one-sided jump is exactly 3ᵈ w_j c_j/u if j is active, and zero otherwise. At an integer use d=0. Only that one level can jump at the given point because each numerator u is prime to 3. Uniform convergence yields continuity elsewhere and right continuity everywhere. The observed x=8n/3ᴬ always has reduced numerator divisible by 8 and so avoids active jumps.

## Counting all the remaining digits

Fix h≥1 and A≥h−1. Set P=3^(h−1). Modulo 3ʰ the order of 16 is P since v₃(16^k−1)=1+v₃(k). Partition [1,3) into its J=2P grid cells. In each cell the chart modulo 3ʰ is fixed. For each r mod P the number of clocks in that cell with n≡r mod P differs by at most one from the real interval length in n divided by P. Thus the joint distribution of (cell,n mod P) differs in total variation from the independent product of the uniform grid and uniform residues by at most (JP+1)/(2S), where S is the shell's integer clock count. Indeed the expected ideal unnormalized count uses the real shell length M=3ᴬ/4, |S−M|≤1, and summing the componentwise errors gives an ℓ¹ bound JP+1 before normalizing by S. In particular the error tends to zero even for a varying h with 2h−A→−∞.

For any fixed x the independent residue sweeps 16ⁿ through the entire subgroup 1+3ℤ/3ʰℤ. Multiplication by F_a(x) makes the output uniform on the coset determined by its valuation and leading unit digit, with the natural reduction modulo 3ʰ. The [depth proof](TERNARY_LEADING_DIGITS.md) yields the leading residues of 3ᴰ16^(−n)U_n for D=v₃(den U_n). For A even, and for A odd with x≥2, the unique top contribution has residue 1. For the other odd-shell intervals the sum at the top surviving level is 1, 2, 2 in order. These are also the chart's first nonzero residues, either directly from its formula, or by sampling the dense set of sufficiently large fixed-parity shells in each constant residue cell. Hence averaging the coset laws over uniform x∈[1,3) gives exactly the table above. The domain lengths for the odd shell are 1 for [2,3) and 1/3 each for [1,4/3), [4/3,5/3), [5/3,2).

**Finite calibration.** The [independent modular-prefix comparison](ternary_shell_law.py) checks the chart through its full precision A+1, the finite coset TV bound on complete shells, and a mutation removing the lane-dependent chronological factors. The exact local law and its finite precision bound are analytic conclusions. The [rational locked comparison](DENOMINATOR_TWIN.md) explains which real implication remains open.

## Uniform digits at one clock and correlations between clocks

Write Z_n=3ᴬU_n on a complete shell and sample its S clocks uniformly. Fix a precision h≤A+1 and an integer window H. Outside O(3^h(H+1)) exceptional starting clocks, including the right endpoint, the chart at precision h has no boundary throughout the next H steps. Consequently, simultaneously for 0≤k≤H,

    Z_(n+k) ≡ 16^k Z_n  (mod 3^h).

For 3^h H=o(S) (and 3^h=o(S)) the exceptional fraction vanishes. At fixed precision and finitely many lags, the limiting law is therefore one draw Z from the table followed by its deterministic iterates 16^k Z. The one-time uniform law can coexist with complete time predictability once the current residue is known.

For example on even shells the event E={Z≡1 mod 9} has limiting mass 1/3. The limiting probability of E both now and k clocks later is 1/3 when 3 divides k and zero otherwise. The three residues follow 1→7→4→1. Thus the limiting local dynamical system fails the ordinary strong-mixing test, which would require these probabilities to tend to 1/9 as k grows. This is a direct source-specific discriminator between uniform occupation and loss of chronological correlation.
