# Pi · The cost of a coarse descendant aperture

**Status.** The comparison below is a finite partition theorem and a uniform transfer for the prescribed prime bank on every nonempty window. The original OT-08 residual estimate remains open. Use the coverage and entropy-transfer hypotheses in the stated conditional OT-07 implication. TARGET PS remains the normality criterion for every sufficiently large integer shell at fixed width \(1/16\). [Selected-source campaign](../ASCENSIO_V.md) · [Pi workstream](PI.md) · [Proof spine](../../principia/PROOF_SPINE.md)

## Source and charge

Use the literal BBP rail with \(U_0=0\), the four signed lanes and its actual completion. For an integer \(X\), fix \(M=16^{\lfloor(2/5)\log_{16}X\rfloor}\) and take the prescribed complete bank of primes \(p=8u+1\in[X,5X/4]\) with \(L_p=\operatorname{ord}_p(16)>\sqrt p/\log p\). Suppose the bank is nonempty and let \(I_X=\bigcap_p[u+1,4u]\cap\mathbb Z\), \(N=|I_X|\), and \(W=\sum_p\log p\). Set \(i_n=\lfloor M\{U_n\}\rfloor\) for every start \(n\). For fixed forward depth \(H\) and integer mode \(k\), a descendant phase can supply the tag \(j_n=\lfloor Q\{kU_{n+H}\}\rfloor\). Its clock, availability, cost and all retained source marks are part of that choice. [Source passport](../../principia/SOURCE_PASSPORT.md) · [Operation Talisman](../OPERATION_TALISMAN.md)

For a partition \(P\) of the starts write \(C_P(n)\) for the cell of \(n\), and let \(\mathbb E\) denote the uniform average over starts. Define

\[
a_P(n)=\frac{M}{N}|C_P(n)|,\qquad
b_P(n)=\frac{M}{NW}\sum_{m\in C_P(n)}
  \sum_{p:L_p\nmid(m-n)}\log p,\qquad
A_P=\mathbb E\log(1+a_P),\quad B_P=\mathbb E\log(1+b_P).
\]

