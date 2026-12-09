# Virtualis and Quanta

The compressed terminal observer admits a certified error below any prescribed inverse power of the Abel scale. A second result gives the exact coverage radius of unobserved odd prime coordinates even after fixing every forcing term and the binary terminal word. The results concern different observation records.

## VQ-01. The finite forcing correction pays the raw Abel transport

Use the literal recurrence at #772, $b=16$, $R_0=0$, and

$$g(n)=15\left(\frac4{8n-7}-\frac2{8n-4}-\frac1{8n-3}-\frac1{8n-2}\right),\qquad R_n=bR_{n-1}+g(n).$$

Write $D_N=\operatorname{lcm}_{1\le n\le N}\operatorname{den} g(n)$, with reduced rational denominators. It is odd. Write $[x]_M$ for reduction modulo a positive integer $M$, using denominator inversion for a rational with denominator coprime to $M$. Set $x_n=\{R_n\}$ and $K_*(t)=B_2(\{t\})-b^{-2}B_2(\{bt\})$, where $B_2(t)=t^2-t+1/6$. The primitive Green energy of a circle probability is $E_*(\mu)=\iint K_*(x-y)d\mu(x)d\mu(y)$. The periodized kernel is $(1+b^{-1})$-Lipschitz in circular distance. From SS-02, the normalized radial observable is

$$E_*(\nu_q)=(1-q)^2 A(q),\qquad \nu_q=\sum_{n\ge0}(1-q)q^n\delta_{x_n}.$$

For $p^e\Vert D_N$, compute the literal $c_p=[D_NR_N(D_N/p^e)^{-1}]_{p^e}$ by the sum of the original injections modulo $p^e$. Set $a=[R_N]_{b^N}$ and compute the compressed word

$$v_N=\left[a-\sum_{p^e\Vert D_N}c_p(p^e)^{-1}\right]_{b^N},$$

with the inverses in this last display taken modulo $b^N$. The CRT fractional part is $x_N=\{\sum_p c_p/p^e\}$. Write $\ell=\lfloor\sum_p c_p/p^e\rfloor$ for the proof, so $0\le\ell\le\omega(D_N)$ and $\lfloor R_N\rfloor\equiv v_N+\ell\pmod{b^N}$. This is the VT-05/SS-08 transport input.

Use the measured finite forcing range to define for $0\le n<N$

$$H_{n,N}=\sum_{j=n+1}^N b^{n-j}g(j),\qquad x'_n=\{b^{n-N}v_N-H_{n,N}\}.$$

A backward pass computes $H_{n,N}$ from $H_{N,N}=0$ and $H_{n,N}=(H_{n+1,N}+g(n+1))/b$. The exact unwrapped recurrence gives $R_n=b^{n-N}R_N-H_{n,N}$. The integer discarded in reducing $\lfloor R_N\rfloor-\ell$ modulo $b^N$ still gives an integer at clock $n$. Hence

$$x_n-x'_n\equiv b^{n-N}(\ell+x_N)\pmod1,\qquad \|x_n-x'_n\|_{\mathbb T}\le\min\bigl(1/2,J b^{n-N}\bigr),\qquad J=1+\omega(D_N).$$

Let $q\in[1/2,1)$ and set $k=\lceil\log_b(2J)\rceil$. Construct the finite rational proxy on rational $q$ by

$$\nu'_{q,N}=\sum_{n<N}(1-q)q^n\delta_{x'_n}+q^N\delta_0.$$

Couple equal clocks and send the omitted mass to zero. For $j=N-n$ the weights before the cutoff are $(1-q)q^N q^{-j}$. The first $k$ reversed clocks cost at most $kq^{-k}/2$ before the common factor, and the remaining sum costs at most $q^{-k}/(2(bq-1))$, by summing the geometric majorant $\frac12 b^{k-j}q^{-j}$. Thus

