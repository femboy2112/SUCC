# Affine realization, its lost translations and their recovery

Work in one fixed source and epoch. Let $R=\mathbb Z[1/6]$,
$U=\langle2,3\rangle\subset\mathbb Q_{>0}$, $G=R\rtimes U$ discrete and
$A=\mathbb R\times\mathbb Q_2\times\mathbb Q_3$ with the product topology.
Write $g=(b,u)$ for $x\mapsto ux+\Delta b$. **Products of maps act rightmost
first. Words and `then` run left to right in time.** Keep the source identity,
epoch, exact lift and ordered word until a particular observation explicitly
forgets them.

[Implementation](../../observational_succ/marked_affine.py) ·
[Exact tests](../../tests/test_marked_affine.py) ·
[CUCC contract](../CUCC.md) ·
[Native generation, cylinders and four-corner control](../../research/2026-12-11/principia_coniunctionis/COLLATZ.md)

## AX1. Two completions and the carry law

**PROVED LOCAL, recovered.** Start with the free category on one object and
symbols $a\ge1$. Inverting all arrows gives the free group on these symbols.
Indeed every assignment to automorphisms extends uniquely by reversing words,
inverting the letters and cancelling adjacent inverse pairs. A graph of
source-specific legal transitions has instead its free **groupoid** of
zigzags, with those same cancellations at matching endpoints. Preexisting
path equations, if imposed, also have to be imposed after inversion.

Send $a$ to $T_a(x)=(3x+1)/2^a$. The image of the free group is exactly $G$
([CNJ-05](../../research/2026-12-11/principia_coniunctionis/COLLATZ.md)).
Indeed $D=T_1T_2^{-1}$ doubles, $B=DT_1$ acts by $3x+1$, and
$DBD^{-1}B^{-1}$ adds one. Subtract one after $B$ to triple. Conjugating
translation by one by these dilations and their inverses gives translation by
$6^{-j}$ for all $j\ge0$, hence by every element of $R$. Conversely each
generator and inverse belongs to $G$. The affine image is universal among
group representations **respecting affine equalities of signed words**,
by factorization through the kernel. AX3 detects a nontrivial kernel.

Write $u=3^n/2^V$, $b=C/2^V$. Unique prime exponents determine the two signed
ranks, then $C\in R$ is unique. Composition gives

$$
(n,V,C)_{wv}=(n_w+n_v,V_w+V_v,3^{n_v} C_w+2^{V_w} C_v).
$$

Inversion sends these to $(-n,-V,-C/(3^n2^V))$. The normalized carry $b$
satisfies $b(gh)=b(g)+u_g b(h)$. More generally a crossed homomorphism with
this multiplier on the free group is specified by arbitrary values on
generators, since $c(g^{-1})=-u_g^{-1}c(g)$ makes inverse pairs cancel.
AX6 classifies which carry classes survive on the topological action.

