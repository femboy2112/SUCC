# How often can a large surviving window have only linearly many factors?

**W1–W6 · DISCLOSED / local research proof with two classical quantitative inputs.** The result is a computable bound for the logarithmic size of a set of exceptional scales. It gives a finite polynomial height and repetition test under a family of local complexity checks. The constants are far too large to evaluate for practical orbits. Neither an effective last exceptional scale nor an unconditional bound on the complexity of integer parity words is claimed.

Use the shortened map on positive integers, $T(x)=(3^b x+b)/2$ with $b=x\bmod2$, and chronological bits. Write $p_w(n)$ for the number of distinct consecutive length-$n$ factors wholly inside a word $w$. Logs are binary unless marked. A scale $n$ here measures **bits of the initial height**.

## W1. Statement and novelty boundary

Fix a rational $0<\beta\le1$. For each integer $A\ge1$ there are computable integers $K,B$ with the following property. Put $n\in\mathcal E_A$ if **some** $2^n\le x<2^{n+1}$ has

$$
 T^j x\ge 2^{\beta n}\quad(0\le j\le Kn),\qquad p_{w_x(Kn)}(n)\le An,
 \tag{24}
$$

where $w_x(t)$ denotes the first $t$ parities. Then
$$
 \boxed{\sum_{n\in\mathcal E_A}1/n\le B,\quad
 \#\{j\ge0:m2^j\in\mathcal E_A\}\le B\quad(m\ge1\text{ integral}).} \tag{25}
$$
The constants depend on $A,\beta$. The bound allows different witnesses at every scale. Outside the exceptional scales, each source either descends below $2^{\beta n}\le x^\beta$ in $O_{A,\beta}(\log x)$ steps or already has more than $An$ distinct factors in that window. W6 gives the consequence for **one** trajectory. It also specifies how to compute the constants. The proof does not have to compute any of the exceptional linear subspaces.

**Precedents and attribution.** [#884 OM-S1–6](https://github.com/femboy2112/SUCC/blob/44b36c9c3f89372839aefadbf1e69e559b13428b/research/2026-12-11/oily_macaroni_collatz_moonshot/SELECTED_ORBIT.md) uses direct binary window separation. Its linear lower constant has precedents, including [Dubickas](https://doi.org/10.1017/S0017089508004655). One correction to its examples is that an arbitrary half-open rotation interval gives up to $2n$ atoms by cutting at translates of its two endpoints. Coding the orbit of zero by membership in $[0,1/2)$ under rotation by $\sqrt{2}/8$ starts $1110001$, giving all four length-two factors. The Sturmian specialization matters for the $n+1$ count. W6 below handles the arbitrary half-open case with $A=2$.

[Weaver, paper 173 v1, §§2–9](https://rstation.ai/problems/collatz/papers/173/v1) gives the qualitative superlinear conclusion for aperiodic rational trajectories and a finite descent theorem with qualitative constants. Those results already imply finiteness of a set such as (24) for suitable $K$ by taking a power floor below $2^{\beta n}$. Its excursion decomposition and shifted monomials are essential precedents here. Compare also [papers 235](https://rstation.ai/problems/collatz/papers/235), [236](https://rstation.ai/problems/collatz/papers/236) and [240](https://rstation.ai/problems/collatz/papers/240), including the realized-vector filtration in 236 §3, and this packet's [Q3](QUANTITATIVE.md). We address the quantitative count for arbitrary fixed $A$ in the positive integer setting. We use a finite thinning of unit ratios and a **second quantitative subspace test on the coefficients** to permit repeated elimination without a lower bound on any individual nonzero unit sum at every scale. No priority claim. All necessary arguments except the two classical inputs below are included.

## W2. Two uniform finite bounds

Use $S=\{\infty,2,3\}$. A positive unit means $2^u3^v$ with integer exponents, an $S$-integer is a rational in $\mathbb Z[1/6]$. Scalar height is the maximum of absolute reduced numerator and denominator. Projective height $H$ of a rational row is the largest absolute entry of its primitive integral representative. The inhomogeneous height of a rational form is the maximum of the absolute integer coefficients and positive common denominator after clearing minimally.

**Unit zeros.** In a list of $d$ positive units varying across rows, assume each pairwise ratio is injective across the rows. Any fixed nonzero rational linear form on the $d$ entries vanishes on at most
$$
 U(d)=2^d\,3^{(6d)^{3d}(2d+1)}
$$
rows. Choose a minimal vanishing subsum among terms with nonzero coefficients. Divide by one term chosen by the indices. The remaining at most $d-1$ ratios give a nondegenerate unit equation in a group of rank at most $2d$. Apply [Evertse–Schlickewei–Schmidt, Theorem 1.1](https://arxiv.org/pdf/math/0409604#page=2), bounding the exponential there by the displayed power of 3. For one ratio the equation fixes it directly. Each tuple occurs on at most one row by injectivity. Sum over subsets. With one nonzero term there is no zero.

**Small products.** The following version specifies a computable count $P(D,H_1,\eta)$, uniform for $2\le d\le D$, $H_1\ge1$ integral, $0<\eta\le1$ rational. At each place take a fixed determinant $\pm1$ system of $d$ rational forms. Consider rows $z\in\mathbb Z[1/6]^d$ of scale $n$ with all coordinates and form values nonzero. Assume
$$
 H(z)\le2^{H_1 n},\quad H^*(L_{iv})\le2^{\eta n/8},\quad
 |L_{iv}(z)|_v\le\|z\|_v,\qquad
 \prod_{v\in S,i}|L_{iv}(z)|_v\le2^{-\eta n},
$$
and that at least one $|L_{iv}(z)|_v/\|z\|_v\le2^{-\eta n}$. The norm is the local sup norm. For all $n$ beyond an explicitly computable threshold, these rows are covered by at most $P$ proper rational linear subspaces.

To see this, pass to primitive coordinates. Clearing denominators by a unit preserves the product. Dividing out a common integer cannot increase it by the product formula. In primitive coordinates a nonzero normalized form value at any of these places is at least $1/(d\,2^{\eta n/8} H)$ by clearing that form's denominator. Hence $\log H\ge \eta n/2$ for $\log d\le\eta n/4$. Put $\delta=\eta/(4H_1)$. Require also $\eta n/2> (2D/\delta)\log D$. These two elementary tests suffice for the large-height threshold in [Evertse–Ferretti, Theorem 3.1, (3.1)–(3.10)](https://annals.math.princeton.edu/wp-content/uploads/annals-v177-n2-p04-p.pdf#page=11). In particular $H>H^*$ and $H>d^{d/\delta}$.

The negatives of the base-$H$ logs of the normalized values are nonnegative and sum to at least $d+4\delta$. Cap each at $d+2$, and round down to multiples of $1/Q$ with $Q=\lceil 12D/\delta\rceil$. The sum still exceeds $d+\delta$. Trim in fixed index order to sum $d+\delta$, allowing a fractional final change. Their negatives satisfy the theorem's sign and sum conditions. Local determinants have norm one. There are at most $3d$ forms, rational and of degree one, so a convenient overcount of profiles times subspaces is
$$
 P(D,H_1,\eta)=
 (1+(D+2)Q)^{3D}\left\lceil
 10^9\,2^{2D}D^{14}\delta^{-3}(12D/\delta)^2\right\rceil .
$$
Here both natural-log factors in (3.10) were bounded by $12D/\delta$. In subsequent uses take $D\ge2$ even if some dimensions are one. A one-coordinate product with determinant $\pm1$ cannot be small for a nonzero $S$-integer.

**Cancellation corollary.** Let the units above have log heights at most $Gn$ ($G\ge1$ integral). For any nonempty sum $P_0=\sum_{i=1}^d a_i u_i$ with fixed nonzero integers $|a_i|\le2^{\eta n/8}$, remove at most
$$
 W(D,G,\eta)=(1+D\,P(D,DG,\eta))\,U(D)
$$
rows, $d\le D$. Above the same threshold with $H_1=DG$, every remaining row satisfies
$$
 |P_0|\ge2^{-\eta n}\max_i |a_i u_i|. \tag{26}
$$
First remove zeros. At a strict violation choose a maximizing $i$ and replace just that real coordinate form by $\sum a_j X_j/a_i$. The determinant is one. Its value divided by the old value is smaller than $2^{-\eta n}$. Each unit has local product one. Clearing the unit list gives projective height at most $2^{d G n}$, for instance by multiplying the individual scalar heights. The small-product estimate applies for each choice of $i$. Each covering subspace accounts for at most $U(D)$ rows by the unit-zero bound. This step would fail if two distinct listed units could remain proportional on arbitrarily many rows.

## W3. Finite elimination for a dominant head

Here is the abstract calculation. It concerns many finite **rows**, one per scale. The scalars inside one row can depend on the row. Bounds are simultaneous. We specify a finite horizon $J_*$ and show that no sufficiently long list of rows at sufficiently separated scales can satisfy the assumptions. Both qualifications will have computable bounds.

Fix positive integers $r,C,L$, positive rationals $\lambda,\epsilon\le1$ and a computable nondecreasing sequence of positive integer bounds $G_j$, $j\ge0$. A row at scale $n$ has $r$ nonzero integer coordinates $Z_i$ of magnitude at most $2^{Cn}$. For each $1\le J\le J_*$ suppose
$$
 F_J=H+\sum_{j=1}^J T_j\ne0,\qquad
 v_2(F_J)\ge(\lambda J-C)n . \tag{27}
$$
The head $H\ne0$ and each group $T_j$ are sums of at most $L$ terms $c\,u\,Z_i$. The integer coefficient $c$ comes from one common alphabet of at most $L$ nonzero integers, each of magnitude $\le2^n$ at every row. The positive unit $u$ has log height at most $G_j n$ in group $j$, or $G_0 n$ in the head. Every individual group term, $j\ge1$, has real magnitude at most $2^{-\epsilon n}|H|$. The choice of slots, units, and coordinates may vary across rows. No independence is assumed for $Z_i$.

**Lemma.** There are computable integers $J_*,N,R,q$, depending only on these data, for which there do not exist $q$ rows with $n_1\ge N$ and $n_{i+1}\ge R n_i$. Scales need not be powers of two.

**Cutoff and finite list.** Choose the least positive $J$ with
$$
 \lambda J-2C-2G_0-1\ge 2(rC+1).
$$
Only the first $J$ groups and the head are used in this elimination. Let $m=(J+1)L$. Pad with missing slots of unit 1. Thin the rows to fix all $m$ coordinate indices and alphabet choices, including absence. The number of colors is at most $(1+rL)^m$. Regard the $m$ raw units as functions on the retained rows, identical slots allowed.

Let $b$ be the first positive integer with $2^b>(2b+1)^m$. Among all products with exponents in $[-b,b]^m$, thin the rows so that each pair of products has ratio **constant or injective** on the retained list. This is finite and uniform. For one function a list of $t^2$ elements suffices to keep $t$ elements of equal value or $t$ elements of distinct values. Apply to at most $(2b+1)^{2m}$ functions. Keep at least two rows.

Normalize each raw unit by its value at the first retained scale $n_0$, paying that value in the corresponding rational coefficient. Products now equivalent under constant ratios are literally equal as functions. Distinct product functions in the box have injective ratios. Drop the row $n_0$. All normalized products remain distinct on **each** later row since the ratios at $n_0$ were one. Each such product has log height at most $Gn$ where
$$
 G=2bmG_J,\qquad D=\max(2,r(2b+1)^m).
$$
Let $E_i$ be the set of distinct normalized products with exponents in $[-i,i]^m$. Some $1\le i\le b$ has $|E_i|\le2|E_{i-1}|$, by growth from $|E_0|=1$. Set $E=E_i$ and $I=E_{i-1}$. Multiplying any element of $I$ by any normalized raw unit lands in $E$.

**A low-valuation pivot.** Combine the terms of $F_J$ by coordinate and normalized unit to obtain
$$
 F_J=\sum_{\ell=1}^r\sum_g b_{\ell g}\,g\,Z_\ell
$$
with fixed rational coefficients. Some nonzero coefficient occurs at a pair $(\ell,g)$ containing an original head term. Otherwise the total group contributions in head pairs would cancel all of $H$, contradicting $JL\,2^{-\epsilon n}<1$ at large $n$. Any unit appearing in the head has $|v_2(g)|\le2G_0 n$ after normalization. The whole coefficient list, including the denominator when put over a common denominator, is bounded by $2^{C' n_0}$ in absolute integer numerator and positive denominator, for $C'=10m^2(G_J+2)$. This follows by multiplying at most $m$ denominators of size at most $2^{G_J n_0}$ and summing at most $m$ terms whose coefficients before normalization were at most $2^{n_0}$.

In each row order the normalized units lexicographically by their valuation pairs $(v_2,v_3)$. Positive units give a total order, invariant under multiplication. Thin by at most $m$ colors to fix a pair $(\ell_*,g_*)$ having the least unit in the combined support, breaking coordinate ties by index. Its binary valuation is at most $2G_0 n$. This uses the head only for the existence of a surviving **low** valuation. No uniqueness of the largest real monomial is required.

Consider the vector of $d=r|E|\le D$ coordinates $g Z_\ell$ for $g\in E$. Its projective log height is at most $H_1 n$ with $H_1=C+DG$, by clearing the denominators of the units and using the common magnitude bound on the integer $Z_\ell$. Use the coordinate forms everywhere except at 2. At 2, for every $s\in I$, replace the coordinate of $(\ell_*,s g_*)$ by the row evaluating to
$$
 s F_J/b_{\ell_*g_*}.
$$
These are fixed rational forms on the retained rows by the multiplication table of functions. The inhomogeneous form heights are at most $2^{C'n_0}$ by the common-denominator bound. Sorting the replaced columns at any one retained row by the valuation-pair order gives triangular pivot matrix with ones on the diagonal, since the other units in the pivot coordinate are strictly greater. Hence determinant one.

Choose the scale ratio $R$ large enough that $C'n_0\le n/8$ on all later rows. Each replacement gains at least
$$
 (\lambda J-C-1-2G_0-C)n\ge 2(rC+1)n
$$
bits in the binary norm ratio to its old coordinate, by (27), the pivot coefficient height, and $|Z_{\ell_*}|\le2^{Cn}$. Every original coordinate had product over $S$ at most $2^{Cn}$. There are at least $|E|/2$ replacements. Thus the full product is at most $2^{-n}$, with all normalized local values at most one and at least one at most $2^{-n}$. In dimension one this is impossible. Otherwise W2 with $(D,H_1,1)$ covers these vectors by at most $P(D,H_1,1)$ proper rational subspaces. Keep one color.

**A small normal.** The cover bound controls the count of subspaces, not their coefficients. Split this last list into $D+1$ consecutive blocks of equal required size, discarding extras. Since total rank is less than $d$, some block adds no dimension to the span of all earlier blocks. It cannot be the first, since rows are nonzero. Take a nonzero integral normal to that earlier span by maximal minors on primitive rows at the rank-increasing dates. If $n'$ is the last earlier scale, the entries of this normal have magnitude at most $D! 2^{D H_1 n'}$, hence at most $2^{D(H_1+D)n'}$. This is the same height principle as the realized filtration in paper 236. Keep just the block that added no dimension. On it the relation reads
$$
 \sum_{\ell=1}^r P_\ell Z_\ell=0,\qquad
 P_\ell=\sum_{g\in E} a_{\ell g}g . \tag{28}
$$
The integer entries $a_{\ell g}$ are fixed and not all zero. Choose $R$ sufficiently large for $D(H_1+D)n'\le(\epsilon/16)n$ on this block.

Put $\eta=\epsilon/2$. The units in $E$ have pairwise injective ratios. Apply (26) with $(D,G,\eta)$ to each formally nonempty $P_\ell$. Discard at most $rW(D,G,\eta)$ rows in total. Each surviving nonempty polynomial now has a nonzero value controlling its individual terms. **This is where a unit equation bound on exact zeros alone would be inadequate.**

**Descent in the number of coordinates.** Thin once more by at most $r$ colors so a fixed index $h$ maximizes
$$
 |Z_h|\max_g|a_{hg}g|
$$
on each row. In dimension $r=1$, (28) now contradicts $Z_1\ne0$. Otherwise multiply every equation (27), including the head and all later groups, by $P_h$. Replace $P_hZ_h$ by $-\sum_{\ell\ne h}P_\ell Z_\ell$. Expand the products and keep the original head and group boundaries. The new head is $P_hH\ne0$. For an original term $cuZ_i$, each descendant has magnitude at most
$$
 2^{\eta n}|P_h|\, |cuZ_i|.
$$
When $i\ne h$ this follows from (26) on $P_h$. When $i=h$ it follows from maximality and then (26). Thus all group terms retain the dominance gap with $\epsilon$ replaced by $\epsilon/2$. Moreover $v_2(P_h)\ge-G n$ since its coefficients are integers. No estimate on the place of its actual cancellation beyond (26) is used.

The data now satisfy the original assumptions with
$$
 (r',C',L',\lambda',\epsilon',G'_j)
 =(r-1,C+G,2DL,\lambda,\epsilon/2,G_j+G).
$$
Here $C'$ in this tuple denotes the new parameter only. Each old term expands to at most $D$ terms and the new alphabet needs at most $2DL$ signed products. To ensure its size bound $|c'|\le 2^n$, recall that each old coefficient was at most $2^{n_0}$ and the new normal entries at most $2^{\epsilon n/16}$, with $n\ge2n_0$. The same multiplication works for all later groups without stabilizing their labels.

**Explicit recursion.** Compute the tuple for the next stage if $r>1$ and obtain $J_*',N',R',q'$ recursively. For $r=1$ use $J_*'=N'=R'=q'=1$. Set $J_*=\max(J,J_*')$. For $N$ take the maximum of $N'$, the two W2 thresholds for $(D,H_1,1)$ and $(D,DG,\eta)$, and an integer large enough that $JL\,2^{-\epsilon n}<1$ for $n\ge N$. Use for $R$ at least the maximum of $R'$, $2$, $8\cdot10m^2(G_J+2)$ and $16D(H_1+D)/\epsilon$, rounded up. For $q$ start with
$$
 1+m\,P(D,H_1,1)(D+1)\left(rq'+rW(D,G,\eta)\right).
$$
Square this integer $(2b+1)^{2m}$ times, then multiply by $(1+rL)^m$. Running the thinning operations above leaves at least $q'$ rows for the recursive step, or one contradictory row at $r=1$. Rounding thresholds upward by extra units avoids all strict equalities. All choices are finite recursions using integers and rationals with elementary upper bounds on logs. This proves the lemma.

## W4. Turn a low factor count into a bounded list of affine coordinates

Assume (24) for a horizon multiplier $K$ to be fixed. Use $n\ge 6$. Set $b_0=4A+4$ and $\lambda=\beta/(64b_0)$. The proof below is a finite version of the short-excursion argument in paper 173.

Write $w=w_x(Kn)$. For $k\le n$ the factors not extending to an $n$-factor on the right account for at most $n-k$ positions. Thus $p_w(k)\le(A+1)n$. Telescoping from $\lceil n/2\rceil$ to $n$ gives some $k$ with $\lceil n/2\rceil\le k<n$ and $p_w(k+1)-p_w(k)\le4A$. Use the graph of $k$-factors as vertices and $(k+1)$-factors as directed edges from prefix to suffix. Its specified path consists of the consecutive $k$-factors of $w$. Mark its initial and terminal vertices and all vertices with two outgoing edges. Since only the terminal vertex can have outdegree zero, at most $b_0$ vertices are marked. Each path between successive marked visits is an arc. It is determined by its starting mark and its first edge, since all internal vertices have exactly one continuation. An internal vertex cannot repeat or the path could never reach another mark. Thus at most $2b_0$ arc types occur, each of length at most $(A+1)n$. Arc labels use the bits consumed on departure from vertices.

Call an arc short if its length is less than $\lambda n$. Take each maximal excursion of consecutive short arcs. For at most $b_0$ arcs we can retain the whole label directly. Otherwise the first $b_0+1$ marked visits include two equal marks at positions $p<q$ in the word. The interval $[p,q+k)$ has period $q-p\le b_0\lambda n$ by equality of the two factors. Repeat this argument in each sliding list of $b_0+1$ visits within the excursion. The starts of adjacent periodic intervals differ by at most $(b_0+1)\lambda n$. Their overlap is at least $k-(b_0+1)\lambda n\ge2b_0\lambda n$. Two periodic extensions of periods $d,e$ agreeing on at least $d+e$ bits coincide. Indeed the $d$-periodic extension inherits period $e$ by the comparisons on one complete period, then they agree everywhere. This propagates the first extension up to the exit mark and at least $k-b_0\lambda n$ bits past it. The initial part before $p$ uses at most $b_0$ arcs. The phase at the exit is determined by the exit mark alone among these excursions, by the same overlap argument applied at that mark. In particular there is no free offset parameter for each long repetition.

Parse the walk into its initial short excursion (possibly empty) and groups consisting of one long arc and the following short excursion (possibly empty). Each part has a word $UV$, with $U$ of length at most $(A+2)n$, and $V$ empty or the periodic portion just proved. The walk stops at the beginning of the last $k$-factor, so all the comparisons used here are inside $w$.

For a word $W$ let $c(W)=P_W(3)$ as in [P1](PARALLAX.md), $\rho(W)=2^{|W|}3^{-s(W)}$ and $g(W)=-c(W)3^{-s(W)}$, with $s$ the one-count. The inverse branch is $I_W(z)=g(W)+\rho(W)z$. For a periodic phase starting with one period $D$, take the real rational anchor $c(D)/(2^{|D|}-3^{s(D)})$. Its odd denominator and the parity bijection give the stated periodic 2-adic itinerary. Its log height is at most $2|D|\le\beta n/32$ by $c(D)\le 3^{|D|}-2^{|D|}$, the all-odd bound. Write $U_*,V_*$ for the entry and exit anchors of $V$, zero for both when $V$ is empty. Since $I_V(V_*)=U_*$,
$$
 I_{UV}(z)=R+\rho(UV)(z-Q),\qquad
 R=g(U)+\rho(U)U_*,\qquad Q=V_* . \tag{29}
$$
The initial arc if present, the short prefix, the at most $b_0$ arcs specifying the first repeated interval and the exit mark determine $(R,Q)$. Empty cases can be padded. Thus
$$
 H_0=(2b_0+2)^{2b_0+6}
$$
bounds the number of pairs, independently of $K,n$. The scalar log height of each coordinate is at most $C_0 n$ for $C_0=10(A+3)$ by (29), clearing $3^{s(U)}$ and the anchor denominator.

## W5. Verify the dominance and valuation hypotheses

Index the initial part by 0, and the long-arc groups by $1,2,\ldots$. Let $t_i$ be the date just after part $i$, $t_{-1}=0$. At date $t$ write $x_t=T^t x$, $M(t)=2^t3^{-s_t}$. If a periodic portion begins at $t$, its anchor $Q'$ has magnitude at most $2^{\beta n/32}$ and differs from $x_t\ge2^{\beta n}$. The numerator of $x_t-Q'$ over its odd denominator is a nonzero integer divisible by $2^{|V|}$ by the parity agreement. Since $x_t\le 2^{t+n+1}$, this gives $|V|\le t+3n$ for $n\ge6$. Taking into account $U$ gives
$$
 t_i\le 2t_{i-1}+(2A+7)n,\qquad
 \lambda i n\le t_i\le D_i n,\quad D_i=(2A+8)2^{i+1}. \tag{30}
$$
These hold for every part that exists. If $K>D_J+1$, at least $J$ long-arc groups must exist since the whole walk lasts $Kn-k$ steps.

Multiply through by the product $\Delta$ of the positive reduced denominators of the list of coordinates $(R,Q)$, each pair included only once. Use as variables the integer $\Delta x$ and the nonzero $\Delta R,\Delta Q$ from this list, padding with unused ones to have
$$
 r=1+2H_0,\qquad C=(2H_0+2)C_0
$$
so all their log heights are bounded by $Cn$. The head is $\Delta x$. Iterating (29) gives
$$
 F_J=\Delta x+\sum_{i=0}^{J}
 [-M(t_{i-1})\Delta R_i+ M(t_i)\Delta Q_i]
 =\Delta M(t_J)x_{t_J}.
 \tag{31}
$$
Use the initial part and part 1 together as group 1 of W3, omitting zero terms. Each subsequent part is a group. Take $L=4$, alphabet $\{-1,1\}$ and $G_i=2D_i$ for all $i\ge0$. Equation (30) gives the height bound on units and $v_2(F_J)\ge\lambda J n$ since $\Delta,x_{t_J}$ are integers.

Compute $J_*$ from W3 with these parameters and $\epsilon=\beta/2$, **before** taking $K=D_{J_*}+2$. For $n$ large enough that $Kn\le2^{\beta n}$, the literal product and (24) yield, through the whole window,
$$
 M(t)=\frac{x}{x_t}\prod_{\substack{j<t\\x_j\text{ odd}}}
 (1+1/(3x_j))\le 2^{1+(1-\beta)n}e^{Kn/(3\cdot2^{\beta n})}\le4\cdot2^{(1-\beta)n}.
$$
For $U$ beginning at $t$, $M(t)g(U)$ equals $-1/3$ times the sum of $M(j)$ over its odd dates, by expansion of the affine formula. Also $M(t)\rho(U)=M(t+|U|)$. Hence both terms of part $i$ in (31) have magnitude at most
$$
 \Delta\,2^{(1-\beta)n}\big(4(A+2)n/3+4\cdot 2^{\beta n/32}\big)
 \le 2^{-\beta n/2}\Delta x .
$$
For example both startup requirements hold for every $n\ge 100\lceil(K+A+10)/\beta\rceil^2$ since $\beta n\ge10(K+A+10)\sqrt n$ and $\log_2 n\le2\sqrt n$. This proves all W3 hypotheses with an explicit scale cutoff.

## W6. Exceptional lengths and a finite positive-orbit test

Enlarge $N$ from W3 by the W5 startup threshold. Greedily take the first available scale $n\ge N$ in $\mathcal E_A$, discard all remaining scales below $Rn$, and continue. The chosen scales number fewer than $q$ by W3. Thus the bad lengths at least $N$ are covered by fewer than $q$ intervals of the form $[n,Rn)$. Such an interval costs at most $1+\ln R$ in harmonic mass and contains at most $1+\log_2 R$ points of any grid $m2^j$. Taking $B=N+q(2+R)$ more than suffices in (25).

**Effective superlinear rate on a density-one set of scales.** Now vary both parameters. Use the choices $K(j),B(j)$ above at $A=j,\ \beta=1/j$ for each positive integer $j$. Put $S_0=0$, $S_a=\sum_{j=1}^a (K(j)+B(j))$ and
$$
 a(n)=\max\{a\ge0:2^{S_a^2}\le n\}.
$$
This computable integer function increases without bound, albeit exceptionally slowly. For all $1\le n\le X$, consider all sources $2^n\le x<2^{n+1}$. Except at a set of scales of harmonic mass at most $\sqrt{\log_2 X}$, **every** such source satisfies
$$
 \min_{0\le t\le n^2}T^t x < 2^{n/\max(1,a(n))}
 \quad\text{or}\quad p_{w_x(n^2)}(n)>a(n)n.
$$
Indeed, a failure with $a(n)=j\ge1$ belongs to $\mathcal E_j$ at $\beta=1/j$ since $K(j)\le \sqrt{\log_2 n}\le n$. Failure at $j=0$ is impossible. Summing the exceptional bounds for $1\le j\le a(\lfloor X\rfloor)$ proves the claim. The same argument gives at most $\sqrt{\log_2 X}$ failures on any one grid $m2^i$ up to $X$. Thus the density here is logarithmic among all lengths, or ordinary among grid indices. There is no averaging over sources. The first alternative is a drop below $x^{o(1)}$. An unbounded positive orbit eventually stays above each fixed threshold since returning infinitely often below it would repeat a state. Its last crossings of $2^n$ therefore require the second alternative at every sufficiently large nonexceptional scale.

**Finite test.** Return to fixed $A,\beta$. Take any $x<2^m$ with $x,m\ge1$ integral. Set
$$
 \boxed{U=2^{(K+2)\,2^B m}.} \tag{32}
$$
If a prefix ending with the first hit of $[U,\infty)$ exists, then for **some** $n\in\{m,2m,\ldots,2^B m\}$ that prefix contains a length-$Kn$ window with more than $An$ distinct length-$n$ factors. Indeed, before that hit take the last state below $2^n$. Its successor belongs to $[2^n,2^{n+1})$, and its next $Kn$ steps are available before the hit since $T(z)\le2z$. The states stay at least $2^n$. Failure of the conclusion would exhibit $B+1$ exceptional scales, contradicting (25).

Consequently, checking just the first $U$ parities for the stated upper complexity bounds on all such subwindows forces a repeated state among the first $U+1$ states. A hit before then would have produced the forbidden subwindow. In the absence of such a hit there are only $U-1$ possible positive labels. For $m=\lceil\log_2(x+1)\rceil$, the bound $U$ is at most $(2(x+1))^{(K+2)2^B}$, polynomial in the source at fixed $A,\beta$. With a global complexity promise $p(n)\le An$ from a specified $n_0$ onward, use $m=\max(n_0,\lceil\log_2(x+1)\rceil)$. An escaping orbit would violate the local bound in **every** such dyadic batch, even when each scale uses its own last crossing.

This is an effective magnitude or repeat bound under the indicated finite language constraint. It does not say a repeat is the trivial cycle, that the last bad $n$ is computable from (25), or that every infinite orbit has this complexity bound. The assumed upper bound on window richness is a genuine extra hypothesis, and (32) is not a practical test. In the opposite direction, the finite calculation is deliberately weaker than the full qualitative assertion of paper 173. A next discriminator is a lower bound on the number of scales with compressible windows along a hypothetical exceptional source that is **independent** of the result being sought.

**Crucible and replay.** The exact tests in [windows.py](windows.py) exercise the finite interfaces in both directions, including long rising runs and arbitrary periodic phases, multiple overlapping short cycles, proportional units, genuine unit cancellation, loss of the dominant head, and changing coefficient orientation. [Receipt](windows.json) reports only finite observations. A real factor count does not enforce a small height by itself. The negative fixed point $-1$ and positive Mersenne lifts share arbitrarily long all-odd prefixes. An estimate omitting the scale-to-horizon relation would fail on those lifts. Keeping a zero sum of two proportional monomials as a relation on the underlying $Z_i$ would invalidate the elimination. Dropping disjointness of multiple pivot columns would invalidate the determinant. The proof uses neither assumption.
