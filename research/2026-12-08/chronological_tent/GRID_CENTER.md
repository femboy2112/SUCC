# Resolve the analytic center below a chronological CRT cell

On the integer window $n<l\le 2n$, the Main XXVII true center is $\theta=T_n-T_l$ and the comparison grid is $H_l^{-1}\mathbb Z$, where $\log H_l\sim 2l$. Although $\theta$ is a difference of infinite tails, an alternating rational expansion has a certified sub-cell error uniform on this entire window. It applies also when the window is restricted to the pairs in a doubling shell. See the [two-injection correction at short precision](HARMONIC_SEAM.md) and [original cofactor](../../../docs/principia/SELECTED_PAIR_ESTIMATE.md).

**Finite rational enclosure.** Write $P(t)=4-2t^3-t^4-t^5$ and define
$$
 M_k=\int_0^1 t^{8n}P(t)(1-t^{8(l-n)})(1-t^8)^k\,dt>0.
$$
Use the exact finite expansion of $1/(16-t^8)=1/[15+(1-t^8)]$. With $S_p=\sum_{k=0}^{p-1}(-1)^k M_k/15^{k+1}$, the two consecutive rational sums $S_p,S_{p+1}$ strictly enclose $\theta$. The proof is the signed remainder of the finite geometric sum under the positive lag integral. $S_1$ is exactly the Main XXVII rational center $g$. Each coefficient uses only the two native addresses and the four pole weights:
$$
 M_k=\frac{k!}{8}\sum_j c_j
   \left\{\frac1{(n+j/8)_{k+1}}-\frac1{(l+j/8)_{k+1}}\right\}.
$$
Here $(a)_k=a(a+1)\cdots(a+k-1)$. To verify, change variables $u=t^8$ and evaluate the elementary beta integral. Equivalently $M_k$ is the $k$th signed forward difference of the fresh lag $R_n-R_l$ with sign $(-1)^k$. Thus the approximation has one rational endpoint on each side and fixes the sign of the omitted analytic correction.

Taking $0\le P(t)\le4$ and $1-t^{8(l-n)}\le1$, its width satisfies
$$
 |S_{p+1}-S_p|\le\frac4{15^{p+1}}
      \max_{0\le u\le1}u^n(1-u)^p
 =\frac4{15^{p+1}}\frac{n^np^p}{(n+p)^{n+p}},\qquad p\ge1.
$$
In particular $p=n$ gives width at most $(4/15)60^{-n}$. Since $\log H_l\le (4+o(1))n$ uniformly and $\log60>4$, this is eventually smaller than the spacing of the *full* history grid for every lag in the shell. The bracket can contain at most one grid point. Determining the nearest grid point also requires deciding on which side of a half-cell midpoint $\theta$ lies.

**Linear bound on resolving the rounding branch.** Let $L_l=\operatorname{lcm}(1,\ldots,8l)$, containing the denominators of the zero-seeded $U_l,U_n$ and divisible by $H_l$. Put $k=(16^l-16^n)/16>0$. Since $T_n=16^{n-1}\pi-U_n$,
$$
 \theta=U_l-U_n-k\pi .
$$
In particular it never equals a grid boundary or midpoint. The known bound $\mu(\pi)<8$ gives $|\pi-a/q|>q^{-8}$ for every sufficiently large denominator and every integer numerator; decreasing the bound for finitely many small reduced denominators gives the same statement eventually for unreduced denominators. For any integer $r$, the distance $|\theta-r/(2H_l)|$ equals $k|\pi-a/q|$ with integer $a$ and $q=2kL_l$. The prime number theorem gives $\log L_l=8l+o(l)$, hence uniformly
$$
 \min_r|\theta-r/(2H_l)|
 \ge \exp\{-[16(8+\log16)+o(1)]n\}.
$$
Now $64\log15>16(8+\log16)$. The softer geometric width bound $4/15^{p+1}$ at $p=64n$ is already smaller than this separation for all sufficiently late $n$. Both rational endpoints then round to the same nearest history residue and have the same grid-cell floor. The computation uses no digits or oracle for $\pi$. The argument invoking irrationality measure proves its eventual worst-case iteration bound. At a specific pair it suffices to check the two rational endpoints' floors and nearest integers; if either disagrees, refine the bracket. Irrationality ensures this decision terminates at every pair. [Zeilberger and Zudilin, irrationality measure of pi](https://arxiv.org/abs/1912.06345) · [NIST beta integral](https://dlmf.nist.gov/5.12.E1)

**The same resolution on the center with binary signatures.** Use the [two-tick rational center](SELECTED_NUMERATOR.md) $g_m=C_m(n)-C_m(l)$, for which $U_l-U_n-g_m$ has the stated exact even-lag binary valuation. Its proven integral remainder and $P(t)/(16-t^8)\le1$ give
$$
 |g_m-\theta|\le 255^{-m}\max_{0\le u\le1}u^{n/2}(1-u)^m,\qquad u=t^{16}.
$$
At $m=\lceil3n/5\rceil$ the error is at most $\exp(-cn)$, where
$$
 c=\tfrac35\log255+\tfrac{11}{10}\log(11/10)
       -\tfrac12\log(1/2)-\tfrac35\log(3/5)>4.08.
$$
This follows by maximizing the product at $u=5/11$ for $m=3n/5$; increasing $m$ decreases the bound. Thus the two adjacent alternating centers enclose $\theta$ in width at most $2e^{-cn}<1/H_l$ eventually. At even lag the *same* center has exact signature $2m+v_2((m+1)!)+v_2(h)$ on the unwrapped raw difference, paying the winding readout specified in the linked theorem when converting that signature into an address. For the stronger nearest-cell decision the coarser bound $255^{-m}$ at $m=32n$ suffices eventually, since $32\log255>16(8+\log16)$. These are two-cost statements about a single rational construction. Finer-than-grid localization of its center can coexist with wholly undetermined selected occupation.

**Scope of the obstruction.** The first enclosure isolates a grid address where the center may fall; the second settles its rounding. These are properties of the known forcing and entire grid, including grids used with comparison seeds. The selected numerator $R_{n,l}$ still has to be located relative to that address. A polynomial-width tube contains exponentially many finer grid cells. A signed bound on the fixed-width shoulder requires still more than the center address. Bit complexity also depends on the size of intermediate rational numerators and denominators. The iteration counts above count beta-coefficient steps only.

[Exact arithmetic controls](grid_center.py) · [Receipt](grid_center_receipt.json)
