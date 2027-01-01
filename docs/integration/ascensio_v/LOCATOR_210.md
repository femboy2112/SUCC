# Ascensio V · Locator 210 Green comparison

The directed mathematical relation is **IP-01’s Green energy identity, assigned-cell uniformization and the Fourier gap imply TD-GREEN**. The original edge labels the two statements `equivalent_to`. Keep that row as historical evidence and record the directed implication in the live relation review. The Green identity is common proof input. The earlier TD manuscript supplies its own argument, so the relation does not identify a later manuscript as an earlier historical dependency. [Frozen graph](https://github.com/femboy2112/SUCC/blob/e019958a68cdfd437445b188c298283f1c65bd19/docs/integration/main_xxxii/MATHEMATICAL_DEPENDENCY_GRAPH.json) · [Locator audit](https://github.com/femboy2112/SUCC/blob/52ae61d28721afcf42dc6316aaab008d1ef2da91/docs/integration/ascensio/LOCATORS.md#L36)

| Statement | Original source pin and scope |
|---|---|
| IP-01 | #946, `1f7035c1d214c8cd787ff9dcf704b9532176214c`, manuscript blob `9f7952dc209a726a6dbe32ca549cbe84b40bf149`. Lines 29–46 specify the operator, reflected spatial kernel and current orientation. Lines 50–64 specify the centered primitive of finite circle probabilities and their signed differences. [Pinned source](https://github.com/femboy2112/SUCC/blob/1f7035c1d214c8cd787ff9dcf704b9532176214c/research/2026-12-17/principia_interpolationis/MANUSCRIPT.md#L27-L64) |
| TD-GREEN | #945, `c27505d92a6fa10c3d7763188f39f1bc4d4f813a`, manuscript blob `e0c811211764f8882376f564a4fbf2df580c8bcb`. Lines 225–245 assign a uniform aperture to each coded cyclic-word phase, bound the smoothing error, and apply the spectral gap. The selected BBP winding transport and the subsequent accumulated action require the separate premises at lines 170–219 and 247–267. [Aperture bound](https://github.com/femboy2112/SUCC/blob/c27505d92a6fa10c3d7763188f39f1bc4d4f813a/research/2026-12-17/principia_tenacitatis/MANUSCRIPT.md#L223-L245) · [Winding transport](https://github.com/femboy2112/SUCC/blob/c27505d92a6fa10c3d7763188f39f1bc4d4f813a/research/2026-12-17/principia_tenacitatis/MANUSCRIPT.md#L170-L219) |

Both original manuscript blobs match the corresponding paths at the frozen graph’s commit `e019958a68cdfd437445b188c298283f1c65bd19`. The graph uses zero-based edge index 210. Its citation to IP lines 245–246 states agreement in the use of the Green construction. It supplies no proof of a reverse implication. [Frozen graph edge](https://github.com/femboy2112/SUCC/blob/e019958a68cdfd437445b188c298283f1c65bd19/docs/integration/main_xxxii/MATHEMATICAL_DEPENDENCY_GRAPH.json#L1709-L1715) · [IP comparison](https://github.com/femboy2112/SUCC/blob/1f7035c1d214c8cd787ff9dcf704b9532176214c/research/2026-12-17/principia_interpolationis/MANUSCRIPT.md#L238-L246)

## The directed implication

Let $G(t)=B_2(\{t\})$ on the unit circle with Haar probability $dx$. For finite real signed measures $\sigma$ with total mass zero, Fourier coefficients give the centered periodic primitive $D_\sigma$ and
$$
J(\sigma)=\iint G(x-y)\,d\sigma(x)d\sigma(y)
=\sum_{m\ne0}\frac{|\widehat\sigma(m)|^2}{2\pi^2m^2}
=2\|D_\sigma\|_2^2 .
$$
The kernel series converges absolutely and uniformly, since its coefficients are summable. The coefficients of $D_\sigma$ are square summable by boundedness of the measure coefficients, so Parseval applies. This extends the signed atomic statement to the cell density used by TD. For a probability $\mu$ write $J(\mu)$ for $J(\mu-dx)$. These energies agree with the direct double integral because $G$ has zero constant mode.

Fix an integer $b\ge2$ and $k\ge1$. Put $N=b^k$ and $h=N^{-1}$. Give each atom of a finite probability cloud $\mu$ a chosen cell label $i$ whose closed radix cell contains it. This includes TD’s symbolic endpoint assignments. Keep the original point even when it lies at a shared boundary. Let $p_i$ be the total mass carrying label $i$, $\nu$ the measure that is uniform within each cell with mass $p_i$, and $f=d\nu/dx$. Then
$$
E_k=\|f-1\|_2^2=h^{-1}\sum_i p_i^2-1,\qquad
J(\nu)\le \frac{E_k}{2\pi^2}.
$$
The second statement uses $m^2\ge1$ on every nonzero Fourier mode of $f-1$. It keeps the zero mode removed. The feature distance $\|\Psi(x)-\Psi(y)\|^2=2d(1-d)$, where $d$ is circular distance, follows from $2(G(0)-G(x-y))$. Under the same-cell coupling, $d\le h$. Triangle and Jensen therefore give
$$
\sqrt{J(\mu)}\le\sqrt{J(\nu)}+\sqrt{J(\mu-\nu)}
\le\frac{\sqrt{E_k}}{\sqrt2\pi}+\sqrt{2h}.
$$
Solving for $E_k$ yields the exact inequality called TD-GREEN in the donor, with its original quantifiers and normalization.

## Exact cell-uniformization loss

The same signed primitive gives the following sharp bound on the larger class of finite marked clouds with a prescribed histogram. For every fixed mass vector $p=(p_0,\ldots,p_{N-1})$,
$$
\max_\mu J(\mu-\nu)=
\frac{2h}{3}\sum_i p_i^2-
\frac{h^2}{2}\min_{\varepsilon_i\in\{-1,1\}}
      \left(\sum_i\varepsilon_i p_i\right)^2 .
$$
The maximum ranges over clouds that can distribute the mass of each label within its closed cell. Shape restrictions on a specific cyclic word can remove some maximizing placements.

To prove the formula, choose one atom of mass $p_i$ in each cell at relative coordinate $z_i\in[0,h]$. The difference between that atom and its cell-uniformized counterpart has a primitive supported on that closed cell. In the cell interior it is
$$
F_i(t)=p_i\big(\mathbf 1_{\{z_i\le t\}}-t/h\big).
$$
Its endpoint jumps retain any atom assigned there, including the circle seam. The interior supports of different $F_i$ are disjoint. The centered primitive of the entire difference is $\sum_i F_i-\sum_i\int F_i$. The integrals are
$$
\int F_i=p_i(h/2-z_i),\qquad
\int F_i^2=p_i^2(h/3-z_i+z_i^2/h).
$$
It follows that
$$
J(\mu-\nu)=2\sum_i p_i^2(h/3-z_i+z_i^2/h)
           -2\left[\sum_i p_i(h/2-z_i)\right]^2.
$$
This function is convex in each coordinate separately. Its second derivative in coordinate $i$ is $4p_i^2(h^{-1}-1)$. Replacing one coordinate at a time by a better endpoint shows that the maximum is attained with all $z_i\in\{0,h\}$. The remaining choice minimizes the signed sum in the claimed formula. An arbitrary finite allocation with the same masses is a convex combination of single-atom allocations, by expanding independently over the points in each labeled cell. Convexity of the signed Green energy bounds its value by their maximum. This is a convexity argument on the declared observables and makes no sampling assumption on the selected source.

In particular
$$
J(\mu-\nu)\le \frac{2h^2}{3}(1+E_k).
$$
Thus an explicit lower bound from the sharper loss estimate on the aperture energy is
$$
E_k\ge
\left[\frac{(\sqrt{J(\mu)}-\sqrt{2/3}\,h)_+}
{1/(\sqrt2\pi)+\sqrt{2/3}\,h}\right]^2 .
$$
It follows by triangle and $\sqrt{1+E_k}\le1+\sqrt{E_k}$.

The exact strongest spectral constant for this cell density alone can also be retained. If $u_i$ are the nodal values of its centered piecewise-linear primitive, then
$$
J(\nu)=\frac{2h}{3}\sum_i(2u_i^2+u_i u_{i+1}),\qquad
E_k=\frac{2}{h}\sum_i(u_i^2-u_i u_{i+1}).
$$
Because $\sum_i u_i=0$, discrete Fourier diagonalization gives
$$
J(\nu)\le C_N E_k,\qquad
C_N=h^2\left[\frac{1}{2\sin^2(\pi/N)}-\frac13\right].
$$
The maximum ratio is on modes of lowest nonzero frequency. A sufficiently small real multiple of such a mode keeps the cell density nonnegative and attains the constant. One can replace $1/(\sqrt2\pi)$ by $\sqrt{C_N}$ in the displayed explicit lower bound. This sharpens the aperture estimate on the stated domain.

## Exact obstructions and quantifiers

The same aperture counts can conceal different Green energies even on actual periodic radix-phase clouds. Take each cyclic rotation with its multiplicity, and assign by the first digit. Direct rational evaluation of the Bernoulli kernel gives these comparisons.

| Radix | Cyclic words | Shared $E_1$ | Green energies in word order |
|---:|---|---:|---|
| 2 | `01` and `0011` | 0 | $1/18$ and $1/60$ |
| 16 | `08` and `0088` | 7 | $73/1734$ and $53/1542$ |

For example the binary clouds have phases $(1/3,2/3)$ and $(1/5,2/5,4/5,3/5)$. The radix-16 clouds have phases $(8,128)/255$ and $(8,128,2048,1928)/3855$. The distinction survives a known symbolic first-digit aperture. At the statement level a second control is to replace the full Green functional by half of itself. TD-GREEN still holds for this smaller energy because its right-hand side is monotone in that energy. The reflected Green normalization $HG=\delta_0-1$ changes under the rescaling. The scalar bound therefore cannot characterize IP-01’s operator identity.

For any fixed radix $b\ge2$, the cyclic phase cloud of a de Bruijn word of order $r$ has $E_r=0$. Every order-$r$ digit cell occurs exactly once. Its $b^r$ distinct next words also occur once, so
$$
J(\mu_r)\le \tfrac23 b^{-2r}\longrightarrow0,\qquad
E_{r+1}=b-1.
$$
This keeps the entire word authentic as a periodic radix history while falsifying the reverse estimate at the prescribed growing aperture $r+1$. The words vary with $r$. They supply no statement about the actual selected BBP orbit.

There is a reverse convergence fact for **each fixed** $k$. For a sequence of probability clouds with $J(\mu_j)\to0$, each nonzero Fourier coefficient tends to zero, so $\mu_j$ tends weakly to Haar. Every given cell boundary has zero Haar mass. Open-cell and closed-cell counts therefore squeeze the assigned $p_i$ to $h$, giving $E_k(\mu_j)\to0$. The forward implication also holds when $k_j\to\infty$ and $E_{k_j}\to0$, by the displayed loss bound. A growing aperture chosen in advance retains an independent scale obligation.

The exact arithmetic control computes the signed energy independently using $G(x-y)=(x-y)^2-|x-y|+1/6$ on a length-one lift. It verified 32 attaining endpoint placements, 128 interior controls and all four cyclic energies. Run `python docs/integration/ascensio_v/locator_210.py`. The Green transport and sharper loss bound leave the selected upper aperture-action estimate in TD-TARGET open. [TD comparison and target](https://github.com/femboy2112/SUCC/blob/c27505d92a6fa10c3d7763188f39f1bc4d4f813a/research/2026-12-17/principia_tenacitatis/MANUSCRIPT.md#L247-L273)
