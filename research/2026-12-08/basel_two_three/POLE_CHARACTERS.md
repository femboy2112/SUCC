# The four pole characters give every original prime-primary cylinder numerator

Keep the exact folded masses m_(L,n) and their integer source numerators N_(L,n)=(16^L−1)m_(L,n) from the [threshold theorem](OBSERVER_MODULUS.md). At a prime p dividing 16^L−1 put s=v_p(16^L−1). All algebraic congruences below are in the integer ring of the unramified splitting field of D, modulo p^s. The resulting sum is an ordinary rational-integer class. Branch labels identify algebraic roots, rather than square-root signs selected after computing an integral.

**Character formula.** For any residue a mod L, represented by any integer, and n≥0,
$$
N_{L,n}(a)\equiv
\sum_{\substack{\alpha\in\{\sqrt2,-\sqrt2,1+i,1-i\}\\
                 \overline\alpha^{\,L}=1}}
         b_\alpha\,\alpha^{8n-a}\pmod{p^s},
\qquad
 b_{\pm\sqrt2}=-1,\quad b_{1\pm i}=1\pm i.
$$
Here the bar denotes residue-field reduction. A sum with no surviving pole is zero. Thus the algebraic spectrum of the generating germ supplies the **full** primary residue of the actual finite folded numerator, including its sign and clock.

For the proof at n=0 write G(y)=Σ_α c_α/(1−y/α). At either real pole c=−1/8 and at either complex pole c=α/8, as follows by substituting in c=(α−1)/D′(α). Multiplication of the length-L cyclic inverse by 16^L−1 gives the exact geometric multiplier
$$
\frac{16^L-1}{1-\alpha^{-L}}
  =\alpha^L\sum_{u=0}^{7}\alpha^{Lu}.
$$
A nonresonant pole has unit denominator on the left and contributes zero modulo p^s. At a resonant pole α^L≡1 modulo p^s, by the valuation identity proved in the threshold theorem. Its multiplier is therefore 8 modulo p^s. This also proves independence of the representative a on the surviving sum. Translation by 8n gives the claimed phase. In particular N_(L,n)(a)≡16^n N_(L,0)(a) modulo 16^L−1 for every L, also a direct consequence of the rational recurrence m_(L,n+1)(a)=16m_(L,n)(a)−Σ_j w_j 1_(8n+j≡a).

## Why 37 and 73 split at the same nine-clock threshold

For every odd multiple L of 9 the 37-adic and 73-adic sums each have exactly one term. At 37 it is the quarter-turn pole γ with γ²−2γ+2=0 and γ≡7 mod 37. At 73 it is the real-quadratic pole τ with τ²=2 and τ≡32 mod 73. They give
$$
N_{L,n}(a)\equiv \gamma^{8n+1-a}\pmod{37^{1+v_{37}(L)}},
\qquad N_{L,n}(a)\equiv-\tau^{8n-a}\pmod{73^{1+v_{73}(L)}}.
$$
Indeed 7 mod 37 and 32 mod 73 have exact order nine. At 37 the other complex pole is −5, with (−5)^9≡31 of order four; the two real-quadratic poles have even order since 2 has order 36. At 73, 2 has order nine, the opposite real pole has even order, and the fourth powers of both complex poles equal −4, of even order. Direct reduction gives v_37(16⁹−1)=v_73(16⁹−1)=1. The displayed laws show that ALL cells attain the two prime depths, via two different surviving poles. At L=9, ratio of neighboring cells recovers γ or τ in the respective finite field. This explains a specific asymmetry without using the decimal representations of these primes.

At 43 and L=28h with h odd, both real-quadratic poles have order 28, whereas both complex poles have order 56. To check this, ord_43(2)=14, and ord_43(−4)=14. Squaring the real poles and taking fourth powers of the complex ones now gives those two orders. The actual residue is zero on odd cells and −2·2^(4n−a/2) on even cells, modulo 43^(1+v_43(L)). Thus the two real poles interfere destructively on half the cells despite survival of both. The same statement up to the relevant precision holds at p=3 for L=4·3^k. Its two real poles have order four and the complex ones order eight. At p=5 for L=2·5^k precisely the complex pole congruent to −1 mod 5 survives. The signed ±6 check modulo five in RG-08 is the bottom digit of an exact single-character clock modulo 5^(k+1).

These are cylinder numerators. They read how the native address weights arrange on a periodic partition. An individual orbit-frequency statement for π would need to control the winding of its selected reciprocal register; none of the character identities supplies that distribution. The [full-precision probe](pole_characters.py) checks nonsplit real-pair cancellation and Hensel-lifted single-root formulas directly against integer numerators. In particular it tests 37² and 73², beyond the first residue-field cycle.
