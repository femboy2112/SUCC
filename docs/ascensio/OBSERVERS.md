# Joint observation, chronological Gamma and the price of a prime

Take the image of a **single marked source** first. A transformation of that source can be performed on a report precisely when it respects the fibers of the report. Applied to native Gamma this test produces an arithmetic constraint on the shape parameter (AO-4). Applied to Talisman it gives the first possible separating clock for a finite task (AO-5).

The [implementation](../../observational_succ/ascensio_observers.py) specializes the [observer atlas](../CATEGORICAL_OBSERVER_ATLAS.md) and [CUCC](../CUCC.md). The [tests](../../tests/test_ascensio_observers.py) are **TESTED MODEL** controls. The proofs below are on paper. No result assumes statistical cancellation, physical access or a normality oracle.

## AO-1. Joint quotients and the objective observer

**CLASSICAL / PROVED LOCAL.** Let $R$ consist of histories with source, preparation, epoch, basis, actions and receipts. Restrict to a common domain of lawful reads. For a partial menu whose availability is public, keep an explicit unavailable outcome. For interventions compare *policies on the same initial world*, keeping which policy was performed. A counterfactual table of possible responses does not constitute a receipt of simultaneous performance.

For each set of tests $I$, including tests of lawful continuations, write

$$
q_I(r)=(f_i(r))_{i\in I},\qquad C_I=q_I(R),\qquad
E_I=R\times_{C_I}R=\bigcap_{i\in I}\operatorname{Eq}(f_i).
$$

Here $\operatorname{Eq}(f)$ is the kernel pair. In sets, $q_I:R\twoheadrightarrow C_I$ coequalizes the two projections of $E_I$. Any function constant on these pairs descends uniquely by evaluating it on a representative. Thus for $I\subseteq J$ the projections $p_{JI}$ are surjective and $p_{JI}q_J=q_I$. All triangles commute by surjectivity. A source map $a:R\to R'$ induces a unique map $A:C_I\to C'_{I'}$ with

$$
A q_I=q'_{I'}a\quad\Longleftrightarrow\quad (a\times a)E_I\subseteq E'_{I'}.
$$

This is the naturality test used below. It respects identities and composition by the same uniqueness argument. In topology require quotient maps for the claimed descent of continuous functions, automatic for compact sources and Hausdorff image spaces.

The realized map $C_{I\cup J}\to C_I\times_{C_{I\cap J}}C_J$ is injective by coordinates. It is onto exactly when every compatible pair admits a common witness. Three bits with $z=x\oplus y$ have full pairwise images and only four of eight triples. Even the uniform laws on even and odd parity agree in every proper marginal. A fiber ledger keeps $q_I^{-1}(c)$, split disjointly over $p_{JI}^{-1}(c)$, so counts **add** within each coarse fiber. With a probability law, finite entropy gains add under refinement by the chain rule. Neither calculation multiplies marginal sizes.

For a directed exhaustive system of finite families the full image is dense in $\varprojlim C_I$. Any basic open cylinder meeting the limit can be matched on all its finitely many coordinates at one dominating stage. With compact $R$ and continuous maps to Hausdorff spaces the image is closed too. On $\mathbb N$ the tests modulo $2^k$ separate all points, yet the compatible point $(-1\bmod 2^k)_k$ is missing. For finite $R$ the partition stabilizes at a finite stage by choosing one witness per distinguishable pair. This is the distinction between attained observational volume and completion.

The objective quotient uses all available tests and continuations. On a deterministic instrument system, equality of all such responses implies equality of enabled menus, outputs and successor classes by prefixing each next test. Conversely any equivalence respecting these data implies equal finite responses by induction. This is the greatest such equivalence. It reconstructs the original worlds iff the family separates them. For arrows, restricted Yoneda tests $u,v:X\to Y$ by all precompositions from the probes. Faithfulness requires joint detection of every unequal parallel pair. The identity probe at $X$ suffices there. Fullness additionally requires every compatible natural family to be induced, as in ordinary Yoneda with all probes.

