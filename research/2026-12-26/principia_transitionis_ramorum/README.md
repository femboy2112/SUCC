# PRINCIPIA TRANSITIONIS RAMORUM
## Bipolar vacuum, signed branch descent, and authentic Gamma/Talisman

Research-only child of #1100. Positive odd integers, forward accelerated map \(T(x)=(3x+1)/2^{a(x)}\), \(a(x)=v_2(3x+1)\). 1 fixed; even inputs reduce to odd. Distinguish literal integer trajectories from Haar reference. The block arithmetic is classical one-climb/one-exit cycle machinery (Steiner; Simons–de Weger), integrated here with the inherited CC, IG, GA interfaces; no priority claim or Collatz closure.

### TR-01. Complete branch and composition
Write \(x=2^r b-1\), \(r=v_2(x+1)\ge1\), b positive odd, \(t=v_2(3^rb-1)\ge1\). For \(0\le j<r\), the intermediate value is \(2^{r-j}3^jb-1\), and the first r−1 depths are one; the final numerator is \(2(3^rb-1)\), of depth t+1. The full block exists for every positive odd integer (no return-existence assumption). Define \(B(x)=T^r(x)=y=(3^rb-1)/2^t\). Let \(H=3^r,U=2^r,P=2^{r+t},C=H-U\); then
\[
 Py=Hx+C,\qquad M_{r,t}=\begin{pmatrix}H&C\\0&P\end{pmatrix}.
\]
Its word \(1^{r-1}(t+1)\) determines all intermediate carry; C independent of t. Chronological block composition multiplies matrices in reverse order, \(M_{uv}=M_v M_u\), on columns with projective division. Thus \(C_{uv}=H_v C_u+P_u C_v\), the original CC convolution. Preserve full block word, source, P,C and intermediate chronology; a scalar endpoint alone does not identify history.
With \(y=2^s c-1\), s=v2(y+1), c odd,
\[
 3^r b=1-2^t+2^{t+s}c.
\]
The congruence \(3^rb\equiv1-2^t+2^{t+s}\bmod2^{t+s+1}\) specifies both exit and next growth lengths exactly. For fixed r,t the b-cylinder is \(b\equiv3^{-r}(1+2^t)\bmod2^{t+1}\); inverse b from c requires integer positive odd b and division by \(3^r\) exact. At m≥3 the order of 3 modulo 2^m is 2^{m−2} (squaring establishes v2(3^{2^j}−1)=j+2 for j≥1); generated units are exactly 1 or 3 mod8. Thus fixed b admits one exponent class for t≥m if b is in that subgroup, none otherwise.
During a1 steps, x_j+1=2^{r-j}3^j b transfers one binary valuation unit to ternary. Its three-place product of absolute values is \(b/3^{v_3(b)}\). Along fixed odd b and r,j,r−j→∞ the family tends to −1 in Q2 and Q3 and diverges in R. Relative normalized plus mass shrinks, not necessarily absolute mass across different seeds. No infinite positive all-a1 orbit.

