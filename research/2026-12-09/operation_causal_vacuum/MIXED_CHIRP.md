# Mixed incomplete prime-primary phases

## IFX-01. A fixed bank of genuine odd-prime ports

**Proved.** Fix a finite set $\mathcal P$ of odd primes containing 3. Fix integers $h_p$, $p\in\mathcal P$, with $h_3\ne0$. For $N=2B+1$, write $R_N=a/q$ in lowest terms using the literal zero seed. At each $p$ let $p^{e_p}\Vert q$ and take the actual local charge $c_p=[p^{e_p}R_N]_{p^{e_p}}$. Interpret an absent port as zero. Use the selected reciprocal clock phases
$$
 X_p(t)=\frac{[c_p16^{-t}]_{p^{e_p}}}{p^{e_p}},\qquad 1\le t\le B .
$$
The clock labels are those of [IF-02](INTERFERENTIA.md), with joint period $J$ before dividing into $K$ intervals. Fix $0<\eta<1$, set $r=|\mathcal P|$, and choose an integer $k\ge2$ with $\rho=1/(k+1)\le\eta/(8r)$. Assume
$$
 JK\le B^{1-\eta},\qquad v_3(J)\le (\rho/2)\log_3 B .
$$
Uniformly over all such labels $\Lambda_t$ and all functions $G$ of those labels with $|G|\le1$,
$$
 \left|B^{-1}\sum_{t=1}^B G(\Lambda_t)
       \exp\!\left(2\pi i\sum_{p\in\mathcal P}h_p X_p(t)\right)\right|
 \ll_{\mathcal P,\mathbf h,\eta} B^{-\rho/2^k}+B^{-\eta/2}.
$$
This retains every actual numerator and includes an incomplete selected pairing of the terminal ternary and 5-primary phases, even though the latter can carry the entire bias in the one-port alias of IF-04.

**Arithmetic reduction.** Reduce each character to its conductor $Q_p=p^{a_p}$, removing ports with $a_p=0$. Its numerator is then a $p$-unit and each $Q_p\le 8N$ because the original denominator divides the lcm of the active addresses. Since $h_3$ is fixed and nonzero, TC-01 gives $Q_3\asymp_{h_3} B$. The clock cells are consecutive portions of progressions of step $J$. Those with fewer than $B^{\eta/2}$ terms cost at most $B^{-\eta/2}$ in total as in IF-02. Consider a remaining progression $t=t_0+Jx$ of length $H\ge B^{\eta/2}$.

Let $D_0$ be the lcm of $\operatorname{ord}_p(16)$ over the fixed bank. For each nontrivial conductor let $\ell_p=\lceil\rho a_p\rceil$. Write $u_p^0=v_p(16^{D_0}-1)$, and split the index $x$ into residue classes modulo
$$
 S=D_0\prod_{Q_p>1} p^{\max(0,\ell_p-u_p^0-v_p(J))}.
$$
The integer step $JS$ is divisible by $D_0$. For $U_p=[16^{-JS}]_{Q_p}-1$, lifting the exponent shows $U_p$ is divisible by $p^{\ell_p}$. At $p=3$ the valuation is *exactly* $\ell_3$ for all sufficiently large $B$. Indeed $u_3^0$ is constant, $v_3(J)\le (\rho/2)\log_3 B$, and $a_3=\log_3 B+O_{h_3}(1)$. The extra factors for other ports do not add any 3-adic valuation. If $U_p=0$ at another port its reduced factor is constant on the split class.

In a split class $x=x_0+Sy$, each residue is given modulo $Q_p$ by $c_{p,0}\sum_{j=0}^k\binom{y}{j}U_p^j$, where $c_{p,0}$ is the corresponding actual unit. Terms beyond $k$ vanish because $(k+1)\ell_p\ge a_p$. The resulting real polynomial phase has degree $k$ and leading coefficient
$$
 \theta=\sum_{Q_p>1}\frac{c_{p,0}U_p^k}{k!Q_p}.
$$
The reduced denominator $q_\theta$ is at most $O_k(\prod_p Q_p^\rho)=O_{\mathcal P,k}(B^{r\rho})$. Its 3-part is exactly $3^{a_3-k\ell_3+v_3(k!)}\asymp_k B^\rho$ up to constants depending on $h_3$. The other summands have 3-adic valuation at least $-v_3(k!)$ and cannot cancel this denominator. This separation by valuations authenticates oscillation of the *joint* phase.

**Short-sample saving.** The split modulus satisfies $S=O_{\mathcal P,k}(B^{r\rho})$. A nonempty class in a retained long cell has length $H'\gg B^{\eta/2-r\rho}$ and $H'\le B$. By Weyl's degree-$k$ inequality its normalized exponential sum is bounded by a constant times
$$
 (H')^\xi (q_\theta^{-1}+{H'}^{-1}+q_\theta/{H'}^k)^{1/2^{k-1}} .
$$
The parenthesis is $O(B^{-\rho})$ since $\eta/2\ge4r\rho$. Taking $\xi=\rho/2^k$ pays the stated power. Weight by the actual class and cell sizes. This uses the same classical input and short-class accounting as IF-01. [Incomplete single-port estimate and references](INTERFERENTIA.md)

In particular for a fixed continuous function of the other ports, multiplying it by any bounded $G$ of the allowed joint clock still gives zero in the limit after multiplying by a fixed nontrivial ternary harmonic. Approximate the fixed continuous function uniformly by a finite trigonometric polynomial, take $B\to\infty$ for that polynomial, then send the approximation error to zero. This statement allows clock-dependent choice of $G$. The frequency bank and the continuous function have to be fixed before the shell limit. The theorem gives no estimate for a rapidly growing bank of ports or an arbitrary function resolving each retained clock. The high-stride and one-port near-lock controls in IF-01 and IF-04 retain their scope.

For fixed $h\ne0$ set $h_p=h$ on the bank. Let $w^{(\mathcal P)}$ be the terminal word with its $\mathcal P$-ports omitted. Explicitly it is the residue of $[R_N]_{16^B}-\sum_{p\notin\mathcal P}c_p(p^{e_p})^{-1}$ modulo $16^B$, using the actual odd-primary charges and their binary reductions. Put $F^{(\mathcal P)}_t=\exp(2\pi i h w^{(\mathcal P)}/16^t)$ and $Z_t=\exp(2\pi i h\sum_{p\in\mathcal P} X_p(t))$. The same reciprocity as TC-01 writes each removed port as $X_p(t)-c_p/(p^{e_p}16^t)$ modulo one. The omitted finite lift and the sum of these rational corrections cost $O_h((\log B+r)/B)$ in mean. The terminal completion error has mean $O(B^{-1})$ by VT-03. Hence for the completed shell,
$$
 W_B(h)=B^{-1}\sum_t Z_t
 \bigl(F^{(\mathcal P)}_t-
       \mathbb E[F^{(\mathcal P)}_t\mid\Lambda_t]\bigr)
 + O_{h,\mathcal P,\eta}\left(B^{-\rho/2^k}+B^{-\eta/2}+\frac{\log B}{B}\right).
$$
The true complementary word still uses a growing set of ports and the binary carry. A new bound on the displayed signed residual would pay the selected estimate. The removal of a fixed bank and its low-period predictable term uses only the actual joint chronology. [Validation and finite overlap diagnostic](VALIDATION.md)