`JointFamily` keeps the marks until image formation, recovers `cucc.CouplingSheet` on pairs and sends nonempty, bounded static menus to the existing `BeliefGame` and `ObservationPathCategory`. The readouts have identity transitions in this specialization. General interventions use the original instruments. See [October causal descent](../../formal/EODCS_CausalDescent.lean), [future-safe forgetting](../../formal/FutureSafeForgetting.lean), [operational Yoneda](../../observational_succ/operational_yoneda_descent.py) and [the original attained nerve](../../research/2026-12-07/principia_talisman/YONEDA.md). Chronological converse, Pontryagin characters and joint-image formation have three different types.

## AO-2. Gamma acts on a marked history

**CLASSICAL / PROVED LOCAL.** Use the GC-01 signs. For $j\ge1$ write
$$
r_j=4/(8j-7)-2/(8j-4)-1/(8j-3)-1/(8j-2),\qquad U_0=0,\quad U_j=16U_{j-1}+r_j.
$$
The upper reference $V_j=U_j+r_{j+1}/15$ has $V_0=47/225$. Substitution gives $V_{j+1}=16V_j-g_j$ with $g_j=(r_{j+1}-r_{j+2})/15$. These four signed differences are kept separately. The upper reference at clock $j$ costs the next force. It cannot be booked as a read of the unaugmented prefix.

On a window $J,\ldots,J+N$, let $L_-$ be the zero-padded shift from past to present and $L_+$ its transpose. For a characteristic-zero field and fixed shift and scalar $\rho$, put

$$
G_s(\rho,L)=\sum_{k=0}^N c_s(k)\rho^kL^k,\qquad
c_s(k)=\binom{s+k-1}{k}.
$$

By multiplication of formal binomial series modulo $z^{N+1}$, $G_sG_t=G_{s+t}$, $G_0=I$, $G_s^{-1}=G_{-s}$. Equivalently the coefficient identity is polynomial in $s,t$ and holds on all positive integer pairs by counting weak compositions. This is an additive parameter representation. Its order is independent of source time. With $q=1/16$, the recurrence gives the exact diagram

$$
(V_J,-g_J,\ldots,-g_{J+N-1})
\xrightarrow{G_1(16,L_-)} X=(V_J,\ldots,V_{J+N})
\xleftarrow{G_1(q,L_+)}
(qg_J,\ldots,qg_{J+N-1},V_{J+N}).
$$

Changing the right anchor by $\delta$ changes the left state by $q^N\delta$. Dropping a winding fails too. Reverse order one sends the integer vector $(0,1)$ to $(q,1)$, visible modulo one. Lifted lanes, including signed carry, are recovered by inverse order on each lane. Summing lanes beforehand loses their decomposition.

For the category of marked vector histories and linear maps intertwining $\rho L$, every $G_s$ is a natural automorphism by polynomial evaluation. Prefix restriction intertwines the past shift, suffix restriction the future shift. A change of frame $B$ transports the operator to $BG_sB^{-1}$, including time-dependent gauges. Reversal after weighting entry $i$ by $q^{2i}$ conjugates $16L_-$ to $qL_+$. This basis change need not exchange the two authentic inputs. At stride $h$, the identity
$$
(1-z)^{-s}=(1-z^h)^{-s}(1+z+\cdots+z^{h-1})^s
$$
holds on the nilpotent shift. The last factor retains the omitted residue contributions. Even at order one an impulse in the middle of three entries contributes to the final entry after decimation.

On one-sided past histories the prefix inverse limit works entrywise. On a Banach space at a real or complex place, $\|\rho L\|<1$ gives absolute operator-norm convergence for every fixed complex shape by the coefficient ratio test or termination. Over $\mathbb Q_p$, for $s\in\mathbb Z_p$ all $c_s(k)$ are integral by continuity from nonnegative integers. The same strict contraction suffices by ultrametric completeness. Thus for shift norm one, 16 contracts at 2 and its reciprocal contracts over the reals. Neither contracts at odd primes. At the unit boundary order one on a constant future sequence already has terms that do not vanish. For the actual upper reference even real reverse contraction on bounded histories does not authorize erasing the boundary. Indeed
$$
16^{-N}V_{J+N}\longrightarrow 16^J\sum_{j\ge1}16^{-j}r_j>0.
$$
The forces are bounded and positive by the four-pole expression. This gives convergence and strict positivity without importing digits.

