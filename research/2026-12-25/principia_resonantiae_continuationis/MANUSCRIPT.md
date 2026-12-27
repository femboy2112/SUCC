# PRINCIPIA RESONANTIAE CONTINUATIONIS
## Native signed chronological resonance, fixed-primary exclusion, and moving-primary carry

**Research-only, stacked on CONTINUATIONIS CAUSALIS (CC), #1062.** All clocks are arithmetic; all statements below concern the literal AP upper-reference chart, not physical dynamics. No π digit, zeta zero, or free phase selection is a construction input.

### 0. Hole contract and source
Let B=16, m=B^k-1 for fixed integer k>=1, L=(log B)/2, c=15/64, and lane set (l,c_l)=(1,4),(4,-2),(5,-1),(6,-1). Use the zero-based source
\[
g_J=\sum_l c_l/(8J+l),\qquad M_{J,r}=\sum_{h=0}^r(-1)^h\binom rh g_{J+h}.
\]
AP.Native, AR-01 and CC-08 give the actual maximal eligible J_j, m B^(j-J_j)g_(J_j)>=B-1, d_j=j-J_j; J_(j+1)-J_j in {0,1}. Thus d_j is nondecreasing. C_J=(B-1)sum_(i<J) B^(-i-1)g_i+B^(-J)g_J, α=lim C_J=(B-1)π/B, Ω_j=m B^j C_(J_j), ε_j=Ω_j-m B^j α. Γ_j=frac Ω_j and W_j=floor Ω_j; full native kick, winding and denominator history retained. CC proved
\[
T(x)=2\log_B x+\tau_k,\quad \tau_k=\log_B((B-1)/(mc)),\quad
v(x)=B^{\lceil T(x)\rceil-T(x)},\quad
\epsilon_j=2v(j)/j+r_j
\]
with sum |r_j|j^δ finite for every δ<1 and d_j=ceil T(j) except near integer T(j) within O_k(log j/j). In each geometric shell there are O_k(log X+1) exceptional ticks. Also d_j=2log_B j+O_k(1). Equalities at the jump use v=1. The exact cutoff is still used at all exceptional ticks.

**Target:** separate actual native signed primary incidence resonances (not free phases) from signed selected harmonic h≠0 of Ω_j. Weakest proposed step: prove fixed-primary signed gate cancellation and classify the mixed clock/gate analytic spectrum, then identify carry that prevents passing to all primes. This is weaker than Weyl cancellation: the signed gate depends on the authentic cut and pole lanes, whereas the selected harmonic depends on the entire raw phase history. Novelty tax: explicit uniform gate bounds, exact satellite residues, and a nonzero moving-prime contribution with a proved large-prime restriction. A finite periodic readout cannot determine the selected phase (AR-08, CC-09). A theorem that simply assumes selected phase mixing is not a proof. Cheap falsifiers: destroy the signed DC balance; merge or swap lane labels; omit the lag phase; interchange a finite prime aperture with the infinite chronological limit. Fresh probes: primality powers 3,5,7,11,17 and 9,25,49,121; shell windows and high local clocks; exact origin lock/prime factor reconstruction. Unresolved: control the phase-weighted primary return conductor uniformly on expanding apertures, not just incidence. No imported theorem changed.

### RC-01. The literal signs and the signed response ladder
**Disclosed.** For integer r>=0 and J>=0,
\[
\Delta_-^r(8J+l)^{-1}=\frac{8^r r!}{\prod_{a=0}^r(8J+l+8a)},
\quad \Delta_-u_J=u_J-u_{J+1}.
\]
Induction subtracts the two products over consecutive factors, leaving 8(r+1). Consequently, for fixed r, J→∞,
\[
M_{J,r}^{(l)}=\frac{c_l r!}{8}J^{-r-1}
 [1-((r+1)l/8+r(r+1)/2)/J+O_r(J^{-2})].
\]
The lane sum satisfies sum c_l=0, sum l c_l=-15. So the entire leading order cancels and
\[
M_{J,r}=c(r+1)!J^{-r-2}+O_r(J^{-r-3}).
\]
Moreover all M_(J,r)>0 by AR-01's moment integral with p(u)=(1-u)(4+4u+4u²+2u³+u⁴). The signs c_l are signed lane weights, **not** the signs of complex pole locations. The four weights sum to zero and the first moment is negative; their net leading surviving coefficient is positive. For a general weight vector a_l on the *fixed* source chart the first nonzero moment μ_t=sum a_l l^t, t in {0,1,2,3}, determines the first nonzero asymptotic coefficient of sum a_l/(8J+l), namely (-1)^t μ_t/8^(t+1). Vandermonde invertibility follows from the four distinct l; all four moments are required to recover arbitrary weights. Thus merely knowing four pole *positions* does not imply the four BBP signs. The response-order hierarchy persists under many alterations of weights with zero DC and nonzero first moment. An explicit alternate vector (3,-1,-1,-1) has zero DC and nonzero first moment, but is not the authentic source. QED.