These are ordered, per-start charges. Each \(a_P(n)\) counts \(n\) itself. Its self-pair contributes zero to \(b_P(n)\). The log remains inside the average, and the normalization \(M/(NW)\) stays fixed under refinement. Write \(P\) for the old bin partition, \(P'\) for the joint bin/tag partition, \(c_i\) for an old cell count, \(c_{ij}\) for a positive joint cell count, and \(q_i\) for the number of occupied tags within an occupied old cell.

## Exact bounds for a tagged partition

For the start \((i,j)\), let \(a=M/N\). Then

\[
1\le\frac{1+ac_i}{1+ac_{ij}}\le\frac{c_i}{c_{ij}},
\qquad
0\le A_P-A_{P'}\le
\mathbb E\log(c_i/c_{ij})=H(J\mid I)\le\log Q .
\]

Multiplying the right ratio inequality by \(c_{ij}(1+ac_{ij})\) reduces it to \((1+ac_i)c_{ij}\le(1+ac_{ij})c_i\). The entropy identity uses conditional entropy with natural logarithms. The finite bound improves when few tags are occupied.

\[
A_P-A_{P'}\le
\sum_{i:c_i>0}\frac{c_i}{N}
 \log\frac{1+ac_i}{1+ac_i/q_i}
\le
\log\frac{1+M}{1+M/\min(Q,N)}.
\]

Indeed \(s\mapsto s\log(1+as)\) has second derivative \(a(2+as)/(1+as)^2>0\) on \(s\ge0\). Jensen in an occupied old cell gives \(\sum_{j:c_{ij}>0}c_{ij}\log(1+ac_{ij})\ge c_i\log(1+ac_i/q_i)\), with equality exactly at equal occupied subcell sizes. Apply monotonicity of \(\log[(1+x)/(1+x/q)]\) in \(x\ge0\) and \(q\ge1\) to obtain the global bound. When the \(Q\) available labels include empty subcells, the same convexity with coefficient \(MQ\) and all \(Q\) subcells gives \(A_P\le\mathbb E\log(1+MQc_{ij}/N)\). That last upper bound changes the charge and would require a fresh estimate on every removed class.

For a contiguous window each residue modulo \(L_p\) contains at most \(\lceil N/L_p\rceil\) positions. Consequently, at either partition and each start,

\[
0\le a_P(n)-b_P(n)\le
\epsilon_X=\frac{M}{NW}\sum_p(\log p)\lceil N/L_p\rceil
\le M\left(\max_p L_p^{-1}+\frac1N\right).
\]

The ratio of \(1+a_P(n)\) to \(1+b_P(n)\) is at most \(1+\epsilon_X\), so each raw minus weighted log average belongs to \([0,\log(1+\epsilon_X)]\). Taking the difference for the two partitions gives

\[
\left|(B_P-B_{P'})-(A_P-A_{P'})\right|
\le\log(1+\epsilon_X),\qquad B_P\ge B_{P'}.
\]

Here \(N=4u_{\min}-u_{\max}\ge11X/32-3/8\) for the prescribed nonempty bank. The order threshold bounds \(L_p^{-1}\) by \(\log(5X/4)/\sqrt X\). With \(M\le X^{2/5}\) this yields \(\epsilon_X=O(X^{-1/10}\log X)\) uniformly on the nonempty windows. The estimate uses only the stated order threshold, window geometry and positive weights.

## Leading loss and circular aperture

At a start write \(s=[\log(Mc_i/N)]_+\) for the positive part and \(\ell=\log(c_i/c_{ij})\). Since \(\log(1+e^t)=t_++\log(1+e^{-|t|})\), the raw loss differs from \(\mathbb E\min(s,\ell)\) by at most \(\log2\). The weighted loss adds at most \(\log(1+\epsilon_X)\) to this error. Thus

\[
\frac{B_P-B_{P'}}{\log M}\longrightarrow0
\quad\Longleftrightarrow\quad
\frac{\mathbb E\min(s,\ell)}{\log M}\longrightarrow0 .
\]

In particular \(\log Q=o(\log M)\) suffices. The condition also allows larger tag alphabets. Since \(0\le\min(s,\ell)\le\log M\), it holds exactly when, for every \(\eta>0\), the fraction of starts satisfying both \(c_i/N\ge M^{-1+\eta}\) and \(c_{ij}/c_i\le M^{-\eta}\) tends to zero. Indeed each such event gives a lower bound of \(\eta\log M\) on the truncated loss, and its complement gives an upper bound of that size.

Let \(B_\delta\) use the old charge with partners restricted by \(\|k(U_{m+H}-U_{n+H})\|\le\delta\), where \(\|x\|\) is distance to the nearest integer. For \(0<\delta\le1/2\), take \(Q=\lceil1/\delta\rceil\). Equal tags imply the aperture because the fractional phases lie in the same half-open interval of length \(1/Q\). Circularly close pairs across a hard bin seam may have different tags. Nonnegative charge gives \(B_{P'}\le B_\delta\le B_P\). Therefore

\[
0\le B_P-B_\delta\le
\log Q+\log(1+\epsilon_X).
\]

Every schedule with \(\log(1/\delta_X)=o(\log M)\) preserves the normalized full OT-08 condition. For example \(Q=\lceil\log M\rceil\) is admissible at large \(M\). If the already removed RD classes have averaged log charge \(o(\log M)\) at the original normalization, their aperture intersection does as well by monotonicity. For each start the inequality \(\log(1+x+y)\le\log(1+x)+\log(1+y)\) then shows that the aperture residual alone is sufficient and necessary for the same normalized condition. Check the original removal estimates and their quantifiers before making this substitution. [RD-10 on its pinned branch](https://github.com/femboy2112/SUCC/blob/f4fcdb71b9d9cd73b88fc361f8aa7669acbb0c54/research/2026-12-31/principia_realizationis_defectus/CLAIMS.md#L17)

## Controls and remaining estimate

- **Full resolution can erase leading charge.** With one old cell, \(Q=M\) equal subcells and \(N\) a multiple of \(M\), the raw averages are \(\log(1+M)\) and \(\log2\). The normalized loss tends to one. Place the descendant phases uniformly at \(j/M\) for \(0\le j<M\). The circular aperture \(1/M\) then admits exactly three phase values per start for \(M\ge3\), giving raw average \(\log4\) and the same limiting loss. Both comparisons retain that asymptotic for an artificial single return clock with period at least \(N\) and \(N=M^2\), because each restricted partner set then loses only its self-pair.
- **Return sparsity matters.** With one old cell on an even interval, an artificial period-two return clock and a parity tag, the weighted averages are \(\log(1+M/2)\) and zero. Two tags can erase leading charge when the order threshold is absent. Both examples are abstract partition controls.
- **The literal BBP control has two scales.** The \(X=1024\) fixture at mode 3 and \(M=16\) leaves 450 of its 516 forward residual pairs outside the fine mode-three near-zero arc. The pair \((157,285)\) starts in bins \((11,11)\) and ends in \((2,7)\). The recorded \(X=1177\) run and the matching-force wrong-entry \(1/3\) run are additional finite checks. Run the independent replay from the repository root. [Replay instructions and reference](../../integration/ascensio_v/REPLAY.md)

The remaining estimate uses the original prime weights, both pair orientations, literal carry and winding, and the completed shift on the authentic source. Bound the resulting residual in a predeclared coarse aperture uniformly as the all-integer scale grows. The entropy comparison pays the partition change. Acquisition of the descendant read and asymptotic cancellation among the retained pairs remain separate obligations. [Pi workstream](PI.md)

The native arithmetic replay compares exact log-prime exponent vectors in both orientations. Its radius-$1/3$ controls are finite coarse apertures. At $X=1024$, of 1,032 ordered residual pairs 348 share a tag and 736 lie within the aperture. Each per-start count in the replay is an exponent of its displayed prime, whose logarithm supplies the weight. The optional detail report retains the signed pair carry and raw phases used for each cut.

~~~sh
PYTHONPATH=. python docs/integration/ascensio_v/bbp_aperture.py --scale 1024 --tags 3
PYTHONPATH=. python docs/integration/ascensio_v/bbp_aperture.py --scale 1177 --tags 3
~~~

The reviewed Green aperture inequality gives a separate histogram loss bound. The fixed-width tent also transfers through the actual paid far mask under its stated transport and omission estimates. The masked tent and the OT-08 log-prime charge have different normalizations. [Green cell-uniformization review](../../integration/ascensio_v/LOCATOR_210.md) · [Fixed-width signed tent review](../../integration/ascensio_v/LOCATOR_217.md)