## AO-3. Historical admission and the missing binary fiber

**PROVED LOCAL.** Distinguish the raw historical conductor $M_n=\operatorname{lcm}_{1\le j\le n}\operatorname{den}(r_j)$ from the TL-01 source
$$
R_n=15U_n,\qquad D_n=\operatorname{lcm}_{1\le j\le n}\operatorname{den}(15r_j)=M_n/\gcd(M_n,15).
$$
Both start at modulus one. The equality follows prime by prime. Either conductor also equals the historical lcm of denominators of its states, since forcing and states express each other by integral triangular maps. The instantaneous denominator may be smaller.

For odd $q$, the earliest literal lane denominator divisible by $q$ occurs at
$$
\tau(q)=
\begin{cases}
(q+7)/8&q\equiv1\pmod 8,\\
(q+3)/8&q\equiv5\pmod 8,\\
(2q+2)/8&q\equiv3,7\pmod 8.
\end{cases}
$$
The permitted residues are $1,4,5,6$ modulo eight, so the first eligible multiple is $q$ or $2q$ as displayed. For an odd prime power $q=p^a$, only one denominator has depth $a$ there, since differences are at most five and $q=3,5$ are checked at tick one. Its coefficient is a unit at $p$. All earlier forces and the other lanes have strictly smaller depth. The two even-denominator lanes together have odd reduced denominator by combining them as $-(3j-1)/((2j-1)(4j-1))$. Consequently the first TL admission of $p^a$ is exactly

$$
b(p,a)=\tau\big(p^{a+v_p(15)}\big).
$$

| Prime | 3 | 5 | 7 | 11 | 13 | 17 | 19 | 23 | 29 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Raw first depth | 1 | 1 | 2 | 3 | 2 | 3 | 5 | 6 | 4 |
| TL first depth | 2 | 4 | 2 | 3 | 2 | 3 | 5 | 6 | 4 |

For example, RT-05 guarantees contacts at clocks 5 and 9 using the *first lane* for 11 and 13. Their actual first admissions are 3 and 2 using all lanes. Calling every guaranteed contact a first birth would change the source.

On the **full** TL additive solenoid $S=(\mathbb R\times\widehat{\mathbb Z})/\Delta\mathbb Z$ put $p_d([u,z])=(u-[z]_d)/d\pmod1$. The corresponding character is $\exp(2\pi i p_d)$. On odd-denominator rationals the lift $\iota(x)=[x,(x_2,0_{\rm odd})]$ is injective. A diagonal integer with all odd components zero must vanish. Its dyadic projection admits no other additive lift on this domain, since the difference maps into $\prod_{p\text{ odd}}\mathbb Z_p$ and every source rational is divisible by arbitrarily high powers of each odd prime. The code computes the compensating residue by CRT. For instance $p_{16}(\iota(1))=0$ while $p_{13}(\iota(1))=1/13$.

For candidate seed $X\in S$, set $X_n=16^nX+\iota(R_n)$. Subtracting the authenticated offset gives
$$
p_{16^n d}(X_n)-p_{16^n d}(\iota(R_n))=p_d(X).
$$
The native addresses $16^nD_n$ consequently test only odd denominators at common time. For any family, equality of character values means that the difference lies in the decreasing joint kernel $K_I$. A source subset $B$ is separated exactly when $(B-B)\cap K_I=\{0\}$ for nonempty $B$. In the native limit the kernel on $S$ is precisely the copy of $\mathbb Z_2$ with real and odd components zero. Indeed $p_1=0$ permits gauging the real component to zero, and all odd prime powers eventually occur. Adding a nondecreasing depth $k_n$ at two leaves $2^{\sup k_n}\mathbb Z_2$, interpreted as zero for unbounded depth. Lifting one exact circle reading to depth $k$ costs exactly $k$ extra binary labels in bits since every angle has $2^k$ roots. This count assumes ideal angles.

