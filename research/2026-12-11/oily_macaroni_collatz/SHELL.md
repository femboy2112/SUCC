# Price a record by the heights it actually crosses

**SC1–SC3 · local proof.** [R2](RECORDS.md) bounds a sum in which every record pays the same price. Here retain the log interval actually crossed by a jump. For the pairs of [X5](EXIT.md) this gives an unconditional logarithmic upper bound, a limit on each individual shell, and an explicit comparison with a monotone finite quantity. No absolute growth bound for a selected escape is assumed.

## SC1. The shell and the observable

Use the shortened map $T$, $a>1$ and fixed integer delay $d\ge0$. Write $P(w)$ for the next strict record from $w$ or the cemetery if none occurs. For $1\le X<Y$ put

$$
 \ell_w(X,Y)=\int_X^Y 1_{\{w\le t<P(w)\}}\,dt/t,\qquad
 J_d(X,Y)=\sum_{w\le Y}\ell_w(X,Y)B_{w,d}.
$$

A cemetery jump contributes **zero**. All inputs to these finite sums are decidable by [X1](EXIT.md). Denote by $m_w(z)$ the squared coefficient of the source $z$ at first exit to $w$ above $w-1$, for parameter $a$. Set $c_d=(3/2^{2d+2})^a$, $D=2^{d+1}$. By the exact synchronous pair paths of X5,

$$
 B_{w,d}=c_d\sum_{z\equiv2\bmod3,\ Dz<w} m_w(z)^2.
$$

Let $K_R^{(2a)}$ be X2's Gram matrix at **double** parameter, $Q$ projection on labels $2\bmod3$, and $U_R=\operatorname{Tr}(QK_R^{(2a)}Q)$. Then $U_R$ decreases by (17) applied to just those sources. By X3 it converges to

$$
 U_\infty=\sum_{\substack{z\equiv2\bmod3\\z\ \mathrm{escapes}}}
 z^{-2a}\exp\left(-2a\sum_{\substack{i\ge0\\T^iz\ \mathrm{odd}}}
                \ln(1+1/(3T^i z))\right).
$$

This is positive exactly when escape exists. Every escape passes through an odd step and its shortened output is $2\bmod3$. Its entire correction sum is finite by D4. Any cycle, including a nontrivial one, contributes zero.

## SC2. The exact comparison

For integer $R\ge1$ define the instantaneous observable
$F_R=\sum_{w\le R<P(w)} B_{w,d}/c_d$ with the same cemetery convention. Then

$$
 \boxed{U_R-\sum_{z>R/(2D)} z^{-2a}\ \le\ F_R\
 \le U_R+\sum_{R/2<w\le R}(U_{w-1}-U_w).} \tag{SC1}
$$

To see this, a source $z\le R$ with a finite exit above $R$ has a unique last record $w\le R$ before it, possibly the source itself. Its crossing jump ends at $P(w)$, and $P(w)\le(3w+1)/2\le2w$. Its contribution to $U_R$, if in the projected class, is $m_w(z)^2$ times the squared jump multiplier for parameter $2a$, hence at most $m_w(z)^2$. If excluded by $Dz\ge w$, then $z>R/(2D)$. The same tail absorbs the untouched sources $z>R$. This proves the first inequality. Conversely every term counted by $F_R$ belongs to such a crossing. Its excess over the corresponding post-jump contribution is exactly that source's trace loss on eliminating $w$, bounded in aggregate by the trace drops on the right. This proves (SC1).

Consequently $F_R\to U_\infty$. In particular for **any** moving $Y>X\to\infty$, even $Y/X\to1$,

$$
 \frac{J_d(X,Y)}{\ln(Y/X)}\longrightarrow c_d U_\infty .
$$

Indeed $J_d/c_d$ integrates $F_{\lfloor t\rfloor}$ against $dt/t$. Over $[1,Y]$ the unnormalized discrepancy from the corresponding integral of $U_{\lfloor t\rfloor}$ is $O_{a,d}(1)$ uniformly in $Y$. Each loss at $w$ costs at most $\ln 2$ since $t<P(w)\le2w$ for the actual crossing. Each excluded term costs at most $z^{-2a}\ln(2Dz+1)$ because $\lfloor t\rfloor<2Dz$. Both sums converge. Thus $J_d(1,Y)=O_{a,d}(\ln(2Y))$. This improves the order for this **changed** observable only. Jumps can have tiny log width. There is no such logarithmic estimate here for the unweighted X5 sum.

## SC3. Consequences on actual input cells

A persistently positive shell average has a quantitative consequence away from the record itself. If $U_\infty\ge u>0$, then there is an escaping unit $z\le Z$, where one can take

$$
 Z=1+\left\lceil (2/((2a-1)u))^{1/(2a-1)}\right\rceil .
$$

Indeed the tail above $Z$ is at most $u/2$. By O1, uniformly in the marked observation cells there with target $z$, at least a fraction $\gg1/Z$ of the inputs reach this fixed integer in $O(\log X)$ steps. For every $H\ge2X$ these inputs subsequently exceed $H$ within a further $O(H^h/\sqrt{\log H})$ steps by X1, $h=H_2(\log_3 2)$. Thus a persistent shell signal forces **both** a rapid drop and a later large excursion on the same positive fraction of any admissible cell. A descent statement of type DT1 is compatible with precisely such a scenario.

**Failure tests.** A bounded trajectory with huge finite maximum eventually makes no contribution. Assigning a nonzero width to its cemetery edge gives the wrong result even for 1. A toy chain of pure doublings has a positive crossing signal on every shell. [shell.py](shell.py) checks both controls, literal pair products and the trace inequalities by a separate forward scan. The next decisive estimate would force $F_R$ close to zero on just one unbounded subsequence. The summable leakage estimate alone does not achieve this. The uniform inverse theorem does not show that a component really contains an escape.