### TR-02. Bipolar Gamma and integer-labelled normalized branch Lyapunov
Let \(Q_n=2^{A_n}/4^n,\ X_n=Q_nx_n,\ Z_n=Q_n(x_n-1),\ Y_n=Q_n(x_n+1),\ q=3/4\). Z here is the bipolar residual, not GA's moment-power symbol. The native IG selector supplies each micro-depth a; direct algebra gives
\[
 Q'=Q2^a/4,\quad Y'=qY+Q(2^a-2)/4,\quad Z'=qZ+Q(4-2^a)/4.
\]
These are the order-one CC chronological Gamma convolutions with signed forcing; preserve the impulses and word. \(Q=(Y-Z)/2,\ x=(Y+Z)/(Y-Z)\) recovers the integer, not entire history without marks.
Aggregating r microsteps gives
\[
 Q'=2^{t-r}Q,\quad Y'=q^rY+Q(P-U)/4^r,\quad
 Z'=q^rZ+Q(2H-U-P)/4^r.
\]
Proof: multiply branch numerator by Q/4^r and add/subtract PQ/4^r; equivalently sum geometric micro forcings. Y contracts purely on a1 rails but can increase at exit (x=5 gives Y=6→8).
**Native normalized branch Lyapunov:** \(Z-Z'=Q(x-5+2^a)/4\ge0\) (a1 implies x≥3, otherwise x≥1). On every exit a≥2, \(Z'\le qZ\); a1 steps are nonincreasing, Z≥0. Thus after J completed branches, \(Z_J\le q^J(x_0-1)\), including unbounded micro duration. The faithful atomic moment of order α>0 contracts by \(q^{\alpha J}\) if initially finite. Signed fractional forcing \(Z'^\alpha-q^{r\alpha}Z^\alpha\) retained; positive/negative forcing not discarded. At 1 continue the trivial block and archive marks. Raw 7→13 despite Z=6→3; Q is the remaining obstruction.
**Switch-sensitive bipolar potential:** at each micro state let V=λY if its next depth is one, else V=Z, with λ=7/8. Low→low contraction q, low→exit ≤q/λ, exit→exit ≤q. Exit→low has terminal y≡3 mod4, coprime3, so y≥7; \(Y'/Z=(3/4)(y+1)/(y-2^{2-a})\le1\) for a≥2 (substitute \(x=(2^ay-1)/3\)). Hence exit→low ≤λ, so all four switches satisfy \(V'\le(7/8)V\). λ=√q yields factor √q, but rational 7/8 simplifies exact probes. Exact integer legality is essential; no arbitrary real affine sheets asserted.

### TR-03. Coefficient crossing and cumulative rounding debt
Set \(D=P-H\ne0,\ z=x+1,\ m=H/P,\ \delta_t=1-2^{-t}\). Then
\[
 2^t(x-y)=bD-(2^t-1),\quad z'=mz+\delta_t.
\]
0<δ<1: m>1 implies ascent; m<1 gives y−x<1, so nonascent by integrality. Equality iff \(bD=2^t-1\), giving a lawful positive one-block cycle. Steiner's classical theorem (Lagarias 1985, Theorem J) excludes nonvacuum fixed blocks, hence for x>1 strict descent iff \(t>r\log_2(3/2)\). The last exclusion relies on the external theorem, not this proof. Odd Mersenne exponent r≥3 gives t=1, strictly ascending block. Arbitrarily many consecutive ascending complete blocks are realized by the exact CC cylinder of word (1,1,2)^J; each slope 27/16>1. No fixed-horizon universal raw descent.
For J blocks let R=sum r, T=sum t, \(\mathcal M=3^R/2^{R+T}\). Exact positive rounding debt:
\[
 z_J=\mathcal M z_0+\sum_{i<J}\delta_{t_i}\prod_{\ell=i+1}^{J-1}m_\ell,\qquad
 \frac{z_J}{z_0\mathcal M}=\prod_{i=1}^J\frac{x_i+1}{x_i+2^{-t_{i-1}}}.
\]
If J endpoints are distinct and >1, sorted values are ≥3i+1 because each is coprime6. Since \((1+1/u)^3\le u/(u-3)\) for u>3 by expansion, telescope:
\[
 1\le z_J/(z_0\mathcal M)\le(3J+1)^{1/3}.
\]
Thus \((2^{R+T})^3>(3J+1)3^{3R}\) certifies strict descent on distinct nonvacuum prefixes. Compare IG-04's odd-step ninth-power bound; this counts blocks. For a nonperiodic infinite orbit x_J→∞, hence \(\mathcal M(3J+1)^{1/3}\to\infty\). For any cycle, the product slope is strictly below one by positive forcing; distinct-prefix arguments alone cannot exclude cycles.

### TR-04. Adjacent-rail merger and least-counterexample sieve
For fixed b let x_r=2^r b−1. If t_r=1, then \(T(B(x_r))=(3^{r+1}b-1)/2^{v_2(3^{r+1}b-1)}=B(x_{r+1})\). This proves equivalence of eventual hitting1, not basin coverage. If 3^r b≡3 mod8, B(x_r)≡1 mod4 and its next block length1, so B²(x_r)=B(x_{r+1}); else merger can occur within next block. Example 7→13→5 versus 15→5. For b=1 and odd r the two-block merger always applies, with even neighbor's exit depth 2+v2(r+1) by elementary squaring.
A least hypothetical nonterminating odd x must have r≥2, since r=1 directly descends (nonvacuum); t=1, since r≥2,t≥2 implies t_{r−1}=1 (mod4), giving smaller equivalent x_{r−1}; and 3∤b, since otherwise smaller \(2^{r+1}(b/3)-1\) has exactly the same B endpoint. The relative natural density of these necessary candidates among odds is 1/6: r≥2 gives 1/2, t1 conditional on r gives 1/2 by b mod4, 3∤b gives 2/3 by CRT; tails r≥K have vanishing density. This is a least-counterexample reduction, not a bound on nonterminating density.

**Second screen, at most 1/12 relative density.** On the first sieve, write next state y=2^s c−1 and next exit u. If r=2,t=1 and s=1, then \(3^{r+1}b-1\) has valuation ≥3, so \(B(y)=(27b-1)/2^{\ge3}<x\). If r=3,t=1,s=1,u≥2, the same valuation is u+2≥4 and \(B(y)=(81b-1)/2^{\ge4}<x\). If r=2 or3 and s≥2,u≥2, by adjacent merger y has smaller equivalent (y−1)/2, itself <x because 3^r/4<2^r. All such cases are excluded for the least counterexample. For fixed r,t the next odd endpoint varies with stride \(2\cdot3^r\) along the full b-cylinder, so conditional next binary block frequencies are exactly \(2^{-s-u}\) asymptotically. The extra restriction 3∤b does not alter these binary frequencies by CRT. The r2 part of the first sieve has relative mass1/12, of which 3/4 is removed (s1 or s≥2,u≥2); r3 part mass1/24, of which 1/2 is removed (u≥2). Residual ≤1/6−1/16−1/48=1/12. This still only restricts a hypothetical least seed, not all exceptions or basin density. At r2,b7, x=27→31 avoids these two screens: an illustrative surviving finite pattern, not an exceptional trajectory.
**One-branch density.** Under exact finite cylinder frequencies and vanishing r,t tails, relative density of strict branch descent among odds is
\[
 \sum_{r\ge1}2^{-\lfloor r\log_2 3\rfloor}=0.71372549767589\ldots .
\]
Indeed conditional t>r log₂(3/2) has geometric tail \(2^{-\lfloor r\log_2(3/2)\rfloor}\). Multiply by 2^{-r}, sum. Strict sign uses Steiner (or equality is zero density by ≤1 seed per class and vanishing tails). Sum first R terms exactly with integer bit length of 3^r; remaining tail ≤3^{-R}. Not universal per-orbit descent.
