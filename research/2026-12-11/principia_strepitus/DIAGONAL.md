# ST25–26 · A normal diagonal from one Gaussian, and a converse at finer precision

**Steelman.** A circuit with a single vacuum sample keeps calculating more precise approximations to the same number. Every fixed digit eventually settles, and the stream of digits at the advancing observation boundary is normal. Can those facts together prove the original number normal?

The distinction between a limiting output and a moving readout matters even for a single reused Gaussian coordinate. The following two results are local proofs. The first is a counterexample to the proposed inference. The second gives a sufficient precision condition that restores it, including the difficult case of near-boundary carries.

## ST25 · One reused coordinate suffices to fool the advancing readout

Let $b=16$ and let $a_n$ be **any deterministic sequence of real numbers**. There is a single explicit sequence of positive integers $L_n=O((1+\log n)^4)$, chosen independently of the $a_n$, such that for one Gaussian draw $G$ almost surely

$$
 y_n=\{a_n+L_n G\}
$$

has uniform overlapping blocks of every fixed length on the corresponding tori. This statement holds for every absolutely continuous input law. The null set is allowed to depend on the deterministic sequence. Statements for countably many specified sequences hold simultaneously. The process need not be independent in distribution. Each finite block is supported on a translated one-dimensional subtorus for the given dates.

**Construction and proof.** Work on the epoch $2^j\le n<2^{j+1}$, $j\ge1$. Put $P=j^4$ and $d=\lfloor\sqrt j\rfloor$. Concatenate every length-$d$ word over $1,\ldots,P$ in lexicographic order and cycle the resulting list of integers through the epoch. Restart at the next epoch. Set $L_1=1$. Its period within epoch $j$ has length $D=dP^d=2^{o(j)}$ (an available period suffices).

Fix a nonzero integer vector $h$ of length $k$. In each epoch prefix discard starting positions whose $k$ entries cross a word boundary or epoch end. This removes $O_k(2^j/d+1)$ positions. At each fixed offset inside one complete list of words, at most $P^{d-1}$ words can give any prescribed value of the integer

$$
 m_n=\sum_{i=0}^{k-1}h_i L_{n+i}
$$

because fixing all coordinates but one with nonzero coefficient determines the last one. Thus the maximal multiplicity of any $m_n$ on retained starts is at most $2^j/P+D$. Integrate the squared modulus of the sum of $e(\sum_i h_i a_{n+i}+m_n G)$ over a uniform $G$ modulo one. By orthogonality and this multiplicity bound, after dividing the sum by $2^j$ its second moment is at most $1/P+D/2^j$, for **any** prefix. The deterministic phases have modulus one and require no cancellation assumption.

Check $j+1$ evenly spaced prefixes. The sum over epochs of the resulting union bounds at any fixed positive tolerance is finite. By Borel–Cantelli, countably many rational tolerances, and interpolation costing at most $1/j+2^{-j}$, the maximum normalized prefix error tends to zero almost surely. Restore discarded positions and combine completed epochs by geometric summation. Countability of $k,h$ and the Fourier criterion give the result for Lebesgue almost every $G\bmod1$, hence also for the Gaussian. The proof makes no exchange of the quantifiers over $G$ and over arbitrary deterministic offsets.

**Apply it to the actual BBP program.** Use the rational $a_n=U_n$. Before taking a digit report

$$
 \widetilde\alpha_n=b^{-n}\big(U_n+\{L_n G\}\big),\qquad
 |\widetilde\alpha_n-\alpha|< b^{-n}.
$$

The inequality uses $0<T_n<1$. Every fixed prefix eventually stabilizes to the correct digits by irrationality. Yet the advancing digits $\lfloor b\{b^n\widetilde\alpha_n\}\rfloor$ are normal almost surely by ST25, even for the control $U_n=0,\alpha=0$ (fixed prefixes also stabilize in this control). The same conclusion holds for the exact completed offsets $a_n=b^n\alpha$. The fractional part in the noise term simply saves input amplitude. Omitting it still gives the same moving digits with approximation error $O_G(b^{-n}(1+\log n)^4)$.

This is a concrete failure with the original rational BBP recurrence still inside the circuit. It changes the last readout. Exact real access to $G$ is a resource. Finite output decisions are possible almost surely by interval refinement, with no uniform worst-case bound at ties.

## ST26 · When normality of the advancing digits does transfer

Let $x_n=\{b^n\theta\}$ and let $y_n$ be arbitrary observed angles with $\|y_n-x_n\|_{\mathbb T}\to0$ **in natural density**, meaning that every fixed positive error threshold is exceeded on a density-zero set. Then

$$
 \big(\lfloor b y_n\rfloor\big)_{n\ge1}\text{ is a normal digit tape}
 \quad\Longleftrightarrow\quad
 \theta\text{ is normal in base }b .
$$

Here take representatives in $[0,1)$. In the forward implication no regularity of the true orbit near digit boundaries is assumed.

**Proof.** If the true tape is normal, its angles are uniformly distributed, so the upper density of altered digits is at most $2b\epsilon$ for every small $\epsilon>0$. Conversely suppose the observed tape is normal. Fix $k$. Except on a density-zero set of starts, the errors at dates $n,\ldots,n+k$ are all below $\epsilon=b^{-k-2}$. If the digit at $n$ differs, $x_n$ lies within $\epsilon$ of some multiple of $1/b$. Hence for $1\le i\le k$ the true angle $x_{n+i}$ is within $b^i\epsilon$ of zero on the circle. The next $k$ observed digits must all lie in $\{0,b-1\}$ since $b^k\epsilon+\epsilon<1/b$. Those observed blocks have total frequency $(2/b)^k$. Let $k$ grow. Again altered digits have density zero. An alteration of density zero changes the frequencies of no fixed length of block, proving the equivalence. This proof uses $b>2$.

In particular the unperturbed rational observations $\{U_n\}$ meet the accuracy hypothesis, regardless of the unknown carry statistics. One may also move the ST25 perturbation back by any diverging number of hex places. The easy normality proof then no longer applies. The criterion identifies exactly where **this attempted transfer** needs more than convergence of each fixed digit. It is a sufficient error condition, with the one-unit control refuting a general replacement by $O(b^{-n})$ absolute source error. Normality of the unperturbed reports remains open.

[diagonal.py](diagonal.py) enumerates small exact multiplicities and carry neighborhoods. It includes a cancellation choice that violates the independence of the offsets from the reused coordinate. No finite word frequency is used as evidence for an infinite hypothesis.
