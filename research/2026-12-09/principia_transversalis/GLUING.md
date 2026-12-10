# Source-authenticated gluing of the complementary screens

Status: PROVED LOCAL within the stated hypotheses; reviewed by the root and a delegated audit agent of the same model family. No selected asymptotic decay is claimed. All results are for the original rational four-pole recurrence, not an ensemble of seeds.

## 1. Literal state and exact CRT fields

Let b=16, R_0=0, and

\[
R_{n+1}=bR_n+g(n+1),\qquad
g(n)=\frac{60}{8n-7}-\frac{30}{8n-4}-\frac{15}{8n-3}-\frac{15}{8n-2}.
\]

Write R_n=A_n/q_n reduced, q_n odd. Put Q_n=3^{v_3(q_n)}5^{v_5(q_n)}, E_n=q_n/Q_n,

\[
c_n=[A_n E_n^{-1}]_{Q_n},\quad
u_n=[A_n Q_n^{-1}]_{E_n},\quad
a_n=c_n/Q_n,\quad e_n=\nu_n/E_n,\quad
z_n=R_n-a_n-e_n\in\mathbb Z.
\]

Use the convention residue modulo 1 is zero. Thus 0<=a_n,e_n<1, and z_n is an actual integer, including its sign. The symbol e_n here is a rational complementary fraction, not an exponential or an error.

For each shell index B>=1, N_B=2B+1, M_B=b^B, put

\[
w_B=[z_{N_B}+c_{N_B}Q_{N_B}^{-1}]_{M_B},\qquad
v_B=[w_B-c_{N_B}Q_{N_B}^{-1}]_{M_B}=[z_{N_B}]_{M_B}.
\]

The inverse in the last displays is modular: Q_n is odd. Subtracting the 3/5 rational register gives v_B, the **decharged complementary screen**. This is a reversible change of readout when the actual primary field is retained; no statistical averaging is performed.

## 2. Bounded signed current, exact aperture gluing

Define the actual signed integer source current

\[
\kappa_n=z_{n+1}-b z_n
 =g(n+1)+b(a_n+e_n)-(a_{n+1}+e_{n+1}),
\]

and the two-clock current

\[
D_B=z_{N_B+2}-b^2z_{N_B}=b\kappa_{N_B}+\kappa_{N_B+1}.
\]

All appearances of E_n and its selected numerator are retained in this formula. In particular D_B has not been proved recoverable from the primary 3/5 fields alone.

**Theorem G-1 (PROVED LOCAL).** For every B>=1,

\[
\boxed{v_{B+1}=[b^2v_B+D_B]_{b^{B+1}}.}
\]

For all B>=1, -1<=D_B<=517. For B>=4 the sharper -1<=D_B<=512 holds.

**Proof.** The CRT identity proves integrality of kappa and D. Multiplying a representative of v_B by b^2 multiplies its unknown b^B lift by b^{B+2}, which is zero modulo the next aperture b^{B+1}; hence the map is well defined. Substitute the defining z identity.

For the bound, put s_n=a_n+e_n in [0,2). Then

\[
D_B=b^2s_{N_B}+\gamma_{N_B}-s_{N_B+2},\qquad
\gamma_N=16g(N+1)+g(N+2).
\]

The original pole formula has the elementary positive integral

\[
g(n)=15\int_0^1 x^{8n-8}(4-2x^3-x^4-x^5)\,dx.
\]

The integrand's polynomial is nonnegative on [0,1], and is strictly positive on (0,1), so g is positive and decreases in n. Since gamma_3=121643419/23546985<6, one has -2<D_B<518; integer rounding gives [-1,517]. For B>=4, N_B>=9, gamma_9=18463811939/27402594219<1; hence -2<D_B<513, giving [-1,512]. This is an unconditional source-specific bounded-current identity, not a distributional bound on the current. QED.

The exact fractions in the current provide a second implementation independent of subtraction of huge z integers. A wrong current sign, wrong primary residue, or wrong shell step must fail the stated recurrence. The source and comparison seeds are not silently interchanged.

## 3. Finite forgetting with a growing screen

**Theorem G-2 (PROVED LOCAL).** Suppose an alternative residue sequence tilde(v)_B obeys G-1 with the SAME D_B for B>=B0. Let Delta_B0 be any integer representative of tilde(v)_B0-v_B0. Then

\[
\tilde v_B-v_B\equiv b^{2(B-B_0)}\Delta_{B_0}\pmod {b^B}.
\]

