# Selected charged interactions and the original thermal observable

## 0. Object, conventions, and inheritance

Let $b=16$, $e(x)=\exp(2\pi i x)$, and retain the literal source

$$
R_0=0,\qquad R_n=bR_{n-1}+g(n),\qquad
g(n)=\frac{60}{8n-7}-\frac{30}{8n-4}
     -\frac{15}{8n-3}-\frac{15}{8n-2}.
$$

Write $\alpha_n=R_n/b^n$ and
$\beta=\sum_{n\ge1}b^{-n}g(n)=15\pi/16$. For every integer $B\ge1$,
set $N=2B+1$, write $R_N=a/q$ in lowest terms, and take

$$
Q=3^{v_3(q)}5^{v_5(q)},\quad E=q/Q,\quad
c=[aE^{-1}]_Q,\quad u=[aQ^{-1}]_E,\quad
z=(a-cE-uQ)/q.
$$

The denominators $q,Q,E$ are odd; use residue zero for modulus one.
The inherited exact terminal decomposition and complementary word are

$$
R_N=z+\frac cQ+\frac uE,\qquad
w=[z+cQ^{-1}]_{b^B},\qquad
P_t=\frac{[cb^{-t}]_Q}{Q},\qquad
x_t=\frac{[w]_{b^t}}{b^t}\quad(1\le t\le B).
$$

They satisfy $P_t+x_t\equiv(z+c/Q)/b^t\pmod1$. Let
$A_h(t)=e(hP_t)$. The actual completed Weyl shell is

$$
W_B(h)=\frac1B\sum_{n=B+1}^{2B}e(hb^n\beta).
$$

All asymptotic conclusions below quantify over **all integer shells B**.
Finite dyadic tests alone do not supply that quantifier.

The primary aperture bound, the PO-07/08 threshold-gate theorem, and the
CX-03/04/06 harmonic and thermal constructions are inherited. This packet
audits and uses them without changing their authority. The first Noether
action and selected-boundary warning already appear in the October NWR
packet; CAUSALIS supplies the source rechart; CP supplies the all-order
boundary-charge distinction. The present extensions are identified below.

## NO-01. Complete odd-prime histories do not bound a finite binary word

**Status: paper proof in the enlarged rational carrier; exact controls.**

For any requested word $w^*\bmod b^B$, put

$$
k=[w^*-w]_{b^B},\qquad s_B=k/b^N.
$$

Run the same forcing with initial seed $s_B$. Then
$R'_n=R_n+b^n s_B$ and $\alpha'_n=\alpha_n+s_B$.
Both differences are integral at every odd prime. Thus every odd-prime
fractional charge, its order, and its complete chronological current history
agree with the original, at every clock. At the terminal,
$R'_N=R_N+k$, so $q,Q,E,c,u$ are unchanged, $z'=z+k$, and $w'=w^*$.
Also $0\le s_B<b^{-B-1}$.

In particular the word $w^*=[cQ^{-1}]_{b^B}$ gives