The positive monoid embeds faithfully even before retaining the word
([#962 CR-03](../../research/2026-12-17/principia_reciprocitatis_convolutionalis/MANUSCRIPT.md)).
For $w=(a_1,\ldots,a_n)$ put $V_i=\sum_{j\le i}a_j$, $V_0=0$. Then
$C=\sum_{i=0}^{n-1}3^{n-1-i}2^{V_i}$. For $n>1$ subtract $3^{n-1}$.
The remainder is $2^{a_1}$ times the odd suffix carry. Read $a_1$ by
valuation, divide, and recurse. The last letter is the unused budget.
The empty word has $(0,0,0)$.

**Parity and Pascal.** In the [Oily-Macaroni shortened chart](../../research/2026-12-11/oily_macaroni_collatz_moonshot/om_core.py)
expand each $a$ to a one followed by $a-1$ zeros. A bit $d$ contributes
$(d,1,d)$, giving exactly its `P_word(bits, 3)`. At any cut of lengths $m,l$,
counts $i,j$ and carries $c,d$ compose to rank $i+j$ and carry
$3^j c+2^m d$. Push counting measure on pairs of tapes along this map,
adding multiplicities at equal outputs. Unique cutting proves the Pascal
convolution of [#1107](https://github.com/femboy2112/SUCC/blob/c8d6beca09e300656990b7253e279186f3dc34f3/research/2026-12-26/principia_convolutionis_pascalianae/pascal.py).
Forgetting carry yields Vandermonde's binomial convolution. This counts
tapes. A cut through a block can have an even endpoint, so it need not
give two accelerated arrows.

## AX2. Legal restriction, realization and full marked CUCC

**PROVED LOCAL, recovered with an alternative decoder.** The action groupoid
has objects $x\in A$ and arrows $(g,x):x\to gx$. Source, target, inverse,
units and $(h,gx)(g,x)=(hg,x)$ are continuous in $G\times A$.
It is étale, since each $g$ acts by a homeomorphism. Take a disjoint copy
for each discrete source and epoch. `Transport` represents its restriction
to the invariant dense rational chart using the existing
[finite-S Tate implementation](../../observational_succ/tate_lattice_descent.py).
`MarkedPath` retains raw letters. Evaluation commutes with concatenation and
takes marked converse to inverse. A path followed by its converse retains
two records even when the composite action is identity.

On positive odd diagonal integers retain forward letters only with
$a=v_2(3x+1)$. For a fixed positive word the necessary and sufficient cylinder
is $3^n x+C\equiv 2^V\pmod{2^{V+1}}$. Necessity is terminal oddness. At
every earlier cut $i<n$, reduce modulo $2^{V_i+1}$, expand by AX1 and use
oddness of the suffix carry to obtain
$3^i x+C_i\equiv2^{V_i}\pmod{2^{V_i+1}}$. This proves exact valuation at
each step and positivity follows by induction. See CNJ-06 and the
[classical parity-vector ancestry](../integration/main_xxxii/CLAIM_AUDIT.md).
The resulting category embeds by AX1, and is a strict non-full subcategory
of the ambient action groupoid. For instance $3\to5$ uses $T_1$ while its
inverse sends $5$ to $3$, and every nonempty legal path out of $5$ ends
at $1$. `replay` checks a permissible path. `matches` compares an explicit
record including all states. Authentication and admission of that record
remain external. Metadata alone cannot authenticate an event.

For the [CA-05 reports](https://github.com/femboy2112/SUCC/blob/d51c8f513f4f6af1f0089200123dc7ab972b5f82/research/2026-12-26/principia_cordarum_arithmeticarum/README.md)
let $P=2^V,H=3^n$. Every permissible input and output have forms

$$
x=2(Pq+U_0)+1,\qquad y=2(Hq+W)+1,
\qquad 0\le U_0<P,\quad 0\le W<H,\quad q\in\mathbb N_0 .
$$

To prove the common $q$, the representative $q=0$ lies below $2P$.
An odd state below $2M$ maps on letter $a$ to a positive odd number
strictly below $6M/2^a$, since its numerator is at most $6M-2$ when $M$
is integral. Start with $M=P$ and iterate with $M'=3M/2^a$ integral
throughout. Thus the final representative is below $2H$. Larger inputs
shift by $2Pq$ and the output shifts by $2Hq$.

Use $L=3V+2n,\ L'=5V+3n$. The arrows

$$
(x,w)\longrightarrow ((L,U_0,q),(L',W,q))
\longrightarrow (V,n,x)\longrightarrow (x,w)
$$

compose to identity on the permissible image, with the source and epoch
carried on both sides. Indeed $V=2L'-3L,\ n=5L-3L'$, then replay the
unique $n$ actual steps and reject if either report differs. This includes
the empty identity. The earlier [#1108 `Word.C`](https://github.com/femboy2112/SUCC/blob/651438874de5af551cd3b7093b4218c50f4515c7/research/2026-12-26/principia_pingpong_arithmetici/pingpong.py)
gives the independent direct check $C=P(2W+1)-H(2U_0+1)$. It simplifies
the CRT route **when both unwrapped addresses are supplied**. The inverse certifies membership in the
mathematical image. A smaller actual event set still needs its own common
record. Tests check wrong epochs, impossible target addresses and changes
of lift invisible in the quotient.

## AX3. Fibonacci substitution detects the lost relation

**PROVED LOCAL.** Recover the substitution $\sigma(a)=(2,1^{a-1})$ from
[CA-02](https://github.com/femboy2112/SUCC/blob/d51c8f513f4f6af1f0089200123dc7ab972b5f82/research/2026-12-26/principia_cordarum_arithmeticarum/README.md).
Splitting at twos recovers the original word. Its ranks change by
$(V,n)\mapsto(V+n,V)$, so the signed debt
$D_k=F_{k+1}n-F_kV$ satisfies $D_{k+1}(\sigma w)=-D_k(w)$ for
$F_1=F_2=1$. Iterating from $(1)$ gives $(2),(2,1),(2,1,2),\ldots$
by the consecutive block recursion of [#1121](https://github.com/femboy2112/SUCC/blob/5b57a7a86bb3c0b13624aa8d8516ddd5a7355159/research/2026-12-26/principia_renormalizationis_fibonaccianae/fibren.py).
For the [Gaussian–Eisenstein clocks](https://github.com/femboy2112/SUCC/blob/d9e0dfbd40cc15b55534b6999fdc33ddaa84b21b/research/2026-12-26/principia_gaussianae_transportationis/gaussiana.py)
$g=(1+i)^V$, $e=(1-\omega)^n$, $\omega=\exp(2\pi i/3)$, complex conjugation
gives $g\bar g=P,\ e\bar e=H$. The argument of $g\bar e$ is $\pi L/12$
modulo $2\pi$ by the single-factor arguments $\pi/4,-\pi/6$. The next
longitude is $L'$. Even unwrapped ranks agree for $(8,16)$ and $(16,8)$,
but their carries are $259$ and $65539$.

**REFUTED, descent of substitution to the signed affine group.** Extend
$\sigma$ to the free group by reversing substituted inverse blocks.
Let $\tau=[T_1,T_2]=T_1T_2T_1^{-1}T_2^{-1}$, translation by $1/4$.
Then $D\tau D^{-1}\tau^{-2}$ acts identically. Under substitution
$T_1\mapsto T_2,\ T_2\mapsto T_1T_2$, so $D$ acquires slope $2/3$
and $\tau$ becomes translation by $-1/4$. The relation becomes translation
by $-1/6+1/2=1/3$. Thus even the full signed affine action loses a relation
needed by the changed frame. A second obstruction is chronological,
since $T_1$ is legal at $3$ but $\sigma(1)$ is illegal there.

## AX4. The three-place carrier and its harmonic observations

**CLASSICAL, specialized.** The diagonal $\Delta R$ is discrete by intersecting
with $(-1,1)\times\mathbb Z_2\times\mathbb Z_3$. Subtract both finite
principal parts, then an integer to put the real point in $[0,1)$.
This gives a unique representative in
$[0,1)\times\mathbb Z_2\times\mathbb Z_3$ as any remaining diagonal
difference is an integer of magnitude below one. The closed cell surjects
onto a compact quotient. Thus in locally compact abelian groups

$$
0\longrightarrow R_{\rm disc}\xrightarrow{\Delta} A
\xrightarrow{\pi}\Sigma\longrightarrow0
$$

is exact with open quotient (a union of translates lifts each image of
an open set). The map $\pi$ coequalizes lattice addition and projection
in topological spaces by the quotient topology.

For $h\in R$ use Tate's sign convention and phases in turns,

$$
\theta_h(x)=h x_\infty-\{h x_2\}_2-\{h x_3\}_3\bmod1 .
$$

Principal parts are the finite negative-power digits. They are additive
modulo integers and locally constant modulo one. Applied to a diagonal
$R$ element, the residual is an integer as above. Hence
$[x]\mapsto(\theta_{6^{-j}}(x))_{j\ge0}$ is continuous into the circle
inverse limit with bonding maps multiplication by six. It is onto, since
a finite initial segment is realized by a real coordinate alone and the
image is compact. For injectivity choose a canonical representative of a
kernel point. Level zero forces real part zero. At level $j$ the two
principal parts have coprime power denominators and sum to an integer,
so both vanish. This forces the finite coordinates divisible by all
corresponding powers, hence zero. Compactness and Hausdorffness finish
the homeomorphism. A continuous circle character kills some level kernel,
since the kernels eventually lie in a neighborhood mapped into an arc
containing no nontrivial subgroup. It therefore factors through that
circle by compact quotient descent. The classical circle characters give
$\widehat\Sigma=\varinjlim(\mathbb Z,\times6)=R_{\rm disc}$.
This recovers the finite-place convention of
[Edge Carrier](../../research/2026-10-15/EDGE_CARRIER_RECONSTRUCTION_LAB.md),
[Tate](../../research/2026-10-15/OBSERVER_TATE_ATOMIC_RECONSTRUCTION.md)
and the native [global chart](../../observational_succ/adelic_solenoid_duality.py).
For $D$ prime to six and $h=r/s$ in reduced form, the diagonal point
$k/D$ has phase $rk(s^{-1}\bmod D)/D$ modulo one, since the difference
from $hk/D$ lies in $R$ and the displayed representative is integral at
both finite places. This is the torsion calibration of
[#1093](https://github.com/femboy2112/SUCC/blob/a23f38194bb3b695d630694637d7c8f43ee4ac70/research/2026-12-26/principia_solenoidis_adelici/solenoid.py).

The exact squares are

$$
\pi(gx)=u\pi(x),\qquad \theta_h(gx)=\theta_{uh}(x).
$$

The quotient kills **exactly** lattice translations among translations
of $A$. Arbitrary diagonal rationals need not vanish, as $1/5$ shows.
Every integer seed does vanish. A finite level $j$ even aliases
$(6^j,0,0)$ with zero, yet level $j+1$ separates them. The lifted action
is faithful by its real coordinate. Computationally retain the canonical
cell and the gauge $d(x)\in R$ removed in obtaining it, or just retain $x$.
The gauge displacement $d(gx)-u_g d(x)$ satisfies the same twisted law
by telescoping, and equals $b(g)$ on $\Delta R$. The cell convention is
Borel and discontinuous at its real cut. AX6 uses continuous cochains.

For product Haar the factors are
$(3^n2^{-V},2^V,3^{-n})$. This follows from the index of $p\mathbb Z_p$
in $\mathbb Z_p$, invariance under local units and real scaling.
For $T_a$ set $n=1,V=a$. They multiply to one, so their logarithms sum
to zero. Under pushforward a local probability density with finite
differential entropy gains precisely the local log factor by change of
variables with respect to the chosen Haar measure. The joint density
gains zero. The integer diagonal has measure zero and this calculation
does not apply to a point sampling law or prove orbit descent.

Pullback by $g^{-1}$ is consequently a unitary representation on
$L^2(A)$. It detects nonidentity by translating or dilating a sufficiently
small positive-measure box disjoint from its image. On $L^2(\Sigma)$
characters instead permute by $h\mapsto h/u$. Orthogonality and density
follow from Haar invariance and Stone–Weierstrass using the separating
coordinates above. For $u\ne1$ each nonzero frequency has an infinite
two-sided orbit, so an eigenfunction with nonzero coefficient there
would violate square summability. The only eigenfunctions are constants,
and the mean-zero representation is a sum of bilateral shifts. This
Haar statement permits the fixed class of all integer seeds.

## AX5. Rigidity of lifts

**PROVED LOCAL.** The extension in AX4 admits no continuous section.
The inverse limit of the circles is connected by the classical connected
inverse-limit theorem (compact connected stages and surjective bonds).
A continuous section would therefore have constant totally disconnected
coordinates, and bounded real coordinate by compactness. At sufficiently
high level its image under $\theta_{6^{-j}}$ would lie in a proper arc,
contradicting surjectivity of the level projection.

Suppose $F:A\to A$ is continuous, $\pi F=u\pi$ for $u\in U$, and for
every $t\in R$ there exists a **point-independent** $\lambda(t)\in R$
with $F(x+\Delta t)=F(x)+\Delta\lambda(t)$. Then $F(x)=ux+\Delta b$
for a unique $b\in R$. Indeed $\lambda$ is additive and
$h(x)=\Delta^{-1}(F(x)-ux)$ is continuous into discrete $R$, hence
independent of the real coordinate by connectedness. Thus
$h(x+\Delta6^j)=h(x)$ for large $j$ at any fixed $x$, since the finite
coordinates converge back to their starting point. Consequently
$6^j(\lambda(1)-u)=0$, so $\lambda(1)=u$. Additivity and torsion-freeness
give $\lambda(t)=ut$ on all of $R$. Then $h$ descends to the connected
quotient and is constant. Conversely every such affine map satisfies
both hypotheses. In particular these lifts form exactly the split group
$G$ over $U$, although the **additive space extension** AX4 has no section.

**Failure without the translation condition.** Add $\Delta1$ on
$x_2\in2\mathbb Z_2$, subtract it on $x_2\in1+2\mathbb Z_2$, and leave
the rest fixed. These clopen pieces give a continuous involution over the
identity of $\Sigma$. Its increments under $\Delta1$ at zero and one
are respectively $-1$ and $3$, ruling out any point-independent law.

## AX6. A universal continuous carry class

**PROVED LOCAL, in a specified coefficient category.** For every discrete
$R$-module $M$, give the trivial bundle on $A$ the action $m\mapsto u_gm$.
Continuous groupoid one-cocycles and coboundaries mean exactly

$$
c(gh,x)=c(g,hx)+u_gc(h,x),\qquad
\delta f(g,x)=f(gx)-u_gf(x)
$$

for continuous maps into $M$. Then naturally in $M$,

$$
M\simeq H^1_{\rm cont}(G\ltimes A,M),\qquad
\alpha\longmapsto[(g,x)\mapsto b(g)\alpha].
$$

In particular $b$ represents the universal class, since choosing $\alpha$
is precisely choosing an $R$-linear map $R\to M$. This is a statement
modulo continuous changes of origin with the specified coefficient action.

**Proof.** Denote translation by $t$ by $N_t$ and pure scaling by $D_u$.
Since $M$ is discrete, every continuous cochain is constant along the
real coordinate at fixed finite coordinates and arrow label. Work first on
$K=\mathbb Z_2\times\mathbb Z_3$. Compactness makes
$a(z)=c(N_1,z)$ factor through some finite $K/6^jK$, identified by CRT
with a single cycle of length $m=6^j$ under adding one. Its mean
$\alpha=m^{-1}\sum a$ exists in $M$ and is unchanged under refinement.
A coboundary has mean zero by telescoping after refining to a common
period with its continuous primitive on $K$. Thus the displayed
map is injective, with left inverse given by this mean.

Subtract $b(g)\alpha$ to obtain $c_0$. Its unit-step values on $K$ now
sum to zero. Integrate around the cycle, starting at zero, to obtain
$f_K(z+1)-f_K(z)=c_0(N_1,z)$. The cocycle law extends this to all integer
translations. Every $z$ in $\mathbb Q_2\times\mathbb Q_3$ has a translate
$z+t\in K$ by removal of principal parts. Put

$$
f(z)=f_K(z+t)-c_0(N_t,z).
$$

Any two choices differ by an integer, so the preceding identity and the
cocycle law give the same value. On each open translate of $K$ a fixed
$t$ works, proving continuity. Using $t-s$ at $z+s$ proves
$f(z+s)-f(z)=c_0(N_s,z)$ for every $s\in R$.

Now $c_1=c_0-\delta f$ vanishes on translations. By
$D_uN_t=N_{ut}D_u$, the value $c_1(D_u,z)$ is invariant under translation
by every $t$. These translations are dense on the finite coordinates,
since integers are dense on $K$ by CRT and its translates cover the space.
Continuity gives a constant $d(u)$. Commuting $D_2$ with $D_u$ gives
$d(2)+2d(u)=d(u)+ud(2)$, hence $d(u)=(u-1)d(2)$, the coboundary of the
constant $-d(2)$. This kills the remaining cocycle. All constructions of
the class and its inverse commute with module maps. ∎

**Arithmetic content and falsifiers.** For $M=R$, `odometer_split` computes
the mean and centered current $j_i=f_K(i+1)-\operatorname{mean} f_K$.
It satisfies $j_i-j_{i-1}=a_i-\alpha$. Every other feasible current adds
a constant $k$ and increases $2\sum j_i^2$ by $2mk^2$. This recovers the
[GA-08 Oily-Macaroni action](../../research/2026-12-13/principia_gandalf/OILY_MACARONI_ACTION.md)
on the exact discrepancy. Repeating a tape $q$ times for $q$ dividing a power of six repeats the centered
current, so the work per site is unchanged. Adding a constant to every
entry keeps that current fixed and changes the cohomology class. The
current alone therefore misses the universal invariant.

The generator $[b]$ remains nonzero on reduction into $R/mR$ for any
$m>1$ prime to six by the same proof. In contrast on the positive odd discrete source the
carry is already $\delta f$ for $f(x)=x$. On the whole ambient groupoid
with **topological $A$ coefficients**, $\Delta b$ is likewise the
coboundary of the identity map. The coefficient choice and source
restriction are essential. The next discriminating problem is to specify
a source-derived smaller family of admissible primitives with a quantitative
cost bound, then prove a lower bound on that cost for an exceptional orbit.
No such bound follows from this cohomology calculation.

## AX7. What a bounded primitive costs on the selected trajectory

**PROVED LOCAL.** Fix one actual positive odd trajectory, including its
exact letters $a_i$. On a finite window $0\le i<N$, write $u_i=3/2^{a_i}$,
$P_{j,k}=\prod_{j\le i<k}u_i$, $V=\sum_{i<N}a_i$. A primitive along the
time indices has $f_{i+1}=u_i f_i+2^{-a_i}$. Subtract the actual recursion
to obtain $x_N-f_N=P_{0,N}(x_0-f_0)$.

Suppose $f_0\in R$ differs from $x_0$. Let $D$ be the binary exponent in
the reduced denominator of $f_N$, and $E$ the ternary exponent in that
of $f_0$. Then

$$
2^V\le 2^D3^E |x_0-f_0|\le 2^D3^E(x_0+|f_0|).
$$

Indeed $v_2(x_0-f_0)=V+v_2(x_N-f_N)\ge V-D$. Removing the binary power
from $x_0-f_0$ leaves a nonzero odd integer divided by a divisor of $3^E$.
The test `primitive_cost` checks the two charged apertures. This bound
can be tight even on $x_0=1$, taking $f_0=2$, where $D=V=2N$.
Conversely the moving seed $2^{N+1}-1$ admits $N$ ones and $f_i=-1$,
paying in initial height.

Thus a fixed $R$-primitive of uniformly bounded binary depth must equal
the actual source throughout an infinite trajectory. A primitive with
both bounded real size and bounded binary depth exists exactly for an
eventually periodic trajectory, since bounded positive integers repeat.
This includes any hypothetical nontrivial cycle.

**Real-only boundary.** Suppose the trajectory escapes to infinity.
A bounded real primitive exists if and only if there are $c>0,\lambda>1$
such that $P_{j,k}\ge c\lambda^{k-j}$ for **every** $k\ge j\ge0$.
In that case it is unique. Indeed boundedness forces $P_{j,k}\to\infty$
for each fixed $j$ by the difference equation. Divide the recursion
by $P_{j,k}$ and pass to the limit to get

$$
f_j=-S_j/3,\qquad S_j=\sum_{i\ge j}P_{j,i}^{-1}.
$$

The summands arise from $2^{-a_i}/u_i=1/3$. Hence $1<S_j\le B$ uniformly.
Using $S_j=1+S_{j+1}/u_j$ gives
$P_{j,k}^{-1}=(S_j/S_k)\prod_{i=j}^{k-1}(1-1/S_i)
\le B(1-1/B)^{k-j}$. Conversely the exponential estimate bounds all
these sums by one geometric series, and $-S_j/3$ solves the recursion.

**An actual sublinear primitive.** On the same escaping ray, the states
are distinct and eventually exceed $2^{70}$. The uniform reciprocal bound
in [ASC-F1](FRONTIERS.md) therefore makes
$A_{j,\infty}=\prod_{i\ge j}(1+1/(3x_i))$ finite and tending to one as
$j\to\infty$. Set $g_j=x_j A_{j,\infty}$. The actual odd recursion gives
$g_{j+1}=u_jg_j$. Thus $f_j=x_j-g_j$ is a real primitive with
$f_j/x_j\to0$. It is the unique such primitive, since any difference
propagates by $u_j$ and so is a fixed scalar multiple of $g_j$.
In fact $P_{j,k}=g_k/g_j\to\infty$, and $f_k/P_{j,k}\to0$, so the
same telescoping argument gives $f_j=-S_j/3$ even without a uniform
bound on $S_j$. Relative decay and absolute boundedness are separate
obligations. The product uses the full future.

This places an explicit cost on changing the AX6 primitive, even for a
least exceptional seed. It leaves open whether arithmetic alone supplies
a bounded primitive, or excludes the uniformly expanding case. In
particular the real-only construction uses the entire future and confers
no right to observe it.

## Validation boundary

The starting main revision was `08c107e1c8d963841d947a23213c4764640798c1`.
Linked sister results are read at the specified commits. Proofs here
cover the statements above, leaving other claims in those packets at
their own review status. The executable uses exact rationals, finite
words and fully expanded integer ranks. Callers must budget for growth
in $2^V$, $3^n$ and substitution lengths. The tests use the existing
CUCC affine oracle, Oily parity polynomial, GANDALF current and Tate
pairing. Run `python -m unittest discover -s tests -p 'test_marked_affine.py'`.
This is a finite regression suite. [Core Lean](../../formal/AscensioAffine.lean)
checks the natural-number mark monoid laws, extension and uniqueness on
finite words, exact carry, odd-to-odd replay implication and commutation
with parity expansion. Run `lean formal/AscensioAffine.lean` with the pinned
4.14.0 toolchain. Signed inversion and the continuous results are paper
proofs.
