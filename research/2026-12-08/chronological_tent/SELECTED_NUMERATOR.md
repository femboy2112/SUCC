# Two-place moving centers and the selected numerator

Use the Main XXVII indices. The zero-seeded register satisfies $U_n=16U_{n-1}+r(n)$, where $r(n)=4/(8n-7)-2/(8n-4)-1/(8n-3)-1/(8n-2)$. Its tail is $T_n=\sum_{i\ge1}16^{-i}r(n+i)$ and $U_n+T_n=16^n\pi/16$. At each clock $x_n=\{U_n\}=a_n+k_n/H_n$, with $H_n=\operatorname{lcm}(3,1,3,\ldots,2n-1)$, $0\le a_n<1/H_n$, and $k_n=\lfloor H_nx_n\rfloor$. The chronological carry is the integer $c_i=H_i(16a_{i-1}+\gamma_i-a_i)$, with $\gamma_i=r(i)$ for $i\ge2$. Use $\Delta f(n)=f(n+2)-f(n)$ throughout. [Authenticated source and carry](../../../docs/principia/PROOF_SPINE.md) · [MH-01/02](../../2026-12-07/interferentia_mixed_history/MIXED_CLOCK.md) · [TF-01](../../2026-12-07/interferentia_talisman/FRESH_RIGIDITY.md) · [SP1–3](../../../docs/principia/SELECTED_PAIR_ESTIMATE.md)

## A rational center with two exact limiting evaluations

**Paper theorem.** For $m\ge1$, set $J_n=16r(n+1)+r(n+2)$ and
$$
C_m(n)=\sum_{j=0}^{m-1}\frac{\Delta^j J_n}{255^{j+1}}.
$$
The center uses the finite injection tape through $n+2m$. The finite geometric identity $J=(\Delta-255)U$ gives
$$
 U_n+C_m(n)=255^{-m}\Delta^m U_n .
$$
The real completion is an eigenvector of $\Delta$ with eigenvalue 255, so $C_m(n)=T_n-255^{-m}\Delta^m T_n$. The authentic zero-seeded $U$ satisfies MH-01, hence $v_2(U_n+C_m(n))=2m-1+v_2(m!)$. The same rational sequence converges to $T_n$ in the reals and to $-U_n$ in $\mathbb Q_2$. Its exact binary valuation uses the selected history. Its real geometric identity holds with the same forcing at other seeds.

For $l=n+h>n$, put $g_m=C_m(n)-C_m(l)$ and $\theta=T_n-T_l$. The source integral $T_n=\int_0^1 t^{8n}P(t)/(16-t^8)\,dt$, with $0\le P(t)/(16-t^8)\le1-t$, gives
$$
 0<(-1)^{m+1}(g_m-\theta)
 =255^{-m}\int_0^1 \frac{t^{8n}P(t)}{16-t^8}(1-t^{8h})(1-t^{16})^m\,dt
 \le\min\left\{\frac{T_n}{255^m},
 \frac{(m+2)!\,8h\,16^m}{255^m\prod_{i=1}^{m+3}(8n+i)}\right\}.
$$
Adjacent rational centers enclose the exact moving center. The second estimate follows from $1-t^a\le a(1-t)$ and the beta integral. It supplies $O_m(h/n^{m+3})$ at fixed order. Tighter center information leaves the SP2 visit-count obligation intact.

For **even** $h$, the identical displacement has the binary signature
$$
 v_2(U_l-U_n-g_m)=v_2(255^{-m}\Delta_h\Delta^mU_n)
       =\kappa_m=2m+v_2((m+1)!)+v_2(h).
$$
Substitute $m$ steps of size two and one step of size $h$ in MH-01. Odd-lag extensions require their own valuation theorem.

## A sharp arithmetic test at the selected pair

Fix $B\le n<l<2B$, $h=l-n$, and write $H=H_l$. The PS-04 numerator is $R=[k_l-(H/H_n)k_n]_H$, with residues in $[0,H)$. Compute the future carry sum
$$
 F=\sum_{i=n+1}^l16^{l-i}(H/H_i)c_i,\qquad
 d=(H/H_n)\gcd(H_n,16^h-1),\qquad N=H/d .
$$
At every lag, $R\equiv F\pmod d$ because its full expansion adds $(16^h-1)(H/H_n)k_n$. For even $h$ supply $w\bmod Q$, with $Q=2^{\kappa_m+1}$ and the **oriented unwrapped winding**
$$
 w=(U_l-U_n)-(a_l-a_n)-R/H\ \in\mathbb Z .
