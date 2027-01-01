# Ascensio V · Paid Collatz returns and interval boundaries

This review joins the actual accelerated odd clocks in [TM-01–02](https://github.com/femboy2112/SUCC/blob/ea7e350bfc3a46442a9e0e5629bf54ff50b4c2cd/research/2026-12-31/principia_transportationis_mantissae/README.md) and [PC-01–04](https://github.com/femboy2112/SUCC/blob/04c51392ed3984362d8493528b6d0fc9f9dcc656/research/2026-12-31/principia_conductantiae_primitivae/README.md). The result applies to complete nonvacuum returns on positive odd integer histories. The final accelerated arrow must genuinely unlock an older paid clock. Each realizing origin below supplies its entire history.

## Sharp paid return scale

Write the return source as $X=2^H U-1$, where $H=v_2(X+1)\ge1$ and $U$ is positive odd. Put $g=v_2(3^H U-1)$. The actual word has $H-1$ letters equal to $1$, followed by $a=g+1$. The last source is $x=2\cdot3^{H-1}U-1$ at raw clock $k$, and the landing is $y=(3^H U-1)/2^g>1$. Set
$$
r=(X-1)/2,\qquad r'=(y-1)/2,\qquad \theta=2^{H+g}/3^H .
$$
The exact affine carry is
$$
2^{H+g}y=3^H X+3^H-2^H,\qquad
\theta r'-r=1-\theta/2-\tfrac13(2/3)^{H-1}.
$$

Let $\eta$ be the old selected sign, $\lambda=1$ for $\eta=+1$ and $2$ otherwise, and $d=v_3(x+\eta)\ge1$. A genuine live arrow has $k>d$, $a\ne\lambda$, $v_3(a-\lambda)=d$ and $v_3(y+\sigma)\ge d+2$, where $\sigma=+1$ for odd $a$ and $-1$ for even $a$. These conditions are necessary by PC-01. They also give the native unlocked-clock test on an authentic history with $y>1$. The old and new interval lengths are $d$ and $c'=\min(k+1,v_3(y+\sigma))$, by the denominator-capacity construction. The old interval is $[k-d,k)$, and the new one is $[k+1-c',k+1)$. The new interval contains $c'-d-1\ge1$ older clocks outside the old interval and the just-performed clock. [PD capacity](https://github.com/femboy2112/SUCC/blob/5817371397cb8ec82babe1f61e963d25243765b6/observational_succ/talisman_primitive_denominator.py) · [CR interval comparison](https://github.com/femboy2112/SUCC/blob/e3d05b12429d731294300ec27396daeb02a2529e/observational_succ/talisman_retrograde_compensation.py)

Since $\lambda\le2<3^d$, positivity of $a$ forces $a\ge\lambda+3^d\ge4$. The live arrow therefore ends its return. For $H=1$, this gives $g\ge3$. The equality $g=3$ forces $\eta=+1$ and $d=1$.

For $H\ge2$, we have $x\equiv-1\pmod3$, hence $\lambda=1$ and $d=v_3(g)\ge H-1$. Write $g=m3^d$. Here $\sigma=(-1)^g$. The binomial congruence
$$
1-(-2)^g\equiv 3g\pmod{3^{d+2}}
$$
follows by starting with $-2=1-3$, cubing $d$ times, then raising to the power $m$. Combine this with $y\equiv-\sigma\pmod{3^{d+2}}$ and $3^H U=2^g y+1$ to obtain
$$
U\equiv m3^{d+1-H}\pmod{3^{d+2-H}} .
$$
The return starts at raw clock $k-H+1\ge1$, so $X$ is a prior accelerated image and is prime to $3$. If $d=H-1$, the congruence $X\equiv 2^H m-1\pmod3$ forces $m\equiv(-1)^{H+1}\pmod3$. If $d>H-1$, the displayed formula gives $X\equiv-1\pmod3$.