There are two other systems. For $m\mid m'$ coprime to six, reduction on residue rings gives an inverse limit, over all such moduli, of $\prod_{p\ge5}\mathbb Z_p$ by CRT. In the three-place $\Sigma_{2,3}$, the diagonal classes $[\Delta(a/m)]$ form the *direct* system of torsion under inclusion, with numerator multiplied by $m'/m$. Indeed $m[x]=0$ forces $mx=\Delta t$ for $t\in\mathbb Z[1/6]$, reducible modulo $m$. The order is prime to six since multiplication by two and three are automorphisms. Its union over the prime-to-six parts of $D_n$ is dense because the annihilator is $\bigcap_m m\mathbb Z[1/6]=0$ by duality. A prescribed residue in a finite bank corresponds to a torsion point only after choosing the modulus and coordinate map. These systems do not identify incompatible local fields, and the full TL lift must be distinguished from the diagonal three-place quotient that kills integer carries.

## AO-4. Exactly which Gamma orders survive historical admission?

**PROVED LOCAL, new synthesis.** Fix a prime $p$, nondecreasing finite depths $0\le e_0\le\cdots\le e_N$, and a lane $x\in\mathbb Z_p^{N+1}$. Report coordinate $i$ modulo $p^{e_i}$. This is a product of local tests on the full independent lane space. Integer masked operands realize every such finite residue vector. For the native schedule take $e_i=v_p(D_i)$ at an odd prime. No assumption that the upper reference $V_i$ is locally integral at those primes is licensed. A nonintegral lane requires its own denominator clearing and appropriate depth adjustment.

**Least precision.** For a locally integral matrix $A$, the unique least independent input depths that determine the output report are
$$
f_j=\max\big(\{0\}\cup\{e_i-v_p(A_{ij}):A_{ij}\ne0\}\big).
$$
Indeed the kernel of reporting at these depths is generated as a module by the coordinate vectors multiplied by $p^{f_j}$. Applying $A$ gives sufficiency, while testing each such vector forces every displayed inequality. If the source is smaller, the correct test is inclusion on its realized difference set as in AO-1. Independent precision can overcharge a correlated source.

**Shape theorem.** Let $\rho\in\mathbb Z_p^\times$. All future orders $s\in\mathbb Z_p$ act by automorphisms of this quotient since later inputs are at least as precise as earlier outputs, including for $-s$. Past orders act on the quotient **exactly** for
$$
s\in p^B\mathbb Z_p,\qquad
B=\max\big(\{0\}\cup\{e_i-e_j+v_p(i-j):j<i,\ e_i>e_j\}\big).
$$
Thus integral shapes form the subgroup $p^B\mathbb Z$. This is a condition for carrying out the action using the available reports. All orders still act on the uncut lift.

*Proof.* Constant depths and $s=0$ are immediate. Write $t=v_p(s)$. At lag $k\ge1$,
$$
c_s(k)=\frac{s}{k}\prod_{a=1}^{k-1}(1+s/a).
$$
If $p^t\le N$, the coefficient at lag $p^t$ is a unit, since all inner factors are units congruent to one. Some interval of that length crosses a strict increase in depths. The corresponding column fails the least-precision test. In this case $B\ge t+1$ by the same interval. Otherwise $p^t>N$, and all inner factors are units for every lag through $N$. The valuation becomes exactly $t-v_p(k)$, giving the formula on substitution. It is unchanged for $-s$, so the induced maps are invertible. ∎

For TL through tick three at $p=3$ the depths are $(0,0,1,1)$. Order 3 has coefficient $10\rho^3$ at lag three, exposing a missing digit of the first operand. Order 9 descends. Order one requires uniform input precision $e_N$ on every row. For every fixed odd prime, unbounded growth of $e_N$ excludes **every nonzero fixed integral past shape** on the full tower by taking $j=0,i=N$. The future shape and the lifted history survive. This is stronger than failure of one direction at a single birth. It also identifies the precise obstruction to transporting a frame conjugacy to these finite reports. A reversal does not in general preserve the depth filtration.

### Joint banks on lawful Collatz histories with hidden words

**PROVED LOCAL.** Restrict to length-$N$ state tapes $x_0,\ldots,x_N$ generated by the exact accelerated map from **all positive odd integer seeds**. The audit journal keeps the word and seed. The public input at each time consists only of residues for a finite bank of primes $p\ge5$, with depths nondecreasing in time at each prime. For each prime ask for specified output residues of a matrix integral at that prime. The matrices can differ between primes. Their outputs need not themselves be lawful state tapes.