### RC-02. Cut-difference continuation has a signed lane rail one order earlier
**Disclosed.** For r>=1 form the native linear response
\[
\eta_{r,j}^{(l)}=mB^{d_j}\sum_{h\ge0}B^{-h-1}M_{J_j+h,r}^{(l)},
\qquad \eta_{r,j}=\sum_l\eta_{r,j}^{(l)}.
\]
This is not a modified cutoff; r=1 gives ε_j. All r use the same AP marks. From the product expansion, summing the geometric h-tail incurs a relative O_r(1/J) error in each nonzero leading asymptotic; use |(1+h/J)^(-a)-1|<=a h/J and summability of B^-h(1+h). Also m B^d=(B-1)λ_j/g_J, with λ_j=v(j)+O_k(log j/j) off the CC exceptional set, λ_j bounded on all sufficiently late ticks. J=j+O_k(log j). Therefore
\[
\eta_{r,j}^{(l)}=\frac{c_l r!}{8c}v(j)j^{-(r-1)}+e_{r,l,j},\quad
\eta_{r,j}=(r+1)!v(j)j^{-r}+e_{r,j}.
\]
For each approximation of order t (t=r-1 for the lane, t=r for the sum), sum |e|j^δ finite for δ<t: on good ticks error O(log j/j^(t+1)); on O(log X) bad ticks per geometric shell O(X^-t). The result for the sum uses the **summed** asymptotic M before estimating, not an unproved cancellation of individual remainder estimates.

For any sequence y_j=A v(j)^q j^-t + e_j with q>=1 integer, t>=0 integer, and that weighted summability, its Dirichlet series continues to Re σ>-t with simple poles for A≠0 at σ=1-t+4πin/log B, residues A exp(2πinτ_k)(B^q-1)/(q log B+2πin). This is CC-08/08B's period-integral proof: compare sum with integral using derivative on jump-free intervals and geometric jump locations. Both errors locally normally converge on the indicated half-plane. QED.

In particular each signed lane rail has pole line Re σ=2-r, q=1, A=c_l r!/(8c); their residues cancel exactly there (all n). The actual summed rail continues one line deeper, Re σ=1-r, with q=1, A=(r+1)!; ALL its zero-frequency residues are positive. For r=1,2,3,4 these are 0,-1,-2,-3; they are not a sign derivation of (4,-2,-1,-1) from positions. Rather at a *common* r the four marked lane residues, divided by their known common nonzero factor, return the exact signed weights. These cut differences and CC's nonlinear powers share line locations but have different residues. The exact tails and holomorphic corrections remain distinct.

### RC-03. Prime-resolved signed incidence and a uniform selected-clock bound
**Disclosed.** For any odd integer M>1 (in particular M=p^a), define the literal lane incidence gate
\[
A_M(J)=\sum_l c_l\,1_{M\mid8J+l}.
\]
The unique lane congruence r_l=-8^{-1}l mod M gives exact period M and sum over one complete period zero. Any consecutive interval sum has absolute value <=sum|c_l|=8, uniformly in M, even in collision cases. For p>5 the four lane residues are distinct and c_l is a p-unit. If exactly one lane's denominator is divisible by p, v_p(g_J)=-v_p(8J+l), and [p^a g_J]_p=c_l[(8J+l)/p^a]^-1 when a=v_p(8J+l); all other terms vanish after multiplication by p^a. This is a literal primary contact, not an arbitrary periodic label. For force M_(J,1) and p>13 the eight offsets l,l+8 are distinct; a single hit has oriented weight c_l or -c_l, with the analogous residue. Low-prime collisions and all deeper levels are retained rather than inferred from an incidence gate.

