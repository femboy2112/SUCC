# What can an observer of the packet grade see?

HG-05 supplies a joint law. First sample $t$ from the normalized mixed-lag tail and then sample the packet split $K,L$ with

$$
 P(K=k,L=l\mid t)=(1-u)(1-v)u^kv^l,\qquad
 u=t-t^2/2,\qquad v=t^2/2.
$$

The packet decomposition of $R$ gives exactly this normalized weight. The grade $J_g=K+L$ is a coarser observation. The original third-shadow calculation already identifies the endpoint grade score, and the two-stage wavefront observer gives its labeled geometric realization. The conditional law at $t=1$ means its continuous endpoint limit. [Oily packet source](../interferentia_harmonic_dual_seam/OILY_LAG.md) · [Original grade derivative, §4](../../2026-10-26/OILY_TOTIENT_THIRD_SHADOW.md) · [Two-stage observer](../../2026-10-28/WAVEFRONT_ORACLE_TWO_STAGE_DIFFERENCE.md)

**A coherent-state check.** At the endpoint $u=v=1/2$, so $P(J_g=j)=(j+1)/2^{j+2}$. In the positive square-root lift all splits of grade $j$ have equal amplitude. Compress their normalized symmetric sum to a basis vector $|j\rangle$. For $K_+|j\rangle=\sqrt{(j+1)(j+2)}|j+1\rangle$, the normalized state

$$
 (1-|z|^2)e^{zK_+}|0\rangle
 =(1-|z|^2)\sum_{j\ge0}\sqrt{j+1}\,z^j|j\rangle,\qquad |z|<1
$$

has exactly these amplitudes at $z=1/\sqrt2$. This is the positive discrete-series $SU(1,1)$ coherent state of index 1 in this basis. With the ladder held fixed, an active change of preparation $|j\rangle\mapsto(-1)^{j(j-1)/2}|j\rangle$ preserves every observed grade count while reversing the sign of $a_0a_2/a_1^2$, which equals $\sqrt3/2$ for every nonzero coherent parameter. Thus coherence requires a preparation convention. [Fu and Sasaki](https://arxiv.org/abs/quant-ph/9610024)

**Information lost by forgetting the split.** Consider a smooth curve $(u,v)$ through $(1/2,1/2)$ with derivatives $a,b$ in the stated parameter. The joint score is $S=2a(K-1)+2b(L-1)$. The two independent geometric variables each have mean one and variance two. At fixed grade every split has equal probability. The grade score is therefore $E[S\mid J_g]=(a+b)(J_g-2)$. Squaring gives the exact local Fisher information budget

$$
 I_{\rm split}=8(a^2+b^2),\qquad
 I_{\rm grade}=4(a+b)^2,\qquad
 I_{\rm hidden}=4(a-b)^2.
$$

The actual Oily curve has the one-sided endpoint tangent $(0,1)$, so a grade-only observer reads 4 units out of 8. The symmetric mutation $a=b$ retains everything at first order. The antisymmetric mutation $a=-b\ne0$ hides everything from the grade at first order. For the full positive lift, quantum Fisher information equals the joint classical value, since differentiating a square root gives half the score and the mean score vanishes. These numbers refer to local estimation of the kernel parameter $t$ in the conditional split experiment. The $r=m+2$ metrology concerns log scale of the endpoint position in a different experiment. [Braunstein and Caves](https://doi.org/10.1103/PhysRevLett.72.3439)

**Finite-clock signature of the two constituent loops.** Put $N=8n,\ Y=-N\log t,\ r=m+2$ with fixed positive lag labels (or the empty list). In the joint native law,

$$
 N\,\operatorname{Cov}(Y,L)\longrightarrow-4r,\qquad
 N^2\,\operatorname{Cov}(Y,K)\longrightarrow-4r(r+1).
$$

Indeed $E[K\mid t]=u/(1-u)$, $E[L\mid t]=v/(1-v)$. With $d=1-t$, $1-E[K\mid t]=2d^2/(1+d^2)$ and $1-E[L\mid t]=(1-t^2)/(1-t^2/2)$. At fixed $Y=y$, $Nd\to y$; the corresponding scaled deficits tend to $2y^2$ and $4y$ and are bounded by the same two polynomials since $Nd\le y$. HG-05 and the exponential domination in the [affine note](AFFINE_SEAM.md) give convergence of the necessary mixed moments. For a unit-rate Gamma variable, $\operatorname{Var}(Y)=r$ and $\operatorname{Cov}(Y,Y^2)=2r(r+1)$. The covariance with each count equals the covariance with its conditional mean. This proves both rates. Thus two records with the same limiting independent endpoint and grade still encode different finite-clock corrections. The loop label makes the slower and faster responses separately observable.

**Status and scope.** The score, hidden-information and covariance formulas are deductions for the authenticated auxiliary kernel. The executable probe differentiates the original two-loop packet law, checks the two opposed tangent controls, and integrates an independent four-lane expression for the true tail. These results constrain which packet observers could measure a phase or clock correction. Distinguishing chronological seeds requires the signed arithmetic experiment in [the selected-clock note](SELECTED_OILY_CLOCK.md).
