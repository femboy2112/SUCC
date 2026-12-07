# What a past record can predict on the literal BBP carrier

Take a uniformly sampled physical clock. An observer sees the specified labels and measurements at relative times. Showing it the absolute clock would identify the row in the deterministic experiment. All entropies in this note use natural logarithms. The two prime constructions below use different physical observables.

## The three fixed deep carriers survive conditioning on a growing past

Use [DC-01/02](../../2026-12-06/interferentia_deep_carrier/CONVOLUTION.md) and [DC-06/07](../../2026-12-06/interferentia_deep_carrier/SIGNAL.md) on their original stride-four shell. Fix \(d=16, M=36,\theta=1/16, b=16^4\). At each of \(p=5,37,73\), \(X_p(j)\) is the full real primary fraction of the actual deep filtered return, with the threshold held fixed for the shell's entire finite history. Its companion is \(Y_p(j)=\{D_j-X_p(j)\}\), and \(\Lambda_j\) records the address, plateau and three low local return mantissas. Let
\[
m=\lfloor\log_b(B)/16\rfloor,\qquad t+L=m,\qquad
P_n=(\lfloor b X_p(n-4t)\rfloor,\ldots,\lfloor b X_p(n-4)\rfloor),
\quad A_n=\lfloor b^L X_p(n)\rfloor .
\]
Let \(T_n\) be the entire local label record from \(n-4t\) through \(n\); intermediate physical ticks may be included. Give incomplete records an escape label. Write \(W_n=(T_n,P_n)\). This sampling convention uses returns from a window of length \(d\). The strictly causal version retains local returns only through \(n-d\) and forms each historical carrier digit at clock \(j\) from the past-computable state \(\{(16^d-1)\rho_p(U_{T_p}(j))\}\). It agrees with the previous carrier digit on good plateaus.

**Past-conditioned theorem.** Uniformly for splits \(t+L=m\), each fixed carrier has
\[
H(A_n\mid W_n)\ge L\log b-o(1).
\]
The same estimate holds for the strictly causal record, and after any deterministic compression of the observations. On good windows, the real word in \(A_n\) is also the next \(L\) actual stride-four carrier digits.

**Proof.** Put \(j=n-4t\). Shifting a uniform stride-four shell by \(4t\) changes at most \(O(t/B)\) of its probability mass. Use the original shell experiment at \(j\); pad undefined boundary records arbitrarily. DC-06 gives the pair consisting of its length-\(m\) bin and \(\Lambda_j\) a conditional entropy deficit \(o(1)\). Splitting that bin into a prefix of length \(t\) and a suffix of length \(L\) is bijective, including at bin boundaries under the floor convention. Given \(\Lambda_j\) and the prefix, the suffix has entropy at least \(L\log b-o(1)\) by the chain rule.

Reject windows crossing either shell edge or a cut between \(j\) and \(n+4(L-1)+d\). There are \(O(B^\theta)\) cuts, so the mass of exceptions, including shift endpoints, is \(r=O((m+d)B^{\theta-1})\). On the others the actual filtered state and its return rotate freely by 16. Therefore the prefix is \(P_n\), and the suffix is \(A_n\). From \(\Lambda_j\), the intervening addresses are translated modulo 36, the plateau is constant, and every low return numerator is multiplied by the corresponding power of 16 modulo \(q^{\ell_q}\) for \(q=5,37,73\). The entire local record is a function of the initial label on these windows. Extend that function arbitrarily off the plateau. Conditioning on this predicted record costs no more than conditioning on \(\Lambda_j\). Coupling to the actual records costs at most \(2h_2(r)+r L\log b=o(1)\) in conditional entropy, where \(h_2\) uses natural logarithms. To see the bound, condition both experiments on the disagreement flag; the good parts coincide and each bad-part conditional entropy lies in \([0,L\log b]\). This argument has no factor for the size of the transcript alphabet. Deleting the last \(d\) local return times weakens conditioning, and replacing past carrier digits by their past-computable versions changes only the same exceptional mass. This proves the strictly causal assertion.

**Consequence for the residual.** Set \(S_n=\lfloor b^LY_p(n)\rfloor\). For either instrument above, the DC-07 one-bit addition and completion transport give
\[
D_L^*:=L\log b-H(\lfloor b^L R_n\rfloor)
\ \le\ I(A_n;S_n\mid W_n)+\log 6+o(1).
\]
Indeed the raw sum given \(S_n,W_n\) determines \(A_n\) up to two adjacent bins, and completion changes the entropy by at most \(\log 3\). On any subsequence with a fixed length-\(k\) deficit \(D_k^*\ge\delta>0\), DC-07 subadditivity gives \(D_L^*\ge\lfloor L/k\rfloor(\delta-o(1))\) for \(L\le m\). Thus if \(L/m\to\lambda>0\), on the same subsequence and for **each** of the three primes,
\[
\liminf\frac{I(A_n;S_n\mid W_n)}{\log B}
\ \ge\ \frac{\lambda\delta}{16k\log b}.
\]
Nonnormality supplies such a subsequence by DC-07. Half of DC-06's proven digit budget may therefore be spent on observing the actual past and half on predicting future digits. On all shells, an \(o(L)\) upper bound on this conditional information, for any one of the three primes and such a split, would imply normality. No residual-side upper bound follows from the concatenation. Conditioning on an extra measurement can raise or lower mutual information; the proof re-establishes carrier entropy and the carry inequality for the enlarged observer.

