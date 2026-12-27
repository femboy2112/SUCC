# CR-05–06. Exact finite pole capacity, moving-pole pressure, and selected continuation

## Fixed pole recurrence
For any nonempty finite word w with n,A,C,H=3^n,P=2^A, \(p_w=C/(P-H)\) is odd 2-adic rational. It is the unique repeated code point: \(F_w(p_w)=p_w\), and oddness plus the CC cylinder identity \(x\equiv(P-C)H^{-1}\bmod2^{A+1}\) ensures lawful 2-adic word. Applying to w repeated j times gives its unique cylinder
\[
 w^j\text{ executed at }x\quad\Longleftrightarrow\quad
 x\equiv p_w\pmod{2^{jA+1}}.
\]
Thus for a positive integer with \(d=(H-P)x+C\ne0\), maximum consecutive full repeats (allow zero) is exactly \(\max(0,\lfloor(v_2(d)-1)/A\rfloor)\). For expanding H>P, d>0 and ≤(H-P)L+C for x≤L; log2 gives explicit finite repeat bound. For contracting periodic code, positive integer repeated indefinitely iff it equals the positive rational fixed point and realizes a genuine cycle. A positive eventually periodic depth word therefore corresponds to an actual cycle after its prefix, not an escaping orbit. Negative rational periodic point has expanding derivative, not necessarily growing absolute negative orbit. In particular (1,1,2) has p=−19/11 and repeat condition \(2^{4j+1}\mid11x+19\). Arbitrarily many consecutive expanding blocks exist as positive finite prefixes, but one fixed positive integer cannot repeat that code indefinitely. Full microtime convergence to −1 in Z2 impossible: eventually x≡−1 mod4 forces a1 forever, yet v2(x+1) decreases by one each step. This does not exclude subsequence visits near −1 at branch starts.

For a finite prefix of depth A and next pole condition v2(x_N+1)≥d, d≥1, there is one lifted odd cylinder modulo \(2^{A+d}\) by exact affine forward map. For exact v2=d, lift modulo \(2^{A+d+1}\). Number of positive representatives ≤L is \(\max(0,1+\lfloor(L-r_0)/M\rfloor)\) for least positive residue r0 and modulus M. When M>L there can still be one seed, not zero. Infinite compatible schedules give unique 2-adic inverse-limit address (finite prefix cylinders nested), not necessarily positive integer. A deterministic finite seed and time J generate finite valuation prefixes algorithmically with description length at most O(log x+log J) (fixed interpreter, binary seed/time), regardless of growth. Information/entropy counting alone cannot exclude aperiodic positive trajectories; no finite-state bound on the evolving arithmetic value supplied by finiteness of the starting description. This refutes the stronger inference from finite information alone, not the user's proposed structural obstruction.

## Moving pole and exact capacity pressure
For prefix w with positive endpoint y and next branch mark y+1=2^r b, b odd, define the negative rational inverse image of the pole \(\gamma_w=-(C+P)/H\). Then
\[
 H(x-\gamma_w)=P(y+1)=2^{A+r}b.
\]
Consequently
\[
 A+r+\sum_{p\ {\rm odd}}v_p(b)\log_2 p=n\log_2 3+\log_2(x-\gamma_w).
\]
This is an exact information/valuation pressure: cumulative inverse precision, next pole proximity and all odd complement mass must fit in the lifted numerator. Prime factor sum finite and literal. Authentic Talisman phases measure the numerator and b via exact mark \(2^{A+r}\) (unit mod odd moduli), with binary valuation read separately. Equality of local phases is not equality in an unbounded frame. At complete distinct nonvacuum J endpoints (n=R,A=R+T), TR-03 gives
\[
 x-\gamma_w=(y+1)/\mathcal M\le (x+1)(3J+1)^{1/3}.
\]
Therefore
\[
 r+\log_2 b\le R\log_2(3/2)-T+\log_2(x+1)+\tfrac13\log_2(3J+1).
\]
This excludes specific aperiodic pole spirals: choose r_1=3, each r_{j+1}=2R_j, t_j=1. Every finite prefix is lawful in a positive integer cylinder, each branch expands; any common positive seed would have distinct endpoints, but r_{J+1}=2R_J exceeds the right side eventually for every fixed x (R_J=3^J). Thus this infinite increasing-pole code is not realized by a positive integer. It does not exclude all aperiodic codes or assert that this particular address is an ordinary negative integer. For all expanding blocks, a second exact bound follows from \(x-\gamma_w=x+1+\sum_i \delta_{t_i}/\mathcal M_{i+1}\le x+1+J\); if every slope≥1+δ, the sum≤1/δ. The pressure is deterministic, not an entropy assumption.

## CR-07. Coupled two-rate reference and remaining selected gap
On J complete branches define \(\beta_J=q^J(5/6)^{R-J}\), \(q=3/4\) (CR-01); can improve pointwise further by min with \((4/5)^G q^J\). For positive faithful prior μ from GA and p=s/(1+s), Hölder gives
\[
 \sum\mu(x_J-1)^p\le[\sum\mu(x-1)]^p
 [\sum_{\tau>J}\mu(\beta_J Q_J^{-1})^s]^{p/s}.
\]
Here τ is branch hitting time and all masses/marks retained. Vanishing liminf of selected weighted moment on right suffices to exclude all nonterminating atoms, cycles included. For a never-hitting seed the per-prefix contribution of its selected factor ≥ a positive constant, by CR-01. No global estimate proved.
The exact Haar reference r,t law (TR-07) gives \(\lambda_s=\mathbb E[(q (5/6)^{r-1}2^{r-t})^s]\):
\[
 \lambda_s=\frac{q^s 2^{s-1}}{(1-2^{s-1}(5/6)^s)(2^{1+s}-1)}
\]
when both geometric sums converge. At s=1/2,p=1/3, \(\lambda_s<1\): numerator √6/4<5/8, denominator \((1-\sqrt{5/12})(2\sqrt2-1)>(7/20)(9/5)=63/100>5/8\). This is a stricter length-sensitive benchmark than using only q^J; the two-rate minimum can further lower reference moment.
Let tilted law \(\nu_s(r,t)=2^{-r-t}[q (5/6)^{r-1}2^{r-t}]^s/\lambda_s\) and selected cylinder likelihood \(h_J(w)=\mu(\mathrm{cyl}(w)\cap\{\tau>J\})/2^{-R-T}\). Exact selected moment equals \(\lambda_s^J\mathbb E_{\nu_s^{\otimes J}}h_J\). Thus growth rate strictly below 1/λ_s suffices; not proved by Haar. A finite precision bank for merger can eliminate certified candidates, but must not silently delete all exceptional atoms. Unresolved low-shell selected correlation remains the actual gap. No RH needed here.