These restrictions give the sharp lower bounds
$$
g_{\min}(H)=
\begin{cases}
3 & H=1,\\
3^{H-1} & H\ge3\ \text{odd},\\
2\cdot 3^{H-1} & H\ge2\ \text{even}.
\end{cases}
$$
To attain any $H\ge2$ bound, take its displayed $g$, set $y=2\cdot3^{H+1}-\sigma$ and $U=(2^g y+1)/3^H$. The congruence makes $U$ an odd positive integer prime to 3. It gives $X\equiv1\pmod3$. Prepend a positive odd predecessor of $X$ using one of the exact letters $2,4,6$. Their powers of 2 have distinct residues modulo 9, so two of the predecessors are also prime to 3. The subsequent live source has $k=H$, $d=H-1$ and $v_3(y+\sigma)=H+1$, so clock 0 really unlocks. In fact the same construction with $y=2\cdot3^{d+2}-\sigma$ realizes every $g$ satisfying the preceding congruence restrictions if one prepends $d-H+2$ predecessors. A positive odd target greater than 1 and prime to 3 has positive odd predecessors prime to 3. For the required parity pick $1,3,5$ or $2,4,6$. The three powers of 2 again have distinct residues modulo 9.

Consequently $\theta\ge16/3$, with equality precisely at $H=1,g=3$. The next possible scale is $32/3$, attained in the toll-47 witness below. At scale equality the source and landing necessarily have the form
$$
x=5+288n,\qquad y=1+54n,\qquad n\ge1.
$$
Indeed $a=4$ and $d=1$ imply $y\equiv1\pmod{27}$, and $y$ is odd. Conversely the exact paid word $(2,3,4)$ is realized by
$$
17+1024n \longrightarrow 13+768n \longrightarrow 5+288n \longrightarrow 1+54n .
$$
It unlocks older clock 0 at landing clock 3.

The signed affine identity and $\theta\ge16/3$ give the stronger integer statement
$$
3r-16r'\ge5+(2/3)^{H-1}>5,\qquad 16r'\le 3r-6 .
$$
At $H=1,g=3$ the difference is exactly 6. In every other case $\theta\ge32/3$ makes the affine identity strict at that bound. On the equality family $r=2+144n,\ r'=27n$, so the constant 6 is sharp and $r'/r$ tends to $3/16$. This optimality ranges over realized paid histories with changing origins.

## Paid interval ledger

Use raw landing clocks for consecutive conductance links. Use the actual paid raw word to locate each complete return. At a live landing $j$, the toll uses source $j-1$ and target $j$. The complete return ends at $j$, with a start determined by the preceding completed return in the same raw history. Preserve the raw and return products, all primitive rails and the signed delta in their original coordinates.