$$
\{P_t+x'_t\}=\frac{c}{Qb^t},\qquad
\left|\frac1B\sum_{t=1}^B A_h(t)e(hx'_t)-1\right|
\le \frac{2\pi|h|}{15B}.
$$

The identity follows by multiplying the congruence for $w^*$ by $Q$,
and the estimate by summing $b^{-t}$.

**Quantifier boundary.** These are shell-dependent ambient controls, outside
the selected native zero boundary. For each fixed choice of $B,k$, the
fractional orbits rejoin exactly at every $n\ge N$, because $b^ns_B$ is
then integral. This theorem does not construct an asymptotically nonnormal
fixed rational seed, or refute normality of the actual source. It rules out
a uniform finite-shell complexity/cancellation estimate based only on the
odd-prime transcript. The binary initial boundary must enter such an estimate.

## NO-02. The two post-birth coefficient families reproduce opposite BBP limits

**Status: paper identity for rational coefficients and their real completion.**

PO-02 gives depth-one charges by reducing rational pulse coefficients
$s_{m,r}$ modulo primes $p>\max(M,7)$, with $r=p\bmod8$.
The families $r=1,5$ agree pulsewise, as do $r=3,7$.
For a complete block $M=8K$, their sums are exactly

$$
S_+(8K)=\frac{15}{16}\sum_{j=0}^{K-1}16^{-j}
\left(\frac4{8j+1}-\frac2{8j+4}
      -\frac1{8j+5}-\frac1{8j+6}\right)=\alpha_K,
$$

$$
S_-(8K)=\frac{15}{32}\sum_{j=0}^{K-1}16^{-j}
\left(-\frac8{8j+2}-\frac4{8j+3}
      -\frac4{8j+4}+\frac1{8j+7}\right).
$$

Here the two formal real limiting kernels are

$$
f_+(t)=\frac{15(4-2t^3-t^4-t^5)}{16-t^8},\qquad
f_-(t)=\frac{15(-8t-4t^2-4t^3+t^6)}{2(16-t^8)}.
$$

Termwise integration of the absolutely convergent geometric series gives
$S_\pm(8K)=\int_0^1[1-(t^8/16)^K]f_\pm(t)\,dt$.
Direct rational identities give

$$
f_++f_-=\frac{d}{dt}
\left[\frac{15}{4}\log\frac{2-t^2}{t^2-2t+2}\right],\qquad
f_+-f_-=\frac{15}{2((t-1)^2+1)}.
$$

The logarithm has equal zero endpoint values. Integrating the difference
gives $15\pi/8$. Consequently

$$
S_+(\infty)=15\pi/16,\qquad S_-(\infty)=-15\pi/16.
$$

The neutral combination is a boundary derivative; the signed difference
retains the BBP constant. At finite $K$ the neutral sum is strictly
positive: writing the logarithmic expression as $\Lambda(t)>0$ for
$0<t<1$, integration by parts gives

$$
S_+(8K)+S_-(8K)
=\frac{8K}{16^K}\int_0^1t^{8K-1}\Lambda(t)\,dt>0.
$$

Safe tails are

$$
0<15\pi/16-S_+(8K)
\le \frac{15\,16^{-K}}{(8K+1)(8K+2)},\qquad
0<S_-(8K)+15\pi/16
\le \frac{15\,16^{-K}}{2(8K+2)}.
$$

There is also a direct **native finite congruence**. For $p>8K$, the
complete-block pulse cutoff is exactly $n=Kp$. Set
$C_K=S_+(8K)+S_-(8K)$. Then

$$
[p\alpha_{Kp}]_p=[\alpha_K]_p
\quad(p\equiv1,5\bmod8),\qquad
[p\alpha_{Kp}+\alpha_K]_p=[C_K]_p
\quad(p\equiv3,7\bmod8).
$$

All reductions are of $p$-integral rationals. This relates a distant
source-selected charge to a shorter authentic prefix, with a known rational
defect. In the first block $C_1=1/28$, not zero.

This is **not cancellation of charges at different primes**. At every finite
cutoff the modular formula requires $p>8K$; a fixed prime cannot satisfy
that condition while $K$ tends to infinity. Real smallness does not imply
modular smallness. The result identifies shared deterministic source
structure and an exact real boundary identity, not a stochastic reservoir or
a new physical symmetry. The signed source must remain when it is used in
the selected diagram calculation.

### NO-02A. A unit-sensitive prime witness repairs the boundary blind spot

Fix $K\ge1$ and a prime $p>8K$. Let $\alpha_n(s)=\alpha_n+s$
for a $p$-integral seed $s$, and put
$\eta_p=(-1)^{(p-1)/2}$. This sign is distinct from the Legendre sign
$(2/p)$ used in the individual pulse formula. Define

$$
\mathfrak D_{p,K}(s)=
\left[p\alpha_{Kp}(s)-\eta_p\alpha_K(s)
-\frac{1-\eta_p}{2}C_K\right]_p.
$$

The native congruence gives zero for $s=0$; adding $s$ changes its
argument by $(p-\eta_p)s$. Therefore

$$
\boxed{\mathfrak D_{p,K}(s)=-\eta_p[s]_p.}
$$

The late fractional-charge label $[p\alpha_{Kp}(s)]_p$ remains seed-blind.
The new datum is the **short-prefix residue in $\mathbb Z_p/p\mathbb Z_p$**.
That integral residue was discarded by the fractional-charge quotient
$\mathbb Q_p/\mathbb Z_p$. It is an additional observable, not something
recovered from the charge-only transcript.

For the NO-01 family $s=k/16^N$, $0\le k<16^B$, this witness gives
$k\equiv-\eta_p16^N\mathfrak D_{p,K}(s)\pmod p$.
A finite bank of distinct admissible primes with product $M$ recovers
every word in that range if and only if $M\ge16^B$: CRT gives sufficiency,
and $k=0,M$ collide if $M<16^B$.
Thus $\log_2M\ge4B$ is the exact capacity threshold for full recovery in
this specified bank. It is not an interaction-gate bound or a universal
minimum cost for testing one prescribed seed. It supplies a concrete
boundary discriminator to accompany the source-selected diagram estimates.

## NO-03. Both Noether theorems with the source and boundary retained

**Status: explicit identity on a declared real lifted variational family.**

Consider

$$
\mathcal S[R,p;A]=\sum_{n=1}^Np_n(R_n-bR_{n-1}-A_n),\qquad A_n=g(n).
$$

The inherited global family symmetry $\delta R_n=b^n\epsilon$ leaves the
action invariant for fixed $A$. Variation in $R_n$ gives
$p_n-bp_{n+1}=0$, hence the first-theorem charge
$b^np_n$ is conserved. It is an adjoint multiplier charge, distinct from
the arithmetic torsion charge $\operatorname{pr}_p(\alpha_n)$.
It moves $R_0$; the selected condition $R_0=0$ breaks this family symmetry.

For the second theorem set $(D_bR)_n=R_n-bR_{n-1}$.
The arbitrary-node variation

$$
\delta R=\epsilon,\qquad \delta A=D_b\epsilon,\qquad\delta p=0
$$

leaves the residual and action invariant off shell. Since
$E_R=D_b^Tp$, $E_A=-p$, the full identity is

$$
\boxed{E_R+D_b^TE_A\equiv0.}
$$

In the interior this is
$E_{R,n}+E_{A,n}-bE_{A,n+1}=0$; the endpoints are
$E_{R,0}-bE_{A,1}=0$ and $E_{R,N}+E_{A,N}=0$.
These follow by multiplying out $D_b^T$, without an equation of motion.
Fixing the source forces $\epsilon_n=b^n\epsilon_0$, and fixing the
initial boundary forces $\epsilon_0=0$.

The source variation is a covariant variation of a background, not an
additional physical equation. Varying $A$ dynamically without adding
a source action would instead give $p=0$. A physical field completion
therefore needs additional specified dynamics.

Noether's two original variational theorems and the finite-difference
extension of Hydon and Mansfield are the classical methods here; the
finite identities above are proved directly. Full derivation and primary
references: [NOETHER_NOTES](noether/NOETHER_NOTES.md).

## NO-04. Exact Feynman-style rules retain the external charge

**Status: finite character algebra and actual carry identities.**

For a finite conductor $K_0$, source integers $j_n$, initial residue $s$,
and insertions $\ell_t$, impose
$y_n=by_{n-1}+j_n\bmod K_0$. Resolving each constraint with normalized
finite Fourier characters gives the exact contraction

$$
\sum_{y_1,\ldots,y_N}
\prod_{n=1}^N{\bf1}_{y_n-by_{n-1}=j_n}
e_{K_0}\!\left(\sum_{t=0}^N\ell_ty_t\right)
=e_{K_0}\!\left(s\mathcal Q+\sum_{n=1}^Nj_n\mathcal P_n\right),
$$

$$
\mathcal P_n=\sum_{t=n}^Nb^{t-n}\ell_t,\qquad
\mathcal Q=\sum_{t=0}^Nb^t\ell_t.
$$

Direct substitution of the uniquely driven history is a second proof.
The internal line charges obey
$\mathcal P_n=\ell_n+b\mathcal P_{n+1}$.
The boundary charge $\mathcal Q$ remains. Replacing a fixed $s$ with a
uniform average imposes $\mathcal Q=0\bmod K_0$, a different observable.

For the literal digit sum, the constraint tensor is

$$
T(a,f,c_-;z,c_+)={\bf1}_{a+f+c_-=z+bc_+}.
$$

It obeys the continuous phase intertwiner
$e^{i\theta(z+bc_+)}T=T e^{i\theta(a+f+c_-)}$.
For independent local $\theta_t$,

$$
\sum_{t=1}^L\theta_t(a_t+f_t-z_t)
=-\theta_1c_0+b\theta_Lc_L
 +\sum_{t=1}^{L-1}(b\theta_t-\theta_{t+1})c_t.
$$

The outgoing carry has charge weight $b$. Its internal phases telescope
only under $\theta_{t+1}=b\theta_t$, or with covariant edge terms retained.
The constraint tensor is not a unitary after input records are discarded.
These rules organize the actual arithmetic support; they do not choose the
signed weights of the source histories.

## NO-05. The literal complementary phase has summably weak delayed interactions

**Status: uniform paper bound, valid for every actual word and every control.**

Write $w=\sum_{j=1}^B d_jb^{j-1}$, $0\le d_j<b$, and pad $d_j=0$
for $j\le0$. Exactly,

$$
x_t=(d_t+x_{t-1})/b
    =\sum_{r=0}^{t-1}d_{t-r}/b^{r+1}.
$$

Define $x_t^{(L)}=\sum_{r=0}^{L-1}d_{t-r}/b^{r+1}$. Then

$$
|x_t-x_t^{(L)}|\le b^{-L},\qquad
|e(hx_t)-e(hx_t^{(L)})|\le2\pi|h|b^{-L}.
$$

Define the charged vertices

$$
\gamma_{r,h}(\nu)=\frac1{16}\sum_{d=0}^{15}
e\!\left(\frac{hd}{16^{r+1}}-\frac{\nu d}{16}\right).
$$

Finite Fourier inversion gives

$$
e(hx_t^{(L)})=\sum_{\boldsymbol\nu\in(\mathbb Z/16)^L}
\left(\prod_{r=0}^{L-1}\gamma_{r,h}(\nu_r)\right)
e\!\left(\frac1{16}\sum_{r=0}^{L-1}\nu_r d_{t-r}\right).
$$

There is an exact newest-digit selection rule
$\gamma_{0,h}(\nu)={\bf1}_{\nu=h\bmod16}$.
For $r\ge1$, normalized Parseval and Cauchy--Schwarz give

$$
\|\gamma_{r,h}-\delta_0\|_1
\le4\left(\frac1{16}\sum_d
|e(hd/16^{r+1})-1|^2\right)^{1/2}
\le120\pi|h|16^{-r-1}.
$$

Thus the total absolute coefficient mass is at most
$\exp(\pi|h|/2)$, uniformly in $L$.
An alternative subset expansion of
$e(hd_t/16)\prod_{r\ge1}(1+V_r(t))$, with
$V_r=e(hd_{t-r}/16^{r+1})-1$, has total norm at most
$\exp(2\pi|h|/16)$, because
$\sum_{r\ge1}\|V_r\|_\infty\le2\pi|h|/16$.

This is an actual-source interaction expansion with a controlled tail.
It bounds phase-readout memory and diagram weights; it does not bound the
computational cost of generating the digits, their statistical dependence,
or the row/column threshold-gate complexity in PO-08.

Let

$$
D_{B,h,L}=\frac1B\sum_{t=1}^BA_h(t)e(hx_t^{(L)}).
$$

It is exactly the weighted sum of the mixed charged moments

$$
M_{B,h,L}(\boldsymbol\nu)
=\frac1B\sum_t A_h(t)
e\!\left(\frac1{16}\sum_r\nu_rd_{t-r}\right)
$$

with coefficients $\prod_r\gamma_{r,h}(\nu_r)$.
For $16\nmid h$, every contributing diagram has a charged newest vertex.
The bare-primary cancellation estimate, which controls a neutral digit
insertion, does not control these charged insertions.

## NO-06. A finite charged projection controls the selected amplitude

**Status: exact projection/defect identities; decay is OPEN.**

On the length-$L$ words define the complex source-weighted measure

$$
\mu(v)=B^{-1}\sum_{t:(d_t,\ldots,d_{t-L+1})=v}A_h(t).
$$

Its total variation is at most one. Let $T_a$ push forward under addition
of $a\bmod16$ to the newest digit only. The charged projection is

$$
\Pi_h\mu=\frac1{16}\sum_{a=0}^{15}e(-ha/16)T_a\mu.
$$

Writing a word as $(d,\mathbf u)$, set

$$
S_h(\mathbf u)=\sum_{d=0}^{15}e(hd/16)\mu(d,\mathbf u),\qquad
\mathcal K_{B,h,L}=\sum_{\mathbf u}|S_h(\mathbf u)|.
$$

Direct substitution proves
$(\Pi_h\mu)(d,\mathbf u)=16^{-1}e(-hd/16)S_h(\mathbf u)$.
Consequently

$$
\|\Pi_h\mu\|_{\rm TV}=\mathcal K_{B,h,L}\le1,\qquad
|D_{B,h,L}|\le\mathcal K_{B,h,L}.
$$

The last inequality retains the newest charged primary correlation in each
older-digit cell, then uses the triangle inequality only between those cells.
Refining the older word shows $\mathcal K_{B,h,L}$ is nondecreasing in $L$;
thus fixed $L$ before $B\to\infty$ matters.

For $16\nmid h$, take $a_h=8/\gcd(h,16)$. Then $e(ha_h/16)=-1$.
The truncated phase function $\Psi(v)=e(h\sum_rv_r/16^{r+1})$ obeys
$\Psi(T_{a_h}v)=-\Psi(v)$, including digit wrap. Hence the exact Ward
defect formula and bound are

$$
D_{B,h,L}=\frac12\int\Psi\,d(\mu-T_{a_h}\mu),\qquad
|D_{B,h,L}|\le\frac12\|\mu-T_{a_h}\mu\|_{\rm TV}.
$$

This supplies a source-specific defect with no small denominator. The
defect is not zero merely because the bookkeeping has a gauge covariance.
Artificially averaging the newest digit annihilates charged diagrams even
for the near-lock in NO-01, so it is a calibrated false pass.

Let $T_N=b^N\beta-R_N$. The source has
$0<T_N\le15/[(8N+1)(8N+2)]$. From the terminal identity,

$$
|W_B(h)-D_{B,h,L}|\le
2\pi|h|\left[
16^{-L}+\frac{(u/E+T_N)(1-16^{-B})}{15B}\right].
\tag{NW}
$$

To verify the tail, factor
$4-2t^3-t^4-t^5=(1-t)(4+4t+4t^2+2t^3+t^4)\le15(1-t)$,
integrate the source, and sum its geometric tail. To verify (NW), reverse
the shell index by $t=N-n$, use
$b^{N-t}\beta\equiv P_t+x_t+(u/E+T_N)b^{-t}\pmod1$, and apply the
Lipschitz bound for $e(hx)$.

**Bounded witness.** If $|W_B(h)|\ge\eta$ and the displayed error is at
most $\eta/2$, then
$|D_{B,h,L}|\ge\eta/2$ and $\mathcal K_{B,h,L}\ge\eta/2$.
For fixed $h,\eta$, a fixed $L=O(\log(|h|/\eta))$ suffices at large $B$.
For $16\nmid h$, the Ward defect norm is then at least $\eta$.
Persistent bias therefore requires a surviving finite charged correlation;
it does not require unbounded temporal memory.

A sufficient open lemma is
$\mathcal K_{B,h,L}\to0$ for every fixed $L$ and $16\nmid h$,
on the literal zero seed. First let $B$ tend to infinity and then $L$.
Harmonics $h=16^s h_0$ follow by a finite shift of the completed shell,
with cost at most $2s/B$. This would imply all Weyl cancellations.
It is stronger than necessary: different cell/diagram amplitudes can cancel.
The exact signed $D$, with (NW), remains the weaker target.

## NO-07. A finite two-sided certificate for the raw thermal negativity

**Status: proved bound in the inherited CX-06 prepared family; no decay asserted.**

Fix $k\ge1$ and $q_0\in(0,1)$, and put $x=\sqrt{q_0}$.
The original thermal quantity is

$$
\mathcal N_B^{(k)}=\sum_{d\ge1}x^d|C_B^{(k)}(d)|,\qquad
C_B^{(k)}(d)=B^{-1}\sum_{n=B+1}^{2B}e(d\Delta^kR_n).
$$

CX-03 gives
$$
|C_B^{(k)}(d)-W_B(15^kd)|\le2\pi d\,\epsilon_{B,k},\qquad
\epsilon_{B,k}=(15/8)(k+1)!B^{-k-2}.
$$

This also follows by finite differencing the positive integral for $T_n$.
For integers $D,L\ge1$, define

$$
\nu_{B,L}=16^{-L}+\frac{1+15/[(8N+1)(8N+2)]}{15B},
$$
$$
\mathcal A_{B,k,L,D}=\sum_{d=1}^Dx^d|D_{B,15^kd,L}|,\quad
\mathcal E_{B,k,L,D}
=2\pi\left(\sum_{d=1}^Ddx^d\right)
       [\epsilon_{B,k}+15^k\nu_{B,L}].
$$

The triangle and reverse-triangle inequalities give

$$
\boxed{
\max(0,\mathcal A-\mathcal E)
\le\mathcal N_B^{(k)}
\le\mathcal A+\mathcal E+\frac{x^{D+1}}{1-x}.
}
\tag{THERMAL}
$$

Every $\mathcal A$ term is the finite signed diagram sum of NO-05 on the
actual source. There is no new bath, independent carry average, or seed
average. The thermal weight is $x^d$, not $x^{15^kd}$.
For the upper bound one may replace each $|D_{B,15^kd,L}|$ by its
$\mathcal K$ bound. For $16\mid d$, the first charged digit occurs at
index $v_{16}(d)$; choosing $L>\lfloor\log_{16}D\rfloor$ displays it
for every retained frequency. The inequality itself holds at every $L$.

This is a direct quantitative bridge to the **raw** thermal negativity.
To infer its vanishing one still must bound the selected $\mathcal A$:
choose $D$ for the geometric tail, choose $L$ for those finitely many
frequencies, then let all integer $B$ grow. The inherited equivalence
between raw negativity decay and base-16 normality remains conditional on
that unpaid arithmetic estimate.

## NO-08. Which complexity claim survives?

**Status: paper countermodels and retained conditional theorem.**

Separate charge conservation alone permits arbitrarily large entanglement.
For $M$-level registers the unitary
$U|a,c\rangle=e(ac/M)|a,c\rangle$ commutes with every local diagonal charge
rotation. On uniform product input it produces
$M^{-1}\sum_{a,c}e(ac/M)|a,c\rangle$, whose reduced density is $I/M$
by character orthogonality. Its entanglement is $\log M$.
This is a countermodel to a symmetry-only complexity bound, not a model
assertion about the selected BBP dynamics.

The PO-08 bound remains valid in its specified threshold-gate grammar:
with inherited $\delta_B\ll_h B^{-1/9}\log(2B)^{2/9}$, a representation
using $L_B=o(\log B/\log\log B)$ gates and vanishing approximation error
would force cancellation. Its actual-source representation premise remains
OPEN. The digit-memory theorem does not supply that premise: one newest
digit can encode a highly complicated function of the clock.

At the finite balanced $B=512$, $23\times22$ cut, the actual and locked
phase matrices have nuclear effective ranks approximately 16.157 and
16.352 and entropies 2.609 and 2.624 nats, but signed returns approximately
0.02965 and 0.99997. These are floating diagnostics, not an asymptotic
disproof of PO-08. The prescribed asymptotic row width has only one row at
these small shells, so these data do not test its asymptotic rate.

The resulting research target is specific: derive a bound on the literal
source's finite charged projection, or on its weaker signed contraction,
using the authenticated binary boundary and the post-birth source currents.
Noether identities organize and constrain that calculation. They do not
supply its missing cancellation by themselves.