If Delta_B0 is nonzero modulo b^B0, write a=v_b(Delta_B0), where v_b means the largest integer a such that b^a divides Delta; it is floor(v_2(Delta)/4). The two screens agree identically for every

\[
\boxed{B\ge 2B_0-a.}
\]

This time is sharp for the specified initial difference: just before it the displayed residue is nonzero. In particular all possible B0-screen errors disappear by B=2B0.

**Proof.** Iteration is legitimate because b^2 maps every ambiguity modulo b^j to zero modulo b^{j+1}. The displayed difference vanishes precisely when 2(B-B0)+a>=B. QED.

For arbitrary alternative records define injected current error epsilon_j by

\[
\epsilon_j\equiv \tilde v_{j+1}-b^2\tilde v_j-D_j\pmod {b^{j+1}}.
\]

Then, exactly,

\[
\tilde v_B-v_B\equiv b^{2(B-B_0)}\Delta_{B_0}
 +\sum_{j=B_0}^{B-1}b^{2(B-1-j)}\epsilon_j\pmod{b^B}.
\]

A change in representative of epsilon_j is killed modulo b^B, so the formula is well defined. Once B>=2B0, only errors with j>=floor(B/2) can survive. The authentic screen has the exact finite current representation

\[
\boxed{v_B=\left[\sum_{j=\lfloor B/2\rfloor}^{B-1}
 b^{2(B-1-j)}D_j\right]_{b^B},\qquad B\ge2.}
\]

Thus the growing observer forgets every fixed initial residue, but retains a moving window of about B/2 selected currents. The retained window has linear, not sublinear, information capacity.

## 4. A source-consistent lock must continually inject errors

The shellwise reciprocal lock of CM-07 replaces w_B by [c_N Q_N^{-1}]_(b^B); it therefore makes tilde(v)_B=0. For B>=2, its gluing error is zero exactly when D_B=0, since b^(B+1)>517. Hence its source error is the exact residue [-D_B]_(b^(B+1)).

**Theorem G-3 (PROVED LOCAL).** The literal D_B is not eventually periodic; in particular it is nonzero infinitely often, and the zero screen cannot obey the authenticated current eventually.

**Proof.** Iterating the actual integer recurrence and using R_n/b^n -> beta=15pi/16, with R_n-z_n bounded by 2, gives the convergent signed-digit expansion

\[
\beta=\frac{z_{2B_0+1}}{b^{2B_0+1}}
  +\sum_{j\ge B_0}\frac{D_j}{b^{2j+3}}.
\]

An eventually periodic bounded integer sequence gives a rational value for this geometric power series. That would make beta rational, contrary to irrationality of pi. QED.

This excludes eventual *perfect* reciprocal locking and an eventually periodic authentic current. It gives no positive density of nonzero D_B and no cancellation of a bounded, diffuse statistical bias. The stronger claim that nonnormality forces such a zero screen is false: biased full-support invariant digit laws need not produce pointwise locks. G-3 must not be promoted to normality.

## 5. Real and adic behavior differ at exactly this aperture

Let V_B=v_B/b^B in [0,1). G-1 becomes the exact real-circle equation

\[
\boxed{V_{B+1}=\{bV_B+D_B/b^{B+1}\}.}
\]

Its real expansion factor is b; the adic forgetting above is not real contraction. Define the completed source y_n={b^n beta} and authentic tail 0<T_n=b^n beta-R_n<=tau_n=15/[(8n+1)(8n+2)]. The source lift gives

\[
z_{2B+1}=b^{2B+1}\beta-(a_{2B+1}+e_{2B+1}+T_{2B+1}),
\]

so, in circle distance,

\[
\boxed{\|V_B-y_{B+1}\|_{\mathbb T}
 < (2+\tau_{2B+1})b^{-B}.}
\]

This is a literal common-source transport, with no independence assumption. The growing complementary screen is an exponentially accurate delayed readout of the actual radix orbit. Its full source-authenticated recurrence is asymptotically an expanding map with exponentially small forcing, which can have many statistical laws for different currents.

On B<=j<2B, set m_B=B^-1 sum_j Phi(V_j), where Phi has the Bernoulli Green kernel B2 and ||Phi||^2=1/6 as in BAND.md. The completed shell energy J_B uses y_(B+1),...,y_(2B). Kernel Lipschitz continuity and the geometric sum give the completely explicit bound

