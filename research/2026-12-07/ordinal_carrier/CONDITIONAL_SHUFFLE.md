# A word test for information lost when the BBP clock is shuffled

Consider two ways to read the same finite BBP data. On the first reading the primary phase and the complementary phase come from the same time. On the second, draw the primary and complementary times independently from the same observation cell. Both readings retain the entire measured relationship of each individual phase with the observer. They can give exponentially different probabilities to the same observable event.

## The finite experiment

Use the shell, admissible prime, observer $O$, and growing word length $L=\lfloor c\log_{16} B\rfloor$ of [the conditional prime theorem](../inferential_dichotomies/PRIME_FIBERS.md) and [its entropy bound](../inferential_dichotomies/ENTROPY_BALANCE.md). Here $0<c<\min(\eta,1/2-\alpha-4\theta)$, $m=16^L$, and $[z]_m=\lfloor m\{z\}\rfloor$. Under the authentic law $P_B$ draw $B\le n<2B$ uniformly and record
$$
 (O,A,C)=\big(O_n,[\rho_p(U_n)]_m,[U_n-\rho_p(U_n)]_m\big).
$$
The conditional shuffle $Q_B$ first draws $O$ at its empirical frequency and then draws $A$ and $C$ independently from their respective empirical laws in this cell. Tiny cells and repeated indices stay in the experiment. All three recorded variables are finite.

Fix a hexadecimal word $w$ of length $k$ and a rational tolerance $\epsilon>0$. For an $L$-digit string $v$, write $F_w(v)$ for the fraction of its $L-k+1$ starting positions at which $w$ occurs. Use leading zeros. Let $S$ be the set of labels whose strings satisfy $|F_w(v)-16^{-k}|\ge\epsilon$. The observable event is
$$
 E_B(w,\epsilon)=\big\{(A+C+j)\bmod m\in S\ \text{for some }j\in\{0,1,2\}\big\}.
$$
The raw sum of two bins can carry once. The positive completion tail $0<T_n<1/[15(n+1)^2]$ can carry once more since $mT_n<1$ on late shells. Every atypical *completed* word is therefore detected using only the two *raw* bin labels. The wrap from the last bin to the first is included.

## CS-01. Exponential false-alarm law and a complete family of tests

**Paper theorem for the original four-tap source, using the conditional prime theorem.** For every fixed $w,\epsilon$ there are $K<\infty$ and $\kappa>0$ such that $Q_B(E_B)\le K e^{-\kappa L}$ for every sufficiently large shell. Moreover,
$$
 \pi\text{ is base-16 normal}
 \quad\Longleftrightarrow\quad
 P_B(E_B(w,\epsilon))\longrightarrow0
 \quad\text{for every finite }w\text{ and rational }\epsilon>0.
$$
In particular, nonnormality implies there are a single word, a single tolerance, $a>0$, and infinitely many shells with $P_B(E_B)\ge a$. The word and tolerance are held fixed as the depth grows. Persistence here means a positive fraction along a subsequence. There is no requirement of an anomaly on every late shell.

**Shuffled reading.** Put $d_B=\mathbb E_O\|P_B(A\mid O)-\mathrm{Unif}(m)\|_{\rm TV}$. The prime theorem gives $d_B\ll m\Delta_B$, where $\Delta_B\ll(p^{-\eta}+B^{\alpha+4\theta-1/2}\log p)\log(2p)+1/p$ and $5B\le p\le6B$. The strict choice of $c$ gives $d_B=O(e^{-\kappa_0 L})$ for some $\kappa_0>0$. Given $(O,C)$ under the shuffle, $E_B$ tests $A$ against a translate of a set of size at most $3|S|$. Thus
$$
 Q_B(E_B)\le 3|S|/m+d_B.