## A long-lag echo on the distinct moving prime

Now use the [full moving-primary state](../inferential_dichotomies/PRIME_FIBERS.md), sampled at every integer \(B\le n<2B\), with the original selection of the least admissible \(p\in[5B,6B]\). Let \(a_n=\rho_p(U_n)\). Until the next active multiple, its exact numerator is \([4\,16^{n-n_p}]_p\) from \(n_p=(p+7)/8\) onwards. In particular all shell starts are on that branch.

**An old word repeated on three quarters of every large shell.** Take the single scheduled lag
\[
u=(p-1)/8 .
\]
It grows linearly with \(B\). Since \(p\equiv9\pmod{16}\), the supplementary law \((2/p)=1\) and Euler's criterion give \(16^u=2^{(p-1)/2}\equiv1\pmod p\). On every actual clock
\[
n\in E_B=[\max(B,(p+3)/4),2B)\cap\mathbb Z
\qquad\text{one has}\qquad a_{n-u}=a_n.
\]
The endpoint is \(n_p+u\), exactly when the old state has received its first injection. On the rest of a large shell the old state is still zero. For each fixed \(0<\epsilon<1\), the same progression prime-count and exceptional-order product used to select \(p\) give \(\gg_\epsilon B/\log B\) admissible candidates in \([5B,(5+\epsilon)B]\) after removing \(O(B^{2/3})\) exceptions. Hence \(p/B\to5\), and \(|E_B|/B\to3/4\). The actual order is an odd divisor of \(u\); using the full \(u\) gives an explicit lag without computing that order.

The repeated word also has measurable entropy. For the #719 local observer \(\mathcal O_n\) and its supported lengths \(L=\lfloor c\log_{16} B\rfloor\), use a past record \(H\) returning an escape symbol before the old prime's birth and otherwise \(\lfloor 16^L a_{n-u}\rfloor\). The conditional prime theorem applies on \(E_B\): clip each of its existing progressions to this terminal interval and divide by \(|E_B|\asymp B\). The number of progression ends and bad points has the same bound as before, and the complete-period bound is proportional to retained length. Thus the present bin \(A\) satisfies \(H(A\mid \mathcal O,E_B)\ge L\log16-o(L)\), where the conditioning here means sampling on \(E_B\). The past record reveals membership in \(E_B\) and, on this event, the exact present bin. The chain rule gives
\[
 I(A;H\mid\mathcal O)\ge (3/4-o(1))L\log16 .
\]
The same echo holds literally at single-digit resolution. An assertion that *every* diverging lag eventually loses predictive power fails on the selected arithmetic source. This echo concerns the moving carrier. The mandatory residual information theorem above concerns the three fixed deep carriers.

Two instrument boundaries help interpret this comparison. First, the #719 conditional prime theorem also screens a short contiguous past followed by a future word whenever their combined hexadecimal length is below its logarithmic budget. Apply its whole-bin law to the earlier start and use the same concatenation, local-plateau reconstruction and endpoint argument as above, now with stride one. Second, on the moving carrier \(K=\lceil\log_{16}p\rceil\) leading hexadecimal digits at a single earlier post-birth clock identify its numerator: each bin has width at most \(1/p\). Within the clean branch that one sufficiently precise measurement determines every subsequent state by modular multiplication. These are different limits in lag, measurement precision, and shell size. There is no transfinite event in either proof.

## Checks and proof frontier

The [executable probe](causal_prime_memory_probe.py) computes the local primary states from the four original taps, compares deep projections with a separately grouped address sum, and checks the window reconstruction on good clocks. It separately tests the moving-prime echo, exact onset, one-step lag mutation and exact decoding from a fine historical bin. The receipt uses finite integer identities; entropy rates above follow from the paper estimates. A residual-side proof must still control how the actual complementary primary sum depends on the new carrier digits once the specified past is given.

**Adjacent signed returns on the moving prime.** There is an all-lag statement on the overlap of the shell with its translate. Put \(s=\operatorname{ord}_p(16)\). For fixed \(0<\beta<1\) and any lag \(1\le d'\le(1-\beta)B\), take starts \(B\le n<2B-d'\), keeping the original fixed local observation instrument. The full primary increment is exactly \(\{(16^{d'}-1)a_n\}\). If \(s\mid d'\) it vanishes everywhere. Otherwise its conditional law has the same interval or growing-bin bounds as #719, with constants depending on \(\beta\): clip the old progressions to the overlap and multiply each frequency by the nonzero residue \(16^{d'}-1\). The selected-prime character bound is uniform over all such residues. Since \(s>p^{1/3}\), at most \(O(B^{2/3})\) lags in this range can vanish. At the consecutive lags \(s,s+1\), the increments are respectively zero and \(\{15a_n\}\) on at least \(B/4-1\) common starts, using \(s\le(p-1)/8\). Both use the same source, observer and shell. This concerns the increments of the moving primary component; the real BBP return includes the remaining primary contributions.
