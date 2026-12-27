# Collatz at one authenticated integer

**Current continuation.** See the [selected-source estimates](ascensio/FRONTIERS.md) and [open obligations](ascensio/LEDGER.md). The earlier results below keep their stated hypotheses.

**Main XXX · Universal termination OPEN.** The exact arithmetic can enumerate every address and can emit a terminating representative in every finite binary and ternary residue class. The missing quantifier is about **the same positive integer**. This page reconciles the manuscripts and gives two further obstructions to a proposed induction. It makes no claim of priority.

The sections from "What a certificate must prove" through "Next discriminating checks" are the Main XXIX reconciliation and are kept as written. The closing section, [Main XXX: the returning carrier](#main-xxx-the-returning-carrier), adds the integrated ROTATIONIS, GANDALF, NEGATIVORUM, MODULATIONIS, QUADRATURAE and UNITATIS Collatz results and the new REDITUS XC track. It reads every donor result through the [Main XXX claim audit](integration/main_xxx/CLAIM_AUDIT.md). Rational periodic-word counts are never integer-cycle counts on this page.

[Source and claim ledger](CLAIM_LEDGER.md) · [PR and revision index](integration/main_xxix/PR_DISPOSITIONS.tsv) · [Main XXX dossier](integration/main_xxx/README.md) · [Main XXX claim audit](integration/main_xxx/CLAIM_AUDIT.md) · [Prior parity interface](../research/2026-12-09/principia_machinae/COLLATZ_APERTURE.md) · [Earlier dual radix construction](../research/2026-11-20/dual_radix_collatz_seam/THEOREMS.md)

## What a certificate must prove

Use the ordinary step $x/2$ for even $x$ and $3x+1$ for odd $x$. The shortened clock $T$ includes one halving in an odd step. On positive odd inputs the accelerated clock is

$$
a(x)=v_2(3x+1),\qquad C(x)=(3x+1)/2^{a(x)}.
$$

One $C$ step costs $a(x)$ ticks of $T$. Write $\tau(x)$ for the first $C$ time at 1, allowing infinity. The reference is $1\to4\to2\to1$ on the ordinary clock, $1\to2\to1$ on $T$, and $C(1)=1$ with gap 2. Here $C$ denotes an arithmetic map. CUCC denotes the compatible recorded views.

**PROVED LOCAL · reduction.** [COMPLETIONIS #905, CP-05](../research/2026-12-12/principia_completionis/README.md) uses the order six of 2 modulo 9. For $3\nmid n$ choose $1\le k\le6$ with $2^kn\equiv1\pmod9$. Then $m=(2^kn-1)/3$ is a positive odd multiple of three. One ordinary odd step followed by $k$ legal halvings reaches $n$, including when $n$ is even. Thus proving every positive multiple of three converges suffices. The path points **from** a multiple to $n$. A unit modulo 3 cannot enter a multiple of three by forward iteration.

**A smaller sufficient set.** It suffices to certify every member of $L=\{12j+3:j\ge0\}$. [FOLIORUM #903, FO-01–04](../research/2026-12-12/principia_foliorum/README.md) gives a direct compiler. Put $G(x)=4x+1$. For odd $x$, $3G(x)+1=4(3x+1)$ gives $C(G(x))=C(x)$. Moreover

$$
v_3(G^r(x)-G^s(x))=v_3(r-s)\quad(r\ne s).
$$

Indeed $3x+1$ is a ternary unit and cubing raises $v_3(4^d-1)$ by one. Hence a unique $0\le r<9$ gives $G^r(x)\equiv5\pmod9$. Then $z=(2G^r(x)-1)/3\in L$ and $C^2(z)=C(x)$. Even inputs first reduce to their odd parts. This is a common-future proof of sufficiency. The general progression theorem is classical in [Monks, Theorem 1.1](https://monks.scranton.edu/content/pubs/SufficiencyRev4.pdf).

For chronological positive gaps $a_1,\dots,a_m$, set $K_0=0$, $K_i=\sum_{j=1}^i a_j$ and $B_m=\sum_{i=0}^{m-1}3^{m-1-i}2^{K_i}$. The **open** lane obligation is exactly

$$
\forall j\ge0\quad\exists m\ge1,\ a_1=1,\ a_i\ge1\quad
2^{K_m}-B_m=3^{m+1}(4j+1).
$$

Composition gives $2^{K_m}y=3^m x+B_m$. For odd positive terminal $y$, divisibility of $2^{K_m}y-B_m$ by $3^m$ suffices for branch legality. Reduce modulo 3 to remove the last step, whose inverse $(2^{a_m}y-1)/3$ is then positive and odd, and iterate. Set $y=1$ for the displayed target. The word may contain trailing gap-2 loops. Trim these for first-hit counts. [DIAGONALIS #900, DG-91–96](../research/2026-12-12/principia_diagonalis/TERNARY_LEAF_GRAMMAR.md) gives the equivalent primitive leaf grammar. Over a unit endpoint $y$, leaf gaps have one class modulo six. Raising a gap by six appends a radix-64 digit $q\mapsto64q+7$ to the leaf quotient $q=x/3$. The two unit predecessor types keep a live branch. Completeness holds on the terminating basin. Bounded depth fails even for most large leaves by DG-95.

## Two tests for any proposed induction on the lane

[DG-101–104](../research/2026-12-12/principia_diagonalis/WAVEFRONT_FELLOWSHIP.md) seeks a smaller $z\in L$ with $C^s(z)=C(n)$. Its example $n=1731$, $z=1215$, $s=7$ works and extends to an arithmetic progression. The finite compiler reaches 1,736 of 177,147 residue classes at its stated depth. There are two different reasons to broaden this search.

### Record first-hit times rule out the one-step target

**PROVED LOCAL · Main XXIX deduction from DE-03 and DG-101.** Call a terminating $n\in L$ a record if its first-hit time exceeds those of every smaller *terminating* member of $L$. There are infinitely many records of unbounded depth, regardless of the fate of other inputs.

For every even $K\ge2$ put $e=3^{K-1}$, $q=(2^e+1)/3^K$, $n=2^Kq-1$. Then $q$ is odd and $q\equiv1\pmod3$. Start at $K=1$ with quotient 1. Cubing $u=2^e$ multiplies the quotient by $(u^2-u+1)/3\equiv1\pmod3$ since $u\equiv-1\pmod3$. Even $K$ gives $n\in L$. The first $K-1$ gaps are 1 by $v_2(n+1)=K$. Their endpoint is $2\cdot3^{K-1}q-1$ with next numerator $2^{e+1}$. Thus $\tau(n)=K$. Taking records in increasing order proves the assertion, without assuming these particular seeds are records.

Now suppose $C^s(z)=C^r(n)>1$ for a record $n$, $z\in L$, $z<n$. The common tail terminates, so $z$ terminates and

$$
\tau(z)=\tau(n)+s-r,\qquad s<r.
$$

In particular $r=1$ cannot work, even allowing all inverse words. The only shorter choice $s=0$ would require $z=C(n)>n$. Every lane member $n=12j+3$ has $C(n)=18j+5>1$. Thus DG-101 alone plus finitely many base cases **must miss infinitely many terminating members**. Productive alternatives include a longer forward prefix with $s<r$ or a direct terminal certificate of unbounded depth.

### The ternary valuation sets a lower bound on how far a join can reach

**PROVED LOCAL · Main XXIX deduction from the literal affine branches.** Suppose $3\mid n$, $n$ is positive odd, $h=v_3(n)$, and its first $r\ge1$ accelerated gaps are all 1. For *any* positive odd $z<n$,

$$
C^s(z)=C^r(n)\quad\Longrightarrow\quad s>r+h.
$$

**Proof.** Every step satisfies $C(x)+1\le(3/2)(x+1)$ with equality for gap 1. This excludes $s\le r$. Set $t=s-r>0$ and $u=C^t(z)$, a ternary unit. Evaluate the last $r$ marked branches from $u$ as an affine map $ax+b$, where $a=3^r/2^K$ and $K$ is their gap sum. The all-1 word would imply $u=n$ by injectivity, impossible. Applying those affine maps to zero gives $b<(3/2)^r-1$, since at least one branch has a larger denominator. The shared endpoint therefore forces

$$
u=\rho n+d,\qquad \rho=2^{K-r},\qquad 0<d<\rho.
$$

For the upper bound, each formal branch $f_k(x)=(3x+1)/2^k$ satisfies $f_k(x)+1\ge (3/2^k)(x+1)$. Composition yields $u+1\le\rho(n+1)$. The lower bound follows from the strict bound on $b$. Here $d$ is an integer.

Suppose $t\le h$. Walk backwards along the actual $t$ steps from $z$ to $u$. For each inverse gap $k$ replace $(\rho,d)$ by $(2^k\rho/3,(2^k d-1)/3)$. After $i\le t$ steps the product of the new $\rho$ with $n$ is integral because $3^i\mid n$. The new $d$ is integral by subtraction from the actual intermediate state. Starting from $d\ge1$, it remains positive and strictly below the new $\rho$. At $z$ this forces $\rho>1$, hence $z>n$, a contradiction. The zero used to evaluate $b$ is a formal affine input only. No Collatz edge at zero has entered the proof.

**Sharp additive constant · PROVED LOCAL.** The same hypotheses force
$$
s\ge r+h+5,
\qquad\text{and if }h\ge3,\quad s\ge r+h+6.
$$
Write $(\rho_0,d_0)=(\rho,d)$ at $u$. In the two length-$r$ paths ending at the same value, cancel their common trailing gap-1 steps by injectivity. At the last differing step the common output $y$ satisfies $2y\equiv2^k y\equiv1\pmod3$. Thus the other gap $k>1$ is odd, so $K-r\ge2$ and $\rho_0\ge4$.

Since $t>h$, run the inverse updates above through $i=h$, obtaining $C^{t-i}(z)=\rho_i n+d_i$. Each $d_i$ is a positive odd integer, including $d_0$ since $u$ is odd and $\rho_0$ is even. The recurrence $3d_i+1=2^k d_{i-1}$ therefore gives **an actual companion trajectory** $C(d_i)=d_{i-1}$ with the very same gap. Also $\rho_i-d_i\ge1$ by induction, since the difference starts at an integer at least one and updates by $w\mapsto(2^k w+1)/3$.

This forces $\rho_h\ge16/3$, and $\rho_h\ge8$ when $h\ge3$. Indeed $\rho_h$ is $\rho_0$ times the product of $2^k/3$ over the first $h$ gaps of $d_h$.

* If $d_h\ge7$, use $\rho_h\ge d_h+1$.
* If $d_h=1$, all gaps are 2, so $\rho_h\ge4(4/3)^h$.
* If $d_h=5$, its gaps start with 4 and continue with 2, so $\rho_h\ge4\cdot16/3$.
* If $d_h=3$ and $h\ge2$, its gaps start with $1,4$ and continue with 2, so $\rho_h\ge4\cdot32/9$. For $h=1$ we have $d_0=5$, hence the power of two $\rho_0>d_0$ is at least 8 and $\rho_h\ge16/3$.

Now $z+1\le n$, so
$$
(3/2)^{t-h}n\ge C^{t-h}(z)+1=\rho_h n+d_h+1>\rho_h n.
$$
Use $(3/2)^4=81/16<16/3$ and $(3/2)^5=243/32<8$. Equality in the first depth bound occurs throughout the DG-101 progression $(n,z)=(1731+8748j,1215+6144j)$, $j\ge0$, since $h=1$ and $(r,s)=(1,7)$. It also occurs at $(6219,5823)$ with $h=2$. For $h\ge3$ the second bound is attained at $(75195,62591)$ with $h=3$, $r=1$, $s=10$ for the stated domain of arbitrary smaller odd $z$. This last witness uses $z$ outside the lane.

**Independent finite control.** Store the earliest arrival at each odd state from all strictly smaller odd seeds. At each query the table includes exactly the already processed seeds, regardless of their eventual fate. The scan below uses ordinary odd steps and repeated exact halvings. It checks every forbidden depth in its range and exhibits both boundary cases. The replay counted 16,668 tested prefixes and 88 instances attaining the applicable lower bound.

~~~python
def odd_return(x):
    x = 3*x + 1
    while x % 2 == 0:
        x //= 2
    return x

first = {}
hits = set()
checked = 0
for n in range(1, 100000, 2):
    if n % 3 == 0:
        h, q = 0, n
        while q % 3 == 0:
            h, q = h+1, q//3
        r, y = 0, n
        while y % 4 == 3:
            r, y = r+1, odd_return(y)
            lower = r + h + 5 + (h >= 3)
            assert lower <= 36
            s, z = first.get(y, (37, None))
            assert s >= lower
            if s == lower:
                hits.add((n, z, r, s, h))
            checked += 1
    x = n
    for s in range(37):
        if first.get(x, (37, None))[0] > s:
            first[x] = (s, n)
        x = odd_return(x)

assert {(1731, 1215, 1, 7, 1), (6219, 5823, 1, 8, 2),
        (75195, 62591, 1, 10, 3)} <= hits
assert (checked, len(hits)) == (16668, 88)
print(checked, len(hits))
~~~

**Further consequence for a fixed forward depth · PROVED LOCAL.** Fix $r$. Along any such joins with $h\to\infty$, the excess $s-r-h$ must itself tend to infinity. This is qualitative and gives no uniform rate in $r$.

Suppose the excess stays bounded along a subsequence. The growth bound above bounds $\rho_h$ and hence the positive integer $d_h$. Pass to one recurring value $D=d_h$. Its first $h$ gaps take it to $d_0$. To see what happens next, let $K_j,B_j$ now denote the partial sums and intercept numerators of the **last** $r$ steps from $u$. Put $a=K_r-r\ge2$. Substituting $u=2^a n+d_0$ in the endpoint identity gives

$$
3^r d_0+B_r=2^a(3^r-2^r).
$$

Let $i$ be the first index with $K_i\ge a$. For $1\le j<i$, the remaining terms of $B_r$ after $3^{r-j}B_j$ equal $2^{K_j}$ times an odd number. Reduction modulo $2^{K_j+1}$ shows $v_2(3^j d_0+B_j)=K_j$. Thus those prefixes are actual. At $i$ the same decomposition modulo $2^a$ gives divisibility by $2^a$, so the next actual odd return satisfies

$$
C^i(d_0)\le(3^i d_0+B_i)/2^a\le3^r-2^r .
$$

The orbit of the fixed positive odd $D$ visits a finite set at unbounded times $h+i$. Determinism forces eventual periodicity. On any positive odd cycle the product of the factors $2^k/3$ is $\prod_x(1+1/(3x))>1$ by telescoping. Hence $\rho_h=\rho_0\prod_{j<h}(2^{v_2(3C^j(D)+1)}/3)$ diverges since $\rho_0\ge4$. This contradicts bounded excess. The proof permits a hypothetical nontrivial cycle and uses no global termination premise.

**Controls.** Remove the all-1 prefix and $C^4(15)=5=C(3)$, with gaps $1,1,1,5$ from 15. The 1731 example rules out increasing the additive constant at $h=1$. To defeat any fixed budgets $r\le R$, $s\le H$ even on *terminating* seeds, choose $R,H\ge1$, $K=R+1$ and a positive exponent $e$ solving

$$
2^K(2^e+1)\equiv 3^K\pmod{3^{K+H}}.
$$

The target for $2^e$ is a unit equal to $-1$ modulo 3, and 2 generates the units by the same cubing argument, so such an odd $e$ exists. With $q=(2^e+1)/3^K$, $n=2^Kq-1$, we have $n\in L$, $3^H\mid n$ and exact word $1^R,(e+1)$ as above. No smaller odd input joins any of the first $R$ outputs in $H$ or fewer steps. This rules out a uniform pair of budgets for this kind of proof. Induction using a different rank or adaptive budgets remains possible. [AF-07](../research/2026-12-12/principia_activationis_foliorum/SUCCESSOR_SPLICE.md) separately obstructs bounded splicing to the specific next leaf.

## Which observer sees what

| Donor and local result | Required transport and boundary |
|---|---|
| [CONVOLUTIONIS #879, CN-01–06](../research/2026-12-11/principia_convolutionis/README.md) | For shortened bits $b_j$ the polynomial $P_w(z)=\sum_j b_j2^j z^{\sum_{l>j}b_l}$ records the additive signal. $P_w(1)$ is the binary journal. The literal numerator uses $3^{\sum b_j}x+P_w(3)$. On $(10)^t$ the journal is $V_t=(4^t-1)/3$ and $1+4^t u$ goes to $1+3^t u$. The variance of uniform signed binary coordinates gives this same $V_t$. Its ternary clock is an isometry with periodic finite quotients. Equidistribution of that clock supplies no mixing of an individual source. |
| [DEBITI #901, DE-01–04](../research/2026-12-12/principia_debiti/README.md) and [DG-73–79](../research/2026-12-12/principia_diagonalis/TRIVIAL_CYCLE_CAUSAL_DEBT.md) | On actual odd states, $\log_2(x_m/x_0)=2m-K_m-\sum_{j<m}\log_2(4x_j/(3x_j+1))$. A least counterexample would never descend and would require linear debt at every prefix. Gap 1 acts on $x+1$ by $3/2$, gap 2 on $x-1$ by $3/4$. After $r$ gap-1 moves a direct return to 1 costs at least $1+3^r$ divisions. Other continuations can delay full repayment arbitrarily. This ledger uses logarithmic ratios, with no physical energy law. |
| [LEXICOGRAPHIAE #902, LX-01–04](../research/2026-12-12/principia_lexicographiae/README.md) | On $4k+1$ strip trailing base-four ones of $k$. The next gap is $2+v_2(3k+1)$. Group this gap $a$ with the following $m$ ones. Input and return indices move by $2^{a+m}$ and $3^{m+1}$ respectively per shared lift. At output index 4, $v_3(2\cdot4+1)=2$ allows both $m=0,1$. Conditional frequencies require the declared reference ensemble. |
| [ACTIVATIONIS FOLIORUM #904, AF-01–06](../research/2026-12-12/principia_activationis_foliorum/README.md) | The square increment $(2d+1)^2-(2d)^2=4d+1$ and $V_0=0$ generate the inverse rail before any positive input is selected. For a word of length $m$ with $s$ ones, choose $t$ so $x=(2^m V_t-P_w(3))/3^s$ has the requested ternary mark. The witness may differ from the source by $2^m3^h k$ at depth $h$. A common interval narrower than that spacing identifies the exact integer. |
| [DIAGONALIS #900, DG-105–110](../research/2026-12-12/principia_diagonalis/PENTADIC_GATE_COMPILER.md) and [DG-111–117](../research/2026-12-12/principia_diagonalis/THREE_ACTIVATION_WAVEFRONTS.md) | SUCC consumes bits. FUCC reverses marked gate operations. CUCC checks the shared lift. After $m$ ticks the actual state is $3^s\lfloor n/2^m\rfloor+z$, with $0\le z<3^s$. At $0<n<2^m$, $P_w(3)\equiv 2^m\pmod{3^s}$ certifies endpoint 1. Before exhaustion, adding $2^m$ changes that endpoint by $3^s$ with identical local history. The six-cell permutation fixes label 5 through arbitrarily long growth on $2^b-1$. Its [relative lattice](../research/2026-12-12/principia_diagonalis/CUCC_EISENSTEIN_ROOTS.md) measures signed contrasts, without controlling the selected sweep. |

The fellowship may relay any local halt whose co-source, word, positive domain, clock and height witness agree. An odd component at height $H$ either exits through one source or contains one cycle. Its root membership certifies the actual forward path stayed inside the aperture. The number of exits is $H/12+O(1)$ even if every fixed input eventually joins. A summable positive weight such as $(x!)^{-2}$ instead measures a decreasing unresolved mass including unseen labels. A zero limit is equivalent to convergence everywhere. No fixed precision test forces it. The altered odd rule $5x+1$ supports the same construction of addresses but has distinct accelerated cycles through 1 and 13.

## A common clock for all admissible modular endpoints

[DIODORUM, DI-01–05](../research/2026-12-12/principia_diodorum/README.md) classifies the directed graph at an odd modulus. Its edges $g_0(x)=x/2$ and $g_1(x)=(3x+1)/2$ use modular division. A vertex records an entire residue class. If a factor 3 is visible, every odd edge enters the ternary units and both edges keep that set invariant. Outside it, each strongly connected component is an orbit of the even permutation. Without a factor of 3 the whole graph is strongly connected. The following refinement synchronizes both clocks.

**Local theorem.** Let $M=3^s m$ be odd, with $3\nmid m$. Choose any source residue $x$ and destination $y$ modulo $M$, requiring $3\nmid y$ if $s>0$. There is an integer $L=L(m)$, the same for every pair, such that some chronological word with

$$
\text{length }2L+3s,\qquad \text{odd count }L+s
$$

takes $x$ to $y$ in the graph. One can take $L=0$ for $m=1$, and $L=O((1+\log m)^2)$ otherwise. Some positive integer at most $M\,2^{2L+3s}$ in class $x$ realizes the entire word. The coefficient 3 in the ternary term is sharp for a uniform linear bound with exactly $s$ odd steps when $m=1$.

**Proof on the factor coprime to six.** The two-tick choices 10 and 01 send $z$ to $(3z+c)/4$ for $c=1,2$ respectively. They have identical length and weight. From a nonempty proper set of residues their union grows by at least one element. Indeed the first image has the same size and the second translates it by the generator $1/4$. This already proves coverage at $L=m-1$. All greater pair counts also work.

For the shorter bound assume $m>1$ and choose each pair by an independent fair bit. This is a counting device for constructing paths. At frequency $h\ne0\bmod m$ the modulus of the Fourier coefficient of the endpoint law is

$$
\prod_{i=0}^{L-1}|\cos(\pi t_i/m)|,\qquad
t_i\equiv h\,4^{-1}(3/4)^i\pmod m,\qquad |t_i|<m/2.
$$

Indeed each independent increment contributes a mean of two phases separated by $2\pi t_i/m$. The deterministic initial term contributes a phase of modulus one. None of the $t_i$ vanishes, even when $h$ is a nonunit.

Let $B$ be the least positive integer with $7\cdot4^{B-1}\ge m$. In every string of $B$ consecutive terms some $|t_i|\ge m/7$. Otherwise $4t_{i+1}-3t_i$ is divisible by $m$ with absolute value strictly below $m$, hence zero. Iteration forces the first term to be divisible by $4^{B-1}$, contradicting its nonzero size below $m/7$. Write $\rho=\cos(\pi/7)<1$. Fourier inversion bounds the error in each atom relative to $1/m$ by $(m-1)\rho^{\lfloor L/B\rfloor}$. In particular one may take

$$
L=\min\{m-1,\ B(1+\lfloor\log(m-1)/(-\log\rho)\rfloor)\}.
$$

Use the growth argument when the first bound wins. The second makes the relative error strictly below one. This estimate concerns the artificial pair law, with no distributional assertion about the orbit of a fixed integer.

**Ternary suffix.** For a word of length $n$ and weight $j$, the endpoint is $(3^j z+B_w)/2^n$. We need a suffix that is constant with value $y$ modulo $3^s$. There is a direct $4s$ construction. Work backwards from a unit $y$. Choose $1\le e\le4$ so that $2^e y$ is 4 or 7 modulo 9. The two exponents of the required parity differ by two and give distinct values congruent to one modulo 3. Thus at least one works. Replace $y$ by $(2^e y-1)/3$, still a unit. This inverts a 1 followed by $e-1$ zeros and drops one known ternary digit. Repeat, reverse the list of blocks and pad on the left with zeros.

For the $3s$ version use the following small [finite certificate](integration/main_xxix/diode.tar.gz) in short_tail.py. Its entire enumeration rule is to choose the $j$ positions of the ones, start at the stated input and compose $g_0,g_1$ in order. Record distinct residues. All outputs are units because at least one odd edge occurs.

| Length | Ones | Starting values | Modulus | Distinct outputs |
|---:|---:|---|---:|---:|
| 3 | 1 | 0 | 3 | 2 |
| 6 | 2 | 0 | 9 | 6 |
| 9 | 3 | 0 | 27 | 18 |
| 12 | 4 | 0 | 81 | 54 |
| 12 | 4 | 1, 2 | 243 | 162 |

Each count is the full number of ternary units. For $1\le s\le4$ the endpoint is independent of the input modulo $3^s$, by its slope, so the first four rows suffice. For $s>4$ use the fifth row for $y\bmod243$ to choose a last block and an input unit modulo 3. Then $(2^{12}y-B_w)/81$ is a well-defined unit modulo $3^{s-4}$, congruent to that input modulo 3. Apply induction to reach it and append the last block. The empty suffix works for $s=0$. Sharpness at $s=2$ follows already from destination 7 modulo 9. Inverting the last odd step with its following zeros requires an even gap. Gap two gives a multiple of 3 before that step, impossible after the preceding odd step. Gap four gives a preimage congruent to one modulo 3, needing a preceding gap of at least two. Length six works, for example 101000.

**Putting the clocks together.** The ternary suffix is a permutation modulo $m$. Choose the prefix of $L$ pairs to hit the inverse image of $y$ there. The suffix enforces $y$ on both factors. The unique parity cylinder modulo $2^{2L+3s}$ intersects the prescribed residue class by CRT. The least positive representative gives the asserted bound. All paths at this clock have the same valuation vector and can have different additive signals.

**Selection control.** At $M=3$ from class 1 the three-tick word 100 reaches class 2. It is realized by 13, which goes through 20 and 10 to 5. The integer 1 has the same starting residue but its three labels are 101. The graph cannot choose the word for that specific integer. Even synchronous reachability leaves universal coverage open. [Replay results and negative controls](integration/main_xxix/VALIDATION.md#directed-reachability-and-fixed-clocks).

## How long a ternary label can disappear

[DM-08](../research/2026-12-12/principia_daemonis/NATIVE_RETURN.md) supplies a family of actual positive inputs. Take $x_h=2^Lh-1$ for $1\le h\le 3^k$ with $L\ge k\ge1$. Induction gives $T^j(x_h)=3^j2^{L-j}h-1$ through time $L$. Each earlier input is odd. The initial ternary labels modulo $3^k$ cover all residues. From tick $k$ through tick $L$ they all read $-1$. The next $r$ parity bits determine $3^L h-1$ modulo $2^r$, hence $h$ modulo $2^r$. The exact worst-case retrieval depth is $\lceil k\log_2 3\rceil$ bits after the common prefix.

Two inputs can thus be invisible to this ternary probe for as long as desired. This changes the input heights with $L$. It does not give an arbitrarily long delay for a fixed finite set of starting integers. More generally, the first $m$ parity bits and the **initial** ternary residue modulo $3^k$ identify exactly the class modulo $2^m3^k$. The final residue alone can already have lost information. Every pair of distinct integers eventually differs in a parity experiment. The multiplier-five control also permits delayed retrieval, so the phenomenon cannot decide capture at 1.

## Survivor, spectral and proof audit

**SUPERSTITUM #881.** [ST-01–03](../research/2026-12-11/principia_superstitum/PRESSURE.md) obtains order $m^{-3/2}2^{-\delta m}$ for strict coefficient survival under iid gap weights $2^{-a}$, with $\theta=\log_2 3$ and $\delta=\theta-\theta\log_2\theta+(\theta-1)\log_2(\theta-1)$. The recurrence uses the classical strict-positive fluctuation identity. [ST-05–06](../research/2026-12-11/principia_superstitum/SOURCE.md) retains $x\le B_i/(2^{K_i}-3^i)$ at every positive denominator on an actual no-descent prefix. The error of one count per residue class becomes material at fixed seed. A reference entropy deficit is a necessary cost, with no source-specific upper bound yet.

**RECIPROCA COLLATZ #880.** [RCX-01–06](../research/2026-12-11/principia_reciproca_collatz/README.md) retains word labels and restricted Haar masses for product Jacobian one on the real, binary and ternary factors. The integer diagonal has measure zero. At ternary depth $k$, a coherent uniform coset ket trades $r=\min(k,s)$ ternary digits of position entropy for $r$ of Fourier entropy. A diagonal statistical mixture is a different preparation. The unitary history shift, the symmetric graph energy and a proposed field action are three distinct dynamics.

Use the shortened graph with $D f=f-f\circ T$, $H=D^*D$ on $\ell^2(x^{-b})$ and, when specified, pins at 1 and 2.

| Weight | Evidence and precise limit |
|---|---|
| $b>1$ | Component indicators are square summable. With pins, the normalized diagonal Green limit at $x\ge3$ is $x^{-b}\sum_{j<\tau_T}(T^jx)^b$ until the first pin, infinite on a disjoint component. The path resistance calculation uses constant extensions on side branches. Even inside the basin the [Mersenne obstruction](../research/2026-12-11/oily_macaroni_collatz/GREEN.md) prevents a uniform gap. |
| $0<b<1$ | [#884 OM-T1–6](../research/2026-12-11/oily_macaroni_collatz_moonshot/INVERSE_TREE.md) records finite integer certificates through $0.84$ and four higher points through $0.8875$. The large vectors must be regenerated for independent verification. [#883 Z1–6](../research/2026-12-11/oily_macaroni_collatz/FLUX.md) separately supplies a local analytic argument across the interval, plus a level-18 certificate at $0.9$. These results concern inverse growth and coercivity, compatible with distinct components of infinite weighted mass. |
| $b=1$ | #883 Z4–5 gives zero spectral bottom and no component indicator of finite mass. [PT1–4](../research/2026-12-11/oily_macaroni_collatz/POINT.md) depends on the sharper path estimates in SH1–4. It gives a fixed-label small-spectral-mass exponent $3/2$ with pins and arrival, $1/2$ otherwise. Distinguish the exterior-charged box law and the order of regulator and arithmetic limits in [D1–4](../research/2026-12-11/oily_macaroni_collatz/DIAGONAL.md). |

**Reconciliation of the two Oily-Macaroni manuscripts.** OM-T7 is labelled conjectural in #884. The later proof route in #883 uses [Tao, Proposition 1.14](https://doi.org/10.1017/fmp.2022.8) for marginal offset oscillation. Pullback of the lower-level density gives the normalized $L^1$ comparison in Z26. Z25 converts this to pointwise control using distinct offsets at fixed command sum, a bounded real offset and a contracting multiplier. Z27–30 protect one cylinder, translate to every odd unit, delete the final letter to keep a unit endpoint and produce a strictly positive margin. The unpinned form restricts to the pinned one because the two pin edges contribute zero. This is a paper proof with named inputs. The stronger joint estimates in [ROUND2](../research/2026-12-11/oily_macaroni_collatz/ROUND2.md) have their own dependencies. No assertion of formal verification or of a general converse from spectral gaps to finite min operators is warranted.

**Corrections and controls.** Scope [OM-B1–2](../research/2026-12-11/oily_macaroni_collatz_moonshot/BOUNDARIES.md) to the displayed fixed-modulus monotone class and the listed analogues. A variable-resolution comparison also needs the same effective chart at both labels. An unchanged transfer to $5x+1$ fails with the old pins, since $T_5(1)=3$ and the odd child of 3 is 1 outside the interior. A bound for that mutation must state its domain and boundary terms anew. In the finite window test, the first omitted pin is 2. The corrected [#884 probe](../research/2026-12-11/oily_macaroni_collatz_moonshot/tightness_probe.py) pads with 0,1. [#883 preserves the discrepancy](../research/2026-12-11/oily_macaroni_collatz/VALIDATION.md) and the two-method check. Keep the corrected minimum $183/70$ on the 229 tested paths separate from any asymptotic claim.

## First-hit roots and a clock budget

[DIAGONALIS #900](../research/2026-12-12/principia_diagonalis/CYCLOTOMIC_FELLOWSHIP.md) and [CYCLOTRONIS #907, CY-01–07](../research/2026-12-12/principia_cyclotronis/README.md) arrived on different branches. The following deductions use the shortened clock. The letter $S_n$ denotes the **first** hit of 1 at time $n$, not the accelerated odd clock.

### Which roots survive the integer guard?

For $m\ge1$, write a primitive numerator modulo $3\cdot2^m$ as $p=3d+r$, $r=1,2$. Use the $m$ bits of $d$ from most significant to least as a chronological journal and invert them from terminal $3-r$, using $y\mapsto 2y$ and $y\mapsto(2y-1)/3$. This is the [rational-root probe](../research/2026-12-12/principia_diagonalis/cyclotomic_fellowship_probe.mjs). On rationals with odd denominator, parity is well-defined. Since $p$ is odd, the final bit is zero at terminal 2 and one at terminal 1. The last predecessor is respectively 4 or $1/3$. Neither belongs to the cycle. Invariance of the cycle rules out an earlier entry. A nonintegral denominator $3^a$ in lowest terms persists under inversion and its exponent increases at every odd inverse. Thus only the first port can give integers, always positive.

**Clock identity · PROVED LOCAL.** The integral roots at depth $m$ are exactly $S_{m+1}$. In one direction append the even step $2\to1$. In the other, every integer first hit of 1 after at least two steps has suffix $4\to2\to1$. Drop the last zero, recover $d$ and use $p=3d+1$. If $\xi_{m+1}$ is the chronological root of CY-02, this gives the exact phase transport

$$
\exp(2\pi i p/(3\cdot2^m))=\exp(2\pi i/(3\cdot2^m))\,\xi_{m+1}.
$$

This identification uses an **integer** guard. The following refinement uses the [independent rational inverse tree](../research/2026-12-12/principia_diagonalis/cyclotomic_fellowship_independent.py). Write $d$ now for the denominator exponent.

Let $I_m$ be the count of integral roots. Then $I_1=I_2=1$. An integral parent gives one even child and another integral child precisely at $y\equiv2\bmod3$. At most one child of any integral parent can branch at the next generation, since a branching parent has $2y\equiv1\bmod3$. A fractional parent stays fractional under inversion, with reduced denominator exponent increasing by exactly the inverse bit. Thus $I_m-I_{m-1}\le I_{m-2}$ for $m\ge3$. Define $a_1=1$ and $a_t=2I_{t-1}-I_t$ for $t\ge2$, the numbers first becoming fractional at each inverse depth. For $d\ge1$ the exact count at debt $d$ is

$$
\#\{x:\mathrm{den}(x)=3^d\}=\sum_{t=1}^{m+1-d}a_t\binom{m-t}{d-1}.
$$

After the first failure the remaining inverse bits are free, with precisely $d-1$ ones required. For a uniform word with $s$ ones, $s-d$ counts the odd inversions preserving integrality. Consequently

$$
\mathbb E[s-d]=\sum_{t=2}^m\frac{I_t-I_{t-1}}{2^t}
\le \sum_{t=3}^\infty\frac{F_{t-2}}{2^t}=\tfrac12
$$

by the Fibonacci bound with $F_1=F_2=1$. In particular $\mathbb E[d]\ge m/2-1/2$. This average concerns primitive labels alone.

**Port check.** At $\ell\ge m$ with $Q=2^\ell>|a|$, take the least positive integer $n\equiv a/3^d\bmod Q$ for a fractional root. Then $3^dn=a+Qj$, $0<j<3^d$. Identical parity words through $\ell$ shortened steps with $u$ odd events give $T^\ell(n)=t'+3^{u-d}j$ where $t'=T^\ell(a/3^d)\in\{1,2\}$ and $u\ge d$. A different endpoint can still be terminal. It is 2 exactly when $t'=1,u=d,j=1$. For $a/3^d=1/3,\ell=1$ the lift is $n=1$ and $T(n)=2$. The mismatch alone certifies neither failure to enter the cycle nor divergence. A repaired positive lift with a longer repunit continuation also changes the input. Universal coverage requires certificates for the original integers.

**Reading [DG-122–127](../research/2026-12-12/principia_diagonalis/CYCLOTOMIC_FELLOWSHIP.md).** For a nonintegral root with even numerator, halving preserves *being* a ternary unit and swaps the two unit residues. In DG-126 the post-prefix bound $2G$ applies to the least solution $1\le k\le G$. Replacing $k$ by $k+rG$ for positive $r$ gives another certificate whose tail takes $2rG$ more shortened clocks. The DG-127 aperture is essential. A fixed $n$ and a fixed root satisfy $2^\ell\mid (3^dn-a)$ if their first $\ell$ bits agree. Once $2^\ell>3^d n+|a|$ this forces equality. A moving family of roots can also move the required threshold.


### Exactly which shadows swap terminal ports?

This sharpens DG-125 under its original $2^\ell>|a|$ condition. Write $I_r$ for the integer first-entry count at depth $r\ge1$. If the least lift ends at the other port, $t'=1$, $u=d$, $j=1$. The reference cycle contributes an odd event in every two steps, so $\ell=m$ or $\ell=m+1$. These two cases have respective counts

$$
1+\sum_{1\le r\le m-2,\ r\equiv m\, (2)}I_r
\qquad\text{and}\qquad
I_{m+1}-1.
$$

At $\ell=m$ the localized history enters via $1/3\to1$. The integer therefore ends by $1\to2$. Its penultimate state is 1 precisely for the indicated earlier first-entry depths and one choice of initial cycle state. At $\ell=m+1$ the localized history ends via $4\to2\to1$. The integer ends by $8\to4\to2$, so its first entry occurs at $m+1$. Exclude the all-even history, which has $u=0$.

For the converse, take any integer $n$ just counted with word $w$, use $Q=2^\ell$ and put $x=(3^u n-Q)/3^u$. Here $u>0$, so the fraction is reduced. The affine identity $3^u n+B_w=2Q$ with $B_w>0$ gives $|3^u n-Q|<Q$. Thus $x$ has the same prefix as $n$, ends at 1 and has least lift $n$ (indeed $0<n<Q$). Reversing the final odd bit gives $1/3$ in the first case, and reversing the last two even bits gives 4 in the second. This proves the required first-entry depths. Different histories give different roots. The count concerns distinct pairs of root and clock. A probe that increases several requested clocks to the same height threshold can repeat the same pair.

[Direct replay](integration/main_xxix/port_counts.py) through depth 16 checks both classes. The 147 observed swaps in the original 3,920 checks reduce to 97 distinct pairs.

### The two root spectra

For every $n\ge6$ the chronological polynomial of CY-02 fails rational Galois closure. At depth six numerator 8 comes from 20. Numerator 40 would require the seed $19/3$ (the word is 101000). Prepending $n-6$ zeros multiplies each seed by $2^{n-6}$ and keeps both numerators fixed. Multiplication of the phase numerator by 5 remains a Galois automorphism. The full determinant in CY-05 instead uses **all** roots for each integer label. Its normalized roots tend to Haar even in the $5x+1$ control. Arithmetic coverage needs the unnormalized multiplicities. For uniqueness of the CY-05 basin equation impose constant coefficient zero, coefficient of $z$ equal to one and all coefficients in $\{0,1\}$. Otherwise the zero series already supplies a spurious solution.

### Decoder rings and the precision of a modular witness

Read [DG-128–134](../research/2026-12-12/principia_diagonalis/CYCLOTOMIC_DECODER_RINGS.md) with [the periodic probe](../research/2026-12-12/principia_diagonalis/decoder_rings_probe.mjs) and [its matrix replay](../research/2026-12-12/principia_diagonalis/decoder_rings_independent.py). For an odd positive multiplier $h$, word $w$ of length $p\ge1$, $s$ ones, put $\Delta=2^p-h^s$, $c_i=2^i h^{\sum_{j>i}w_j}$, $B=c\cdot w$. In DG-129 the ring of integer-valued functions on a finite set is infinite and has finite rank. Its obstruction group is finite. The marked cycle equations are $(Ax)_i=2x_{i+1}-h^{w_i}x_i=w_i$ with indices modulo $p$. Then $cA=(\Delta,0,\ldots,0)$. The map $z\mapsto c\cdot z\bmod |\Delta|$ descends to the integer cokernel and is onto since $c_{p-1}=2^{p-1}$ is a unit. It is an isomorphism because $|\det A|=|\Delta|$ by the cyclic expansion. This also holds for $p=1$ by direct evaluation.

Thus the obstruction class of $w$ has order $q=|\Delta|/\gcd(\Delta,B)$, the reduced denominator of $x_0=B/\Delta$. It vanishes precisely at $q=1$. All coordinates have odd denominators dividing $|\Delta|$ by the adjugate formula. Forward propagation keeps the reduced denominator since $\gcd(q,2h)=1$, and reducing the equations mod 2 recovers the parity marks. Positivity still requires a sign check. For odd modulus $L$, a marked modular closing exists exactly when $\gcd(\Delta,L)\mid B$, by solving $\Delta x_0=B\bmod L$. Testing each prime once loses information.

* With $h=3$, word 00010011101 gives $\Delta=1805=5\cdot19^2$, $B=5320=5\cdot19\cdot56$. All 95 residues close modulo 95. None close modulo 361. The seed $56/19$ has ternary debt zero but nontrivial core $q=19$.
* Words 0000011 and 0000101 have the same phase conductor 127 and $\Delta=119$, yet yield $160/119$ and $16/17$. The conductor records the order of the circle point. The forcing class records the arithmetic obstruction.
* **DG-130 correction.** Both preceding period-seven examples are fractional. To separate integrality itself, take 00011110111 and 00001111111. Both have $p=11$, $s=7$, $\Delta=-139$, and phase conductor 2047 (numerators 247 and 127). Their $B$ values are 18904 and 32944. The first seed is the integer $-136$ and the second is $-32944/139$. Both are negative.
* Dyadic phase $1/2$ identifies journals $1000\ldots$ and $0111\ldots$. Their seeds $-1/3\to0$ and $-2\to-1$ have the same core but different debt. Keep the marked binary expansion.

For $h=3$ and any reduced odd denominator $3^d q$, $3\nmid q$, one forward step preserves $q$ and replaces $d$ by $\max(0,d-e)$ for parity $e$. This follows by cancellation in the even or odd numerator. A prefix leading to a decoded period cannot repair a nontrivial core. [Direct modular checks and arithmetic controls](integration/main_xxix/decoder_controls.py) reproduce the examples above with the marked recursions (the phase endpoint example follows by applying the map once). These tests decide individual marked words. They give no bound on the periods that must be examined and do not address aperiodic escapes.

### Cyclic obstructions and what the block period pays

Use [DG-135–142](../research/2026-12-12/principia_diagonalis/CYCLIC_FORCING_OBSTRUCTION.md) with the [rotation probe](../research/2026-12-12/principia_diagonalis/cyclic_obstruction_probe.mjs), [word replay](../research/2026-12-12/principia_diagonalis/cycle_obstruction_probe.py), [carry checks](../research/2026-12-12/principia_diagonalis/block_carry_probe.py) and [palette checks](../research/2026-12-12/principia_diagonalis/block_palette_probe.mjs). The following local deductions use multiplier 3 and chronological bits. Write $B$ for the literal affine numerator.

**Exact rotation test.** Let $w=uv$ have length $p$ and weight $0<s<p$, with prefix $u$ of length $k$ and weight $t$. Write $\Delta=2^p-3^s$, $g=\gcd(\Delta,B(w))$, $q=|\Delta|/g$. Block composition gives

$$
2^kB(vu)-3^tB(uv)=\Delta B(u).
$$

If $vu\ne uv$, remove the common prefix and suffix of the two strings and write $\delta$ for the difference of the remaining signals. This removes only powers of 2 and 3 from the full difference. Both are units modulo $\Delta$. Subtracting $2^kB(uv)$ gives

$$
\gcd(\Delta,\delta)=g\,\gcd(q,2^k-3^t).
$$

For $a=|ks-pt|>0$, the extra factor divides both $2^a-1$ and $3^a-1$ by eliminating powers between $2^p\equiv3^s$ and $2^k\equiv3^t$. Thus it is 1 for $a=1,2,3$. At $a=4$, take 00111 and $k=3$. Here $\Delta=5$, $g=1$, but $B$ changes from 76 to 31 and the difference has gcd 5 with $\Delta$.

**A local change to a repetition.** Let $U$ have length $\ell$ and weight $0<s<\ell$. Set $X=2^\ell$, $Y=3^s$, $H=X-Y$, $C=(X^r-Y^r)/H$. Replace $t$ of $r$ consecutive copies, $0<t<r$, by a different string $V$ of the same length and weight as $U^t$. For $Z=B(VU^{r-t})$ and $\delta=B(V)-B(U^t)$,

$$
Z=C B(U)+Y^{r-t}\delta,\qquad
g_C=\gcd(C,\delta),\qquad
q(VU^{r-t})=\frac C{g_C}\,\frac{|H|}{\gcd(H,Z/g_C)}.
$$

Indeed $Y$ is a unit modulo $C$ and $C/g_C$ is coprime to $Z/g_C$. Common-prefix and suffix trimming again preserves $g_C$. Both factors matter. For 101000 and 000011 with $r=2,t=1$, the difference is $73=C$ and the remaining denominator is 55.

A sufficient bound for **either sign of $H$** is $8(r-1)\ge11t$. Moving a 1 one place later across a 0 increases $B$ by a positive power product of 2 and 3. Thus the extreme arrangements put all ones first or last. Distinct fixed-length words have distinct $B$ by successively reading its parity and removing the first bit using $B(ew)=e3^{|w|_1}+2B(w)$ at known weight. With $M=\max(X,Y)$,

$$
0<|\delta|\le(2^{t(\ell-s)}-1)(3^{ts}-2^{ts})
<X^t(3/2)^{st}<M^{11t/8}\le M^{r-1}<C
$$

since $(3/2)^8<3^3$. This forces $q>1$. The sharper exponent $1+\log_3(3/2)$ also works by retaining the strict inequality before $M^{11t/8}$.

**Period-sensitive carry bound.** More generally use coprime integers $X>Y\ge1$ and nonconstant integer block signals $b_0,\ldots,b_{r-1}$ of least cyclic period $d$. Assume distinct signal values have distinct residues modulo $X$. This holds for fixed length and weight at $X=2^\ell$ because $B\bmod X$ determines the parity cylinder via $3^s n+B\equiv0\bmod X$. Put $R=\max b_i-\min b_i$, $H=X-Y$, $C=(X^r-Y^r)/H$, $Z_j=\sum_{i=0}^{r-1} b_{j+i}X^iY^{r-1-i}$ with cyclic indices, $q_C=C/\gcd(C,Z_0)$. Then

$$
q_C R\ \ge\ H(d-1)+2Y,\qquad q_C R\ \ge\ 2X+Y\quad(d\ge3).
$$

To prove it, $XZ_{j+1}=YZ_j+HC b_j$ implies that all $A_j=q_C Z_j/C$ are integers since $X$ is a unit modulo $C$. They agree modulo $H$ since $X\equiv Y$ is a unit there. Put $h_j=(A_j-A_0)/H$. Then

$$
q_C b_j-A_0=Xh_{j+1}-Yh_j.
$$

Equal $h_j$ determine equal $b_j$ modulo $X$ since $q_C$ is a unit there. Injectivity therefore forces the same signal, the same next $h$, and identical subsequent lists. Conversely identical rotations have equal $h$. Thus there are $d$ distinct integers $h_j$, of width at least $d-1$. On entering their maximum, the right side is at least $H\max h+Y$. On entering their minimum it is at most $H\min h-Y$. With $W=\max h-\min h$, subtraction gives $q_C R\ge HW+2Y$.

For $d\ge3$ we have $W\ge2$. If either entry jumps at least two units, the bound improves to $HW+3Y\ge2X+Y$. Otherwise there must be both an upward and a downward jump of size at least two somewhere in the cycle. Indeed if all upward jumps were unit steps, then starting at the minimum the distinct integers would have to ascend consecutively to the maximum and jump straight back. The same argument applies after sign reversal. Since $Xh_{j+1}-Yh_j=Hh_j+X(h_{j+1}-h_j)$, those two jumps give $q_C R\ge4X-HW$. Averaging this with $HW+2Y$ proves the second bound. Dropping injectivity fails at $X=2,Y=1,b=(0,1,3)$, where $d=3$, $q_C=1$, $R=3$.

For two distinct signals with difference coprime to $C$, normalize them to 0 and 1. Translation adds a multiple of $C$ to $Z_0$ and the difference is a unit, so $q_C$ is unchanged. The same bound then holds with $R=1$. These are tests for marked words with a specified block decomposition. They neither force such a decomposition for an arbitrary source nor exclude an aperiodic escape.

**Limits of the tests.** A unit geometric denominator means that the boundary displacements are integral. They need not be zero. Keep the positive integral exception of repetitions and rotations of 01 in the mechanical family. A short difference of signals is also unnecessary for an obstruction. For 00101111 one has $p=8$, $s=5$, $\Delta=13$, $B=1364$ and $q=13$. Of the 28 pairs of rotations, the smallest absolute trimmed difference is 17. The strict size comparison fails throughout. The exact gcd test succeeds. Coprime length and weight rule out a nontrivial partition into equal-length, equal-weight blocks. The [replay archive](integration/main_xxix/cyclic.tar.gz) includes this control.

### When a shifted clock recovers the whole denominator

The new [partition probe](../research/2026-12-12/principia_diagonalis/oily_charge_probe.py) and [integer replay](../research/2026-12-12/principia_diagonalis/oily_charge_independent.mjs) expose a distinction between a boundary difference and an absolute state. The following local results specify exactly what an observer of **denominators of differences** can recover. Assume a chronological rational cycle for the shortened multiplier-three map, with parity read on the numerator in lowest terms. Include every tick and retain the phase. Write $x_i=a_i/q$ with $\gcd(a_i,q)=1$. The reduced denominator $q$ is constant and prime to six by the cyclic formula and the one-step recurrence. The all-zero word has $q=1$.

**Aperture.** If a window from $i$ has length $L$ and weight $k_i$, write $R_i(L)=\mathrm{den}(x_{i+L}-x_i)$. Block composition gives
$2^L a_{i+L}=3^{k_i}a_i+qB_i$. Hence

$$
R_i(L)=\frac{q}{\gcd(q,2^L-3^{k_i})}.
$$

An observed family of such differences has common denominator equal to $q$ divided by the gcd of $q$ and all its window defects. For cuts on a path, taking differences relative to the first cut gives the same common denominator as adjacent differences, by addition and subtraction. A unit window reveals $q$ because its defect is $\pm1$.

**Aligned clocks lose information.** Suppose each aligned block has length $\ell$, weight $k$, and $X=2^\ell,\ Y=3^k$. Let $Q_d$ be the denominator across $d$ blocks. Put $g=\gcd(q,X-Y)$, $Q_1=q/g$ and $C_d=(X^d-Y^d)/(X-Y)$. Since $(X-Y)/g$ is a unit modulo $Q_1$,

$$
Q_d=Q_1/\gcd(Q_1,C_d).
$$

At fixed clocks the **entire** stride record is determined by the first reading. Its returns at $Q_d=1$ are the multiples of the order of $Y/X$ modulo $q$ (order one when $q=1$). For $p^a\Vert q$, let $h_j$ be this order modulo $p^j$. Summing the indicator of $h_j\mid d$ separately at each level gives

$$
\sum_{d\le N}\frac{v_p(Q_d)}d
=a H_N-\sum_{j=1}^a \frac{H_{\lfloor N/h_j\rfloor}}{h_j},
\qquad H_m=\sum_{r=1}^m\frac1r,\quad H_0=0.
$$

The prime-weighted readout on the left also factors through $Q_1$. The primitive positive words `010 100` and `001 100` have $X=8,Y=3$, full defect $55$ and signals $14,20$. Their base denominators are 55 and 11, but both give $Q_d=11$ at odd strides and 1 at even strides. Any statistic of those denominators alone fails to separate the two. Keeping the signed displacement does separate them, since the first differences are $1/11$ and $3/11$.

**What the Oily normalization measures.** [DG-143–148](../research/2026-12-12/principia_diagonalis/OILY_GEOMETRIC_CHARGE.md) uses the [original sign](https://github.com/femboy2112/SUCC/commit/f515096f499e11ee59fad5ea7c6b011ba4012bb2) $\Omega=\varphi^{-1}-\gamma$. For the fixed order $h$, multiply the harmonic return sum by $h$ to obtain $H_{\lfloor N/h\rfloor}$. Subtract it from $H_N$ to get a limit $\log h$. Reversing the sign convention reverses the reference subtraction. The algebra uses the [harmonic finite part](../research/2026-10-29/oily_triangle_sheet/PASCAL_GOLDEN_HARMONIC.md) and the [opposing-observer normalization](../research/2026-10-29/opposing_bbp_observers/RESEARCH.md) with a new, explicit arithmetic clock. The limit is for fixed $h$. The prime-level orders require an independently specified modulus. Reading the resulting coefficients alone can miss a prime entirely, as the example shows. The reversed geometric weights have constant pointwise product and give a uniform normalized geometric mean, independently of the signals.

**Two translated windows suffice at any nonperiod.** Let $e_i$ be the chronological bits, with indices modulo the word length. For any stride $L$ which is not a period, choose $i$ where $e_i\ne e_{i+L}$. Then

$$
\mathrm{lcm}(R_i(L),R_{i+1}(L))=q.
$$

Indeed $k_{i+1}-k_i=e_{i+L}-e_i=\pm1$. The two window defects are odd and prime to 3. Their difference is twice a power of 3, so their gcd is one. Apply the aperture formula. At a period every sampled difference is zero and every denominator is one. Thus all translated windows of a fixed nonperiod recover the entire charge. Finding the two positions adaptively requires access to the mark mismatch. If only one aligned phase is available, the counterexample above applies.

The two readings can both be essential. For `00011110` the defect is $256-81=175$, the signal is 520 and $q=35$. At $L=3$ the first two windows have weights zero and one. Their denominators are 5 and 7. Neither one by itself sees 35. More quantitatively, if $m_L$ positions disagree with their translate, then
$2\sum_i\log R_i(L)\ge m_L\log q$
by summing the two-window inequality, since each term is used at most twice. This is a conditional phase-access bound. Even perfect measurement of $q$ leaves the positive integral case $q=1$ to the cycle argument. Aperiodic escape also remains open.

[Exact checks and source comparison](integration/main_xxix/VALIDATION.md#translated-windows-and-denominator-loss)

### How fast can the first-hit wavefront grow?

**Main XXIX · local theorem with a finite integer certificate.** Put $a=133/100$, $b=267/200$. For all $n\ge4$, and for the reverse binary history space $K$ of CY-03,

$$
\frac{1435243}{2919041}\,a^{n-4}\le \#S_n\le 2811436\, b^n,
\qquad
\log_2 a\le\dim_H K\le\log_2 b.
$$

The upper constant for the whole tree is intentionally coarse. For the count $C_H$ of distinct **lane** labels in $S_0,\dots,S_H$ we have the sharper bound

$$
C_H\le \frac{2811436}{1341458}\frac{b^H-1}{b-1}.
$$

**Proof.** Use two integer-valued periodic weights $l,u$ of modulus $N=3^{10}$. Sum child weights over $2y$ and, only for $y\equiv2\bmod 3$, $(2y-1)/3$. Denote this operation by $R$. The following construction and [exact checker](integration/main_xxix/clock_weights.py) specify the entire certificate.

1. Start $l$ at the indicator of ternary units and $u$ at the constant one. Repeat 50 times. At each residue $y$ replace the vector entry by the minimum for $l$, maximum for $u$, of the current child sum over the three lifts $y+jN$, $0\le j<3$. Use the old vector throughout a pass.
2. The checker evaluates the actual child formulas on **every** residue modulo $3N$, including the extra trit consumed by division. It verifies $100Rl\ge133l$ and $200Ru\le267u$. The respective minimum slacks on positive support are 148869 and 67. It checks the supports and constants used below. This finite comparison proves the inequalities on every positive integer by periodicity. No convergence of the construction is required.
3. The upper vector has $u(1)=2811436$ and minimum one. Deleting the recurrent edge only decreases the sum. Iteration proves the upper count. On units its minimum is 1341458. Each lane element is odd and has a unit parent, which supplies at most one odd child. Sum the unit-parent bound at depths $0,\ldots,H-1$.
4. Start the lower construction at 5 in $S_4$. No backward path there revisits 1. The initial weight is $l(5)=1435243$ and the largest is 2919041. Iteration proves the lower count. Split mass at each positive-weight vertex in proportion to the children's lower weights. The product telescopes to at most $(2919041/1435243)a^{-k}$ on a length-$k$ extension. A real interval at that dyadic scale meets a bounded number of cylinders, and single paths have mass zero. The mass distribution bound gives the lower dimension. Covering by the first-hit cylinders gives the upper dimension.

The [classical inverse-tree literature](https://websites.umich.edu/lagarias/doc/3x%2B1trees.pdf) distinguishes full trees, trees pruned to units and random models. Our finite comparison uses actual children throughout. It sharpens the displayed CY-03 interval. No claim of literature priority is made. The same upper vector fails at $4/3$ already at $y=1$. That failure rejects this certificate at that factor, leaving the optimal exponent open.

### A clock obstruction for the partition test

Let $X\to\infty$, $q=e^{-1/X}$ and $Q_H(q)$ be the CY-07 reciprocal product over lane labels unresolved at shortened depth $H$. Removing the first $C_H$ labels would remove the largest summands. Since $-\log(1-t)\ge t$,

$$
\log Q_H(q)\ge
\frac{\exp(-(3+12C_H)/X)}{1-\exp(-12/X)} .
$$

Consequently a schedule delivering $\log Q_H(q)=o(\log^2 X)$ must have $12C_H/X-\log X+2\log\log X\to+\infty$. In particular $H\ge(\log X+\log\log X)/\log b-O(1)$. This is a necessary resource bound. A clock alone gives no location information about the remaining holes. At depth 28 the first missing label is 27 and it reaches 1 at shortened time 70.

**Conditional strengthening.** If the entire [O1 occupancy draft](../research/2026-12-11/oily_macaroni_collatz/OCCUPANCY.md), including its [bridge hypotheses](../research/2026-12-11/oily_macaroni_collatz/BRIDGE.md), holds, even $\liminf_{X\to\infty}X^{-1}\log Q_{H(X)}(e^{-1/X})=0$ suffices. Indeed a bad lane label has a bad unit successor $y$. Apply O1 to the fixed cell $3\bmod12$ in $[X/2,X)$. At least a constant times $X/y$ of these labels reach $y$, so they stay unresolved forever. Each contributes at least $-\log(1-e^{-1})$. This implication inherits the full pointwise occupancy input. The independent single-rail argument in CY-07 needs no such input. Neither radial upper estimate is established.

## Next discriminating checks

1. For each certificate rewrite store $(n,z,r,s)$, both exact gap words and their shared endpoint. Require $0<z<n$ in the same lane or an independently verified terminal witness. Stress record inputs and long growth prefixes at high ternary valuation. A failed bounded search leaves the seed unresolved.
2. For escape, [SC1–3](../research/2026-12-11/oily_macaroni_collatz/SHELL.md) reduces the target to making the crossing observable $F_R$ arbitrarily small on unbounded radii, with the original source and shared suffix retained. A separate [cycle argument](../research/2026-12-11/oily_macaroni_collatz/ROTATIONS.md) must exclude positive primitive periods even when all rotations have many disagreements.
3. Reproduce the finite checks below with ordinary Python assertions enabled. These compare arithmetic identities and controls. Their finite scope cannot certify universal coverage.

~~~sh
python research/2026-12-11/principia_superstitum/verify_pressure.py
python research/2026-12-12/principia_diagonalis/wavefront_fellowship_independent.py
python research/2026-12-12/principia_activationis_foliorum/independent.py
~~~

~~~python
def advance(x, count):
    for _ in range(count):
        p = 3*x + 1
        x = p // (p & -p)
    return x

# Direct finite search for a forbidden meeting in the theorem's range.
for n in range(3, 1024, 12):
    h = 1
    while n % 3**(h+1) == 0:
        h += 1
    y, r = n, 0
    while y % 4 == 3:
        y, r = advance(y, 1), r+1
        for z in range(1, n, 2):
            assert all(advance(z, s) != y for s in range(r+h+1))
assert advance(15, 4) == advance(3, 1) == 5
assert advance(1731, 1) == advance(1215, 7) == 2597
for R in range(1, 5):
    for H in range(1, 5):
        K = R + 1
        M = 3**(K+H)
        e = next(i for i in range(1, 2*M//3+1, 2)
                 if (pow(2, i, M)+1)*2**K % M == 3**K)
        n = 2**K * ((2**e+1)//3**K) - 1
        assert n % 12 == 3 and n % 3**H == 0
        for j in range(R):
            assert advance(n, j) % 4 == 3
        assert 3*advance(n, R)+1 == 2**(e+1)
~~~

## Main XXX: the returning carrier

**Main XXX (2026-12-14) · Universal Collatz OPEN.** Main XXX merged six donor packets with Collatz content. These are [GANDALF #921](../research/2026-12-13/principia_gandalf/README.md), [NEGATIVORUM #922](../research/2026-12-13/principia_negativorum/README.md), [ROTATIONIS COLLATZ #923](../research/2026-12-13/principia_rotationis_collatz/README.md), [MODULATIONIS #924](../research/2026-12-13/principia_modulationis/README.md), parts of [QUADRATURAE #915](../research/2026-12-12/principia_quadraturae/CUCC_DESCENT.md) and the Collatz section of [UNITATIS #926](../research/2026-12-14/principia_unitatis_cucc/COLLATZ.md). It also adds the new research track [PRINCIPIA REDITUS XC](../research/2026-12-14/principia_reditus/collatz/MANUSCRIPT.md). Donor files are preserved byte for byte. Where the [claim audit](integration/main_xxx/CLAIM_AUDIT.md) corrects a donor's status or wording, this section uses the corrected reading and says so. The audits are same-model consistency checks, not blind human review.

GANDALF reuses the bare prefix GA, which collides with two other families. GANDALF results are therefore cited as `principia_gandalf GA-nn`. The identifiers RO, NV, MD, RD, NX, CRL, CD, R4, UC-J, UA and XC are cited as in their manuscripts.

Nothing below proves universal termination, excludes a nontrivial positive cycle or excludes a divergent positive orbit. Several results are **criteria**: they are equivalent to the conjecture or to part of it, and they are labelled that way, not as progress. A count of rational periodic words, or a statement about their anchors, is never a count of integer cycles.

Notation follows the Main XXIX sections. $T$ is the shortened map. A chronological word $w$ has length $m$ and $s$ ones, with $A=2^m$, $B=3^s$ and $c=P_w(3)$. The accelerated odd map is written $A(y)=(3y+1)/2^{v_2(3y+1)}$ only inside the REDITUS and RO-19–24 notation, where $K_j$ is the gap sum.

### The marked affine signal and its compilers

**Affine signal · PROVED LOCAL (classical conjugacy).** On the actual parity cylinder of $w$,

```math
2^m y=3^s x+P_w(3).
```

This is the CN-01 signal in the table above. [`principia_gandalf` GA-38](../research/2026-12-13/principia_gandalf/ANALYTIC_COLLATZ_ENGINE.md) and [GA-56](../research/2026-12-13/principia_gandalf/NEGATIVE_ACTIVATION.md) show that the relation is necessary and sufficient for $w$ to be the actual word of an integer $x$ of either sign. [RO-01](../research/2026-12-13/principia_rotationis_collatz/README.md) gives the source residue $r_w=-3^{-s}P_w(3)\bmod 2^m$, a bijection between words and residues. This is the classical Bernstein–Lagarias conjugacy, with no priority claim.

**Chebyshev compiler · PROVED LOCAL.** [`principia_gandalf` GA-31–34](../research/2026-12-13/principia_gandalf/CHEBYSHEV_COLLATZ.md) put the signal on the circle.

* $F_n=\prod_{j<n}T_{2^j}=U_{2^n-1}/2^n$ has $F_n'(1)=V_n=(4^n-1)/3$.
* $G_n=\prod_{j<n}T_{2^j}^{3^{n-1-j}}$ has degree $3^n-2^n$ and $G_n'(1)=4^n-3^n$.
* For every word and integer $a\ge1$ the jet compiler $G_{w,a}$ satisfies $G_{w,a}(1)=1$ and $G_{w,a}'(1)=P_w(a)$. It uses only integer harmonics.
* Centered at the affine anchor $x_*=c/(A-B)$, the circle reports satisfy $v^A=u^B$ with one common parameter, and $T_A(V)=T_B(U)$ in cosine coordinates.

These are exact representations. The jet is a single number and does not identify the word. Alternating words with lift $t\ge1$ keep a positive height defect while the normalized slope tends to zero. Reading the derivative gap as proof of capture therefore FAILS (GA-34 crucible).

**The $\mathrm{FUCC}_w$/$\mathrm{SUCC}_w$ algebra · PROVED LOCAL.** [`principia_gandalf` GA-40–41](../research/2026-12-13/principia_gandalf/SUCC_FUCC_ROTATION.md) use the expansion isometry $E_d f(z)=f(z^d)$ and the shift $M_c$ on $L^2$ of the circle:

```math
F_w=E_A^{*}M_cE_B,\qquad R_w=E_B^{*}M_{-c}E_A=F_w^{*}.
```

$F_w$ is the forward (SUCC) pushforward, gated by binary integrality. $R_w$ is the reciprocal (FUCC) predecessor operator, gated by ternary integrality. Summing over the seed-free bank gives $P_m$ with $P_m\lvert x\rangle=\lvert T^m x\rangle$ and $P_m=P_1^m$. On one step $\lVert P\rVert=\sqrt2$, and $P(\lvert3\rangle-\lvert10\rangle)=0$ because both states reach 5. This is an exact compiler of finite chronology. The bank has exponentially many words, so it is not a speedup over direct replay.

**Quarter-turn and boost · PROVED LOCAL.** GA-42 builds the marked lift $V_m=(F_w)_w$, an isometry onto the admitted output sector. Its generator $J_m$ satisfies $J_m^2=-I$ there, so $\exp((\pi/2)J_m)$ is an exact quarter-turn, and four quarter-turns return the marked state. The unmarked $P_m$ cannot replace $V_m$: the merge of 3 and 10 at 5 is the countermodel. GA-43 writes the selected slope as $e^{\eta}$ with rapidity $\eta=s\log3-m\log2$. It boosts an **auxiliary** dual pair by $(q,p)\mapsto(e^{\eta}q,e^{-\eta}p)$, which preserves $qp$. GA-43 itself states that this is 1+1 Lorentz-form algebra on that auxiliary pair, not a physical Lorentz spacetime. In the same spirit the claim audit relabels GA-07's "general relativistic carrier" as a flat Lorentz-form congruence carrier with no curvature. Negative rapidity is **not** integer descent:

```math
\log(y/x)=\eta+\log\left(1+\frac{c}{Bx}\right).
```

The checked counterexample is $x=7$ with word 11101001, $m=8$, $s=5$, $c=347$: the slope is $243/256<1$ and the endpoint is $y=8>7$. The selected descent condition is exactly $A>B$ and $x>x_*$.

**Forward descent projectors · PROVED LOCAL; coverage OPEN.** GA-44's projections $L_m$ select the sources with $T^m(x)<x$. Collatz is **equivalent** to the strong limit $L_{\le T}\to I-\lvert1\rangle\langle1\rvert$ (a criterion). At fixed $m$ the admitted set has natural density $2^{-m}\sum_{s:3^s<2^m}\binom ms$, which tends to one. This is the classical density-one stopping-time mechanism. Density one does not cover every source.

### Fourier rotation, Borel defect and the trigamma observable (RO-01–12)

All results in this subsection are PROVED LOCAL in [the ROTATIONIS README](../research/2026-12-13/principia_rotationis_collatz/README.md) and [CYCLOTOMIC_CLOSURE.md](../research/2026-12-13/principia_rotationis_collatz/CYCLOTOMIC_CLOSURE.md). Universal decay is OPEN.

* **Fourier rotation (RO-01).** The state $\lvert S_m(x)\rangle=V_mF_M\lvert\Phi_M(x)\rangle$ is exactly the marked word ket at every integer. It is an exact **representation**. The inverse bank grows exponentially in $m$, so it is not an efficient algorithm or evidence of a quantum speedup.
* **Least-bandwidth readout (RO-02).** The normalized Fejér kernel is the unique nonnegative cardinal kernel of minimal degree $M-1$. Its projective family is the mixture $\sum_n\mathrm{sinc}^2(x-n)$ over all signed integers, so at a noninteger $x$ every signed integer, including negative ones, has positive weight.
* **Borel defect classification (RO-03).** Let $d_j=1_{b_j=b_{j+1}}$, $D(n,z)=\sum d_jz^j$ and $B(n,z)=\sum d_jz^j/j!$. For $n>0$ exactly one case holds. If $n$ hits the trivial cycle, $D$ and $B$ are polynomials. If it enters another cycle, $D$ is rational and nonpolynomial, and $B$ has exact type 1. If it escapes, $D$ has the unit circle as natural boundary (Pólya–Carlson), and $B$ has exact type 1. This is a criterion for termination, not a growth bound.
* **Survivor gap (RO-04).** A positive seed of bit length $L$ that avoids $\{1,2\}$ through $N+1$ ticks has $\sum_{j<N}d_j\ge(N-8L-6)/7$. Hence $A_n(\rho)=(1-\rho)D(n,\rho)\ge[1-(8L+6)(1-\rho)]/7$. A finite Abel certificate below $1/14$ proves termination of that seed. It is complete only in the semidecision sense.
* **Trigamma Abel observable (RO-05).** The signed continuum is contaminated by $B(-1,t)=e^t$. The repair conditions the sinc² mixture on positive labels, with weights $w_n=8/[\pi^2(2n-1)^2]$, and folds them by $W_{M,r}=2\psi_1((r-1/2)/M)/(\pi^2M^2)$. Collatz **is equivalent to** $\liminf_{\rho\uparrow1}A_+(\rho)=0$ (a criterion). A finite height certificate exists. Its required upper bound is not supplied.
* **Cyclotomic closure (RO-07–12).** In the full-state temporal spectrum the limit is $\nu_*=W_E\,m+\sum_pB_p^1\sigma_p$. Here $m$ is Haar measure, $W_E$ is the escape mass and $B_p^1$ are the cycle-basin masses. Collatz is equivalent to "no nontrivial cycle mass and $W_E=0$". The integer gate is separate from root-of-unity closure: word 100 closes at the rational $1/5$, while the integer 5 with the same word does not close. The exact fixed-point bank at lengths 1–13 contains only $\{1,2\}$. This is a finite calibration only.

### FM carrier and the two critical exponents (RO-13–18, RO-21–22)

[CHEBYSHEV_FM.md](../research/2026-12-13/principia_rotationis_collatz/CHEBYSHEV_FM.md) and [WINDING_PRESSURE.md](../research/2026-12-13/principia_rotationis_collatz/WINDING_PRESSURE.md), PROVED LOCAL within their stated domains.

* **FM carrier (RO-13).** On odd states, with $\alpha=\log_23$,

  ```math
  \log_2y_{j+1}-\log_2y_j=\alpha-a_j+\varepsilon_j,\qquad \varepsilon_j=\log_2\left(1+\frac1{3y_j}\right)>0.
  ```

  Halving is integer winding, multiplication by 3 is the carrier and the $+1$ is positive frequency modulation. Harmonic doubling satisfies $u_{j,2h}=u_{j,h}^2$, so real parts obey $T_2$. The tone $e^{2\pi ih\alpha}$ is never a root of unity.
* **Bandwidth and the two spectral views (RO-14–18).** On distinct states the modulation cost satisfies $\sum_j\lvert e_{j,h}\rvert^2\le16\lvert h\rvert$. Along a *hypothetical* nonrepeating orbit, $\log_2y_j\bmod1$ is equidistributed (a conditional Benford law). In the scalar phase spectrum an escape concentrates on one irrational atom, while in the full-state spectrum it is Haar. Coherence in one instrument is therefore not termination. RO-17 gives $W_E=\eta_{\infty,h}(\{\lambda_h\})$ and a moving-band upper certificate. RO-18 records that an escape has mean gap at most $\alpha$.
* **Critical exponents (RO-21).** The tilted ternary inverse pressure has mean $F(s)^j$ with

  ```math
  F(s)=\frac{3^{s-1}}{2^s-1},\qquad F(1)=F(2)=1,\qquad F(s)<1\ \text{for}\ 1<s<2 .
  ```

  The minimum is at $s_*=\log_2(\alpha/(\alpha-1))\approx1.438$. This is an arithmetic two-exponent law (harmonic and inverse-square). It is a reference contraction over the whole conductor, not a source-selected contraction. For the multiplier analogue $F_q(s)=q^{s-1}/(2^s-1)$, the subcritical interval lies to the right of $s=1$ only for $q<4$ (XC-13).
* **No interchange of the two kernels (RO-22).** The $t=2$ harmonic reference and the $t=4$ inverse-square reference differ. The inverse-square law has total-variation distance to ternary Haar tending to one. Per the claim audit this TV bound is asymptotic only: it is negative for $j\le17$ (reference) and $j\le69$ (conditional source), so the executed rows ($j\le6$) do not exercise it.

### Survivor sieve and minimal sources (RO-19–24 with corrections; REDITUS XC)

* **RO-19–20 · PROVED LOCAL.** Each gap word is one residue class modulo $2^{K+1}$, with minimal source $r_w$. Under the half-cell weights the nonminimal (alias) mass is $A_j=\Theta(3^{-j})$, with explicit two-sided constants.
* **RO-23, corrected.** The claim audit reads RO-23 as a **necessary signature equivalent to the winding ledger**. For $x\le H$ the pressure indicator $1[y_j\in S_j(H)]$ is implied by the winding indicator $1[2^{K_j}\le3^jx(j+1)]$, so the pressure gate filters nothing. The FM band factor is the only non-winding filter. The Haar sparsity bound $3^{b_j(H)}/6^j$ is not below 1 until $j=292$ ($H=63$) and $j=455$ ($H=8191$).
* **RO-24 monotone winding sieve · PROVED LOCAL.** Take odd $M\ge3$ with every positive odd state below $M$ certified to reach 1 (unconditional for $M=3$). The gate $B_j(M)$ requires $M^{i+1}2^{K_i}\le(3M+1)^ix$ for all $i\le j$. Its mass $U_j(M)$ decreases to $W_{\rm bad}$, the source mass of seeds that never reach 1. [XC-02](../research/2026-12-14/principia_reditus/collatz/MANUSCRIPT.md) proves $U_j(M)=V_j(M)+A_j$ exactly for $M\in\{3,5,7\}$; the identity fails for $M=9$. Here $V_j$ is the minimal-source part.
* **Minimal-source reduction, corrected (XC-03 · PROVED; BOUNDARY).** The audit corrects RO-24's "genuine unsolved part" sentence. In fact

  ```math
  V_j(3)\to0\iff W_{\rm bad}=0\iff\text{every positive odd seed reaches }1 .
  ```

  This is a **criterion equivalent to positive Collatz**, not a reduction to a smaller problem. A bad seed of bit length $b$ would give $V_j(3)>c\,4^{-b}$ for all $j\ge\max(1,b-1)$, with $c=8/(3\pi^2)$. XC-01 proves that $x$ is its own minimal source at depth $j$ iff $x<2^{K_j+1}$ iff $A^j(x)<2\cdot3^j$, and that minimality is monotone in $j$.
* **RO-24 finite certificate, corrected.** The bound $Q_{8191,128}<0.000024787765$ is correct. Per the claim audit it is a **PROVED-FINITE calibration**, dominated by the source tail: the tail $n>H$ contributes $2.4742\cdot10^{-5}$ of the $2.4788\cdot10^{-5}$ total. Every odd $x\le8191$ reaches 1 within 96 odd events, so the certificate has no content beyond direct verification.
* **Fixed-source pressure (XC-04 · PROVED, criterion).** For a positive odd seed and $s>1$, summable pressure along its orbit holds iff the orbit is eventually periodic. Fixed-source pressure exclusion is therefore exactly exclusion of divergence for that seed. It is cycle-blind, and positivity is necessary: negative cycles have infinite winding sums. One-directionality is shown by a preserved counterexample ($H=3$, $j=4$).
* **Alias tail.** XC-05–XC-07 and XC-09 (PROVED; XC-07 and XC-09 are criteria) reduce $3^jA_j$ to the 3-adic law $\nu_j$. They then reduce it to the Fourier coefficients of $\nu_j$ at the frequencies $h\,2^{-1}$ (XC-07) and to low-bit uniformity (XC-09). XC-10 certifies $3^jA_j$ in rigorous intervals for $j\le13$ (PROVED-FINITE), with float values to $j=15$ and Monte Carlo to $j=80$ (NUMERICAL). For $3\le j\le13$ every certified interval lies strictly below $2/(3\pi^2)$.
* **XC-C1 · CONJECTURE.** $\lim_j3^jA_j=2/(3\pi^2)\approx0.0675474557$. It is certified only to $j\le13$. It is CONDITIONAL on FSM_4 through XC-08, which also gives an Erdős–Turán/Koksma rate.
* **FSM_4 · OPEN.** This is unit-frequency Fourier decay of the radix-four law, $\max_{\xi\ \mathrm{unit}}\lvert\hat\nu_n(\xi)\rvert\to0$. Equivalently, $\nu_\infty$ on $\mathbb Z_3$ is a Rajchman measure. The REDITUS revision, answering its internal audit, re-cites FSM_4 as the analogue of Tao's Proposition 1.17, **not** of Proposition 1.14 ([XC manuscript](../research/2026-12-14/principia_reditus/collatz/MANUSCRIPT.md)).
* **XC-14 · PROVED (route REFUTED).** The radix-four analogue of Tao's Proposition 1.14 is false. The gap entropy is $(4/3)\log4-\log3\approx0.7498<\log3$, so $\mathrm{Osc}_{m,n}(\nu_n)\to2$ uniformly for $m\le\theta n$ with $\theta<0.3175$, and $\nu_\infty$ is singular. The route "fine-scale mixing implies Fourier decay" is closed for this law. XC-14 does not refute FSM_4.
* **XC-C2 · CONJECTURE (NUMERICAL support only).** The maxima $\eta_n$ decay no faster than about $n^{-1/2}$.
* **XC-11–XC-12 · PROVED; BOUNDARY.** XC-11 is an elementary Markov-type remark: the averaged pressure moment cannot see a set of fewer than $(2^s/(2^s-1))^j$ cylinders. A closed condition admitting every positive-integer word admits every word, including $1^\infty$, the word of $-1$. Adding a height bound reduces such a condition to direct verification.
* **The coercive estimate FAILED (XC §4.1).** Every link in the attempted chain is an identity, a height-monotone constraint replenished by the growth it must forbid, or an average over sources. The ingredient-separation table and the controls below show which properties actually separate positive integers: sign, integrality, multiplier drift and stabilisation. On periodic words stabilisation is equivalent to sign and integrality together. One universal sentence about rational anchors was WITHDRAWN after audit. That drift is necessary for divergence exclusion remains CONJECTURAL.

### Negative and rational anchors, the Hurwitz layer and the sign-resolved partition

* **Anchors · PROVED LOCAL** ([`principia_gandalf` GA-56](../research/2026-12-13/principia_gandalf/NEGATIVE_ACTIVATION.md), [NV-01](../research/2026-12-13/principia_negativorum/README.md)). Every nonzero word has the rational periodic anchor $a=c/(A-B)=p/q$ in $\mathbb Z_{(2)}$. It is integral iff $q=1$, that is iff $(A-B)\mid c$. Its sign is negative iff $s/m>\log2/\log3$. Positive integer cycles need $1/2\le s/L<\log2/\log3$, and negative integer cycles need $\log2/\log3<s/L\le1$. The known negative cycles through $-1$, $-5$ and $-17$ are directly replayed and are not claimed exhaustive. Positive rational anchors such as $1/5$ and $19/5$ are periodic in $\mathbb Z_{(2)}$ but are not integers.
* **Negative shadows · PROVED LOCAL** (NV-02–04, GA-60). A positive start $x=c+2^{kL}h$ follows a negative cycle for $k$ periods to $c+3^{ks}h$. This is finite growing-height support, not an escaping orbit. On each shared prefix the real, binary and ternary ratios $3^{s_j}/2^j$, $2^j$, $3^{-s_j}$ multiply to one. The four basins of $1,-1,-5,-17$ meet every finite binary/ternary report class. The positive target 1 alone already saturates finite support.
* **Complement reflection · PROVED LOCAL** (NV-05). The bit-complement of a nonconstant negative integer cycle word has a positive rational anchor with reduced denominator $q\ge5$. It is never a positive integer cycle.
* **Hurwitz hierarchy, relabelled.** GA-57/58 and NV-06/07 prove the Hurwitz identities $\zeta(-r,\alpha)-\zeta(-r,\alpha+1)=\alpha^r$ and $D_k=\zeta(-1,a_k)-\zeta(-1)=a_k(1-a_k)/2$. The algebra is PROVED LOCAL. The **squared-denominator obstruction** says that a fractional anchor has $\mathrm{den}(D_k)=q^2$ and an integral one has $D_k=0$. Per the claim audit this "Hurwitz detector" is an **exact relabeling** of whether $c/(A-B)$ is an integer. Its input $\alpha_k=j_k/q$ already contains $q$, so it adds no discriminating power. The claim audit also reads GA-57, GA-59 and GA-61's "negative boundary is load-bearing" and "source-derived $\zeta(-1)=-1/12$" as lattice-regularization and normalization identities. They are valid for every $q=1$ anchor of either sign, including the positive $1\leftrightarrow2$ cycle. NV-06's chronological decoder $b_j=-12\,\mathrm{mean}(F)-(\Delta F)_j$, with $F_j=Z_j(-1)$, and its negative-index ladder are exact algebra on any periodic word.
* **Sign-resolved partition · PROVED LOCAL on the rational carrier** ([NV-08–10](../research/2026-12-13/principia_negativorum/PERIODIC_PARTITION.md)). There are exactly $2^L$ rational periodic points of $T^L$ in $\mathbb Z_{(2)}$, split as $N_L^++N_L^-=2^L-1$ plus zero. The counts satisfy

  ```math
  Z_+(z)\,Z_-(z)=\frac{1-z}{1-2z},\qquad \frac{N_L^-}{2^L}\le\left(\frac{97}{100}\right)^L .
  ```

  Consequently $C_+=1/(2Z_-(1/2))\in[0.14315769675226,\ 0.14315769827449]$ (exact rational enclosure) and $R_-\approx0.51764841881$. These are counts of **rational** periodic words. They are not counts of integer cycles, and their normalization cannot be transferred to the integer partition without the missing integer-selection theorem. "Negative-sector contribution" in NV-08 means the exact complement identity.
* **NEGATIVORUM verdict, corrected.** The README's "moonshot SURVIVES" is **NOT SUPPORTED** in its strong form. The four listed items are sign-blind. Fractional negative anchors give the same shadows. The positive target 1 alone saturates finite support. The decoder inverts any periodic word. The $q^2$ seam tests integrality in either sign. The identities themselves remain PROVED LOCAL. The proposed route to positive-cycle exclusion reduces to the classical cycle equation $(A-B)\mid c$.
* **Mixed-moment ledger · PROVED LOCAL** ([`principia_gandalf` GA-50–55](../research/2026-12-13/principia_gandalf/TOTAL_CUCC_CENTER.md)). The transported rails $U_m=(A/B)x_m$ and $V_m=c_m/B$ satisfy $U_m-V_m=x$ exactly. For any source law, $\Phi_m(k,-k)=\mathbb E\,e^{ikX}$. Mixed moments must not be factorized: a shuffled-rail control keeps both marginals and the mean but changes the variance from $1/4$ to $25/36$.
* **Cycle quadratic.** $D_m=r_m^2(y-1)(y-2)$ is at least $(2/9)x^2$ on noncycle prefixes. Its binary norm satisfies $\lvert D_m\rvert_2\le2^{-2m-1}$, and its ternary denominator exceeds $6^{s_m}/(x+1)$.
* **All-place product formula.** For nonzero $D_m$,

  ```math
  \lvert D_m\rvert_\infty\prod_p\lvert D_m\rvert_p=1 .
  ```

  The real, binary and ternary factors alone give the prime-to-6 part of $(y-1)(y-2)$. The product formula is a conserved logarithmic sum on one rational. It cannot close Collatz by itself.
* **GA-49 and GA-54 · PROVED LOCAL equivalences; decay OPEN.** Simultaneous real/ternary agreement for every source, and strong decay of the bounded defect $Q_m$, are each **equivalent** to Collatz.

### UNITATIS UC-J1–4 and UA-05/06 (DISCLOSED; corrections from the claim audit)

[COLLATZ.md](../research/2026-12-14/principia_unitatis_cucc/COLLATZ.md) and [OBJECTIVE_ALGEBRA.md](../research/2026-12-14/principia_unitatis_cucc/OBJECTIVE_ALGEBRA.md). One proof auditor and one refuter found the mathematics sound with the caveats below. Their conclusions agree with the blind REDITUS track ([reconciliation](../research/2026-12-14/principia_reditus/RECONCILIATION.md)).

* **UC-J1 · DISCLOSED, conditional input.** Take a floor $H$ and depth $m=\lceil\log_3H\rceil+L$ for a fixed large $L$. The minimal-representative survivor mass and the unrestricted one are both of order $H^{h-2}(1+\log H)^{-3/2}$, with $h=H_2(1/\log_23)\approx0.950$. Every upper bound rests on the donor ballot estimate SV-1 (4) in [SURVIVORS.md](../research/2026-12-11/oily_macaroni_collatz/SURVIVORS.md), which is sketched and not replayed. The constants depend on $L$, and no onset of $L$ is validated. This is a moving-floor statement only.
* **UC-J2–J3 · DISCLOSED, same input.** Under the conditional law the terminal address keeps all but $O(1)$ bits of the word, on average. The full inverse pressure at the selected endpoint grows at rate $-\log_2F(s)$ up to $O(\sqrt{m\log m})$, in conditional probability only. A pressure bound uniform over all minimal prefixes is REFUTED by $x=2^{m+1}-1$. This is the same family as XC-13's $2^k-1$ row.
* **UC-J4, corrected.** $W_{\rm bad}<0.000013121757$ is a **PROVED-FINITE** rational bound for the RO-20 weights. It uses $\pi>3$, the head certificate (all odd $x<8192$ reach 1) and 7-step winding counts on 36 shells. It carries no long-time content: it implies only that a bad seed exceeds 143.5, which the head certificate already covers. UC-J's "infinite continuation estimate at one fixed floor" (a fixed-floor estimate $\Pr(B_j^0(3))\to0$) is **equivalent** to universal positive Collatz by XC-03. It is a criterion, not a next reduction.
* **UA-05 · DISCLOSED.** Every parity quotient is strongly connected, for multiplier 3 and for the $5x+1$ mutation. A source disconnected from 1 forces dipole cost at least $\lfloor(2M-1)/a\rfloor+1$ at every aperture $M=2^m$, and a strict subthreshold value certifies a finite path. The resulting dichotomy is an equivalent obstruction, as UNITATIS itself states. The $5x+1$ cycle through 13 is connected at every quotient, so finite connectivity alone gives a false positive. The cost bound rejects it for $M\ge13$.
* **UA-06 · DISCLOSED.** Truncation gives rational brackets $R_{m,K}/(1+\eta)\le R_m\le R_{m,K}$. The certificate is one-sided, and a failed certificate at finite height is ambiguous. It is not a faster iteration algorithm.

### Other Main XXX Collatz donors

* **MODULATIONIS #924** ([MD-01–04](../research/2026-12-13/principia_modulationis/README.md), [RADICIS RD-01–09](../research/2026-12-13/principia_modulationis/radicis/README.md), [NEXUUM NX-01–07](../research/2026-12-13/principia_modulationis/nexuum/README.md), [CALORIS CRL-01–09](../research/2026-12-13/principia_modulationis/caloris_relationalis/README.md)) · PROVED LOCAL as labelled, with corrections from the claim audit. The RD-03 and NX-05 headings ("negative odd zeta apertures", "causal horizon", "energy") have no physical reading: the $\zeta$ factor cancels identically, and the horizon is an Abel-discount cutoff. For CRL-05 it is OPEN whether universal termination implies the log-moment condition.
* **QUADRATURAE #915.** [CD-01–07](../research/2026-12-12/principia_quadraturae/CUCC_DESCENT.md) shows that the uniform cross-grade rule density tends to one while no bounded grammar closes. It refutes the step from density one to pointwise coverage, using the Main XXIX valuation bound above. [R4-05/07/08](../research/2026-12-12/principia_quadraturae/RADIX_FOUR_KERNEL.md) are derived from Tao's Proposition 1.14 for the harmonic ($t=2$) geometric-gap law. RO-22 and XC-14 show that this input does not transfer to the inverse-square ($t=4$) law.

### Separation from controls

Any proposed closing estimate must fail on at least one control. The figures come from XC-13 and its census (PROVED-FINITE). $\theta$ is the per-step winding over one period.

| Control | Shares with the positive source | Separated by |
|---|---|---|
| Negative cycles through $-1$, $-5$, $-17$ ($\theta=1.5$, $1.0607$, $1.0094$) | Binary cylinder, ternary gate, work identity, positive cylinder weight, drift | Sign. Negative-shadow consumption is violated, stabilisation fails, and the defect gap fails first at $m=5$, $23$, $125$ respectively |
| Positive rational anchors such as $19/5$ (word 113, $\theta=0.9449$) | All of the above, positivity and the defect gap | Integrality and stabilisation. Within the census ($j\le10$) the only positive integral anchor is 1 |
| $5x+1$ cycles $\{1,3\}$, $\{13,33,83\}$, $\{17,43,27\}$ | Positivity, integrality, stabilisation | Drift ($\log q<2\log2$ fails). Their subcritical interval of $F_q$ lies left of $s=1$ |
| Prefixes $2^k-1$ | Genuine finite windows of maximal pressure $(3/2)^j$ over $k-1$ odd steps | The seed changes with the window length. No single fixed seed with sustained pressure is exhibited |
| Signed continuum at noninteger $x$ | Same bank and kernel | Contains $-1$ with $B(-1,t)=e^t$ (RO-05) |
| Tao's Geom(2) gap law | Same 3-adic construction | Entropy $\log4>\log3$, while the radix-four law has $0.7498<\log3$ (XC-14) |

### Status ledger (Main XXX)

| Result | Status | Source |
|---|---|---|
| Affine signal, Chebyshev compiler, $\mathrm{FUCC}_w$/$\mathrm{SUCC}_w$ algebra, quarter-turn, boost | PROVED LOCAL. Representations, not speedups or descent | [`principia_gandalf` GA-31–43](../research/2026-12-13/principia_gandalf/SUCC_FUCC_ROTATION.md) |
| Forward descent projectors, objective limit, bounded defect | PROVED LOCAL equivalences; coverage and decay OPEN | `principia_gandalf` GA-44, GA-49, GA-54 |
| Fourier rotation, Borel trichotomy, survivor gap, trigamma criterion | PROVED LOCAL criteria; decay OPEN | [RO-01–05](../research/2026-12-13/principia_rotationis_collatz/README.md) |
| FM carrier, critical exponents 1 and 2 | PROVED LOCAL | [RO-13–18, RO-21](../research/2026-12-13/principia_rotationis_collatz/CHEBYSHEV_FM.md) |
| RO-22 TV bound | PROVED, asymptotic; numerically unexercised | [CLAIM_AUDIT](integration/main_xxx/CLAIM_AUDIT.md) |
| RO-23 | Necessary signature equivalent to the winding ledger | CLAIM_AUDIT |
| RO-24 sieve; XC-02 | PROVED LOCAL; PROVED | [WINDING_PRESSURE.md](../research/2026-12-13/principia_rotationis_collatz/WINDING_PRESSURE.md), [XC](../research/2026-12-14/principia_reditus/collatz/MANUSCRIPT.md) |
| XC-03 ($V_j(3)\to0$ iff Collatz) | PROVED; BOUNDARY (criterion) | XC |
| XC-04 (pressure iff eventual periodicity) | PROVED (criterion) | XC |
| RO-24 certificate, UC-J4 bound | PROVED-FINITE calibration | CLAIM_AUDIT |
| XC-14 | PROVED (route REFUTED) | XC |
| XC-C1, XC-C2 | CONJECTURE (XC-C1 CONDITIONAL on FSM_4 via XC-08; certified to $j\le13$) | XC |
| FSM_4 | OPEN | XC |
| Coercive estimate | FAILED | XC §4 |
| NV-01–10, `principia_gandalf` GA-56–60 identities | PROVED LOCAL | [NEGATIVORUM](../research/2026-12-13/principia_negativorum/README.md) |
| Hurwitz detector | Exact relabeling of integrality | CLAIM_AUDIT |
| NEGATIVORUM strong verdict | NOT SUPPORTED | CLAIM_AUDIT |
| UC-J1–J3 | DISCLOSED, resting on SV-1 (4) | [UNITATIS](../research/2026-12-14/principia_unitatis_cucc/COLLATZ.md) |
| UA-05/06 | DISCLOSED equivalent obstruction and finite certificate | [UNITATIS](../research/2026-12-14/principia_unitatis_cucc/OBJECTIVE_ALGEBRA.md) |
| Universal Collatz, nontrivial positive cycle exclusion, divergence exclusion | OPEN | — |

### Next obstruction and checks

1. **FSM_4 is the next obstruction on the alias-tail route.** Prove or refute unit-frequency Fourier decay of $\nu_\infty$, for example a lower bound $\lvert\hat\nu_n(2^{k_n})\rvert\ge c\,n^{-1/2}$ along the maximizing family. Settling FSM_4 would decide XC-C1 only. It does not move universal Collatz, because the minimal-source mass $V_j(3)$ is the conjecture itself (XC-03).
2. Extend the rigorous enclosures of $3^jA_j$ past $j=13$, and compute $\mathrm{Osc}_{m,n}$ exactly for $n\ge14$ to test the threshold $0.3175$ in XC-14.
3. Formalize the XC-13 ingredient classes, or exhibit an ingredient that is sign-sensitive, multiplier-specific and non-closed at the level of one source without factoring through stabilisation.
4. Replace the unreplayed SV-1 (4) estimate under UC-J1–J3 by a cited theorem with explicit uniformity or a replayed proof.
5. Any new closing estimate must be tested against every row of the control table before its status is raised.

The finite receipts can be regenerated with the following commands. They were not run in this documentation pass. The Main XXX rerun of the REDITUS Collatz track exited 0 in 225 s ([REDITUS README](../research/2026-12-14/principia_reditus/README.md)).

~~~sh
PY=python bash research/2026-12-14/principia_reditus/collatz/run_all.sh
(cd research/2026-12-13/principia_rotationis_collatz && python winding_pressure_probe.py && node winding_gate.mjs)
python research/2026-12-14/principia_unitatis_cucc/probes/collatz_pressure.py
~~~

## Main XXXI — exact-transport source-below gate and cycle capacity

Main XXXI adds the Collatz boundary-geometry donor [RENORMALIZATIONIS](../research/2026-12-14/principia_renormalizationis/README.md) (#930, RN-01–74), the integer-cycle strand of [PONTIS EX CUCC](../research/2026-12-14/principia_orbitarum/THEOREMS.md) (#929, OR/CY), and the integration round [SYNTHESIS XXXI](../research/2026-12-14/principia_synthesis_xxxi/MANUSCRIPT.md) (SX). All are PROVED LOCAL; universal positive Collatz convergence remains **OPEN**.

- **Shadow descent (RN-68–74).** The orientation-selected Chebyshev residual is bi-comparable to the 2-adic distance to the capture reference, giving the height-weighted gap `u*|2 x_phase(u)-1| >= 2/9` (odd `u`) and the integer source-below gate `(n-2)^2 4^r > 9 u^2 3^r` (`r>=2`), with compression exponent `1-(log2 3)/2`. Controls `27/31 -> 2308 -> 244` (local, not source-below) and the Mersenne shadow-depth-2 prefixes are retained.
- **Exact-transport gate (SX-01).** `T^r(u) < n` computed from RN-70's closed form strictly dominates the RN-71 gate and extends it to `r=1` (0 dominance violations in 10,566,359 deep events; strict witness `n=3, u=8, r=2`). SX-02 measures the deep near-miss split (89.22% source-below, 2.21% local-only, 8.57% no-descent), quantifying the RN-73 joint growth/deep-agreement wall.
- **Cycle capacity (OR-01–07).** The universal central-node exact-two descent with sharp `5/6` contraction, and the integer-cycle count `Tr(Pi_0 E_l)` via the `D | c(w)` integrality projector (recovering Knight's 2026 high-cycle exclusion). Rational periodic-word counts are **not** identified with integer-cycle counts.

The remaining obstacle is the selected-source growth/deep-agreement estimate: bound the forward height against the attained shadow depth so the gate fires below the source for every seed. See the [Main XXXI frontier](integration/main_xxxi/FRONTIER.md#a-collatz-and-arithmetic-boundary-geometry-930-rn-929-orcy-synthesis-sx) and [claim audit](integration/main_xxxi/CLAIM_AUDIT.md).

## Main XXXII audit notes (2026-12-19)

- **A.1 is equivalent to Collatz in both directions.** Every orbit from n > 2 passes 8 → 4, and T²(8) = 2 < n, so the exact-capture clause already encodes the conjecture. It is a restatement, not a smaller step.
- **CP-05 is proved:** Collatz for every positive multiple of three is equivalent to full Collatz (checked to n ≤ 200,000 as a sanity test). Its row is labelled OPEN only because coverage of the multiples of three is open.
- The SX-02 shares (89.22 / 2.21 / 8.57 %) count events after the orbit has already dropped below n (`exact_gate_probe.py:101-131`), so they do not measure the growth wall.
- Full frontier: [current frontier](integration/main_xxxii/CURRENT_FRONTIER.md) §3.