On any [X,2X) at sufficiently large integer X, the actual nondecreasing d_j changes only O_k(1) times by CC. On blocks where d_j stays constant, J_j=j-d_j traverses consecutive integers. Hence all partial shell sums of A_M(J_j) are O_k(1), uniformly in M, and prefix sums are O_k(log(2N)). On each block ε_j=m B^d sum B^-h-1 M_(J+h,1) decreases in J by the positive moment integral. Likewise η_r decreases on those blocks. Since ε_j=O_k(1/j), summation by parts on each block gives for q>=0 integer
\[
\sup_{X\le Y\le2X}\left|\sum_{X\le j<Y} A_M(J_j)\epsilon_j^q\right|\le C_{k,q}X^{-q}.
\]
Here ε^0=1. All constants independent of M; finite early clocks can be absorbed. Partial summation once more against j^-σ gives uniform normal convergence on compact subsets Re σ>-q (dyadic shell geometric bounds). Thus the fixed-primary signed incidence Dirichlet series is holomorphic throughout this half-plane, **all CC power poles are removed**. q=0 statement is a signed chronological cancellation, not just a prime-birth mean over artificially translated observers. The proof uses the actual selected cut and signed weights. Changing DC to nonzero invalidates the bound; replacing A_M by |A_M| also does not have zero DC when a nonzero gate exists. QED.

This does not bound sums with the rapidly varying selected factor e(hΩ_j). With an extra arbitrary bounded z_j of modulus <=1, block summation by parts only gains the factor 1+sum_(shell)|z_(j+1)-z_j|. That debt is retained. One cannot declare the hidden winding absent.

### RC-04. Mixed clock/cut selection: exact resonance satellite theorem
**Disclosed.** Let a(j,J) be any complex function periodic M (same fixed positive modulus) separately in both slots, and let y_j be an order-(t,q) sequence from RC-02 (A is its nonzero leading amplitude, not the gate). Define the exact diagonal mean
\[
C(d)=M^{-1}\sum_{u\bmod M}a(u,u-d),\qquad
\widehat C(n)=M^{-1}\sum_{d\bmod M} C(d)e^{-2\pi i n d/M}.
\]
The series sum a(j,J_j)y_j j^-σ continues from Re σ>1-t to Re σ>-t. Its only possible poles there are simple satellites at
\[
\sigma_n=1-t+\frac{4\pi i n}{M\log B},\quad n\in\mathbb Z.
\]
Precisely those with Ĉ(n)≠0 occur, with residues
\[
\boxed{A e^{2\pi i n(\tau_k+1)/M}\widehat C(n)
\frac{B^q-e^{-2\pi i n/M}}{q\log B+2\pi i n/M}.}
\]

Proof. Replacing y_j by its leading term costs a holomorphic series on Re σ>-t. Replacing d_j by ceil T(j) costs O(log X) terms of size O(X^-t-Reσ) per geometric shell, hence another holomorphic correction there. On ideal d-blocks a(j,j-d)-C(d) has zero period mean and bounded partial sums <=2M||a||∞. Against v(j)^q j^(-t-σ) use Abel summation: on a block, v(x)^q proportional to x^-2q and the derivative factor is -(2q+t+σ)/x. Each geometric shell contributes O_(M,k,compact)(X^-t-Reσ), summable. This subtracts only the nonresonant direction and **retains** its explicit series correction. Next compare the remaining sum to its continuous integral; on ordinary intervals derivative estimates as in CC, on geometric discontinuity intervals use pointwise O(X^-t-Reσ). The integral at x=e^u is A int_0^∞ v(e^u)^q C(ceil T(e^u)) exp(-(σ+t-1)u)du. Its periodic factor has period M L, so it is a finite period numerator divided by 1-exp(-(σ+t-1)M L). At pole σ_n the residue is A times the n-th Fourier coefficient of that periodic factor. With t' = T(x), integrate over t' in [0,M], using d=ceil t', θ=t'-(d-1), 0<θ<1. Each cell gives C(d) e^(-2πin(d-1)/M) times int_0^1 B^(q(1-θ))e^(-2πinθ/M)dθ=(B^q-e^(-2πin/M))/(q log B+2πin/M). The shift τ_k yields the additional phase. For q>0 this factor has no zero; the Fourier coefficient completely classifies survivals. This proves meromorphic continuation and all residue claims within the specified open half-plane. QED.

