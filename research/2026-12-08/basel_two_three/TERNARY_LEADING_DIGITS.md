# The first two leading ternary digits give the exact depth at every clock

The [nested-gap estimate](TERNARY_BIRTH_DEPTH.md) applies to every incoming ternary state in its local argument. For the literal zero seed there is a stronger pointwise identity. Let A=⌊log₃(8n)⌋, n≥1, and let D_n be the exponent of 3 in the reduced denominator of U_n. Then

| Source condition | D_n |
| --- | --- |
| A even, or 8n≥2·3ᴬ | A |
| A odd and 3ᴬ≤8n<5·3ᴬ⁻¹ | A−1 |
| A odd and 5·3ᴬ⁻¹≤8n<2·3ᴬ | A−2 |

The projected denominator depth for 15U_n is max(0,D_n−1). The second row at 3ᴬ≤8n<2·3ᴬ reads the second most significant digit of 8n in base three: a leading 10 or 11 loses one rank, a leading 12 loses two. No n≥1 produces the otherwise empty small-A exception in the third row. The parity of A and at most two leading digits determine the ternary depth of the *entire* chronological past.

**Proof.** The exact zero-seeded state is the sum of 16^(n−t) w_j/a over every address a=8(t−1)+j≤8n, with j in (1,4,5,6) of weight (4,−2,−1,−1). For A even the only possible integer addresses of depth A are 3ᴬ and 2·3ᴬ. The former is present in lane 1 and the latter belongs to inactive residue 2. For A odd the former has inactive residue 3 and the latter has active residue 6. This proves the first row by its unique deepest address.

For the remaining cases A is odd and q=3^(A−1)≡1 mod 8. Write K=⌊8n/q⌋. There is no active address of ternary depth A. At level A−1 the allowed addresses uq have u=1,4,5 up to the cutoff K=3,4,5 respectively; u=2 is inactive and u=3 does not have that exact depth. After multiplying the sum by q and suppressing the common ternary unit 16ⁿ, their residues modulo 3 are 1,1,1 respectively, including their actual weights. Thus K=3 or 4 gives the second row.

If K=5, then A≥3. For the three actual times t=(uq+8−j)/8 at u=j=1,4,5 their residues modulo 3 are 2,2,0. Since 16 has order 3 modulo 9, the three contributions to q·16^(−n)U_n at this highest remaining level sum modulo 9 to

    (4−1/2)16⁻²−1/5 ≡ (7/2)·7−1/5 ≡0  (mod 9).

This extra cancellation matters. At the next level put q'=q/3=3^(A−2)≡3 mod 8. The address cutoff ⌊8n/q'⌋ is 15,16 or 17. Active multipliers not divisible by 3 are exactly 2,4,7,10,11. Their lane residues are 6,4,5,6,1 and weighted reciprocal residues mod 3 are respectively 1,1,2,2,2. Their sum is 2 modulo 3. All shallower terms contribute zero to q'·16^(−n)U_n mod 3 and the preceding higher-bank sum is divisible by 9 before division by 3. Hence D_n=A−2 exactly. This proves all cases.

In particular v₃(den(15U_n))=log₃(8n)+O(1) uniformly in n, strengthening the averaged bound for the original seed. At every sufficiently large clock multiplying the rational phase by three removes exactly one denominator digit. This proves a strong **finite-place** distinction between the actual rational sample and its triple. The possible vanishing of their continuous real Bernoulli gap difference remains a separate statement. The [probe](ternary_leading_digits.py) compares the leading-digit prediction to an independent modular evaluation of all chronological kicks and to the earliest exact rational inputs. Its omission of lane 5 deliberately breaks the third row and tests its sign.
