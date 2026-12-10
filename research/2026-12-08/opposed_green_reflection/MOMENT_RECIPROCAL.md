# A finite decoder from the negative exponent integers to the genuine binary past

Let $\Lambda_n(P)$ be the shared rational value of the forward real and backward binary Green measures on a rational polynomial $P$ in the address $a$. For $j\ge0$ the input $\Lambda_n(a^j)=T_n(-j)$ is an ordinary integer by [EG-05/06](https://github.com/femboy2112/SUCC/blob/526481f8aa46a13bb89b4f6f3c9de09849ea6ea0/research/2026-12-08/interferentia_evaluation_germ/OPPOSED_MEASURES.md). The scalar fractional parts alone erase these inputs. Here we retain their integer values.

Let $D=\{1,4,5,6\}$, the four native lane addresses, and for integer $L\ge1$ set
$$
 V(a)=\prod_{d\in D}(1-a/d),\qquad W_L(a)=\frac{1-V(a)^L}{a}.
$$
This last expression is a rational polynomial of degree $4L-1$. With $M_{n,L}=\Lambda_n(W_L)$, for every integer clock $n\ge0$,
$$
 M_{n,L}\equiv-U_n(1)\pmod {2^L},\qquad
 \lim_{L\to\infty}|M_{n,L}|_\infty^{\,1/L}=\infty.
$$
The entire sequence $M_{n,L}$ is computed by a rational linear combination of at most $4L$ original negative-order integer moments per target clock. It approximates a genuine zero-seed BBP observable to provable binary precision, while over the reals the same integer-moment computation diverges superexponentially.

**Binary proof.** Write each address in one row as $a=d+8b$ with common integer $b$. When $b=0$ all four residuals vanish. Otherwise direct subtraction of the four roots gives
$$
 v_2(V(1+8b))=v_2(V(5+8b))=2+v_2(b),\qquad
 v_2(V(4+8b))=v_2(V(6+8b))=1+v_2(b).
$$
In the two even lanes the weights are $-2,-1$, so each weighted $V(a)^L/a$ has binary order $L(1+v_2(b))-1$. Their leading unit residues agree modulo two and cancel in the sum, increasing the order by at least one. The odd lanes have order at least $L(2+v_2(b))$. Hence the signed residual of every backward block lies in $2^L\mathbb Z_2$. Multiplication by $16^j$ and summation preserve that property. The known authentic binary anchor gives $\Lambda_{2,n}(1/a)=-U_n(1)$, proving the congruence. The minus sign originates in the backward measure. The [three-logarithm evaluation](RECIPROCAL_CLOCK.md) proves the anchor directly.

**Minimum degree for this method.** Suppose $V(0)=1$ and $V$ carries the four native classes into $2\mathbb Z_2$. If its degree were at most three, evaluation at the four first addresses would give
$$
 V(0)=2V(1)-5V(4)+6V(5)-2V(6)
$$
by cubic Lagrange interpolation. The right hand side is even. Thus the quartic conditioner has minimal degree within this class. This does not establish a lower bound for all possible moment decoders.

**Real proof.** The function $f_L(a)=V(a)^L/a$ is positive and strictly increasing for real $a>6$ since its logarithmic derivative is $L\sum_{d\in D}(a-d)^{-1}-1/a>0$. In row $b\ge1$ its weighted sum with weights $4,-2,-1,-1$ is strictly negative. The only possible earlier row ($b=0$) gives zero. Consequently the Archimedean error $M_{n,L}-T_n(1)$ is positive. Choose any one forward block arbitrarily far into this tail. Its contribution to the error is at least $16^{-j}[f_L(8b+6)-f_L(8b+1)]$, where $j$ is that fixed block's forward offset. Taking the $L$-th root and then the liminf gives a lower bound $V(8b+6)$, which is unbounded as the chosen block tends to infinity. Absolute convergence for each finite $L$ follows from the geometric radial weight. This shows why resolving the actual rational binary past from integer moments, with a rate at every clock, leaves the distribution of the real winding open.
