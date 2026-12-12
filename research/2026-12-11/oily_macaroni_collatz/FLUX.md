# The entire open Hardy interval from marginal Syracuse mixing

**Z1–Z6 · DISCLOSED / local proof using Tao's published Proposition 1.14.** For the actual positive shortened graph $T$, every $0<b<1$ has a strictly positive lower spectral bound at weight $x^{-b}$. More quantitatively, with an absolute $c>0$,
$$
 \boxed{\sum_{x\ge1} x^{-b}|f(x)-f(Tx)|^2
 \ge c(1-b)^9 \sum_{x\ge1} x^{-b}|f(x)|^2
 \quad(1/2\le b<1).} \tag{Z24}
$$
This is unpinned, so it also holds on pinning $1,2$. The exponent 9 is a sufficient loss. We do not compute $c$. The gap fails at both endpoints by [I2](INVERSE.md). At $b>1$ see [G1](GREEN.md).

This proves the gap proposed in [#884 OM-T7](https://github.com/femboy2112/SUCC/blob/44b36c9c3f89372839aefadbf1e69e559b13428b/research/2026-12-11/oily_macaroni_collatz_moonshot/INVERSE_TREE.md), and yields its finite ternary subsolutions at levels $O((1-b)^{-1})$ as $b\uparrow1$. It also makes the **conclusion** of [I4](INVERSE.md) unconditional, with logarithmic losses explicitly bounded. We do not establish or require the joint central-slice hypothesis of I4.

**Method and credit.** We use the selected inverse-block construction of N. El Jaouhari ([source](https://doi.org/10.5281/zenodo.23377671), via the detailed account in [fourier_wren, Appendix A](https://rstation.ai/problems/collatz/papers/10/v3)), especially the conversion of mean oscillation into uniform control by real offset counting. Related [predecessor and first-landing estimates](https://rstation.ai/problems/collatz/papers/12) and [Krasikov–Lagarias](https://arxiv.org/abs/math/0205002) address the predecessor problem. No priority claim. We give all the needed block arguments, changing the schedule, imposing extra bounds on every suffix, and paying for overlap in the original shortened graph. The only non-elementary input to (Z24) is the **marginal**, unconditioned Syracuse estimate of [Tao, 2022, Proposition 1.14, equations (1.26)–(1.27)](https://doi.org/10.1017/fmp.2022.8). No other manuscript's central-atom, path-density, or numerical claim enters that proof.

## Z1. Exact transport and a bound for every endpoint

Letters $e\ge1$ represent inverse steps from an odd unit $u$ to $I_e(u)=(2^e u-1)/3$ when integral. Here a unit always means coprime to 3. A word $w=(e_1,\ldots,e_d)$ is ordered from target towards ancestors. With $s_j=\sum_{i\le j}e_i$, $S=s_d$, put
$$
 \Phi_w(t)=\beta_w+\omega_w t,\qquad
 \beta_w=\sum_{i=1}^d3^{i-1}2^{-s_i},\qquad
 \omega_w=3^d2^{-S}.
$$
These are compositions of $F_e(t)=(1+3t)/2^e$ in the order $F_{e_1}\circ\cdots\circ F_{e_d}$. Concatenation $wu$ gives $\beta_{wu}=\beta_w+\omega_w\beta_u$, $\omega_{wu}=\omega_w\omega_u$. The empty word has zero offset and unit multiplier.

For an ordinary positive odd $y$, compatibility $y\equiv\beta_w\bmod3^d$ is exactly the condition for all inverse steps to give positive odd integers. Reduce modulo 3 to take the first inverse, then divide the remaining congruence by 3. An integral inverse of a positive odd label is positive odd, and each nonterminal label must be a unit for the next inverse. The endpoint is $z=(y-\beta_w)/\omega_w$. In particular $y^{-b}\omega_w^b\le z^{-b}$. This last comparison keeps the original integer contribution. All words of length $d$ leading back from a given odd target to the same odd label must coincide, since the forward accelerated map and its division counts are deterministic.

For each $q\ge0$ write $G_q=\mathbb Z/3^q$ with normalized counting measure. A prefix $w$ of length $d$ pushes a density $f$ on $G_q$ to
$$
 (\mathcal T_w f)(r)=1_{r\equiv\beta_w\bmod 3^d}\,
 \omega_w f((r-\beta_w)/\omega_w\bmod3^q),\qquad r\in G_{d+q}.
$$
The map $\Phi_w$ bijects $G_q$ onto the indicated coset. Thus the mean multiplies by $2^{-S}$. The operators compose by concatenation and commute with pullback to a finer quotient. For a family $\Gamma$ of words of length $d$, write $\mathcal T_\Gamma=\sum_{w\in\Gamma}\mathcal T_w$.

Suppose $\beta_w\le B$, $\omega_w\le\Omega$ and at most $L$ totals $S$ occur. Then
$$
 \|\mathcal T_\Gamma f\|_\infty\le L(B+3^q\Omega)\|f\|_1. \tag{Z25}
$$
Indeed for a fixed total $S$ all offsets are distinct. The numerator $b_w=2^S\beta_w$ satisfies $b_w=3^{d-1}+2^{e_d} b_{w^-}$ for $d>1$, with $b_{w^-}$ odd and $w^-$ omitting the last letter. The binary valuation recovers $e_d$, then recurse, using the known total for the first letter. For an integer representative $r$ each contributing word gives a distinct integer $(r-\beta_w)/\omega_w$ in an interval of length $B/\omega_w$. In each class modulo $3^q$ at most $1+B/(3^q\omega_w)$ occur. Multiplying by $\omega_w$ and summing gives (Z25), including $q=0$. Only this counting estimate uses distinctness at fixed total.

## Z2. A protected family of inverse paths

For this construction only, draw independent commands with $\Pr(e=t)=2^{-t}$ for $t\ge1$. The density of $\beta_w$ after $d$ commands on $G_d$ is $D_d(r)=3^d\Pr(\beta_w\equiv r\bmod3^d)$. This is Tao's law, since reversing iid letters leaves their law invariant. Reduction to $G_q$ retains just the first $q$ letters. In particular $\mathcal T_{\mathrm{all}\ d}D_q=D_{d+q}$. The imported theorem gives, with lower densities pulled back,
$$
 \|D_l-D_j\|_1\ll_A j^{-A}\qquad(1\le j\le l). \tag{Z26}
$$
It asserts neither flatness at individual residues nor a law of random forward commands at an actual integer.

Let block $j\ge1$ have exactly $j$ commands. Retain its set $\mathcal W_j$ satisfying
$$
 |S-2j|\le\min(j/10,j^{3/4}),\qquad
 \beta_v\le j^6\quad\text{for every suffix }v\text{ of this block}.
$$
The all-2 word is retained. Rejection has probability $O(j^{-4})$. Indeed the centered command has moment generating function $e^{-t}/(2-e^t)$ near zero, with logarithm $O(t^2)$, so either total violation costs $O(e^{-c_1\sqrt j})$ by exponential Markov with $|t|$ a small constant times $j^{-1/4}$ for large $j$. Also $\mathbb E 2^{-e}=1/3$, so $\mathbb E\beta_v=|v|/3$ for an unrestricted suffix. Sum Markov bounds over suffixes. Thus $p_*=\prod_{j\ge1}\Pr(\mathcal W_j)>0$.

Let $d_j=j(j-1)/2$, $Q_j=d_j+j$, $\Gamma_j=\mathcal W_1\cdots\mathcal W_{j-1}$ and $\rho=3/2^{1.9}<1$. For $w\in\Gamma_j$,
$$
 \omega_w\le \rho^{d_j},\qquad
 \beta_w\le B_*=\sum_{i\ge1} i^6\rho^{d_i}<\infty.
$$
There are $O(j^2)$ totals. For $q\le 2j+1$ the term $3^q\rho^{d_j}$ is bounded uniformly, so (Z25) costs $O(j^2)$.

On $G_{Q_j}$ put $g_j=\mathcal T_{\Gamma_j}D_j$. Its mean is at least $p_*$, and it vanishes off units. At the next level,
$$
 g_{j+1}-g_j=\mathcal T_{\Gamma_j}
   (\mathcal T_{\mathcal W_j}D_{j+1}-D_j).
$$
Here $D_j$ on the right is lifted to $G_{2j+1}$. The first term in parentheses is dominated by $D_{2j+1}$, with mean deficit just the rejection probability. Using (Z26) with $A=4$ and (Z25) therefore gives $\|g_{j+1}-g_j\|_\infty\ll j^{-2}$. Dropping from $D_j$ the words outside $\mathcal W_j$ likewise changes $g_j$ by $O(j^{-2})$ uniformly. Choose a sufficiently large **fixed** $J$ that the tail of the increment bounds plus the last deletion loss is below $p_*/2$ for every $j\ge J$. At some unit $r_*\in G_{Q_J}$, $g_J(r_*)\ge p_*$. Consequently for every $j\ge J$ and every lift $r$ of $r_*$ to $G_{Q_j}$,
$$
 \sum_{\substack{w\in\Gamma_{j+1}\\ r\equiv\beta_w\bmod3^{Q_j}}}\omega_w\ge p_*/2. \tag{Z27}
$$

Now take **any** odd unit $y$ and choose $1\le v\le H=2\cdot3^{Q_J}$ with $2^v y\equiv 1+3r_*\bmod3^{Q_J+1}$. Such a $v$ exists since $2$ generates the ternary units, by the valuation calculation in [Y1](FIBRES.md). The odd unit $I_v(y)$ belongs to the protected cylinder. Prepend $v$ to the words in (Z27) and drop their **last** command. All outputs of the resulting words are odd units since the omitted command was legal. At fixed shortened command prefix the total factor discarded is at most $\sum_{e\ge1}3\cdot2^{-e}=3$. Thus with $n=Q_j$ there is for every $y$ a finite family $\mathcal P_y$ of distinct legal inverse words of length $n$ ending at odd units with
$$
 \sum_{w\in\mathcal P_y}\omega_w\ge \eta:=2^{-H}p_*/2,\qquad
 1.8n\le S(w)\le 3n
 \quad\text{for all sufficiently large }j. \tag{Z28}
$$
For the lower total use $1.9d_j$ and for the upper use $H+2.1n$. The constants, including the large fixed $H$, are independent of $y,j$.

Every suffix $s$ of a word in $\mathcal P_y$ satisfies
$$
 \beta_s\le C n^6. \tag{Z29}
$$
To check this before deleting the last command, a suffix starting within block $i$ begins with a partial block of offset at most $i^6$ and multiplier at most $3i^6$ since $\omega\le3\beta$ for nonempty words. The following whole blocks have total offset at most $j^6/(1-\rho)$ by concatenation. Hence $O(j^{12})=O(n^6)$ suffices. A suffix including $v$ has bounded offset by $B_*$. Deleting the final command decreases the offset. This extra suffix control is needed for the graph energy estimate.

## Z3. The full subsolution range and a quantitative Hardy bound

Let $\delta=1-b$, $0<b<1$. Choose $n=Q_j$ to be the first triangular number at least $A_0/\delta$ with $A_0$ an absolute constant large enough for Z2 and
$\eta 2^{(1.8-\log_2 3)A_0}\ge4$. Then $A_0\le n\delta\le 3A_0$. By (Z28),
$$
 L_{b,M}^n1(y)\ge Z_y:=\sum_{w\in\mathcal P_y}\omega_w^b
 \ge\eta\,2^{\delta(1.8-\log_2 3)n}\ge4. \tag{Z30}
$$
Here $M=3n$, and $L_{b,M}$ is the [I1](INVERSE.md) inverse sum on odd units keeping integral unit children and exponents $1\le e\le M$. Every command in our paths obeys this cap. This directly implies I1 by taking $r=2^{1/n}$ and $W=\sum_{i=0}^{n-1}r^{-i}L_{b,M}^i1$. Indeed $L_{b,M}W\ge rW$ by telescoping, $W\ge1$ and it is bounded by a finite sum independent of $y$.

**Transfer to #884's finite min operator.** Extend $W$ by zero off units. It depends only on the argument modulo $3^n$, since each application of $L_{b,M}$ consumes one more ternary digit. Every unit residue has an odd positive representative. Put $\ell=r^{1/M}>1$ and on all residues modulo $3^{n+1}$ define
$$
 U(y)=\sum_{\substack{1\le e\le M\\3\mid 2^e y-1}}
 \ell^{-e}(3/2^e)^b W(I_e y).
$$
This is zero on multiples of 3 and at least $\ell^{-M}L_{b,M}W(y)\ge W(y)$ on units. Separating the first term and replacing $e$ by $e-1$ in the rest gives
$$
 \ell U(y)\le2^{-b} U(2y)
 +1_{\{y\equiv2\bmod3\}}(3/2)^b W((2y-1)/3).
$$
Every lift of the last argument from level $n$ to level $n+1$ has $U$-value at least this common $W$-value. The OM-T operator at level $n+1$ thus dominates $\ell U$. Divide by $\max U$ to normalize. This supplies a strict subsolution at level $O((1-b)^{-1})$ for every $b<1$ in the stated domain. It neither computes the best level nor uses a floating estimate of a nonlinear eigenvalue.

**Quantitative graph estimate.** Assume now $1/2\le b<1$ and use $m(x)=x^{-b}$. Average $f(z)$ at the endpoint $z$ of each word in $\mathcal P_y$ with probability $p_y(w)=\omega_w^b/Z_y$. Denote the resulting operator on odd units by $P$. Fixed length $n$ and deterministic forward acceleration mean that each $z$ occurs at most once across all rows and paths. Thus $m(y)p_y(w)\le m(z)/4$ implies $\|P\|_{\ell^2(m)}\le1/2$ by Jensen. For all finitely supported $f$ on the whole positive graph,
$$
 \tfrac14\sum_{y\ \rm odd\ unit}m(y)|f(y)|^2
 \le\sum_y\sum_{w\in\mathcal P_y}m(y)p_y(w)|f(y)-f(z)|^2.
$$
The right side uses odd unit roots. Each path has at most $3n$ shortened edges, counting multiplicity, so Cauchy–Schwarz costs $3n$ to replace the last square by a sum of squares of graph differences.

At a specified odd unit $u$ and fixed remaining length, the sum of $\omega_s^b$ over all distinct possible compatible suffixes $s$ from $u$ is $O(n^7)$. Indeed (Z29), $\omega_s\le3\beta_s$ for nonempty words and at most $3n+1$ totals allow (Z25) with $q=0$, $f=1$. For a suffix to occur it must be compatible with the actual $u$, so (Z25) bounds the sum of $\omega_s$. Use $\omega_s^{-\delta}\le 2^{3n\delta}\le2^{9A_0}$ and count the empty suffix separately if needed.

Fix a command slot $k\in\{1,\ldots,n\}$. Charge edge sources as follows.

* For an odd source $u$ it is the output of the $k$th inverse command. The first $k$ commands and their root are determined by $u$. The prefix multiplier contributes $m(y)\omega_{\rm prefix}^b\le m(u)$. The remaining suffix costs $O(n^7)$ as just proved.
* For an even source $2^l u$ with $u$ odd and $l\ge1$, the state before the command must be $u$. Its first $k-1$ commands and root are determined, and $e\ge l+1$. For fixed $e$ the suffix after this command costs $O(n^7)$. Sum $m(u)(3/2^e)^b$ over $e\ge l+1$ to get $O(m(2^lu))$ uniformly for $b\ge1/2$. If $u$ is outside the unit set there is no such path.

Thus every edge source costs at most $O(n^8)$ times its own conductance after summation over slots. The preceding $3n$ Cauchy factor gives $\sum_{y\ \rm odd\ unit}m(y)|f(y)|^2\ll n^9 E_b(f)$. The explicit dyadic convolution and odd-input decomposition in [I1](INVERSE.md) involve only bounded constants on $1/2\le b<1$. They extend the inequality to all labels. Density and boundedness give (Z24). No orbit simplicity and no choice of a random forward history were used.

## Z4. Critical spectrum and pinned boxes

Write $\lambda_0(b)$ for the spectral bottom with or without the pins, keeping the same choice on both sides. Tests $f_R(x)=x^{-(1-b)/2}1_{\{3\le x\le R\}}$ have squared norm $\sim\log R$. Since $T(x)/x\in[1/2,2]$, all internal edges cost at most $O((1-b)^2)$ times the norm by the mean value theorem. Exterior and pin crossings cost $O(1)$ because the far sources lie in $(R/2,2R]$ and the two labels are comparable. Therefore
$$
 c(1-b)^9\le\lambda_0(b)\ll(1-b)^2\qquad(1/2\le b<1).
$$
The test also gives $\lambda_0(1)=0$. On the $b>1$ side the spectral bottom is zero by G1 for the pinned graph, and by the constant vector for the unpinned graph. In fact the bottom is locally Lipschitz at every $b>0$ in each convention. Under the canonical unitary to ordinary $\ell^2$ the composition coefficients $(T(x)/x)^{b/2}$ are uniformly locally Lipschitz in $b$, and at most two rows feed from each column. Thus the incidence and its squared Hamiltonian vary locally Lipschitzly in norm. The variational formula gives the assertion. Absence of a zero eigenvalue at $b=1$ is proved below.

For $a>1$, let $\nu_a$ be the limiting empirical spectral law of the **exterior-charged pinned boxes** in G2. Apply [I3](INVERSE.md) at any $1/2\le b<1$. Its upper bound at small $\lambda$ is
$$
 \nu_a([0,\lambda])\ll_a \lambda^{1/a}
   \big(C(1-b)^{-9}\lambda\big)^{1/(a-b)}.
$$
Indeed (III) there uses only the constant from (Z24), and the subsequent fair-word estimate has constants depending just on $a$. The cutoff must be below one, which holds for the following choice and sufficiently small $\lambda$. Set $L=\ln(1/\lambda)$ and $b=1-1/L$. The difference between $1/(a-1)$ and $1/(a-b)$ is $O_a(1/L)$. With $\sigma=1/a+1/(a-1)$, [G4b](GREEN.md) now gives
$$
 \boxed{\lambda^\sigma L^{-1/2-9/(4(a-1))}
 \ll_a\nu_a([0,\lambda])\ll_a \lambda^\sigma L^{9/(a-1)}.} \tag{Z31}
$$
In particular the logarithmic exponent is exactly $\sigma$, equal to $3/2$ at $a=2$. For the limiting law the inverse moments are finite below $\sigma$ and infinite above it. At equality the displayed estimates alone do not decide it in general (the lower bound forces divergence for $a\ge11/2$ by integration). The estimate concerns a limiting measure, with no exchange to a fixed vertex or to inverse moments of the approximating matrices.

## Z5. The critical harmonic mass without any joint mixing input

For all integers $n$ large enough, not only triangular ones, (Z28) holds with a fixed positive mass lower bound. Write $Q_j\le n<Q_{j+1}$, $n=d_j+t$ with $j\le t\le2j$. Replace the last block in (Z27) by a single block of length $t$ with conditions $\mathcal W_t$. Compared with the lifted $g_j$ this changes the density by at most
$$
 O(j^2)\big(\Pr(\text{reject block }t)+\|D_t-D_j\|_1\big)=O(j^{-2})
$$
using (Z25)–(Z26). Increase $J$ initially to absorb this bound in the same way. Prepending the fixed-range command and deleting the last one gives (Z28) unchanged. Moreover all resulting words satisfy
$$
 S=2n+O(n^{7/8}),\qquad \beta_w\le B_0
$$
with fixed constants. Indeed the errors sum to $O(H+\sum_{i\le 2j}i^{3/4}+j)$, and concatenating the final block costs offset at most $(2j)^6\rho^{d_j}$ before prepending. A prepended command adds at most $1/2$ and multiplies the prior offset by at most $3/2$.

**First application.** For each odd unit $u$ one can choose an odd unit $y$ in its inverse tree with $2B_0<y\le C u$ and $y$ nonperiodic. Take two sufficiently large consecutive choices in a fixed exponent class modulo 6 for which $2^e u\equiv4\bmod9$, using the order of 2 modulo 9. These give distinct odd unit children under acceleration. A deterministic map permits at most one periodic child of any base point. Fix either available nonperiodic candidate. For this $y$, at each sufficiently large $n$, (Z28) gives distinct odd unit ancestors $z\le 2^{3n}y$ with
$$
 \sum_z 1/z\ \ge\ y^{-1}\sum_w\omega_w\ \ge\ \eta/y.
$$
No ancestor can occur at two different accelerated lengths since that would make $y$ periodic. Summing over $n\le \log_2(X/y)/3$, with $z$ reaching $u$ via $y$, gives the uniform harmonic estimate
$$
 \boxed{\sum_{\substack{z\le X,\ z\ \mathrm{odd\ unit}\\z\ \mathrm{reaches}\ u}}1/z
  \gg \frac{\log(X/u)}u\qquad (X/u\text{ sufficiently large}).} \tag{Z32}
$$
Every component has an odd unit. Thus its lower logarithmic density is positive. By [Y1](FIBRES.md) the same holds in every fixed binary and ternary cylinder, since the map on odd units is injective and inflates height by a bounded factor for fixed marks. Consequently at $b=1$ no component constant except zero belongs to the weighted space. The zero-energy kernel is trivial for both pin conventions. By Z4 the bottom is zero, so **zero lies in continuous spectrum**. This conclusion does not assert absolute continuity or classify the rest of the spectrum.

**Second application.** There is also a uniform near-linear ordinary count from the same elementary mass estimate, weaker than results relying on a joint atom theorem. Write $\mu=2-\log_2 3>0$. Starting from the $y$ just constructed, take a current odd unit $v\ge y$ with $L=\log_2(X/v)$ sufficiently large. Use
$$
 n=\lfloor(L-D L^{7/8})/\mu\rfloor
$$
with a large absolute $D$. All output labels $z$ in (Z28) have $\log_2(z/v)=\mu n+O(n^{7/8})$ by the offset and total bounds, since $v>2B_0$. Consequently $z>v$ and $0\le\log_2(X/z)\le L^{15/16}$ for all sufficiently large $L$. Choose the paths with probabilities proportional to $\omega_w$, and repeat from the new label until $L\le L_0$ for a fixed large threshold. The number of rounds is $O(1+\log\log L_{\rm initial})$ for $L_{\rm initial}$ large, since the logarithm of $L$ shrinks by a factor at most $15/16$.

Every final $z$ lies between $2^{-L_0}X$ and $X$. Its concatenated inverse word is unique even with variable length since $y$ is nonperiodic, and the segmentation is deterministic from the visited states. Each round costs at most $v/(\eta z)$ in probability for that round's input $v$ and output $z$. Telescoping and summing the final probabilities give, with some absolute $C_1>0$,
$$
 \#\{z\le X:\ z\ \mathrm{odd\ unit},\ z\text{ reaches }u\}
 \gg \frac{X/u}{(1+\log\log(X/u))^{C_1}}
 \qquad(X/u\text{ sufficiently large}).
$$
The count and (Z32) use no assumption on the fate of $u$. In particular the positive harmonic mass is a stronger conclusion than integrating this last lower bound alone. A uniform estimate on first landing at a *specified moving* endpoint requires more care than this round-by-round survival argument.

## Crucible and replay of Z1–5

* A positive component weight at $b>1$ detects an exceptional component. At $b=1$ the component indicator becomes inadmissible. At $b<1$ even the unpinned operator is coercive. **REFUTED** is the inference from an inverse gap in this regime to forward termination. The missing distinction is already visible on the doubled rays and on the continuous zero spectrum inside the known basin at summable weights.
* Removing the real-offset bound invalidates the uniform step in (Z25). Omitting the last-letter deletion can allow a nonunit endpoint. Replacing a conditioned endpoint law by iid gap probabilities would not control graph congestion. The uses of marginal averaging have all been paid for by a uniform bound on the exact transport.
* The interval conclusion suffices without trusting #884's uncommitted high-level vector or rerunning its memory-intensive search. The finite probe [flux.py](flux.py) checks the operator conversion using a small explicit integer witness, the exact marginal recurrences with their infinite geometric tails, fixed-total recovery, final-letter deletion, and overlap of shortened paths. The [receipt](flux.json) concerns only those finite tests. No small numerical experiment establishes (Z26) or the asymptotic gap.
* **Follow-up.** [SH1–4](SHARP.md) reduce the gap loss to the quadratic power with logarithms. Removing the logarithms and classifying the critical inverse moment of the limiting box law at $a=2$ remain open. Universal forward descent, cycle exclusion and absence of escape remain unresolved.


## Z6. Independent level-18 integer certificate at $b=9/10$

**DISCLOSED / finite computer assistance.** Z3 gives existence with unspecified constants. We also give an explicit positive subsolution and flux bound at $9/10$. This uses the OM-T min operator of [#884](https://github.com/femboy2112/SUCC/blob/44b36c9c3f89372839aefadbf1e69e559b13428b/research/2026-12-11/oily_macaroni_collatz_moonshot/INVERSE_TREE.md) with the forced-doubling rows eliminated. The sibling's high-level vectors were not used. No claim about the best numerical exponent in the literature is intended.

Write $N=3^{17}$, $D=2^{30}$, $\ell=2501/2500$, and set
$$
 A=308351366,\qquad B=828810046,\qquad C=1546614234.
$$
Dividing by $D$ gives lower dyadic approximations to $4^{-b},(3/4)^b,(3/2)^b$, respectively. [flux.py](flux.py) checks by integer tenth powers that each is the greatest such lower bound with denominator $D$.

Use an array $W$ of length $N$ indexed by $(y-2)/3\bmod N$ for $y\equiv2\bmod3$. Write $w(y)$ for its value there. The acceptance test is, with $z=(2y-1)/3$,
$$
 A w(4y)+1_{z=1\bmod3} B w(2z)+1_{z=2\bmod3} C w(z)
 \ \ge\ (1001/1000)D w(y).
$$
Inactive terms are omitted. Test every $y\equiv2\bmod3$ modulo $3^{19}$, thus all lifts of each class at level 18. For $y$ modulo $3^{18}$ extend the vector by
$$
 U(y)\max W=
 \begin{cases}
   w(y)&y\equiv2\bmod3,\\
   2^{-b}w(2y)/\ell & y\equiv1\bmod3,\\
   0&y\equiv0\bmod3.
 \end{cases}
$$
Then $\ell U(y)\le 2^{-b} U(2y)+1_{y=2\bmod3}(3/2)^b U(z)$ for every lift. Indeed on the active rows multiply through by $\ell\max W$ and apply the acceptance test with $\ell^2<1001/1000$. The term with $C$ even has a spare factor $\ell$. All three child lifts occur because raising $y$ by $3^{18}$ raises $z$ by $2\cdot3^{17}$. Thus the minimum over lifts still works.

**Reconstruction.** Initialize every slot to $2^{22}$. Replace a slot at $y$ by the floor of the minimum left side over its three lifts divided by $D$, simultaneously for 90 rounds. Grouping indices $3j,3j+1,3j+2$ gives the compact loop of [flux_level18.cpp](flux_level18.cpp). Its separate verifier enumerates parents directly instead of using the three-row update. In each numerator the coefficient sum is at most $A+C<2^{32}$ and the previous array is unsigned 32-bit. The sum and the scaled threshold fit in 64 bits. Each next-array maximum is checked before the array is used. The [large replay](flux_level18.json) found all $387420489$ lifted rows valid, $\min W=585797$, $\max W=1031375482$, $w(8)=3544918$. The least integer slack above the **ceiling** of the acceptance threshold was $150937445836$. The checksum is diagnostic. Reconstruct the full certificate from this directory with about 1 GiB of memory:

~~~sh
g++ -O3 -fopenmp -std=c++17 flux_level18.cpp -o /tmp/flux18
OMP_NUM_THREADS=3 /tmp/flux18 | cmp - flux_level18.json
~~~

**Explicit consequences.** On units $U\ge(2\ell)^{-1}\min W/\max W>0.00028$. For any nonperiodic unit $y\ge3$ and $X\ge y$, take all ancestors that reach $y$ inside $[3,X]$, including $y$ itself. Call this set $K$. The actual inverse edge weights dominate the coefficients since $(y/z)^b\ge(3/2)^b$ on an odd inverse. Sum the inequality for $U$ weighted by $x^{-b}$ over $x\in K$. Internal terms cancel apart from the root cost, since $Ty\notin K$. The outside children are all doubles of labels $x\in K\cap(X/2,X]$, since an odd child is smaller. Their aggregate weighted $U$ is therefore at least $U(y)y^{-b}$, and each costs less than $X^{-b}$. Thus there are more than $0.00028(X/y)^{9/10}$ such ancestors. At $y=4$ one can use $U(4)>0.0017$ by the displayed value of $w(8)$.

For a fully numerical gap bound use $\eta_0=0.00028(\ell-1)$, $a_0=2^{-b}$ and $\kappa=\eta_0/(1-a_0+3^b)$. Replace $U$ by $-\kappa$ on multiples of 3 only, calling the result $V$. For every label $x$,
$$
 \sum_{Tz=x} (x/z)^b V(z)-V(x)\ge h:=\kappa(1-a_0).
$$
Indeed the left side on multiples of 3 is exactly $h$. At a unit the original margin is at least $\eta_0$ and a dead child costs at most $3^b\kappa$. Multiply by $x^{-b}|f(x)|^2$ and sum. Since $|V|\le1$, Cauchy–Schwarz bounds the result above by $E_b(f)^{1/2}(10\|f\|_b^2)^{1/2}$, using $1+a_0+3^b\le5$ for the weighted degree ratio. Thus the gap in either pin convention is at least $h^2/10>8\cdot10^{-18}$ since $a_0<2/3$ and $h>\eta_0/12$. This weak constant is explicit. Neither Z3 nor Z4 depends on this computation.
