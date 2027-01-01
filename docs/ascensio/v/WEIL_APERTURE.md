# Ascensio V · RM-05 support extension

The RM-05 Schur margin extends conductor-one positivity to a strictly larger interval while the active prime powers and period stay fixed. The derivative calculation below uses the fixed source bank at Ascensio IV and the audited initial bounds on both Schur matrices. [RM-05 source and boundary derivative](https://github.com/femboy2112/SUCC/blob/9969708741c8dc1da95605161d5696464e7faa7e/research/2026-12-16/principia_renormalisationis_multiclock/MANUSCRIPT.md)

## Fixed data

Let $L_0=139/100$, $L_*=7/5$, $P=6$, and $I_L=[-L/2,L/2]$. For $L_0\le L\le L_*$, the exact active prime powers remain $2,3,4$ because $\log4<L_0$ and $L_*<\log5$. All three translations have the same marked phase $t_n k\log p$, where $t_n=2\pi n/P$. The Fourier diagonal, its finite deficit bank and the first four image coefficients are constant throughout this interval of support lengths. The omitted odd-image bound stays below $10^{-16}$ because $a_4(P-L_*)>39$, the image coefficients decay geometrically in $j$, and each denominator factor in the image bound exceeds $19/20$. In the even sector all omitted images contribute positive squares. Both statements use the full form with its two poles and the zero extension to the containing torus. The condition $P>2L_*$ rules out spurious wrap.

Set $g=10^{-14}$ and $A=13/4-\eta-g$ with $\eta=0$ in the even sector and $\eta=10^{-16}$ in the odd sector, so $A>16/5$. Let $U_L$ and $V_L$ synthesize the fixed positive and negative bank functions restricted to $I_L$. As in the RM-05 lower form, $U_L$ consists of the four even image columns and is empty in the odd sector. $V_L$ contains the actual Fourier deficit columns in the corresponding parity and, in the odd sector, the four odd image columns. In each sector,

$$
Q(f,f)-g\|f\|_2^2
\ge \langle f,(A I+U_LU_L^*-V_LV_L^*)f\rangle .
$$

Write $H_L=AI+U_LU_L^*$ and $S_L=I-V_L^*H_L^{-1}V_L$. The audited initial margin was $S_{L_0}\succeq s_0 I$ in both sectors for $s_0=439/10^{16}$. This follows from the reserved $5\cdot10^{-14}$ minus the two exact row-residual bounds. The even and odd blocks have sizes 337 and 340. [Pinned initial receipt](https://github.com/femboy2112/SUCC/blob/9969708741c8dc1da95605161d5696464e7faa7e/research/2026-12-16/principia_renormalisationis_multiclock/certificate.json)

## A uniform derivative budget

The directed interval bank gives $\sum_{n\ge0}d_n<344$ for the Fourier deficits, with $d_n$ denoting the squared coefficient multiplying the corresponding normalized trigonometric mode. The exact upper endpoint from summing the squared coefficient enclosures is

$$
\frac{27239313785890417248530243696333}{79228162514264337593543950336}<344.
$$

At $x=L_*/2$, outward arithmetic bounds the squared norm of the evaluation vector of the even image bank by

$$
\frac{188035013267384364674704753161}{79228162514264337593543950336}
<\frac{12}{5}.
$$

It bounds the squared norm of the odd image portion by

$$
\frac{21276210253070919669952868679}{79228162514264337593543950336}
<\frac{27}{100}.
$$

The same bounds apply at all $|x|\le L_*/2$ by monotonicity of the squares of the hyperbolic sine and cosine on the positive half-interval. A normalized sine or cosine has squared magnitude at most $2/P=1/3$, including the smaller $n=0$ normalization. Thus the endpoint evaluation vectors $g_+(L)$ and $g_-(L)$ of the positive and negative banks satisfy $\|g_+(L)\|^2<12/5$ and $\|g_-(L)\|^2<344/3+27/100<115$. The same bound for the negative bank holds throughout $I_L$, hence $\|V_L\|^2\le 115 L_*$. These arithmetic upper bounds reuse the donor enclosures on the recorded source and the same deficit coefficients used to construct $S_{L_0}$. [Checker](https://github.com/femboy2112/SUCC/blob/9969708741c8dc1da95605161d5696464e7faa7e/research/2026-12-16/principia_renormalisationis_multiclock/certificate.py)

Each differentiable Gram entry is the integral of the product of two same-parity columns over $I_L$. Its derivative equals the product of the two column evaluations at $L/2$, since the two endpoints each contribute one half and the two products agree. Write $K_L=AI+U_L^*U_L$. The Woodbury expression for $S_L$ and the inverse derivative then give

$$
S_L'=-A^{-1}h_Lh_L^*,\qquad
h_L=g_-(L)-V_L^*U_L K_L^{-1}g_+(L).
$$

The finite-domain operator $U_L K_L^{-1}$ has norm at most $1/(2\sqrt A)$. Each singular value $\sigma$ of $U_L$ contributes $\sigma/(A+\sigma^2)\le1/(2\sqrt A)$, including zero singular values. It follows that

$$
\begin{aligned}
\|h_L\| &\le \|g_-(L)\|+
\frac{\|V_L\|}{2\sqrt A}\|g_+(L)\|\\
&<\sqrt{115}\left(1+\frac{13}{25}\right),\\
\|S_L'\| &<
\frac{115}{16/5}\left(1+\frac{13}{25}\right)^2
<84.
\end{aligned}
$$

Here $\sqrt{L_*(12/5)/(4A)}<13/25$. In the odd sector $h_L=g_-(L)$, so the same uniform budget applies. This estimates the derivative of a fixed finite matrix on coefficient space. The full supported function varies in a changing Hilbert space and remains unconstrained apart from the support and finite Gamma energy.

For $\Delta=L-L_0$, integrating the derivative gives $S_L\succeq (s_0-84\Delta)I$. If $s=s_0-84\Delta>0$, then $H_L-V_LV_L^*\succeq sH_L$ by applying the operator norm bound for $H_L^{-1/2}V_L$ to its adjoint. The same inequality holds for $s=0$. Therefore

$$
Q(f,f)\ \ge\ \left(g+\frac{16}{5}(s_0-84\Delta)\right)\|f\|_2^2
$$

as long as $0\le\Delta\le s_0/84$. At $\Delta=5/10^{16}$ this gives at least $1.6\cdot10^{-14}\|f\|_2^2$. At $\Delta=1/10^{16}$ it gives at least $1.2\cdot10^{-13}\|f\|_2^2$. Translation invariance includes all shorter supports. The bound has fixed conductor, period and source bank. Expansion across $\log 5$ requires a new prime mark, and cofinal positivity remains open.

## Direct certificate at full length \(7/5\)

A fresh directed residual verification certifies the whole interval through $7/5$ and yields a stronger bound there than the derivative budget. The deficit bank is unchanged. The restricted trigonometric and image overlaps are freshly evaluated at radius $7/10$, with period, phases, half-density, both poles, complementary parities and image debit retained. The interval arithmetic uses the pinned generator. For each parity a fresh untrusted NumPy factor proposes a dyadic rational matrix at scale $2^{54}$. Every matrix entry of the product is then computed by direct Python integer scalar dot products. Residual row sums compare against the full outward interval matrix on the common $2^{108}$ grid and include the outward enclosure of the diagonal margin. Each zero factor is rejected on an exact diagonal entry.

| Parity | Dimension | Exact maximum residual row sum |
|---|---:|---:|
| Even | 337 | $1612812814383675549/324518553658426726783156020576256$ |
| Odd | 340 | $2000201457045253711/324518553658426726783156020576256$ |

Both residuals are less than $6.2\cdot10^{-15}$. Subtracting them from the reserved $5\cdot10^{-14}$ gives the common bound $S_{7/5}\succeq 4.38\cdot10^{-14}I$. The full supported lower model consequently gives

$$
Q(f,f)\ \ge\ \left(10^{-14}+\frac{16}{5}(4.38\cdot10^{-14})\right)\|f\|_2^2
\ \ge\ 1.5\cdot10^{-13}\|f\|_2^2 .
$$

The new endpoint certifies the conductor-one form on all translated intervals of full length at most $7/5$ and all finite Gamma-energy inputs with that support. Its matrix calculation is an interval certificate on a finite bank of negative terms. The exact Fourier and image reduction pays for all other terms in the continuum form.

The checker reruns the directed entries and verifies the residual with integer dot products. The saved reference records one exact factor proposal. A different floating proposal is admissible when its rational certificate passes the same margin.

~~~sh
OPENBLAS_NUM_THREADS=1 python docs/integration/ascensio_v/weil_residual.py --full-length 7/5
~~~

## Direct certificate at full length $147/100$

A fresh extended-precision proposal allows the exact check farther along the same source era. The active shifts are still $2,3,4$. The rational tail check bounds the odd images below $10^{-16}$ uniformly through full length $3/2$. At that length the first omitted exponent is $38+1/4$. The positive exponential series gives $e^3>20$, $e^2>7$ and $e^{1/4}>5/4$, so the bound with the two denominator factors exceeding $19/20$ remains below the debit.

At $147/100$ the factor entries use scale $2^{68}$ and a reserved matrix margin of $10^{-15}$. Direct integer dot products give even and odd residual upper bounds below $1.1\cdot 10^{-18}$. Each rejects the zero factor on an exact diagonal entry. Both Schur blocks exceed $9.98\cdot10^{-16}I$. In the same continuum reduction this gives

$$
Q(f,f)\ge\left(10^{-14}+\frac{16}{5}(9.98\cdot10^{-16})\right)\lVert f\rVert_2^2
\ge 1.31\cdot10^{-14}\lVert f\rVert_2^2 .
$$

The larger aperture gives a smaller lower bound than the direct certificate through $7/5$. This establishes both stated fixed-aperture bounds, including shorter translated supports in each range. The factor calculation still shares the pinned outward interval generator. [Exact extended receipt](../../integration/ascensio_v/weil_extension_147_reference.json)

~~~sh
OPENBLAS_NUM_THREADS=1 python docs/integration/ascensio_v/weil_residual.py --full-length 147/100
~~~

## A failing lower model at full length \(3/2\)

Keep the original Fourier floor $13/4$, four image rungs and target analytic gap $g=10^{-14}$. At length $3/2$, an exact rational vector in the leading 39 even deficit coordinates, with later coordinates zero, has normalized $S$-Rayleigh enclosure

$$
\left[
-\frac{1503863969001}{79228162514264337593543950336},
-\frac{93991497935}{4951760157141521099596496896}
\right].
$$

Both endpoints are negative. The witness checks $S$ before subtracting a factor-verification reserve. The $g$ debit is already in its positive base $A$, as in the RM-05 lower model for $Q-gI$. The exact sign refutes positivity of this four-image lower model at the specified gap. It leaves the sign of the completed form and the availability of a different lower model open. The witness can be checked directly from its rational vector and the first 39 entries of the authenticated bank, with no floating factor proposal.

The witness also tests two distinct changes at this endpoint.

| Even lower model | Exact verdict for the same rational vector |
|---|---|
| Fifth positive image retained, original gap | Upper Rayleigh endpoint is negative and equals `-46995119721/2475880078570760549798248448`. |
| Four images retained, gap reduced to $10^{-15}$ | Lower Rayleigh endpoint is positive and equals `74661715682991/39614081257132168796771975168`. |

The fifth positive image leaves the original-gap lower-model obstruction in place. The reduced gap removes this witness. A full-matrix factor proposal with reduced gap and reserved matrix margin $10^{-15}$ failed, so this single witness supplies no positivity certificate at the reduced gap.

### A positive certificate at the smaller target gap

At full length $3/2$, keeping $P=6$, $\alpha=13/4$, the same three marked prime powers, four images, and the same odd debit, set the analytic gap to $g=10^{-16}$. The upper bound on the omitted odd images is $5811530282717/79228162514264337593543950336<10^{-16}$. A distinct exact directed residual computation at reserve $\delta=5\cdot10^{-17}$, with factor scale $2^{68}$ and direct integer scalar dots, verifies both parities. Both zero factors are rejected.

| Parity | Dimension | Exact maximum residual row sum |
|---|---:|---:|
| Even | 337 | $29494397014387298990275/21778071482940061661655974875633165533184$ |
| Odd | 340 | $86472824439840904016141/87112285931760246646623899502532662132736$ |

Both residuals are below $1.4\cdot10^{-18}$. Consequently $S\succeq 4.86\cdot10^{-17} I$ for the new lower model, and $A>16/5$ gives

$$
Q(f,f)\ge \left(10^{-16}+\frac{16}{5}(4.86\cdot10^{-17})\right)\|f\|_2^2
\ge 2.55\cdot10^{-16}\|f\|_2^2.
$$

The result covers every translated supporting interval of full length at most $3/2$ on the fixed-source finite Gamma-energy domain. The negative witness remains valid for the earlier lower model at the original gap $10^{-14}$, with either four or five positive even images. The local source estimate extends to this aperture, and cofinal positivity remains open.

[Exact reduced-gap certificate receipt](../../integration/ascensio_v/weil_extension_3_2_reference.json) · [Rational original-gap witness](../../integration/ascensio_v/weil_original_gap_witness.json)

~~~sh
OPENBLAS_NUM_THREADS=1 python docs/integration/ascensio_v/weil_residual.py --full-length 3/2
python docs/integration/ascensio_v/weil_original_gap.py docs/integration/ascensio_v/weil_original_gap_witness.json
~~~
