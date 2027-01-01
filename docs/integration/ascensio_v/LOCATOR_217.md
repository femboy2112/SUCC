# Locator 217 · The reflected kernel and the paid far mask

**Review verdict.** IP-05 identifies the fixed-width kernel exactly. IP-TENT compares the unmasked energy with branch stress. The limiting equivalence with the selected PS-04 far sum uses the paid cofactor transport and omitted-pair estimate from PS-02/03. SP3 gives a separate lower bound on the absolute deficit from maximal weight. The selected upper bound TARGET PS remains open. [Locator 217](https://github.com/femboy2112/SUCC/blob/52ae61d28721afcf42dc6316aaab008d1ef2da91/docs/integration/ascensio/LOCATORS.md#L37) · [Proof spine](https://github.com/femboy2112/SUCC/blob/e019958a68cdfd437445b188c298283f1c65bd19/docs/principia/PROOF_SPINE.md#L84-L100)

## Provenance and route

The frozen zero-based edge 217 records source `interpolationis:IP-05`, destination `main:docs/principia/SELECTED_PAIR_ESTIMATE.md#PS-04/SP3`, relation `equivalent_to`, and `proved: true`. Retain that historical entry. The reviewed route distinguishes the following source passages at commit `e019958a68cdfd437445b188c298283f1c65bd19`. [Frozen graph](https://github.com/femboy2112/SUCC/blob/e019958a68cdfd437445b188c298283f1c65bd19/docs/integration/main_xxxii/MATHEMATICAL_DEPENDENCY_GRAPH.json#L1765-L1772)

| Source passage | Git blob | Reviewed relation |
|---|---|---|
| [#946 IP-05 and IP-TENT](https://github.com/femboy2112/SUCC/blob/e019958a68cdfd437445b188c298283f1c65bd19/research/2026-12-17/principia_interpolationis/MANUSCRIPT.md#L208-L246) | `9f7952dc209a726a6dbe32ca549cbe84b40bf149` | Kernel identity and unmasked spectral comparison |
| [#749 PS-02/03/04](https://github.com/femboy2112/SUCC/blob/e019958a68cdfd437445b188c298283f1c65bd19/research/2026-12-07/principia_talisman_sweep/PRIMITIVE_CARRY.md#L36-L66) | `ebe7dd16def53bb581327011e9221ba0a8d7e6b5` | Exact cofactor carry evaluation on the far mask, with the hypotheses that transfer vanishing |
| [#752 SP3](https://github.com/femboy2112/SUCC/blob/e019958a68cdfd437445b188c298283f1c65bd19/docs/principia/SELECTED_PAIR_ESTIMATE.md#L72-L100) | `f3ca80cf2b8c86a3e803e86a85cb148a423d46d1` | Absolute deficit bound on the same masked observable, with a matching control |

## Exact kernel and optimal spectral constants

On the circle let $b\ge2$ be an integer, $a=1/b$, $d=\lVert t\rVert_{\mathbb T}$, and $G(t)=B_2(\{t\})$ with $B_2(x)=x^2-x+1/6$. By symmetry one can take $t=d$. If $d\ge a$, the two shifts give the ordinary quadratic second difference. If $d<a$, replacing $d-a$ by $d-a+1$ changes the corresponding polynomial value by $2(d-a)$. Thus

$$
G(t)-\frac{G(t+a)+G(t-a)}2=(a-d)_+-a^2,\qquad
K_b(t)=b^2\!\left(G(t)-\frac{G(t+a)+G(t-a)}2\right)
      =b(1-bd)_+-1 .
$$

This is PS-04's kernel at $q=1$. Its exact range is $[-1,b-1]$ and its circular Lipschitz constant is $b^2$. Write $G_{\rm pr}(t)=G(t)-b^{-2}G(bt)$, $\beta(\mu)=\iint G_{\rm pr}(x-y)\,d\mu(x)d\mu(y)$, and $\mathcal K(\mu)=\iint K_b(x-y)\,d\mu(x)d\mu(y)$. With the convention $e(t)=\exp(2\pi it)$, the absolutely summable coefficients of $G$ are $1/(2\pi^2h^2)$ for $h\ne0$ and zero at $h=0$. The primitive kernel retains precisely the frequencies $b\nmid h$. The tent multiplies each retained coefficient by $2b^2\sin^2(\pi h/b)$. Therefore

$$
c_b\beta(\mu)\le\mathcal K(\mu)\le C_b\beta(\mu),\qquad
c_b=2b^2\sin^2(\pi/b),\quad
C_b=2b^2\sin^2(\pi\lfloor b/2\rfloor/b).
$$

Both constants are optimal among circle probabilities. The density $1+\cos(2\pi h_0 x)$ is nonnegative and has only the nonzero modes $\pm h_0$. Choose $h_0=1$ or $h_0=\lfloor b/2\rfloor$ to attain the endpoints. For $b=16$, $C_b=512$. This proof includes every ordered pair, diagonal and multiplicity. [Green normalization](https://github.com/femboy2112/SUCC/blob/e019958a68cdfd437445b188c298283f1c65bd19/research/2026-12-17/principia_interpolationis/MANUSCRIPT.md#L27-L60) · [IP-TENT](https://github.com/femboy2112/SUCC/blob/e019958a68cdfd437445b188c298283f1c65bd19/research/2026-12-17/principia_interpolationis/MANUSCRIPT.md#L208-L246)

## Weighted deletion and transport

On $I_B=[B,2B)\cap\mathbb Z$ let $v_n,z_n$ be two marked phase readings of the same clocks, and $e_n=\operatorname{dist}_{\mathbb T}(v_n,z_n)$. Fix the same ordered-pair weights $w_{nl}\in[0,1]$ for both readings, with $B^{-2}$ normalization throughout. Define

$$
\begin{aligned}
L_w(v)&=B^{-2}\sum_{n,l}w_{nl}K_b(v_n-v_l),\\
E_w(z)&=B^{-2}\sum_{n,l}(1-w_{nl})K_b(z_n-z_l),\\
\rho_w&=B^{-2}\sum_{n,l}(1-w_{nl}),\\
\tau_w&=b^2B^{-2}\sum_{n,l}w_{nl}(e_n+e_l).
\end{aligned}
$$

The circle triangle inequality and the Lipschitz bound give $|L_w(v)-L_w(z)|\le\tau_w$. With $\mu_z=B^{-1}\sum_n\delta_{z_n}$, the full sum is $\mathcal K(\mu_z)=L_w(z)+E_w(z)$. The exact range of the kernel gives $-\rho_w\le E_w(z)\le(b-1)\rho_w$. Hence

$$
\begin{aligned}
|L_w(v)+E_w(z)-\mathcal K(\mu_z)|&\le \tau_w,\\
c_b\beta(\mu_z)-(b-1)\rho_w-\tau_w
   &\le L_w(v)
   \le C_b\beta(\mu_z)+\rho_w+\tau_w .
\end{aligned}
$$

The corrections are asymmetric because the maximum positive weight is $b-1$ and the minimum signed weight is $-1$. A constant cloud attains the lower deletion error $-(b-1)\rho_w$ for every mask when $v=z$, so full versus masked energy agrees uniformly over all phase clouds only if $\rho_w\to0$. On a fixed cloud the measured signed omitted contribution $E_w$ is the sharper condition. For example, two occupied phases at distance $(b-1)/b^2$ have zero cross weight. Omitting all cross pairs then leaves the sum unchanged even when they have positive limiting mass.

If $\tau_w\to0$, branch vanishing is equivalent to $L_w(v)+E_w(z)\to0$, and to $\limsup_B(L_w(v)+E_w(z))\le0$, since the full energy is nonnegative. The one-sided implication from $\limsup_B L_w(v)\le0$ to branch vanishing only needs $\limsup_B E_w(z)\le0$. The implication from branch vanishing to $\limsup_B L_w(v)\le0$ only needs $\liminf_B E_w(z)\ge0$. The full unsigned omitted mass is one way to pay both directions.

For the native PS-04 mask use $w_{nl}=\mathbf1_{S_B}(n,l)$. Here $v_n$ is the cofactor phase on the actual causal grid, while $z_n=\{16^n\pi/16\}$ is the completed phase. The authenticated first-clock integer correction preserves the circle reading. The cofactor rounding and positive tail give $e_n\le H_B^{-1}+(8B+1)^{-2}$, so $\tau_w\le 512[H_B^{-1}+(8B+1)^{-2}]$. The circular Lipschitz constant of $G_{\rm pr}$ is at most $1+1/b$. Applied termwise, it also gives $|\beta(\mu_v)-\beta(\mu_z)|\le 2(1+1/b)B^{-1}\sum_n e_n$, where $\mu_v$ is the cofactor cloud used in IP-05. With largest block length $M_B$ and $K=\lfloor B^{1/5}\rfloor$, the number of omitted ordered pairs is at most $B(2K+1)M_B$, including the two boundary blocks. The inherited prime-gap bound gives $M_B=O(B^{21/40})$ and $\rho_w=O(B^{-11/40})$. This pays the limiting IP-TENT/PS-04 comparison at fixed width on every integer shell. [Cofactor and completion](https://github.com/femboy2112/SUCC/blob/e019958a68cdfd437445b188c298283f1c65bd19/docs/principia/PROOF_SPINE.md#L22-L47) · [Paid transport and omissions](https://github.com/femboy2112/SUCC/blob/e019958a68cdfd437445b188c298283f1c65bd19/docs/principia/PROOF_SPINE.md#L70-L98)

For any fixed $h\ne0$ write $h=b^r h_0$ with $b\nmid h_0$. The two terms $\pm h_0$ in $\beta$ and the true radix shift give the quantitative shell consequence

$$
\left|\frac1B\sum_{n\in I_B}e(hz_n)\right|
\le \pi |h_0|
       \sqrt{\frac{L_w(v)+(b-1)\rho_w+\tau_w}{c_b}}
     +\frac{2r}{B}.
$$

The first term pays the primitive frequency and the second counts the shifted endpoints. Normality follows when the stated upper bound $L_w(v)\le o(1)$ holds on every integer shell, by dyadic subdivision of prefixes and the Weyl criterion. Conversely normality forces all fixed shell modes to vanish, so the summable fixed-width weights give $\beta\to0$ and the paid transfer returns TARGET PS. [Every-shell equivalence](https://github.com/femboy2112/SUCC/blob/e019958a68cdfd437445b188c298283f1c65bd19/docs/principia/PROOF_SPINE.md#L94-L102)

## Controls and SP3 scope

- **A masked upper bound can miss positive stress with exact chronology.** For $b=16$, the circle phases $8/255$ and $128/255$ form an exact two-cycle under multiplication by 16. Use its successive clock records and retain only odd-lag pairs. Their circular gap is $8/17>1/16$, hence each retained weight is $-1$. The normalized masked sum tends to $-1/2$, while the full sum tends to $\tfrac12(15-1)=7$. IP-TENT then forces strictly positive branch stress. This uses an arbitrary parity mask and a comparison orbit.
- **Vanishing branch stress can leave a positive masked sum.** Take the equally weighted $B$-point grid on the circle with $\gcd(B,16)=1$, so multiplication by 16 permutes it. The full primitive energy is at most $1/(6B^2)$ by its Fourier coefficients. Retain just the pairs with $K_b>0$. The grid average converges by the Riemann sum to $\int_{\mathbb T}(K_b(t))_+\,dt=(b-1)^2/b^2>0$. This control demonstrates the opposite implication's dependence on the omitted term.
- **SP3 bounds a different scale of the same sum.** The exact deficit per ordered pair is $15-K_{16}(t)=\min(16,256\lVert t\rVert_{\mathbb T})$. SP3 proves that the unnormalized deficit $15|S_B|-B^2 L_{S_B}(v)$ has limiting inferior at least $12-16\log 2>0$. If $L_{S_B}\to0$ and $|S_B|/B^2\to1$, the deficit is $(15+o(1))B^2$ and diverges, which implies SP3's bound. SP3's constant saving permits a normalized far energy near 15. [SP3 and hostile seed](https://github.com/femboy2112/SUCC/blob/e019958a68cdfd437445b188c298283f1c65bd19/docs/principia/SELECTED_PAIR_ESTIMATE.md#L72-L100)

The native same-force control proves the lack of converse with the actual prime-birth mask. Start at $-\pi/16$, so $U_n^{\rm lock}=U_n^{\rm literal}-16^n\pi/16=-T_n$ at every clock. The completed comparison stays at zero. Project to the same causal grids. Its cofactor difference at $n<l$ differs from $g_{n,l-n}=[r(n+1)-r(l+1)]/15$ by at most $H_B^{-1}+(l-n)/(10B^4)$ as in the pinned tail estimate. Those errors sum to $o(1)$ over ordered pairs. The mask removes $o(B^2)$ pairs with $g=O(B^{-2})$, so their comparison contribution is $o(1)$. With all locked distances eventually in the tent, the absolute deficit tends to

$$
8\int_1^2\int_u^2(u^{-2}-v^{-2})\,dv\,du=12-16\log2,
$$

using $r(n+1)=15/(64n^2)+O(n^{-3})$ and both orientations. Thus the bound is attained while $L_{S_B}\to15$. This control changes the entry while retaining the force and mask. The two-cycle control changes the mask and shows a different failure, namely loss of the upper-bound implication when omitted mass is left unpaid. [Tail estimate](https://github.com/femboy2112/SUCC/blob/e019958a68cdfd437445b188c298283f1c65bd19/docs/principia/SELECTED_PAIR_ESTIMATE.md#L55-L70) · [Same-force locked comparison](https://github.com/femboy2112/SUCC/blob/e019958a68cdfd437445b188c298283f1c65bd19/docs/principia/SELECTED_PAIR_ESTIMATE.md#L100)

Independent fraction arithmetic checked 39,520 kernel identities, 59,049 weighted transport and deletion comparisons, and the exact two-cycle control.

Record the kernel identity, the limiting transfer with its cofactor and omitted-pair costs, and the independent SP3 comparison as three relations. The missing estimate is the upper bound on the signed $1/16$-width tent over the authentic far mask, including the surviving tube and shoulder, uniformly on the prescribed shells. OT-08 addresses a separate log-prime-weighted route with its own normalization. [PS-04](https://github.com/femboy2112/SUCC/blob/e019958a68cdfd437445b188c298283f1c65bd19/research/2026-12-07/principia_talisman_sweep/PRIMITIVE_CARRY.md#L56-L66)

Run the compact exact kernel, transport and chronological-mask controls from the repository root.

~~~sh
python docs/integration/ascensio_v/locator_217.py
~~~