\[
\boxed{\big|\|m_B\|^2-J_B\big|
 \le \frac{2(2+\tau_3)b^{-B}}{B(1-b^{-1})}.}
\]

Similarly the fixed-h Weyl average error is at most

\[
\frac{2\pi |h|(2+\tau_3)b^{-B}}{B(1-b^{-1})}.
\]

Thus one can measure the exact same normality target through the current-driven cross-shell screens, with exponentially small transport cost. The unresolved arithmetic step is now a signed statistical estimate for this actual bounded current and its retained moving window; it has not been removed.

## 6. Dyadic seed resolution boundary

For a dyadic changed seed s=k/b^r, n>=r gives R_n(s)=R_n+k b^(n-r), so q_n,a_n,e_n are unchanged and z_n(s)=z_n+k b^(n-r). If r<=B+1, then N_B-r>=B, hence the entire v_B,w_B readouts are unchanged. More generally the exact decharged change is [k b^(2B+1-r)]_(b^B) whenever r<=2B+1.

Within this admissible shell range r<=2B+1 (where the terminal changed state still has odd denominator), any changed dyadic seed that actually changes the shell-B screen therefore needs r>=B+2 after removing all common powers of b from k. For a prescribed nonzero terminal shift Delta modulo b^B, choose the representative with v_b(Delta)=a<B; the seed Delta/b^(2B+1) has minimal radix-b denominator exponent r=2B+1-a in this class. The dyadic moving lock's seed-resolution cost grows with B. These statements do not cover arbitrary rational seeds with odd denominators, and do not claim complexity lower bounds for the computable authentic source.

### Tail current authenticates the rational seed modulo dyadic shifts

**Theorem G-5 (PROVED LOCAL).** Take two rational initial seeds s,s' for the same four-pole forcing. After the finite powers of two in their denominators clear, form each trajectory's own reduced CRT fields and signed current D_B(s). Then