$$
It includes the wrap used to place $R$ in $[0,H)$. A second necessary congruence is
$$
 R\equiv H(2^{\kappa_m}-w-a_l+a_n+g_m)\pmod Q .
$$
Indeed $w+(a_l-a_n)+R/H-g_m$ has exact valuation $\kappa_m$. All denominators here are odd. The additional register $w$ turns a binary prediction into a constraint on the real numerator. Its acquisition costs real-winding information even if only its binary residue is supplied.

**Exact integer test.** Chinese remaindering gives one residue $r_0\pmod {dQ}$. On any ordinary interval $[u,v]\subset[0,1)$ the number of candidate numerators with $R/H$ in the interval is
$$
 \max\{0,\ \lfloor(Hv-r_0)/(dQ)\rfloor-\lceil(Hu-r_0)/(dQ)\rceil+1\}.
$$
Split a circular interval at zero, count the seam once, and exclude $R=H$. For a radius $\epsilon<1/2$ the count is $2\epsilon N/Q+O(1)$ with endpoint error at most two. This applies to the original rational SP2 center, the adjacent enclosures above, and the wider shoulder. It counts precisely the solutions of the two constraints.

**Size of the odd constraint.** Uniformly for $B\le n<l<2B$,
$$
 \log\gcd(H_n,16^h-1)
 \ll \log(2h)+\tau(h)\sqrt{B\log(2B)}
 \ll B^{1/2+o(1)} .
$$
For each odd prime $p$ in the gcd, $e=\operatorname{ord}_p(16)$ divides $h$. For $e\le Y$, $v_p(16^h-1)=v_p(16^e-1)+v_p(h/e)$, by factoring the geometric sum at exponents prime to $p$ and applying the binomial expansion for powers of $p$. The low-order portion of the logarithm therefore costs at most $\tau(h)Y\log16+\log h$. For $e>Y$ each such prime satisfies $p\equiv1\bmod e$, $p\le4B$. At most $4B/e$ can occur per $e$ and each entire prime power in $H_n$ costs at most $\log(4B)$. Choose $Y=\sqrt{B\log(2B)}$. The standard $\tau(h)=h^{o(1)}$ bound follows since for any fixed positive $\eta$ each large prime costs $a+1\le p^{a\eta}$ and each bounded prime costs a constant times $p^{a\eta}$. The inherited $\log H_n\sim2n$ gives $\log N=2n+o(B)$ uniformly.

**Consequence for tracking.** At radius $\epsilon=h/[B^3(1+\lfloor\log_2B\rfloor)]$, or any polynomially shrinking radius of comparable logarithmic cost, $m=O(\log B)$ leaves $\exp(2n+o(B))$ candidate numerators at every even lag even after supplying the authentic winding residue and every future carry translation. The first depth $m$ for which a nonwrapping tube is shorter than one combined lattice period is $2n/(3\log2)+o(B)$, since $\log_2 Q=3m+O(\log(m+2)+\log(2B))$. Such a nonwrapping tube has at most one candidate. A wrapped tube can have two pieces. Taking $Q\ge N$ guarantees at most one candidate on the entire range. The logarithmic depth that recovers a fresh injection in TF-01 and this linear-depth test concern different unknowns. At linear depth the future tape and winding precision are explicit costs. Earlier order-$j<m$ congruences give no extra reduction when their exact centers have been supplied. The original satisfies all of them and the higher moduli are multiples of the lower.

The count is attainable in a declared comparison class. Allow an old-shell offset $z=u/H_n$ at $n$, propagated by the original injections thereafter. All gaps in the odd coset are attainable. For any finite binary precision $s$, each offset phase admits an unwrapped lift $z\in2^s\mathbb Z_2$ since $H_n$ is odd. If $s$ exceeds the finite tested valuations, the future signatures are preserved. The binary congruence makes the new winding agree modulo $Q$ whenever the new $R$ belongs to the combined progression. To construct such phases from clock zero one must allow the earlier common forcing changes in LC-04's ambiguity class. The strictly positive original forcing contract fixes the earlier path. Exponential candidate counts describe the information lost by the specified compression. The required signed bound still has to exploit selection inside the progression.

## What depth actually excluded the tube in finite originals?

The probe retrospectively supplies each zero-seeded numerator's two residues and asks for the **first** order whose combined progression has no point in the *fixed SP2 tube*. The finite sweep uses every positive even lag in each shell, with one orientation and no far mask. None tracked the original SP2 center on these particular shells. The direct rational moving-center and mixed-signature checks above independently validate the residue formula. The sweep prices the arithmetic discriminator given its input residues; it does not count the cost of measuring the winding.