$$
Under uniform digits the $k$ classes of starting indices modulo $k$ each give disjoint independent Bernoulli trials of mean $16^{-k}$. If the entire average deviates by $\epsilon$, some class average does. For $L\ge2k$, the independent bounded-sum inequality and a union bound give $|S|/m\le2k\exp(-2\epsilon^2\lfloor(L-k+1)/k\rfloor)$. This proves the false-alarm law even if the complementary marginal is atomic, highly structured or changes with $B$. [Hoeffding, 1963](https://doi.org/10.1080/01621459.1963.10500830)

**Authentic reading under nonnormality.** Some fixed word has a shell frequency separated from $16^{-k}$ by $3\epsilon$ infinitely often, choosing a small rational $\epsilon$. Indeed, convergence on every late shell would yield convergence of the prefix frequency by successively halving the endpoint, with $O(\log N)$ rounding error and a vanishing early part. Averaging the $L$-word frequencies $F_w$ over a shell shifts this single-word starting law by at most $L/B$. On the exceptional shells the average of $|F_w-16^{-k}|$ is consequently at least $2\epsilon$ eventually. As the summands are bounded by one, a fraction at least $\epsilon$ are at or above $\epsilon$. The two carries transfer these witnesses to $E_B$.

**Authentic reading under normality.** Write $X_n$ for the indicator that $w$ starts at the $n$th digit of $\pi$ and $u=16^{-k}$. For fixed $t$ set $Z_{n,t}=t^{-1}\sum_{j=0}^{t-1}X_{n+j}$. Normality gives convergence of the shell mean of $|Z_{n,t}-u|^2$ to the uniform-digit expectation, at most $(2k-1)/t$ by disjoint-block independence. Put $s=L-k+1$. Replacing $s^{-1}\sum_{j<s}X_{n+j}$ by $s^{-1}\sum_{j<s}Z_{n+j,t}$ costs at most $t/s$. Jensen's inequality and the shell endpoint error $O(s/B)$ show that the limsup of the shell mean squared deviation of $F_w$ is at most $(2k-1)/t$. Taking $t\to\infty$ proves concentration for the moving length.

One more step handles *false positives of the raw carry cover*. The completed bin $Y^*=[16^{n-1}\pi]_m$ is within two circular integer steps of any candidate $A+C+j$. For fixed $r$ and $L>r$, a displacement of at most two changes only the last $r$ digits unless $Y^*\bmod16^r\in\{0,1,16^r-2,16^r-1\}$. Outside these boundary words, $F_w$ changes by at most $r/s$. Under normality the exceptional fraction tends to $4/16^r$; the suffix is viewed on a shell shifted by $L-r=o(B)$. First take $B\to\infty$, then $r\to\infty$. This proves vanishing authentic firing probability for the carry-inclusive test.

## CS-02. A likelihood witness on individual records

On an obstructed subsequence let $P_B(E_B)\ge a$. For any $0<\kappa'<\kappa$ and the same word test,
$$
 P_B\left(E_B\cap\left\{\log\frac{P_B(O,A,C)}{Q_B(O,A,C)}
                      \ge \kappa' L\right\}\right)
 \ge a-Ke^{-(\kappa-\kappa')L}.
$$
Indeed $Q_B$ has support wherever $P_B$ does, and the portion of the event with likelihood ratio below $e^{\kappa'L}$ has authentic mass at most $e^{\kappa'L}Q_B(E_B)$. The logarithm in this display is natural. On an actual record the ratio is the exact count
$$
 \frac{N_{oac}N_o}{N_{oa}N_{oc}},
$$
where the four multiplicities are taken in the same shell. Binary data processing also gives $I_{P_B}(A;C\mid O)\ge a\log_2(1/Q_B(E_B))-1$ bits when $P_B(E_B)\ge a$. These bounds locate positive information on the actual atypical sums. A large likelihood ratio elsewhere can occur in a normal stream. The signed entropy criterion explains how dependence can survive in a uniformly distributed sum. [Entropy balance](../inferential_dichotomies/ENTROPY_BALANCE.md)

## CS-03. What an additional observer must retain

Let $W$ be any finite extra transcript from the authentic experiment. Its law can depend on the time, the entire path, and both observed bins. Allow its rule and alphabet to change with $B$. Write $i_O$ for the natural log of the record likelihood ratio in CS-02 and $i_{O,W}$ for its value after retaining $W$. Bayes' formula on positive authentic records gives
$$
 i_{O,W}-i_O=\log\frac{P(W\mid A,C,O)P(W\mid O)}
                         {P(W\mid A,O)P(W\mid C,O)}.
$$
Thus $i_O-i_{O,W}\le -\log P(W\mid O)-\log P(W\mid A,C,O)$. The expected right side is at most $2H(W\mid O)$ in **nats**. For any $v>0$,
$$
 P_B(i_{O,W}<i_O-vL)\le \frac{2H(W\mid O)}{vL}.
$$
If $H(W\mid O)=o(L)$, a positive fraction of the obstructing records still have a positive likelihood rate after adding the new observation. This applies even to an adaptively chosen transcript, when the transcript includes the information used to identify the selected observation. Giving the observer the full shell index is a finite countercontrol: $A,C$ are then fixed within each cell and $i_{O,n}=0$ identically. The cost $H(n\mid O)$ is on the observation side of the bound.

There is also a finite false-alarm estimate. If $W$ takes at most $J$ values per existing cell and $Q_{O,W}$ is the shuffle that also retains it, then $Q_{O,W}(E)\le\sqrt{J Q_O(E)}$ for every event $E$ depending on $(O,A,C)$. At fixed $o$, set $t_j=P(W=j\mid o)$ and let $q_j$ be the independent-pair event probability within that refined cell. The product of the two original marginal mixtures contains each diagonal mixture term, so $\sum_j t_j^2 q_j\le Q_O(E\mid o)$. Cauchy–Schwarz bounds $(\sum_j t_j q_j)^2$ by $J\sum_j t_j^2q_j$. Average over $o$ and use Jensen. Hence an observer with $\log J=o(L)$ preserves an exponentially small shuffled firing rate. The entropy-budget result for genuine records allows large alphabets and uses only $H(W\mid O)=o(L)$.

These are rates per measured digit as the finite shell grows. An ordinal index on a chain of observers alone imposes no bound on conditional transcript entropy. The result identifies a growth condition under which enlarging the observer preserves a specific detectable separation.

## CS-04. Simultaneous detection at 5, 37 and 73 on one set of times

There is a second application to the fixed-prime **return** carriers of sibling #720. Use exactly its joint observer, $d=16$, stride-four residue-zero shell, $b=16^4$, $L=\lfloor\log_b(B)/16\rfloor$, $m=b^L$, and three respective deep carrier / residual decompositions. The completed return satisfies $R_{n+4}=bR_n\pmod1$; a length-$L$ word here is in radix $b$. DC-06 gives the unconditional-on-cells average of conditional TV distance $d_B=O(B^{-1/16}+B^{-3/16}\log^2 B)$ for each deep carrier. DC-07 bounds the circular displacement of the completed and raw return bins by one. Use $j\in\{-1,0,1,2\}$ in the event for each prime. This accounts for either sign of that displacement. [Pinned DC-06/07 and chronological normality transport](https://github.com/femboy2112/SUCC/blob/db88eaff02816b8c9b4fe142b1674c4a7d0372c8/research/2026-12-06/interferentia_deep_carrier/SIGNAL.md)

The proof of CS-01 now gives $Q_{B,p}(E_p)\le4|S|/m+d_B\le K e^{-\kappa L}$ for every $p\in\{5,37,73\}$, taking the minimum of the three positive exponents. The starting word laws shift by at most $O(L/B)$ on this stride. In the converse under normality the carry cover may displace a completed bin by up to three, so the endpoint suffix exception has size at most $6/b^r$. The inherited normality equivalence for the completed stride-four return then gives the same two directions as CS-01.

If $\pi$ is nonnormal, along a single subsequence let $F$ be the event that the *completed* common return word is atypical, of authentic mass at least $a>0$. Then $F\subset E_p$ on actual records for **every** prime. For $0<\kappa'<\kappa$ a union bound yields
$$
 P_B\left(F\ \cap\!\!\!\bigcap_{p\in\{5,37,73\}}\!\!\!
  \{i_{O,p}\ge\kappa' L\}\right)
 \ge a-3K e^{-(\kappa-\kappa')L}.
$$
Thus the three carrier / residual pairs exhibit exponential likelihood ratios on **the same physical times**. No product law between primes enters the proof. Their likelihood rates need not add: perfectly duplicate sensors already show why that stronger inference fails. CS-03 also applies simultaneously, by a finite union bound, to further observations of sublinear conditional entropy. The return detector and the state detector in CS-01 use different sampled outputs; the simultaneity statement here is within the three-return experiment.

## CS-05. Fixed chronological re-pairings on dyadic shells

Give each observer cell $o$ its actual chronological order $i=0,\ldots,N_o-1$. For $0\le t<1$, couple the carrier at rank $i$ to the residual at rank $i+\lfloor tN_o\rfloor\pmod{N_o}$ in that same cell. These are deterministic permutations of the observed residuals with full finite cutoffs. Wrap is part of this explicitly changed pairing protocol. Write $f_B(t)$ for the resulting fraction firing the carry-inclusive word test. Then $f_B(0)=P_B(E)$ and
$$
 \int_0^1 f_B(t)\,dt=Q_B(E).
$$
Indeed each of the $N_o$ within-cell shifts is used on a parameter interval of length $1/N_o$. No independence of the shifts chosen in different cells is required.

For $B=2^j$, the bound on the integral gives $|\{t:f_B(t)>e^{-\kappa L/2}\}|\le K e^{-\kappa L/2}$, summable in $j$ because $L$ grows linearly in $j$. The tail union bound shows that **almost every single fixed $t$** has an eventually exponentially small firing fraction on all late dyadic shells for this test. Intersect the full-measure sets over all finite words, positive rational tolerances, and the finitely many carrier choices. This allows one fixed shift for all of them. The conclusion concerns word tests on the resulting paired data; the permutations need not produce a single coherent infinite radix orbit across different shells.

The original nonnormality witness also survives restriction to dyadic shells. Any obstructed shell $[B,2B)$ lies in the union of two neighboring dyadic shells with total length at most $3B$. A positive fraction of genuinely atypical *completed* words on $[B,2B)$ gives a positive fraction on at least one of these dyadic shells, using that the local word length changes by at most a fixed number of digits. For a fixed tested word this alters its empirical frequency by $O(1/L)$, absorbed by reducing the tolerance. The dyadic shell uses its own prime and observer, and the raw carry cover still contains the same completed witnesses. The argument holds also for the return sample restricted to $n\equiv0\pmod4$, allowing $O(1)$ endpoint rounding. Thus a failure at the authentic pairing $t=0$ would distinguish it from almost every fixed re-pairing.

There is a dimension bound for each individual test and fixed firing fraction $a>0$. Write $K e^{-\kappa L}=O(B^{-\gamma})$ with $0<\gamma<1$, reducing $\gamma$ if necessary. The level set $\{t:f_B(t)\ge a\}$ has length $O_a(B^{-\gamma})$ and is a union of intervals with endpoints $i/N_o$. Distinct endpoints are at least $B^{-2}$ apart. For $1-\gamma/2<s<1$ the sum of the $s$th powers of the selected interval lengths is at most $B^{2(1-s)}O_a(B^{-\gamma})$. This is summable along dyadic $B$, and the maximum selected length tends to zero. The dyadic limsup set therefore has Hausdorff dimension at most $1-\gamma/2$. Interval endpoints over all shells form a countable set. The dimension saving depends on the word and tolerance; it is a bound on the parameter of this specified rank permutation.

**Remaining arithmetic estimate.** To prove normality by this route it suffices, for each fixed $w,\epsilon$, to bound the authentic mass of the intersection in CS-02 by $o(1)$ for any chosen $0<\kappa'<\kappa(w,\epsilon)$. The complement of that intersection inside $E_B$ already has exponentially small authentic mass. This target permits the genuine prime and residual to share extensive information elsewhere. The exponential law proven here concerns the observer-conditioned independent reading. Establishing the authentic bound for the complementary BBP numerator remains open.

**Checks.** The finite probe counts within-cell ordered pairs with their exact shuffle weights, uses the original BBP numerator, and compares its carry cover with independently certified completed digits. A planted negative copy of the carrier and an information-preserving positive copy distinguish output locking from input dependence. The finite fixtures are sensitivity checks, with no estimate of the imported exponent. [Probe](conditional_shuffle_probe.py) · [Receipt](conditional_shuffle_receipt.json)


## Finite receipt

At $L=4$, tolerance $1/4$, and the word consisting of the single hexadecimal digit 0, the shell starting at 8,191 had 164 atypical completed words. The raw carry cover flagged 328 authentic times. Omitting its carries missed 37 genuine atypical outputs. The exact conditional shuffle gave a firing fraction of approximately 0.04197, against the authentic cover fraction of approximately 0.04004. The finite conditional carrier TV distance is above 0.999 at this overresolved mesh. These counts demonstrate the carry and occupancy effects and leave the asymptotic direction undecided. On the 65,537-point control grid, negation fired at all 65,537 points while copying the same carrier fired at 3,437 points; in the copy control doubling permutes all grid points.

The script uses exact integer and rational counts for the original state experiment on three shells. The three-fixed-prime conclusion above is a paper consequence of DC-06/07; those three joint return histograms were not measured by this probe.