The native [conductance window](https://github.com/femboy2112/SUCC/blob/04c51392ed3984362d8493528b6d0fc9f9dcc656/observational_succ/talisman_primitive_conductance.py) reports complete links and the links crossing just one boundary of the closed raw interval $[s,t]$. It omits the case $i<s\le t<j$ for a known link $(i,j)$. A spanning link belongs in the boundary ledger while its gross, net and toll stay outside the complete-link product. The same rule applies when $s=t$. For each cut the paired ledger reports the inside-cut clocks and the full original link, including both primitive endpoints and the later incoming primitive. On each raw arrow $\theta_i=2^{a_i}/3$ gives
$$
\theta_i r_{i+1}-r_i=(4-2^{a_i})/6.
$$
Multiplying by $Q_i$ makes these drives telescope. A complete return carries the same weighted difference $Q_{\rm start}\,\mathrm{net}$. Between two live landings the return product is $Q_j/Q_i$. Nonaligned cut ends keep the exact raw product and the product of only the complete returns as distinct fields. Keep the initial interval before the first live landing, the terminal observed interval after the last one and the entire observed interval for an event-free prefix. Classify these against the stated trace horizon.

For origin 18207 the first two live landings are 7 and 15. They are $25925\to4861$ and $2597\to487$. The positive primitives give $u_7=5$, $v^-_{15}=433$ and $u_{15}=1$. Thus gross is $433/5$, net is $1/5$ and toll is $433$, exactly. The same paid link is complete in $[7,15]$, incoming in $[8,15]$, outgoing in $[7,14]$ and spanning in $[8,14]$. It also spans the degenerate cut $[10,10]$. Only the complete window includes its product.

## What a short gap can buy

Consider consecutive live landings at $i<j$, and set $q=j-i$. Write the selected rail at $i$ as $x_i+\sigma=2^p3^h u_i$ where $u_i$ is the first post-event primitive. At the later source $j-1$ the selected rail has divisor at least $6$. Raw growth gives $x_{r+1}+1\le(3/2)(x_r+1)$. It follows that the gross refill $G=v_j^-/u_i$ satisfies
$$
G\le \frac{(3/2)^{q-1}\,2^p3^h}{6}
\begin{cases}
1 & \sigma=+1,\\
28/27 & \sigma=-1 .
\end{cases}
$$
The second factor uses $x_i-1\ge2\cdot3^3=54$ on a nonvacuum live landing with $\sigma=-1$.

The binary depth is also limited by the same gap. On the plus rail, $x=-1+2^p c$ with odd $c$ and $p\ge2$ forces letter 1 and reduces the depth by 1. If $p>q$, all next $q$ letters have this form, contradicting the paid final letter at $j-1$. Thus $p\le q$. On the minus rail, $x=1+2^p c$ with odd $c$ and $p\ge3$ forces letter 2 and reduces the depth by 2. If $p>2q$, the next $q$ letters are all 2. Thus $p\le2q$. A gap bound and a cap on the actual uncapped ternary depth $h$ give a gross refill bound independent of the primitive size.

**Counterexample when the actual ternary depth is omitted.** For every integer $t\ge0$ set $D=3+64t$, $v=227$, $n=3^{D-3}v$. Start from the paid equality family at origin $17+1024n$. Its first live landing is $y=1+2\cdot3^D v$ at raw clock 3, with post primitive $v$, actual ternary depth $D$, and just one newly unlocked clock. Now $3^{64}\equiv1\pmod{256}$ and $7+9\cdot3^3\cdot227\equiv128\pmod{256}$, so the next two exact letters are $(1,7)$. Their intermediate source is $z=2+3^{D+1}v$, and their landing is
$$
y'=(7+9\cdot3^D v)/128.
$$
In fact $z+1=3(1+3^D v)$ has binary depth 1 and ternary depth 1, by the same mod-256 congruence. Also
$$
y'+1=\frac{9(15+3^D v)}{128}
$$
has ternary depth 3. The event at raw source 4 is paid, since $\eta=+1$, $a=7$, $v_3(a-1)=1$, old depth 1 is uncapped and the new depth is 3. The intervening letter 1 is homogeneous. The exact refill over this consecutive live link is
$$
G=\frac{1+3^D v}{2v}\longrightarrow\infty .
$$
The raw word $(2,3,4,1,7)$, two-clock gap, first post primitive and first paid-extra count are fixed. The uncapped depth $D$ varies across origins. This refutes an upper bound based only on those fixed observations and leaves the fixed-origin cumulative problem open.

## Replay controls and boundary

The original pair $195\to293\to55$ and $1041\to781\to293\to55$ shares its final arrow. The first has return start 195, apparent scale $32/9$, and a capped old clock. The second has return start 293 and is paid at scale $16/3$. The minimum primitive toll 47 uses the different origin $4017\to3013\to565\to53$, on whose last return $\theta=32/3$. Origins 27 and 871 reach 1 in 41 and 65 raw accelerated arrows, respectively, with no nonvacuum genuine live landing. The sharp higher-depth controls are $2009\to1507\to2261\to53$ with $(H,g)=(2,6)$, and $32969\to24727\to37091\to55637\to163$ with $(3,9)$. The replay also checks the even-depth rule at $(4,54)$.

The scale theorem controls only returns that end at an actual paid live event. The conductance product lower bound still requires a fixed-origin **upper** estimate for gross refill to contradict infinitely many live links. The event-free controls leave open how to bound uncompensated returns on a root-free live-free tail. The primitive toll and real contraction are coordinates of the same paid transition and cannot be multiplied as independent gains.

Run the replay from an integrated checkout containing both donor modules. Add `--require-native-spanning` to require the source window itself to report the spanning field.

~~~sh
PYTHONPATH=. python docs/integration/ascensio_v/collatz_intervals.py
~~~

Emit a complete ledger for the spanning cut and the separate event-free first-hit control.

~~~sh
PYTHONPATH=. python docs/integration/ascensio_v/collatz_intervals.py --cut 18207 15 8 14
PYTHONPATH=. python docs/integration/ascensio_v/collatz_intervals.py --cut 871 65 0 65
~~~