**The independent-column inequalities are necessary and sufficient even on this correlated source.** Sufficiency holds by the full-product calculation. For necessity, fix a failed output row $i$ at a prime $p$ and choose its earliest failing column $j$. Write $d=e_j$ for its input depth, $b_i$ for the required output depth. Thus $d+v_p(A_{ij})<b_i$. Choose a common modulus $m$ including all input and output precisions, coprime to six.

Use all exponents one in both words except that the second word takes exponent two on leaving $j$ if $j<N$. Prescribe states at $j$ modulo the full $p$-part of $m$ by
$$
z=-1/3+p^d,\qquad z'=2z+1/3.
$$
Their difference has exact valuation $d$, and $(3z+1)/2=(3z'+1)/4$. For each other prime power in $m$ set both residues to $-1/3$ so the next residues both vanish. Solve backwards modulo $m$ using the previous common exponents, which multiplies differences by the unit $2/3$ at each step. Each word has its own genuine odd seed cylinder modulo $2^{V+1}$ by [AX2](AFFINE.md). CRT intersects it with the prescribed seed residue modulo $m$ in a class containing positive integers. Forward replay therefore realizes the desired comparison.

The input reports agree everywhere. At $p$ every earlier difference has valuation $d\ge e_k$ for $k<j$. Each term from such a column is invisible at output precision $b_i$ by minimality of $j$. Later differences vanish to all requested depths. The $j$th term alone survives in row $i$. This proves necessity. The proof also covers $j=0,N$ by omitting the absent side.

For example, at 5 use depths $(0,1,2)$ and at 7 depth one throughout. The paths
$$
575\to863\to1295,\qquad2395\to3593\to2695
$$
have identical reports modulo $7,35,175$ respectively. The readout $25x_0+x_1$ differs modulo 25. Its first failing column is 1.

**Sharp joint consequence.** For prime-to-six TL banks with $e_i(p)=v_p(D_i)$ and $\rho$ a unit throughout, past integral shapes giving well-defined output reports are precisely multiples of $\prod_p p^{B_p}$ with $B_p$ computed above. At 7 through TL tick 8, $(j,i)=(1,8)$ gives $B_7=3$. The executable constructs two legal tapes with identical input reports on **every** admitted prime-to-six port. Their order-49 outputs separate at 7. Order 343 restores agreement at 7. If instead the exact word is public, differences along one word equal the seed difference times a unit at every bank prime. The deepest reported residue then fixes all state residues through that depth, so every locally integral matrix descends to output depths no greater than the corresponding deepest inputs.

**Additional control for nonmonotone schedules.** At a single prime $p\ge5$ with $v_p(2^{p-1}-1)=1$, even a single coordinate can be isolated to arbitrary precision, independently of earlier depths. At depth $d=0$ take $t=2$, otherwise take $t=\operatorname{ord}_p(2)\,p^{d-1}$. Then $Q=2^t$ satisfies $v_p(Q-1)=d$ by binomial expansion at each raising to the $p$th power. Prescribe $z=(Q-1)/(3(2-Q))$ and $2z$ at $j$, a valid pair since $2-Q$ is a unit. Incoming exponents 2 and 1 agree on the predecessor, and outgoing exponents 1 and $1+t$ agree on the successor since $6z+1=Q(3z+1)$. The same cylinder argument proves this stronger isolation. This auxiliary construction can require exponentially many binary positions in $d$. The joint first-failure argument needs no order-lifting assumption.

### Ternary reports can reveal a hidden prime digit

**PROVED LOCAL.** Add ternary input depths $d_0,\ldots,d_N$ nondecreasing with $d_{j+1}\le d_j+1$. This includes the complete TL schedule, since a new prime power has its own unique first depth at a strictly later tick than the previous one. Other primes still have nondecreasing depths. For this result require each output depth at a given prime to be at most its final input depth. The tests are of the lifted integer states. The word is hidden.

Put $L(0)=1$ and $L(d)=2\cdot3^{d-1}$ for $d>0$. This is the order of 2 modulo $3^d$ since the order modulo 3 is two, $4-1=3$ and cubing adds one to the valuation of the difference from one. For each $p\ge5$ with input depths $e_j$, replace the column depths in the matrix test by
$$
f_N=e_N,\qquad f_j=\max\{e_j,\min(e_N,v_p(2^{L(d_{j+1})}-1))\}\quad (j<N).
$$
At 3 keep $f_j=d_j$. With these replacements the inequalities $f_j+v_p(A_{ij})\ge b_i$ are again **necessary and sufficient** for descent at all bank primes.

*Proof of sufficiency.* If two tapes agree in the ternary reports at $j,j+1$, then the numerators $3x_j+1$ agree modulo $3^{d_{j+1}}$ and are units there. Equality of the next states to that depth forces the outgoing exponents to agree modulo $L(d_{j+1})$. These periods are nested. At $p$ every later exponent pair therefore gives equal powers of two modulo the extra depth in the formula. Propagate the final congruence backwards by $x_j=(2^{a}x_{j+1}-1)/3$ using this extra depth. This proves the effective precision bound, and the matrix test suffices.

*Necessity away from 3.* Apply the earliest failing column argument with $f$ in place of $e$. If $j<N$, write $l=L(d_{j+1})$ and $g=v_p(2^l-1)$. Failure requires $f_j<e_N$, hence $g\le f_j$. Change the outgoing exponents from 1 to $1+l$ and use
$$
z=-1/3+p^{f_j-g},\qquad z'=-1/3+2^l p^{f_j-g}.
$$
The difference has valuation $f_j$ and the next residues coincide. Set the other prime-to-six coordinates to the same neutral $-1/3$ at $j$ as before. Impose identical seed residues modulo $3^{d_N}$ by CRT alongside the two binary cylinders and the prime-to-six congruences. The exponent change preserves the ternary report at $j+1$. Every subsequent step gains one ternary digit of agreement, enough by hypothesis. At $j=N$ no failure is possible.

*Necessity at 3.* Choose instead the **latest** failing column $j$ in a row. For $j>0$ take identical seed residues modulo $3^{d_N+1}$ and change the incoming exponent from 1 to $1+L(d_j)$. The common incoming numerator is a ternary unit, so the difference at $j$ has exact depth $d_j$, also when $d_j=0$. Other exponents are one. At $j=0$ use two seed residues differing by $3^{d_0}$ with identical words. Subsequent differences gain one digit per step, so inputs agree and later columns are harmless by choice of $j$. Earlier columns agree to full accuracy. At every other prime set both predecessor residues to $-1/3$ if $j>0$, or choose equal seed residues there if $j=0$. CRT again gives positive odd seeds. ∎

**REFUTED, closure of the lawful report orders under addition.** Take the actual full odd TL bank through $N=325$, $\rho=16$, $p=2593$. This prime first appears at depth one at the final tick. Ternary depth five appears at tick 92 and depth six at 547. The orders of 2 modulo $243,p$ are respectively 162 and 81 (check $2^{81}=1$ and $2^{27}\ne1$ modulo $p$). Thus $x_{324}\bmod p$ is recoverable from the ternary pair and $x_{325}\bmod p$. In fact the effective depth at $p$ is one from index 91 onward.

Take $a=(D_N/p)N!$ and $s=a(-a^{-1}\bmod p)$, using the positive residue in parentheses. This is defined since $p>N$ occurs only once in $D_N$. For every $1\le k\le N$, $c_s(k)$ is divisible by $D_N/p$ since $k!$ divides $N!$. Thus the other primes see the identity. At $p$, $s\equiv-1$, and all these factorials are units. The only requested nontrivial output there is $x_N-16x_{N-1}\bmod p$, which descends by the preceding recovery.

But $(p-1)s\equiv1\pmod p$. Every coefficient in its final row at $p$ is a unit, including the initial one at depth zero. The matrix criterion supplies a legal counterpair by changing the first exponent from 1 to 2. Their initial states differ by a unit at $p$, the suffix agrees there, and every other requested input agrees. Thus a positive multiple of an admissible order fails. A transform on lawful inputs outputs **reports of a transformed tape**. The transformed tape can leave the lawful state space, so there is no right to iterate this map as an endomorphism of lawful reports. The additive Gamma action on full lifts remains intact.

**Costs and boundary.** The witness seed for a word of total valuation $V$ can be chosen below $2^{V+1}$ times the combined odd CRT modulus, with an extra ternary digit for the latest-column construction. The changed exponent can cost $2\cdot3^{d-1}$ extra positions. The example uses a large shape $s< D_N N!$. Its test evaluates the relevant coefficients modulo $p$ and uses exact denominator divisibility elsewhere. All these comparisons vary the seed. They do not certify two observed histories or one fixed exceptional source. The TL schedule prices integer comparison masks without identifying Collatz time with BBP time. The next test is to impose a seed-height budget before computing the realized difference set.

## AO-5. Common affine history and effective prime admission

**PROVED LOCAL.** At a replayed TL row and an admitted odd $d\mid D_n$, a supplied integer intervention $x$ gives
$$
p_d(\iota(R_n+x))-p_d(\iota(R_n))=x/d\pmod1.
$$
Each comparison needs the two turns or a cached reference plus an additional turn. The finite interface records the operand in the audit key and omits it from the reports. The replay costs $n$ source transitions with growing integers. Historical admission does not pay for the intervention, authentication or precision. For an exact real turn on this grid an arc of error radius strictly below $1/(2d)$ suffices for unique nearest-grid decoding.

A bank with lcm $m$ sees a signed interval $[-H,H]\cap\mathbb Z$ faithfully iff $m>2H$ for integral $H\ge0$, by differences and the collision $-H,-H+m$ otherwise. For a rational lane clear a common denominator first and retain it. For the word $(a_1,\ldots,a_n)$ at fixed total $V$, the carry is $\sum_{j=1}^n3^{n-j}2^{a_1+\cdots+a_{j-1}}$, bounded above by $2^V(3^n-1)/2$. This supplies one conservative bound. Keep the ordered word, ranks, seed, signed corrections and epoch as in [the lifted action](AFFINE.md). A faithful reduction on a bounded payload set is not a faithful representation of the unrestricted infinite group.

For a finite menu of odd primes $P$ and two distinct supplied operands, the earliest available separation is
$$
t(x,y)=\min_{p\in P} b(p,1+v_p(x-y)).
$$
Each smaller depth divides the difference, and the first greater depth detects it. On a finite table the earliest epoch for descent of a target is the maximum of these times over pairs with unequal targets, taking zero on the empty set. Equal operands with unequal targets leave an infinite obstruction. For choosing a subbank, the separating sets of all unequal-target pairs must each be hit. This derives the required distinctions from the quotient. Ties, instrument costs and a preference for a numerically next prime need extra policy data. A bank containing just 7 or just 13 distinguishes 0 and 1 at the same TL epoch two.

**A source-timed counterexample and repair.** RT-08's two words $(8,128)$, $(128,8)$ have identical lengths, valuations and phase labels. Their carries are $3+2^8,3+2^{128}$. The difference is divisible by $D_3=51051=3\cdot7\cdot11\cdot13\cdot17$. At tick four $D_4=5\cdot29 D_3$, and 29 alone among these new primes separates them, by reduction of $2^{120}-1$. On the menu $5,7,11,13,17,19,23$ the first separator is 19 at tick five. With only 11 and 13 it is $11^2$ at tick 16. These statements concern the availability of masks for supplied carries. The words need not be legal at the same seed.

### Why 8580 and what changes after 13

For $m>1$ prime to six the two authentic affine turns have multipliers $3/2,3/4$ and offsets $1/2,1/4$. Their commutator is translation by $\pm1/4$, generating all translations modulo $m$. The multiplier quotient contains 2 by division and hence 3, and conversely both multipliers lie in $H_m=\langle2,3\rangle$. Thus the generated common-word group is $(\mathbb Z/m)\rtimes H_m$. Write $u=\operatorname{ord}_m(2)$, $v=\min\{j\ge1:3^j\in\langle2\rangle\}$. Its exact order is $muv$ by the subgroup index formula.

At 11 choose $i^2=-1,\ \omega=5+8i$ in the quadratic extension. At 13 choose $i=8,\ \omega=3$ in the base field. In both cases $\omega^2+\omega+1=0$. The order-12 clocks $z=-i\omega$ are $8+6i$ and 2. Their square roots $\eta=3+i$ and $\sqrt2$ respectively have order 24, verified by squaring and checking $z^6=-1,z^4\ne1$. Frobenius takes $z$ to its inverse at 11 and fixes it at 13. On the signed phase $\eta^{-(3V+2n)}$ retain the extra sign since $\eta^{11}=-\eta^{-1}$ and $\eta^{13}=-\eta$. The product of these exponent actions on the abstract 24-clock is conjugation. These equations do not identify the affine lines across characteristics.

Modulo 143, 2 has local orders 10 and 12, and $3=2^{28}$. Hence the joint slope subgroup has order 60 and consists of exponent pairs of equal parity. The full group has order **8580**, half the independent product. The induced permutation of translation characters has orbit sizes $1,10,12,60,60$. Both mixed sectors have trivial stabilizer in the slope subgroup and are distinguished by the product of the local quadratic signs. More generally a primitive translation character has orbit $uv$, since only the identity slope fixes a unit frequency. In any finite-dimensional complex representation containing that weight, conjugation permutes its weight spaces and forces dimension at least $uv$, plus one if a translation-invariant vector is required.

| Common modulus | $u$ | $v$ | Group order |
|---|---:|---:|---:|
| 143 | 60 | 1 | 8,580 |
| 143 × 17 | 120 | 8 | 2,333,760 |
| 143 × 17 × 19 | 360 | 8 | 133,024,320 |
| 143 × 17 × 19 × 23 | 3960 | 8 | 33,655,152,960 |
| 5 × 7 × 143 × 17 × 19 × 23 | 3960 | 24 | 3,533,791,060,800 |

These finite calculations use repeated multiplication by 2 until the first repeat, then by 3 until first membership. The tests independently enumerate affine actions through 143. The extension past 13 already invalidates a single generator 2 at 17. Conductor admission, phase clocks and full common-history affine actions impose different conditions.

## Provenance and replay

- [TL-01–04, original PRINCIPIA TALISMANIS](../../research/2026-12-09/principia_talismanis/README.md), #821, `bf9ab2675a7b0e3288a117328b7de50430cb2634`, supplies the all-place lift and blind-fiber theorem. [Integer engine](../../observational_succ/integer_bbp_carrier.py) supplies the independent raw prefix.
- GC-01, [GAMMAE COMPUTATIONALIS](https://github.com/femboy2112/SUCC/tree/ef86a16cd33af2ef38854164ae42fe9308bcd4ed/research/2026-12-25/principia_gammae_computationalis), credits PG-03, PB-15 and DLG-01–03. Its `computational.py` and the VA/VS upper source fix the signs and endpoints. The TL forcing and GC difference force are different lanes.
- SA-01–02, [SOLENOIDIS ADELICI](https://github.com/femboy2112/SUCC/tree/a23f38194bb3b695d630694637d7c8f43ee4ac70/research/2026-12-26/principia_solenoidis_adelici), #1093 with follow-ups, supplies the raw prime clock and torsion embedding. [CONVOLUTIONIS CAUSALIS](https://github.com/femboy2112/SUCC/tree/c7137336d14a8ef9a7771c200b96dd7299d59a6a/research/2026-12-26/principia_convolutionis_causalis) supplies the exact paired mask.
- RT-01–05 and RT-08, [RECIPROCITATIS TALISMANIS](https://github.com/femboy2112/SUCC/tree/9379c0683f50ddc54f5e7363f2545269dae5dad8/research/2026-12-26/principia_reciprocitatis_talismanis), supply the field conventions, 8580 calculation, signed ports and hostile pair. AO-4 and the first-separation calculations above are derived here. No priority beyond these pinned comparisons is claimed.

Run `python -m unittest discover -s tests -p 'test_ascensio_observers.py'` from the root. This focused suite checks arithmetic and diagrams on finite inputs. The unresolved questions concern selected histories, authenticated access and growing-window estimates, including the original-zero distribution problem.