For joint character a(j,J)=e((a_0 j+s_0 J)/M), e(x)=exp(2πix), C(d)=0 unless a_0+s_0=0 mod M. In that case C(d)=e(a_0 d/M), and only n≡a_0 (mod M) survive. Pure cut characters are excluded except DC; paired opposite clock and cut characters create a satellite family of spacing 4π/log B with an offset indexed by a_0/M. A phase adjustment depending on d is therefore load-bearing, not decoration. For products of coprime coordinate characters this is the standard CRT diagonal condition modulo the whole product, not an assumption of statistically independent primes.

### RC-05. Primary sign recovery from matched satellite residues
**Disclosed.** Apply RC-04 to a(j,J)=e(a_0 j/M) A_M(J). Then
\[
C(d)=e(a_0 d/M)\widehat A_M(-a_0),\qquad
\widehat A_M(-a_0)=M^{-1}\sum_l c_l e(-a_0 8^{-1}l/M).
\]
If a_0=0, all poles cancel (RC-03). If a_0≠0 mod M, put u=e(-a_0 8^-1/M). The polynomial sum c_l u^l equals u(4-2u³-u⁴-u⁵). On |u|=1 its only zero is u=1: equality in the triangle inequality and the target +4 force u³=u⁴=u⁵=1. Thus **every nontrivial matched primary frequency creates a nonzero satellite** in n≡a_0. This includes prime powers, nonprimitive charges, and composite odd M. No individual fixed prime gate creates an unpaired DC pole.

Given normalized marked residues at n=a_0 for all a_0, divide RC-04's factors to recover Â_M(-a_0), including the DC zero. DFT inversion uniquely recovers A_M(J); if M>5 there are four distinct marked lane locations and each c_l is read off exactly. M=3,5 collide (exact residue label aliases); all lane signs are not recoverable from a single such gate without another mark. The entire phase convention and residue amplitude are required: pole locations alone (even knowing nonzero satellites) cannot recover signs. For example scaling all c_l preserves nonzero supports but changes weights; relabeling may also preserve a spectrum. This is a concrete native response/prime coupling and finite inverse, not a proof that the chosen BBP source is uniquely forced by analytic orders. QED.

### RC-06. The complete primary log carry: finite aperture and infinity do not commute
**Disclosed.** Define every prime-power gate A_(p^a) by RC-03's literal incidence rule, even p=2 using direct divisibility (not the inverse-clock formula). At fixed J the finite sum over all powers gives the exact logarithmic prime factorization
\[
H(J)=\sum_{p,a\ge1}\log p\ A_{p^a}(J)
=\sum_l c_l\log(8J+l)
=-15/(8J)+O(J^{-2})\quad(J\to\infty).
\]
The last expansion uses the zeroth/first signed moments. At every J, the 2-adic valuations of the four lanes are (0,2,0,1). Thus H_2(J)=-5 log 2 exactly and
\[
\boxed{H_{\mathrm{odd}}(J)=5\log2+H(J).}
\]
This separates the authentic dyadic scale and all odd prime births while preserving both. For every fixed q>=1,
\[
H(J_j)\epsilon_j^q=-\frac{15}{8}\,2^q v(j)^q j^{-(q+1)}+e_j,
\quad \sum |e_j|j^\delta<\infty\ (\delta<q+1).
\]
Use J=j+O(log j), CC power error times O(1/j), and the O(log j/j²) log expansion remainder. By RC-02 the total primary log-weighted series continues to Re σ>-(q+1), exact poles on Re σ=-q with residues (-15/8) times CC power-residue formula (q unchanged). The odd-only series equals 5log2 D_(k,q) + this all-primary series and therefore has, on Re σ>-q, exactly the original CC poles, multiplied by 5log2. Do not claim its further continuation past that half-plane before D_(k,q) is continued there. The signed 2-adic part exactly cancels the odd main line; the deeper all-place line survives.

Every fixed finite odd prime-power aperture has a holomorphic series Re σ>-q by RC-03, whereas the complete odd-primary series has these nonzero poles. This explicitly refutes exchanging the growing prime aperture and the boundary continuation. The missing mass is neither arbitrary nor an assumed random phase; it has the exact dyadic contact 5log2. QED.

### RC-07. Quantified escape to large genuine primes, not just prime powers
**Disclosed.** Fix k,q>=1 (also shell statement for q=0). For sufficiently large X, ε_j comparable to 1/j on [X,2X) by CC, so S_X=sum_shell ε_j^q comparable to X^(1-q). H_odd(J_j)=5log2+O(1/X), hence signed full odd-primary shell work is (5log2)S_X+O(X^-q), positive.