| Shell $B$ | Actual pairs | Excluded by order $1+\lfloor\log_2 B\rfloor$ | First excluding order, minimum / lower median / maximum |
| --- | ---: | ---: | --- |
| 41 | 400 | 0 | 20 / 37 / 65 |
| 83 | 1,681 | 0 | 55 / 87 / 145 |
| 137 | 4,624 | 0 | 95 / 148 / 247 |

[One-carry occupation calculation](OLD_CARRY_OCCUPATION.md) · [Exact controls](selected_numerator_probe.py)

## A one-tick center and a parity bit at every lag

The concurrently developed [HG-02, PR #751](https://github.com/femboy2112/SUCC/blob/b4b60ef7ea8ddbe4159644bcb909517833d387f4/research/2026-12-08/interferentia_harmonic_dual_seam/HARMONIC_GREEN.md) proves the equal-step theorem, including odd steps. At unit step D=E−1 its statement is v₂(DᵏU_n)=k−1+v₂(k!) for every k≥1 and every authentic start n. It follows from the restricted 2-adic Taylor coefficients at n: the coefficient of degree j≥1 has valuation j−1, and the kth finite difference of the jth monomial at zero is k! times the integer Stirling number S(j,k). The first surviving term at j=k has uniquely least valuation.

**Mixed-lag deduction.** Let h≥1 and m≥1 be integers and put K=m+v₂((m+1)!)+v₂(h). Then

    (U_{n+h}−U_n−g) ≡ b · 2ᴷ (mod 2ᴷ⁺¹),
    b = 0 if h is even and m is odd, and b = 1 otherwise.

Here g is the oriented one-tick center C(n)−C(n+h), built with C(n)=Σ_{j<m}Dʲr(n+1)/15ʲ⁺¹. Dividing the mixed difference (Eʰ−1)DᵐU_n by the odd 15ᵐ gives the exact expression on the left. To prove the congruence, expand Eʰ−1=(1+D)ʰ−1. The first term hDᵐ⁺¹U_n has valuation K. Relative to it the jth term, 1≤j≤h, has valuation increment

    j−1−v₂(j) + v₂((m+j)!/(m+1)!) + v₂(binomial(h−1,j−1)).

All j≥3 strictly gain. If j=2 is present, its increment is v₂(m+2)+v₂(h−1). This is zero exactly on the stated parity tie. Two units at the lowest valuation add to zero at their leading bit. At that tie only the residue modulo 2ᴷ⁺¹ is claimed. The other parities give the exact valuation K. For h=1 only the first term occurs. This handles every positive lag at the same precision.

The odd chronological congruence and the measured real winding used above therefore also give a **one-tick decoder for all lags**. In the binary congruence substitute b·2ᴷ for 2^κ and the one-tick oriented center for g_m. The known real center has alternating rational brackets by the same positive-tail argument. In a late doubling shell, log₂ Q=2m+O(log B+log(m+2)), so the first order guaranteeing uniqueness throughout the full numerator grid is m=n/log 2+o(B), with natural log. Requiring the combined lattice spacing to exceed a polynomial tube width has the same leading threshold. The two-tick construction requires 4n/(3 log 2)+o(B) fresh **clock positions beyond the later endpoint** at even lag. The one-tick construction saves one quarter of that leading lookahead. This comparison holds the cost of reading the winding explicit. It does not measure total bit operations, and neither clock count predicts how often the decoded numerator is in the tube.

**Companion results and scope.** HG-01 shows that the conductor is the exact cumulative denominator envelope of the odd harmonic accumulator (with the initial factor 3). HG-08 proves exponential retention of the *unrounded* denominator. HG-09 proves that macroscopic shrinking-tube occupation forces macroscopic visits close to a bounded-period rational orbit. A large unrounded denominator is compatible with a close visit of its rounded cofactor. The four finite hits in this packet and their mixed-place decodings test precisely that distinction. Quantitatively bounding the frequency of those periodic visits on the actual zero seed would settle the narrow region, while the atomless fixed-width shoulder remains. [Companion moving-tube theorems](https://github.com/femboy2112/SUCC/blob/b4b60ef7ea8ddbe4159644bcb909517833d387f4/research/2026-12-08/interferentia_harmonic_dual_seam/MOVING_TUBE.md) · [Actual mixed-lag reconstructions](TRACKING_CENSUS.md)
