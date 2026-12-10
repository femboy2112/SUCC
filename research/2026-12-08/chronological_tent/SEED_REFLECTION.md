# Seed reflection, terminal inversion and the sharp locked class

Use the Main XXVII normalization, with the first injection numbered 1. Set
\[
U_0(s)=s,\quad U_n(s)=16U_{n-1}(s)+r(n),\quad
T_n=\sum_{j\ge1}16^{-j}r(n+j),\quad T_0=\pi/16 .
\]
Here \(r(n)=4/(8n-7)-2/(8n-4)-1/(8n-3)-1/(8n-2)>0\). The literal source uses \(s=0\). Write \(x_n=\{U_n\}\), \(z_n=\{U_n+T_n\}\), \(H_n=\operatorname{lcm}(3,1,3,\ldots,2n-1)\), \(v_n=\lfloor H_nx_n\rfloor/H_n=x_n-a_n\). Shells have integer clocks \([B,2B)\). These definitions, the rational moving center and the far mask come from [Main XXVII-SP1–3](https://github.com/femboy2112/SUCC/blob/98d5fe0e6dd5ad7a96bb3e8ebc74adc0fa5c46f5/docs/principia/SELECTED_PAIR_ESTIMATE.md).

## Which operation reverses a direction?

**Exact.** The future boundary condition and the expanding degree of freedom separate:
\[
T_{n+1}=16T_n-r(n+1),\qquad U_n(s)=-T_n+16^n(s+T_0).
\]
The negative seed used in SP3 is specifically \(-T_0\). It cancels the coefficient of the unique growing homogeneous solution. It is the only seed with a bounded unwrapped forward trajectory. Its raw fractional parts equal \(1-T_n\) for all sufficiently large \(n\): they approach the circle origin from the left. Its completed register vanishes identically. A finite backwards computation initialized with terminal register zero at time N yields \(-\sum_{j=1}^{N-n}16^{-j}r(n+j)\) at time n and differs from the bounded solution by exactly \(16^{-(N-n)}T_N\). This is a genuine reversal of the boundary-value computation. The forward multiplier remains 16 at every seed.

The reflection of the growing coefficient is the affine involution \(s^\sharp=-2T_0-s\). It sends \(U_n\) to \(-2T_n-U_n\) and \(z_n\) to \(-z_n\). Its time-dependent coordinate change commutes with the forward updates. The genuine seed's reflected partner is \(-\pi/8\), while the bounded seed is its own reflection. Ordinary replacement \(s\mapsto-s\) instead has midpoint \(U_n(0)\), and it fixes the literal seed. On the real line the inverse computation contracts by 1/16; on the circle the forward map has 16 preimages per point. Reflecting an angle does not select which inverse branch to take.

**Exact asymptotic classification.** The raw phases tend to a single point c on the circle if and only if \(15c=0\pmod1\) and \(s+T_0-c\in\mathbb Z[1/16]\) (using any real representative of c). Indeed the same limit holds for the completed phases, and continuity yields \(16c=c\). Once their signed distances to c are all below 1/32, the unique small real lifts satisfy \(e_{n+1}=16e_n\). Boundedness then forces eventual exact equality to c. Conversely the specified seeds reach c after finitely many completed ticks. Thus every eventually fixed completed orbit, including the other fourteen possible fixed phases, has the same eventual raw pair gaps as the bounded solution. For any two seeds, equal signed lag-one gaps from some time onward are equivalent to \(15(s'-s)\in\mathbb Z[1/16]\), directly by subtracting their raw recurrences. This gives an explicit invariant ambiguity when the observer retains only pair differences.

**An oriented measurement and its tent cost.** At \(n<l\) put \(\theta=T_n-T_l>0\). The two raw oriented differences for a seed and its reflected partner add to \(2\theta\) modulo one. For the cofactor differences t and t' the residual in this equality has circle distance at most \(2/H_B\). The even tent \(K(t)=16(1-16\|t\|)_+-1\) is 256-Lipschitz, so \(|K(t')-K(t)|\le512\theta+512/H_B\). SP3 gives \(256\cdot 2\sum_{B\le n<l<2B}\theta\to12-16\log2\) (replace its rational center by \(\theta\) with total error \(O(B^{-1})\)). Hence over any mask of ordered shell pairs the absolute discrepancy of the two **unnormalized** tent sums has limsup at most \(2(12-16\log 2)\). This bound concerns the tent; a signed phase records the reflection. The data can also be obtained without constructing an irrational seed by reflecting a finite tail approximation and paying the explicit tail error.

## A reversible observer that retains the discarded branches

There is a different operation that genuinely reverses the clock. At a cut in a bi-infinite hexadecimal stream \((d_i)_{i\in\mathbb Z}\) let the future real coordinate be \(z=\sum_{i\ge0}d_i16^{-i-1}\) and the past 2-adic coordinate be \(Y=\sum_{j\ge1}d_{-j}16^{j-1}\in\mathbb Z_2\). On the symbolic space the forward shift and its inverse have coordinate rules
\[
(z,Y)\mapsto (16z-d_0,16Y+d_0),\qquad
(z',Y')\mapsto ((z'+d)/16,(Y'-d)/16),\quad d=Y'\bmod16.
\]
Use canonical digits to compute the forward branch from a single real. On duplicated radix endpoints keep the actual symbolic word for identities involving reflections. The reversal \((Rd)_i=d_{-1-i}\) conjugates the shift to its inverse: its real future reads the old 2-adic past digits in order. The complement \((Cd)_i=15-d_i\) instead sends \((z,Y)\mapsto(1-z,-1-Y)\) and commutes with the shift. Thus the user’s two candidate operations make opposite, testable predictions on the same digit tape. [Previous two-sided source observer, BF-01](https://github.com/femboy2112/SUCC/blob/98d5fe0e6dd5ad7a96bb3e8ebc74adc0fa5c46f5/research/2026-12-07/interferentia_branch_firewall/BRANCH_FIREWALL.md)

The acquired 2-adic history Y is a register for the missing branches. It is distinct from evaluating the rational BBP state in \(\mathbb Q_2\). For the authentic source, raw update carries \(\kappa_n=\lfloor16x_{n-1}+r(n)\rfloor\) produce the required digit after the one-bit seam correction \(e_n=\lfloor x_n+T_n\rfloor\):
\[
 d_{n-1}=\lfloor16z_{n-1}\rfloor=\kappa_n+e_n-16e_{n-1}.
\]
Substitution of \(16T_{n-1}=r(n)+T_n\) proves this identity including on half-open endpoints. Each next digit can be appended to Y and later recovered by reduction modulo 16. Starting with an empty past recovers exactly the subsequent recorded branches. The proof needs no unprovided negative-time history of the genuine source. [Exact source, complement and reversal controls](seed_shadow.py)

## A selected-source escape on bounded sequences of doubling shells

**Deduction for the genuine seed.** Let \(S_C\) be the ordered PS far mask and
\[
D_C=\sum_{(n,l)\in S_C}[15-K(v_l-v_n)].
\]
For every sufficiently large integer B, **at least one** \(C\in\{B,2B,4B\}\) satisfies \(D_C\ge C/4\). This improves the unnormalized constant comparison along bounded multiplicative gaps. It gives an order-1/C saving in normalized energy there. The estimate is still far from near-uniform occupation.

Proof. Write \(d_n=\|15z_n\|\) for the completed distance between adjacent phases. Some \(B\le n<8B\) has \(d_n\ge1/32\) for all large B. Otherwise \(d_{n+1}=16d_n\) throughout these 7B clocks because there is no wrap at the first multiplication. Then \(d_B\le16^{-(7B-1)}/32\). Since \(15z_B\equiv15\cdot16^{B-1}\pi\), this produces an approximation to \(\pi\) with denominator \(Q=15\cdot16^{B-1}\) and error \(O(16^{-8B})=O(Q^{-8})\). If this happened infinitely often, the reduced denominators would be unbounded and yield irrationality exponent at least 8. The published bound of Zeilberger and Zudilin is below 7.104. [Primary paper](https://arxiv.org/abs/1912.06345)

If n is the last tick of one of the three shells, move back one tick: \(d_{n-1}\ge d_n/16\) by the circle triangle inequality. Thus some adjacent pair internal to a shell of size C is at completed distance at least 1/512. Its cofactor distance is at least 1/1024 for C sufficiently large since \(T_n\to0\) and \(H_n\to\infty\). Set \(d'(u,v)=\min(16,256\|u-v\|)\). This truncated circle metric is exactly a pair's deficit. The adjacent pair has deficit at least 1/4 even though the pair itself can be excluded by the far mask.

Each clock has at most \((2\lfloor C^{1/5}\rfloor+1)M_C=o(C)\) excluded neighbours, where the maximal prime-birth block size \(M_C=O(C^{21/40})\) is inherited from [PS-03](https://github.com/femboy2112/SUCC/blob/98d5fe0e6dd5ad7a96bb3e8ebc74adc0fa5c46f5/research/2026-12-07/principia_talisman_sweep/PRIMITIVE_CARRY.md). The adjacent pair therefore has at least C/2 common far neighbours. For each such neighbour the sum of its two incident deficits is at least 1/4. Counting both orientations gives \(D_C\ge C/4\).

The subcritical growth \(D_C=o(C)\) on **every** doubling shell would already force eventual constancy of the completed orbit for an arbitrary seed. In that case every internal adjacent pair has deficit \(o(1)\) by the same common-neighbour argument. The endpoint inequality \(d_{n+1}\le16d_n\) fills the joins. It follows that \(\|15z_n\|\to0\), hence \(15(s+T_0)\in\mathbb Z[1/16]\) by the small-lift argument above. The exponent bound on \(\pi\) supplies the stronger bounded-gap conclusion for the genuine seed. All three assertions concern departures from maximum locking. The fixed-width signed excess over the uniform reference still needs its own selected-source upper bound.