For P>=2 let H_odd,<=P use only odd prime powers p^a<=P. RC-03 and triangle inequality imply
\[
\left|\sum_{X\le j<2X}\epsilon_j^q H_{odd,\le P}(J_j)\right|
\le C_{k,q}X^{-q}\psi(P)=O_{k,q}(P X^{-q}).
\]
Elementary bound ψ(P)=sum_(p^a<=P)log p=O(P): every prime n<p<=2n divides binomial(2n,n)<=4^n; sum dyadic ranges to get θ(P)=O(P); ψ(P)<=θ(P)+O(sqrt(P) log P)=O(P). Thus any P=o(X) contributes o(X^(1-q)), uniformly even when P depends on shell. For fixed sufficiently small η=η_(k,q)>0, powers >ηX necessarily contribute ≥c_(k,q)X^(1-q) for all sufficiently large X.

A power p^a>ηX, a>=2 can only divide a source lane if p^a<=16X+O_k(1) (J_j<=2X+O_k(1)). There are O(sqrt X log X) such powers in the entire range, by bounding possible bases for each exponent; each has O_η(1) hits in the shell because J traverses consecutive labels except O_k(1) plateau ticks and 8 is invertible for odd p. Each hit has |c_l|<=4, log p=O(log X) and weight O(X^-q). Thus high nonprime powers contribute in absolute value O_(η,k,q)(X^(1/2-q) log² X)=o(X^(1-q)). For genuine primes p>ηX we obtain the unconditional signed lower bound
\[
\boxed{
\sum_{X\le j<2X}\epsilon_j^q
\sum_l c_l\!\sum_{\substack{p>\eta X\\p\mid8J_j+l}}\log p
\ \ge c'_{k,q}X^{1-q}>0 .
}
\]
Each such divisor has bounded cofactor <=O(1/η); for large X its valuation is one. All finite-time signs retained. This is **noncancellation** in a particular signed log-incidence observable, not an upper bound on actual harmonic residuals or assertion of a unique large prime per lane. A collapsing fixed primary aperture would lose a macroscopic part of this observable. This gives a source-side mathematical reason to pursue a moving large-primary conductor. QED.

### RC-08. CUCC signed phase debt and exact interface to selected harmonics
**Disclosed identities and bounded conditional statement.** Let z_j=e(hΩ_j) for fixed nonzero integer h. For a rational raw state Ω_j=N_j/D_j in lowest terms, D_j=prod P_i prime powers (include the dyadic coordinate). Put β_i=N_j(D_j/P_i)^(-1) mod P_i. Then Ω_j mod 1=sum β_i/P_i mod 1; multiplying by D_j verifies equality at every CRT place. The full phase is prod e(hβ_i/P_i) on the common mark, not a mean of these local factors. Only the exact raw origin and full denominator permit this identity as a reconstruction; a fixed-primary gate or pole residue cannot replace them. Store every β_i, P_i and raw state, winding, edge signs; no independent-sample interpretation.

The canonical phase z*_j=e(h m B^j α) satisfies |z_j-z*_j|<=2π|h|ε_j, so their ordinary shell means differ by O_h(1/X), and prefix sums differ by O_h(log N). Since m=(16^k-1), α=15π/16, this gives the native multiplier 15m16^(j-1)π, not an automatic all-harmonic normality theorem for π from one fixed multiplier. Likewise for each bounded same-mark gate. The analytic response z_j conjugate(z*_j)-1 begins at degree one in ε; its real component begins at degree two. For any fixed joint clock/cut gate and any analytic response of ε with first nonzero degree q, RC-04 applies with t=q, A=2^q times that Taylor coefficient, since the remaining series is absolutely holomorphic on Re σ>-q. The gate-balanced relative discrepancy has no poles if C=0, while matched prime components retain exactly their satellites. This is signed **relative phase error**, not the absolute selected phase correlation.

