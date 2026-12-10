# The exact pole residue on the selected binary substeps and a linearly growing tripling bank

Let U₀=0 and U_n=16U_(n−1)+r(n) be the original rational BBP recurrence, x_n={15U_n}, B≤n<2B. Write λ_B for the equally weighted circle measure on the 4B readings {2^i x_n}, 0≤i<4. For integer J≥0 and the circle map T₃:x↦3x let τ_B=Σ_{j=0}^J c_j (T₃^j)_* λ_B with arbitrary real weights. The [selected reflection formula](SPECTRAL_SEAM.md) gives Res_{s=1} A_τ(s)=Σ_x τ({x})² for every rational finite grid. For an identically vanishing τ that residue is zero.

**Theorem.** For all sufficiently large B, let 0≤J≤⌊B/8⌋. The 4B(J+1) readings {3^j 2^i x_n} in this bank are pairwise distinct. Every difference of two distinct readings has reduced denominator at least exp(B/16), uniformly in the indicated labels. Thus

    Res_{s=1} A_(τ_B)(s)= (Σ_{j=0}^J c_j²)/(4B).

In particular the unweighted λ_B has residue exactly 1/(4B); its signed tripling defect λ_B−(T₃)_*λ_B has residue exactly 1/(2B). Every local time, digit substep and specified tripling row enters with its original multiplicity. For equal weights c_j=1/(J+1) the residue is exactly 1/[4B(J+1)]. These concern the raw rational sample. Passing to a weak limit before meromorphic continuation can change the result.

## Prime witnesses

Use natural logarithms and θ₁(t)=Σ_{p≤t, p≡1 mod 8} log p=t/4+o(t). This is only the fixed-modulus prime number theorem. Its errors are o(B) uniformly on any fixed compact range of t/B bounded away from zero. Uniformity follows immediately by taking the supremum of the relative error beyond the lower endpoint. The same-substep raw lag already has exponential denominator retention by [HG-08](../interferentia_harmonic_dual_seam/MOVING_TUBE.md); the following direct proof also controls different binary substeps and growing ternary labels. [Petrow, Introduction to Analytic Number Theory, Chapter 11](https://metaphor.ethz.ch/x/2018/hs/401-3100-68L/IANTnotes2018.pdf)

Order the pair by n≥m and put h=n−m. For large primaries p=1 mod8 with 4n<p≤8n−7, exactly one active address is divisible by p through clock n: p itself at t=(p+7)/8, in lane 1 of weight 4. No other multiple occurs since 2p>8n. The local primary coefficient of 15U_n is 60·16^(n−t)/p and all other terms are p-integral; multiplying by powers of 2 or 3 does not affect its local order. Taking a fractional part only subtracts an integer.

If h>m/16, take fresh primes of this class in (8m,8n−8]. Here 8m>4n since n<2B≤2m; every prime appears exactly once at n and is absent at m. Their full product divides the reduced difference denominator. Its logarithm is 2h+o(B), at least B/8−o(B).

If 0≤h≤m/16, use shared primes in (5m,7m]. For large B these are >4n and ≤8m−7; all occur exactly once in both registers. Their log product is m/2+o(B). For two labels (n,i,j),(m,i',j'), a shared prime can cancel in the difference only if it divides

    K=2^(4h+i)3^j−2^i' 3^j'.

This follows by reducing the two primary coefficients after dividing their common p-unit factor 60·16^(m−t). Unique factorization and 0≤i,i'<4 imply K≠0 unless the entire labels are identical. Removing any common powers of 2 or 3 is optional here. The product of canceling shared primes therefore has log at most log|K|≤(4h+3)log2+J log3. With h≤m/16 and J≤B/8≤m/8, the surviving log product is at least

    (1/2−log(2)/4−log(3)/8)m−o(B) > 0.18m−o(B).

In both cases the claimed B/16 follows eventually. Each surviving p enters the reduced denominator once and cannot be undone by any other primary. This proves the denominator and injectivity assertions. The residue formula follows simply by summing squares of the individual atomic weights, since different rows now have disjoint supports.

**Why there are four *binary* substeps.** Adding i=4 on top of i=0,1,2,3 invalidates uniform exponential denominator retention: 16·15U_n−15U_(n+1)=−15r(n+1), whose denominator divides the product of just four O(n)-sized addresses. At that boundary K=0 for the compared labels. Conversely, when J is allowed to grow without a proved bound the shared-prime cancellation estimate must be rechecked.

**Limits.** Distinct rational supports can approach the same real arcs. For J≥1 the raw measures λ_B and its triple are mutually singular at every sufficiently large finite shell. The separate limiting question concerns the continuous energy of their real difference. The exact finite pole residues do not ensure its vanishing or the holomorphy of the limiting Dirichlet series near s=1.

[Actual shell probe](selected_pole_residue.py) · [Receipt](selected_pole_residue_receipt.json)