$$W_1(\nu_q,\nu'_{q,N})\le \frac{q^N}{2}\left[1+(1-q)q^{-k}\left(k+\frac1{bq-1}\right)\right]. \tag{1}$$

This bound applies to the raw source at every scale. A product coupling shows that the primitive energy error is at most $2(1+b^{-1})$ times (1). For the full Green energy the corresponding factor is $2$. The proof of (1) uses only the half-circumference bound for clocks at or beyond $N$. The term $q^N/2$ is sharp for a worst-case missing law when its entire mass can move between antipodal points.

All prime factors of $D_N$ are at most $8N$, so $k=O(\log(2+N))$. For $B\ge2$, $q=1-B^{-1}$ and $N=\lceil tB\log B\rceil$ with any fixed $t>0$, (1) is at most $\frac12 B^{-t}(1+O_t(\log B/B))$. The estimate pays the $O(1/B)$ raw-to-completed error and the $O(\log N/B)$ lift bound from the earlier proxy by retaining the finite forcing correction and pricing the winding at its actual Abel weight. In particular $t>2$ gives distance error $o(B^{-2})$ on the normalized radial observable. For fixed $q$ the error also tends to zero geometrically up to a power of $N$.

There is a signed coefficient version. For $0\le m<N$, put $a'_m=\sum_{i=0}^m K_*(x'_i-x'_{m-i})$ and $a_m=[z^m]A(z)$. The actual per-clock errors give

$$|a_m-a'_m|\le\frac{2(1+b^{-1})J}{1-b^{-1}}b^{m-N}. \tag{2}$$

Indeed each of the two coordinate errors sums a geometric series. This upper bound is independent of the number of pairs after the geometric factor has been paid. Using $|1-z|/(1-|z|)$ bounded on a fixed Stolz cone, the same summation as in (1) controls the normalized holomorphic observable $(1-z)^2 A(z)$ for $|z|\ge1/2$. Use the proxy sequence equal to $x'_n$ through $N-1$ and zero thereafter. In the absolute error sum, factor out $|1-z|^2/(1-|z|)^2$ and apply the product coupling estimate at $q=|z|$. This proves a within-disk approximation.

**Verdict.** VQ-01 is a selected finite approximation theorem using the original injections and literal terminal registers. The proxy's value and the signed cancellation of the selected coefficients remain to be bounded. The raw error guarantee uses $H_{n,N}$. A fixed completed lock shares the same forcing correction and meets the transport bound with large energy. [VT-05](../../2026-12-08/principia_virtualis/SELECTED_TRANSPORT.md) · [SS-02 and SS-08](../../2026-12-08/principia_sufficientia/PROOFS.md)

## VQ-02. Exact coverage with the same forcing and retained prime registers

Fix $N\ge1$, a unitary divisor $F\mid D_N$ (meaning $\gcd(F,D_N/F)=1$), and $Q=D_N/F$. Retain at every clock $0\le n\le N$ the complete normalized odd residues $[D_NR_n(D_N/p^e)^{-1}]_{p^e}$ for $p^e\Vert F$. Retain the binary terminal residue $[R_N]_{b^N}$. Use the original forcing at every clock and consider explicit alternative seeds $r=m/Q$, $m\in\mathbb Z$, with $R_n^{(r)}=R_n+b^nr$.

The original odd residues on $F$ persist because $D_N b^n r=F b^n m$. The binary residue persists because $r$ is integral at 2. The same argument preserves $[R_n]_{b^n}$ at every clock and preserves every retained principal part even at clocks where it is zero. If an observer purchases a finite additional common binary depth $j$, restrict to $r=b^j m/Q$. All residues modulo $b^{n+j}$ then persist. This version permits a larger unwrapped seed. Since $b$ is a unit modulo $Q$, the enlarged binary observation leaves the set of permitted real phases modulo one unchanged.

The minimal common odd denominator of the altered orbit from clock $0$ through clock $N$ is exactly $D_N$. It divides $D_N$ by construction. Conversely, each reduced denominator of $g(n)=R_n^{(r)}-bR_{n-1}^{(r)}$ divides any common denominator of this orbit. Individual reduced state denominators can differ, in particular before an unretained prime is first injected.

The authenticated completion is $y_n^{(r)}=\{b^n(\beta+r)\}$ with $\beta=15\pi/16$ and uniform phase distance from the raw orbit at most $15 T_n$ where $T_n$ is the positive BBP tail. Take any shell start $s\ge0$, length $L\ge1$ with $s+L-1\le N$, and tolerance $0<\eta<1/(b+1)$. The set of completed phases at time $s$ over the rival seeds is the translated grid

$$\{\{b^s\beta+k/Q\}:0\le k<Q\}.$$

For a target $u\in\mathbb T$, some such history satisfies $\|y_{s+i}^{(r)}-b^i u\|_{\mathbb T}\le\eta$ for every $0\le i<L$ if and only if the target lies within $\eta b^{-(L-1)}$ of this starting grid. To see this, let $z_i$ be the signed phase difference at clock $s+i$ in $[-\eta,\eta]$. The integer $bz_i-z_{i+1}$ has modulus at most $(b+1)\eta<1$, so $z_i=b^iz_0$. The converse uses the same representatives with no wrapping. This also proves the sharp uniform threshold over all targets

$$\text{Every target is trackable at tolerance }\eta\quad\Longleftrightarrow\quad Q\ge\frac{b^{L-1}}{2\eta}. \tag{3}$$

The midpoint between consecutive grid sites proves necessity. Below the threshold some targets cannot be tracked, but the particular lock at zero could still be well approximated. One cannot promote the uniform coverage threshold to an exclusion of that selected target. The exact condition for tracking zero is the distance of $b^s\beta$ to $(1/Q)\mathbb Z/\mathbb Z$ at radius $\eta b^{-(L-1)}$. [QN-03](../../2026-12-08/principia_quanta/PROOFS.md)

There is an elementary constructive version which avoids evaluating $\pi$. Set $h=b^{-K}R_K$ with $K\ge s+L-1$, using the same original recurrence. Choose the nearest grid site $k/Q$ to $u-b^s h$ and solve $b^s m\equiv k\pmod Q$ (use $b^{s+j}$ for additional binary depth). Then for every $0\le i<L$ the altered raw orbit obeys

$$\|\{R_{s+i}^{(r)}\}-b^i u\|_{\mathbb T}\le\frac{b^{L-1}}{2Q}+15T_{s+i}+15 b^{s+i-K}T_K.$$

The first term comes from the exact covering radius with $h$ substituted, and the other terms are the two authentic tail corrections. In a late shell choose $K=N$ and use $T_n\le (8n+1)^{-2}$. This bound works even when the seed is chosen independently at every shell.

An option retains a fixed early unwrapped real history to vanishing tolerance. With no extra binary depth, choose a real $r_*$ of modulus at most $b^{-s}/2$ solving $b^s(h+r_*)\equiv u\pmod1$, and round $r_*$ to $m/Q$. The first term of the last display becomes $b^{s+L-1}/(2Q)$. At clock $n$ the exact unwrapped change is at most $b^n(b^{-s}/2+1/(2Q))$. This option spends more denominator and keeps any fixed finite set of early real readings to a tolerance that goes to zero with $s$.

The high part of the terminal winding can also be fixed exactly for $s=L=B$ and $N=2B-1$. Put $H=\lfloor R_N/b^B\rfloor$ and require the seed to lie in the half-open interval

$$I=[b^{-N}(b^B H-R_N),\ b^{-N}(b^B(H+1)-R_N)).$$

This interval contains zero and enforces $\lfloor R_N^{(r)}/b^B\rfloor=H$. Its length is $b^{B-N}$, and $r\mapsto b^B(h+r)$ maps it onto a half-open interval of length $b>1$ when $h=b^{-N}R_N$. Choose $r_*$ in $I$ reaching the desired start phase. If $b^j/Q<|I|$, round within $I$ to a point of $b^j\mathbb Z/Q$ at distance at most $b^j/Q$. The same finite tracking bound follows with first term $b^{N+j}/Q$ and the same two tail terms. Thus keeping this additional high word, or fixed earlier real readings to vanishing tolerance, is compatible with arbitrary completed target windows when $\log Q>(2\log b+\delta)B$ for some fixed $\delta>0$ and $j$ is fixed. This variant retains the high-word feature of the VT-06 adversary while enforcing every original forcing term.

For the SE-01 shell put $N=2B-1,s=L=B$. The common envelope satisfies $\log D_N=(12+o(1))B$, and for any fixed $0<\kappa<8$ the prime powers on primes $p\le\kappa B$ carry logarithmic size $(\kappa+o(1))B$. Here is a direct verification for the reduced forcing denominators. Combine the two even-address lanes to obtain

$$g(n)=\frac{60}{8n-7}-\frac{15}{8n-3}-\frac{15(3n-1)}{(2n-1)(4n-1)}.$$

For primes $p>5$, every $p\equiv1\pmod4$ through $8N-3$ occurs in its own first or third lane, and every $p\equiv3\pmod4$ through $4N-1$ occurs at $4n-1=p$. At those single clocks, no other denominator is divisible by $p$, and the numerator of the listed term is a unit modulo $p$. A prime $p>4N-1$ can occur only in the first or third lane, and with $p>4N-1$ no multiple $mp$ with $m\ge2$ fits the odd addresses there. Such primes must have residue $1\pmod4$. Higher prime powers contribute $O(\sqrt N\log(2+N))$ to $\log D_N$. The classical fixed-modulus prime number theorem gives $\log D_N=(6+o(1))N$, and applying it below $\kappa B$ gives the restricted mass. Fixed small primes affect only the remainder. This uses the same envelope principle as CC-03, with direct verification after reduction. [CC-03/04](../../2026-12-06/interferentia_complementary_conductor/CONDUCTOR.md) · [Fixed-modulus prime number theorem](https://www.math.tau.ac.il/~rudnick/courses/sieves2015/fixed%20progressions.pdf)

If $F$ is the full SE-01 frozen packet then $\log Q=(10+o(1))B$. It exceeds both the one-shell threshold $B\log b$ and the stronger early-real-retention threshold $2B\log b$. More generally fix $\log b<\kappa<4$ and choose $Q$ to contain exactly the prime powers on primes at most $\kappa B$. This keeps every SE-01 frozen prime and all other odd coordinates above $\kappa B$, of total logarithmic size $(12-\kappa+o(1))B$. It still tracks any prescribed completed window to $O(B^{-2})$ on the altered raw shell. The frozen packet reference concentration retains its validity for these histories: its proof allows arbitrary fixed complementary shifts and uses the unchanged frozen primary recurrence. Complementary residues outside $F$ can differ from the literal history.

For fixed tolerance $\eta\in(0,1/(b+1))$, removing uniform target coverage starting from the complete SE-01 packet and binary residue requires acquiring at least $(10-\log b-o(1))B/\log B$ additional whole odd prime coordinates if each new readout is a single previously unobserved $p^e\Vert D_N$. Indeed (3) continues to apply to the remaining coprime complement, and $p^e\le8N$ for each such coordinate. This budget concerns the defined instrument and the uniform coverage property.

For explicit target extremes, first take $u=0$, giving $E_*(\mu_B^{(r)})\ge C-O(B^{-2})$ where $C=K_*(0)$. The same perturbation changes normalized temporal purity by $O(B^{-2})$ by QN-08, so its limit equals the lock's $2C^2/3$. The other target can be the point with a periodic base-$b$ de Bruijn word of order $d=\lfloor\frac12\log_b B\rfloor$ (for large $B$). A cyclic word of that kind is obtained by an Euler tour of the graph with vertices of length $d-1$ and edges of length $d$, since it is connected and balanced. Each of the $b^d$ radix cells has one point in a full period, so the full-period probability couples to Haar at cost at most $b^{-d}$. The leftover block of length less than $b^d$ costs at most $b^d/(2B)$. Hence $E_*(\mu_B^{(r)})=O(B^{-1/2})$ for this second rival including the raw tracking cost. Both have the same retained register values as the literal source, with scope for different complementary register values.

**Verdict.** VQ-02 extends the static alias obstruction in VT-06 and the extra-denominator near-lock in SE-03 to genuine same-forcing histories in the same minimal common denominator. It gives a finite coverage law with a sharp dependence on window length and complementary size. A proof based only on the partial observer above and the uniform reference estimate would also certify the near lock. The unresolved discrimination is the literal zero seed or an authenticated constraint using the omitted complementary phases. A next falsification is to retain measurements of those phases with a proven detector for the lock, then test their explanatory power on diffuse nonnormal histories. [VT-06](../../2026-12-08/principia_virtualis/SELECTED_TRANSPORT.md) · [SE-01–03](../../2026-12-08/principia_selector/PROOFS.md)

For a fixed rational seed $r$, its completed orbit has the same normality verdict as the zero seed. Indeed, the shifts $b^n r\pmod1$ are eventually periodic. If the unshifted orbit equidistributes, every fixed progression also equidistributes. Along any subsequence giving limit laws on all progressions of a fixed period $m$, the mixture is Haar. Each law is invariant under multiplication by $b^m$ and dominated by $m$ times Haar. Absolute continuity and invariance make every nonzero Fourier coefficient vanish by Riemann–Lebesgue. Translating each residue class by its periodic shift preserves Haar. The reverse implication applies the same proof to $-r$. In VQ-02 the rational seed can vary with the window, so the finite separation is a demonstrated lack of uniformity over the partial observation fibers.

## Proposition-relative completion and evidence

For target $E_*(\nu_q)$ use the compact weak space of circle probability laws, with the continuous Green functional. The finite compressed record $(N,v_N,H_{n,N},J)$ determines a certified interval around $E_*(\nu'_{q,N})$ for all raw source histories satisfying the displayed lift relation. A coupled omitted tail and a finite lift interval account for the entire uncertainty. This is an effective example of SS-01 sufficiency for a proposition with a specified tolerance, even when the readout accepts unresolved carriers. VQ-02 shows why a partial record of another type fails to give such an interval with vanishing width. The near-lock and near-Haar examples force the diameter of its compatible scalar image to be at least $C-o(1)$. The existence of these compatible paths is explicit and finite. Establishing that an alternative path is selected by the literal source would require more information.

Here Haar is the specified reference vacuum. The sharp grid reclassification quantum and finite sample floors of QN-01/02 and SS-06 apply in their declared histogram models. The reference chronological noise of QN-07 is an expectation, while the width (1) is a deterministic error and the diameter in VQ-02 is a compatibility range. Taking $t>2$ in (1) resolves below order $B^{-2}$ mathematically. It supplies no reason for the measured value to be at the floor. In the solenoid, multiplication by $b$ contracts the pure binary fiber, while multiplication by $b$ amplifies a small distinguishable real phase difference until wrapping. Formula (3) uses real phase expansion and simultaneous clock readings. Deeper fixed binary observations in VQ-02 leave the real grid at time $s$ unchanged by unit multiplication on its odd modulus. These statements need no physical interpretation of a Planck constant.

Dependencies are the [canonical source passport](../../../docs/principia/SOURCE_PASSPORT.md), the original four-lane recurrence, CRT, VT-05, SS-02/08 and QN-03/08. VQ-01 is the raw chronology recurrence plus a weighted coupling and can be replayed independently of a normality hypothesis or a comparison law. VQ-02 uses the same literal forcing but a labelled set of other seeds and one classical fixed-modulus PNT input for asymptotic size. The exact finite identities and controls use no PNT.

The Crucible worker independently checked the weighted tail sum, the modular invariance and no-wrap condition, the high-word interval, and removal of the even lane denominators in the prime-count argument.

Reproduce exact finite checks from the repository root with `python research/2026-12-09/operation_causal_vacuum/virtualis_probe.py`. The probe uses Fraction and integer modular arithmetic, computes the terminal word via separate modular source accumulators, and uses direct unwrapped replay and the full lift only for checks. Its source input is the four rational lanes. The asymptotic occupation bound remains open. [Exact fixture counts and certified Abel enclosures](virtualis_receipt.json)