An exact new bridge for the absolute selected phase, retaining the dyadic boundary:
\[
\sum_{j<N} z_j H_{odd}(J_j)
=5\log2\sum_{j<N} z_j+O_k(\log(2N)).
\]
In fact the error is bounded by sum |H(J_j)|=O_k(log N) for ANY |z_j|<=1. On shells the error is O_k(1). Thus cancellation at the literal fixed harmonic is equivalent to cancellation of this all-odd signed log-weighted phase sum (normalization by N); it is a useful decomposition, not a weaker theorem masquerading as progress. With aperture P, split exactly into H_odd,<=P and its complement. RC-07 controls the unphased signed work, but supplies **no bound** on phase-weighted terms: z_j can have total variation of order X on a shell. Indeed a bounded synthetic z_j=sgn A_M(J_j) converts a nonzero zero-DC gate to |A_M| and restores nonzero leading mean. This countermodel is not an alternate authentic zero-origin BBP phase. AR-08's wrong-origin lock is another independent obstruction to identifying absolute phase from forcing alone.

**Next dependency cut (Dark):** for authentic fully marked phase z_j, derive a signed phase-work estimate for the moving large-primary/low-primary split with actual CRT β_i, including their historical first-arrival, repeated contacts, and integer floor/Γ carry. It suffices to control the sum of the two *signed* pieces by o(N), without requiring each absolute magnitude to be small. Separate conditional estimates can be tested against the exact mixed satellite classification but cannot be inferred from those residues. Full phase dependence, unknown future denominators and live-origin access remain on ledger. The proven moving-prime lower bound warns against truncating this debt; it is not a normality certificate. The finite-analytic CUCC mark is (source, order, cut, lag, raw Γ/W, boundary, normalized branch and path, primary power factors and their incidence, full residual). The exact holomorphic corrections carry all omitted contributions as functions, not guessed values. No claim of recovering every unknown-unknown from finite probes.

### RC-09. Genuine large-primary rotating charge: two signed families and denominator persistence
**Disclosed.** The incidence lower bound of RC-07 prompts a stronger question: do those large primes actually survive in the raw phase, rather than merely appear in a tap? Fix k and any η>0. For X large, X<=j<2X and odd prime p>ηX, we have p²>8J_j+6 and p∤m. Put J=J_j and assume p<=8J+6 (larger primes have no contact). All previous denominators have p-valuation at most one. From AP/AR's literal normalized upper reference,
\[
\Omega_j=m(B-1)\sum_{i<J} B^{j-i-1}g_i+mB^{j-J}g_J.
\]
Thus β_p=[pΩ_j]_p is well-defined even if the prime cancels from the reduced denominator. If Ω_j has valuation -1, it equals its actual additive CRT phase coordinate mod p, as in RC-08. We retain the whole history of p-contacts i, l, t=(8i+l)/p with t positive integer, t p≡l mod8, i=(pt-l)/8. There are at most K=ceil(17/η)+1 possible cofactors in the shell for all sufficiently large X. A contact has at most one lane for each t since the l labels are distinct mod8. The *normalized* coordinate is the reduction of a rational charge:
\[
(mB^j)^{-1}\beta_p=Q_p(J)\pmod p,\qquad
Q_p(J)=
\frac{15}{16}\!\sum_{i<J,\,pt=8i+l}
 \frac{c_l s_p^{\,t}2^{(l-t)/2}}{t}
+\sum_{i=J,\,pt=8i+l}
 \frac{c_l s_p^{\,t}2^{(l-t)/2}}{t},
\]
where s_p=2^((p-1)/2) mod p, represented by ±1. Proof: multiply Ω_j by p; all terms not divisible by p vanish mod p. For a hit B^(-i)=2^(-(pt-l)/2) ≡ s_p^t 2^((l-t)/2) by the integer exponent identity and Fermat. No arbitrary character phase or extra sampling. The two endpoint multipliers 15/16 and 1 are different and must be retained. The exact phase factor e(h β_p/p) is recovered from this marked charge and the clock, with other primes and the integer deck still necessary. QED.

To compute s_p without importing a quadratic-character theorem, take i=1,...,(p-1)/2 and reduce 2i to its signed representative in ±{1,...,(p-1)/2}; absolute representatives are a permutation (if 2i=±2i' mod p then i=i' in this range). Negative count is (p-1)/2-floor(p/4). Multiplying shows 2^((p-1)/2) equals (-1) to that count mod p, hence + for p≡1,7 mod8, - for p≡3,5.

The weight \(w_p(t)=c_l s_p^t2^{(l-t)/2}/t\), with l=pt mod8 in the lane set, has this **exact two-family table** for the first eight cofactor slots (dash = no lane):