\[
\boxed{D_B(s')=D_B(s)\text{ for all sufficiently large }B
\quad\Longleftrightarrow\quad s'-s\in\mathbb Z[1/16].}
\]

**Proof.** If the currents agree from B0 onwards, their integer lifts differ by

\[
z_{2B+1}(s')-z_{2B+1}(s)
=256^{B-B_0}\big(z_{2B_0+1}(s')-z_{2B_0+1}(s)\big).
\]

Divide by 16^(2B+1). Each trajectory differs from its z lift by a number in [0,2), while R_n(s')-R_n(s)=16^n(s'-s). Letting B tend to infinity gives

\[
s'-s=\frac{z_{2B_0+1}(s')-z_{2B_0+1}(s)}{16^{2B_0+1}},
\]

which is dyadic. Conversely a dyadic seed difference contributes an integer 16^n(s'-s) for all late n. Adding an integer preserves the reduced odd denominator and both CRT fractional residues, so it changes z_n by that exact homogeneous term and leaves all late D_B unchanged. QED.

This is a source-authentication theorem for the tail of the complete current, up to the natural radix gauge. It is not a claim that a finite current prefix identifies the seed, or that this seed distinction by itself proves a statistical law. Rational source changes outside the dyadic class cannot share the authentic current forever, while dyadic differences are eventually invisible in the real digit orbit as well.

## 7. A short local decoder for the delayed phase

The finite memory formula gives more than a growing-window representation. Separate the screen parities. For k>=1,

\[
V_{2k}=\left\{\sum_{r=0}^{k-1}\frac{D_{k+r}}{256^{r+1}}\right\},\qquad
V_{2k+1}=\left\{16\sum_{r=0}^{k}\frac{D_{k+r}}{256^{r+1}}\right\}.
\]

Thus the earliest still-retained currents control the leading real phase. For L<=k, retaining only the first L terms costs at most (517/255)256^{-L} in circle distance for the even screen, and 16 times that for the odd screen. This is uniform in k. Integer carry seams require no extra error because the estimate is on the circle.

**Theorem G-4 (PROVED LOCAL).** The infinite local decoder

\[
X_k=\sum_{r\ge0}\frac{D_{k+r}}{256^{r+1}}
\]

satisfies the exact, source-specific identity

\[
\boxed{X_k=a_{2k+1}+e_{2k+1}+T_{2k+1}.}
\]

**Proof.** Set r_k=b^{2k+1}beta-z_(2k+1). The source expression makes r_k bounded in (0,2+tau_(2k+1)), and the actual current gives D_k=256r_k-r_(k+1). Sum this telescope with the displayed geometric weights. The final bounded r term vanishes. QED.

The authentic decoder has a sharper, one-sided finite tail:

\[
0<X_k-\sum_{r=0}^{L-1}\frac{D_{k+r}}{256^{r+1}}
=\frac{X_{k+L}}{256^L}
<\frac{2+\tau_{2(k+L)+1}}{256^L}.
\]

Consequently {X_k}=y_(2k+1), and {16X_k}=y_(2k+2). One can test genuine selected phase statistics using finite blocks of the actual bounded current with an exponentially small, fully explicit truncation budget. No claim that the current symbols are uniform or independent is warranted: multiple signed carry representations have the same circle readout.

For completeness, the map from a bounded integer current stream D to {sum_r D_r/256^(r+1)} intertwines a left shift of that stream with multiplication by 256 on the circle. It is continuous in the product topology, with the explicit modulus above. Any empirical stationary limit of the authentic current therefore pushes to an actual stationary radix phase law; determining that pushforward law remains the arithmetic problem.

The exact finite carry relation behind this decoder is also explicit. Set m_k=floor X_k in {0,1,2}, x_k={X_k}, and c_k=floor(256x_k) in {0,...,255}. Then

\[
D_k=c_k+256m_k-m_{k+1}.
\]

Thus D is a signed redundant base-256 digit current. Its raw symbol frequencies should not be assumed uniform; they differ from the actual two-hex-digit output by a bounded carry coboundary.

### Exact local-current Green certificate

For any finite consecutive k-window I of length K define

\[
S_{k,L}=\sum_{r=0}^{L-1}\frac{D_{k+r}}{256^{r+1}},\qquad
J_{I,L}=\frac1{K^2}\sum_{i,j\in I}B_2(\{S_{i,L}-S_{j,L}\}).
\]

All terms are rational, and the denominator of each S is at most 256^L, independent of the enormous source denominators used to obtain D. Let J_I^odd be the actual completed Green energy of the phases y_(2k+1), k in I. With C0=2+tau_3,

\[
\boxed{|J_{I,L}-J_I^{\rm odd}|\le 2C_0\,256^{-L}.}
\]

The proof is direct: the one-sided decoder tail gives circle error at most C0*256^{-L} at each endpoint; B2 is 1-Lipschitz. Hence the finite current-block histogram carries an exact rational, uniformly calibrated certificate for this output energy. This is not a model fit and does not assume independent current symbols.

For a fixed harmonic h, the corresponding average of e(hS_(k,L)) differs from the actual odd-clock average by at most 2pi|h|C0*256^{-L}. Any persistent scalar bias eta therefore appears in a fixed finite current-block observable once L is chosen so that the last error is <eta/2. This is an actionable finite-alphabet target for source arithmetic, although an asymptotic estimate for its selected block frequencies is still OPEN. Normality must not be replaced by uniformity of the signed D alphabet.

### Nonperiodic hostile current, retaining finite forgetting

Let t(n) be the parity of the binary popcount of n, and let alpha have hexadecimal digits a_j=t(j-1), all in {0,1}. Put z_n=floor(16^n alpha), and D_B=16a_(2B+2)+a_(2B+3). These currents lie in {0,1,16,17}, obey the same aperture-gluing and finite-forgetting algebra, and are not eventually periodic; their circle orbit is nonnormal because digits 2,...,15 never occur. This is a changed-current model, not the original four-pole source.

An elementary proof of nonperiodicity is useful here. The identity t(n+1)-t(n)=1+v_2(n+1) modulo 2 holds by counting trailing binary ones. If t had eventual period P, choose k>v_2(P) with opposite parity and n=2^k-1 past the putative onset. The two differences at n and n+P would have distinct parity, contradicting periodicity. Eventual periodicity of the paired digits D_B would imply eventual periodicity of t, since the base-16 representation 16a+a' with a,a' in {0,1} is unique. Thus the stronger eventual-periodicity exclusion also does not by itself close normality.

## Scope / next falsifier

G-1/2 and the exponential source transport are exact source algebra and arithmetic. G-3 excludes eventual periodic currents, including eventual perfect lock. No upper bound on the actual signed cross-spectrum has been found. A useful next probe is to seek a source-specific restriction on blocks of D_B beyond boundedness and recurrence, comparing all-shell actual D with counterfeit current streams having full-support biased statistics. Generic finite forgetting cannot decide that distribution: it also holds for any declared integer current stream.