| p mod8 | s_p | t=1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | + | 4 | — | — | -1/2 | -1/5 | -1/6 | — | — |
| 5 | - | 4 | — | — | -1/2 | -1/5 | -1/6 | — | — |
| 3 | - | — | -2 | -2/3 | -1/2 | — | — | 1/14 | — |
| 7 | + | — | -2 | -2/3 | -1/2 | — | — | 1/14 | — |

Every further contact t=t_0+8n has weight w_p(t_0)16^-n t_0/(t_0+8n). Hence the two families are indexed by p mod4; lane identities still differ inside each family and cannot be erased by equality of scalar charge. The t order agrees with source order i for p>5, and the current endpoint is at most one contact. After the first birth the normalized rational charge cannot vanish: for p≡1 mod4 the first positive term contributes at least (15/16)4=15/4, while the total possible negative weight is at most (1/2+1/5+1/6)16/15<1. For p≡3 mod4 the first negative term contributes magnitude at least (15/16)2=15/8, while the total possible positive weight is at most (1/14)16/15<1/10. All future signs bounded by the same geometric series; current coefficient never exceeds 1. Thus the sign of Q_p(J) is positive in the first family, negative in the second, once born, uniformly in future *rational* cofactor history. This is an algebraic sign of the common-mark charge, not a sign of [β_p]_p in an arbitrarily chosen residue representative.

For bounded cofactor K there are finitely many Q_p(J) (first K slots and marked endpoint, two family tables), with denominator dividing D_K=16*2^K*lcm(1,...,K), and |Q_p(J)|<6 by the same geometric series. When p>6D_K and p∤m, every nonzero rational charge remains nonzero mod p. In the growing shell p>ηX these conditions hold for sufficiently large X depending on η,k. Consequently:
\[
\boxed{
p>\eta X,\ X\le j<2X,\ p\mid 8i+l\text{ for some }0\le i\le J_j
\quad\Longrightarrow\quad v_p(\Omega_j)=-1
}
\]
for odd primes p and all sufficiently large X. Before birth the prime is absent. This proves **large-primary denominator persistence** for the literal chronology (not for arbitrary small primes or arbitrary finite X), without a prime-density assumption. For every actual contact in RC-07 in the large-prime regime, its prime coordinate truly persists in the raw phase through that shell after birth. Its normalized charge belongs to a finite rational alphabet on that shell, while the phase still rotates by the literal multiplier m B^j modulo its own prime. A finite alphabet of normalized charges does not imply mixing of those rotations, and treating prime coordinates as independent would lose the common clock and cross-primary carry.

**Hostile finite control.** At p=17, J=10 the three contacts give Q=493/160=17·29/160, a positive rational charge but zero reduction mod17. At p=19, J=10 the charge is -95/32=-5·19/32. The 380 finite marked-cut cases include eight such rational-nonzero / mod-p-zero events, and the separate raw chronology checks include five such actual contacts. Thus the height qualification in the persistence theorem is essential; the asymptotic shell regime cannot simply be replaced by all valuation-one primes. No zero example has been excluded from the receipt.

This also makes the sign question sharper than the raw pole position analogy: the weights (4,-2,-1,-1) enter the table through their exact cofactor transport, including l-dependent powers of 2 and parity, giving two different sign-dominant histories. Neither the table nor the Gamma pole lines alone prove the BBP identity or recover lane labels inside each family without the source marks. For a power p^a beyond the valuation-one large-prime regime the formula needs the higher primary lifts including all contacts; the full denominator/CRT receipt preserves them. For selected phase cancellation the open task is now to control products of these genuine rotating coordinates and their complementary low/deep-primary factors at the *same* ticks, not to prove that the large primes appear. This is a proof step on the source-side persistence obstruction, not normality.

### Provenance
CC #1062 remote head f7ed8039e46b109dbdfa9b894bfed86c03b40bec, tree abf025e9609995c43e66c18bd47ddb5f4b5d2748 (local 82dab0e5 same tree); CC-02/05/07/08/08B/09 read and unchanged. AR-01/03/06/08 and GI-03/04/10 are the exact force, primary conductor, chart, and origin sources; AP.Native is the target chronology; HA common-mark CRT and docs/CUCC.md distinguish transported reports. No imported source modified. Proofs use elementary finite differences, exact congruence, Abel summation and explicit period integrals. No borrowed theorem about prime distributions or analytic continuation of π digits. See validation and exact receipts for scope.
