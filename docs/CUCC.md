# CUCC and the fellowship

**SUCC × FUCC ∼ CUCC** is the mainline observer contract. Start with a common carrier and ask which distinctions two lawful reports can make together. A matching label can be copied. What licenses the pairing is the record of how each value was obtained from the same event.

This page controls interpretation of the [initial proposal](PRINCIPIA_CUCC.md). The architecture is a definition and research program. The finite quotient, linear algebra, arithmetic and compiler results below have the displayed mathematical hypotheses. Physical realization and the ability of any finite implementation to observe every distinction remain open.

[Foundations](FOUNDATIONS.md) · [Architecture](ARCHITECTURE.md) · [Geometry](GEOMETRY_FRONTIER.md) · [Collatz](COLLATZ_FRONTIER.md) · [π](PI_NORMALITY_FRONTIER.md) · [Weil](RH_HANDOFF.md) · [Book registry](principia/REGISTRY.md)

## One event and three reports

Take a specified set $R$ of marked carrier states or histories. Record source, version, event, legal domain, clock and cutoff, orientation, coordinate basis, raw reading, transport, error and missing mass. Keep realized events, predictions and counterfactuals in distinct ledgers. At a finite aperture write $s:R\to S$ for chronology and $f:R\to F$ for a declared reciprocal report. If either is partial, restrict to their common domain and account for excluded states, or include explicit unavailability symbols. A shared source name does not supply a joint sampling law.

| Type | Input to output | What must be supplied |
|---|---|---|
| SUCC | Legal event to a witnessed forward step or prefix | Clock origin, address, transition and causal availability |
| FUCC | Marked presentation to a converse relation, decoder, adjoint or effect pullback | Specify which operation, its domain and exactly what it recovers |
| Finite CUCC | Common mark $r$ to $c(r)=(s(r),f(r))$ | Realized support, admissible joint effects and common coordinates |
| Anchored CUCC | Same mark to $(s(r),f(r),t(r))$ | Talisman $t$ with history, reliability, calibration and acquisition costs |
| Objective observer | All lawful reports in a declared family to the class of indistinguishable source states | Completeness relative to that family and its contexts |

**Common refinement.** [CONIUNCTIONIS CNJ-01](../research/2026-12-11/principia_coniunctionis/CORE.md) gives $C=\operatorname{im}(s,f)$. Even pairs that agree on a common base can fail to occur. If $s$ and $f$ factor through $q$, equality of $q$ implies equality of $c$, so $q(R)\to C$ is well-defined and unique. The symbol $\sim$ records this compatibility construction. Neither independent sampling nor categorical equivalence follows.

**Objective completion.** [COMPLETIONIS CP-03](../research/2026-12-12/principia_completionis/README.md) takes a specified complete family $\mathcal A$ of admissible reports, including operational contexts, admissible transitions and joint effects. Define

$$
r\equiv r' \quad\Longleftrightarrow\quad O(r)=O(r')\ \text{for all }O\in\mathcal A,
\qquad C_{\rm obj}=R/{\equiv}.
$$

The same factorization proof gives the least informative common refinement. It recovers $R$ iff the family separates states. For finite $J\subset\mathcal A$ take the realized image $C_J$. Coordinate restrictions form an inverse system. Singleton restrictions show $C_{\rm obj}\hookrightarrow\varprojlim_J C_J$ is injective. Its image consists precisely of families jointly realized by a single $r$. On eventually zero binary sequences the all-ones family passes every finite test and lies outside the image. Keep such formal boundary points separate. Incompatible sharp observables require context-indexed statistics.

A deterministic $T$ descends iff equal reports have equal next reports, including legality. For stochastic dynamics require equal pushed laws on report classes. For a finite carrier refine by finite legal transition words until stable. Each strict refinement increases the number of classes, hence there are at most $|R|-1$. Observing the refined report may require further access. Equivalence of dynamical categories would also need coherent arrow and composition maps.

### What reciprocal construction guarantees

[CP-01, CP-02 and CP-04](../research/2026-12-12/principia_completionis/README.md) distinguish five questions.

1. **Constructibility.** For a presented $E\subset X\times Y\times M$, exchange the first two coordinates and reverse the orientation label. This compiles an enumerator for $E^{\rm op}$ and conversely. Applying it twice restores the marked relation. Other proposed codecs need both algorithms and their domains. An endless search may never decide that a fiber is empty.
2. **Invertibility.** On counting $\ell^2(\mathbb N_0)$ the successor shift has $S^*S=I$ and $SS^*=I-|0\rangle\langle0|$. Its bounded double adjoint recovers $S$. The boundary remains. At a finite truncated top there is also a top defect. Unbounded double adjoints require domain and closure hypotheses.
3. **Recoverability.** The complete zero-based code $n=pq+r$, $0\le r<p$, reconstructs $n$. The native [positive clock](../observational_succ/reciprocal_succ_fucc.py) uses $n-1=p(q-1)+r$. Carry increments $r$ or resets it and increments $q$. Separately $V_p^*|n\rangle$ is $|n/p\rangle$ on multiples and the zero vector elsewhere. Erasing $r$ loses $p$ possibilities per complete block. Finite labeled prime valuations reconstruct positive integers by multiplication and are computable by trial division. Unlabeled divisibility permits swapping 2 and 3.
4. **Tractability.** The compilation gives no equal time, memory, precision or query cost. Compare equal budgets and record the journal.
5. **Usefulness.** For finite laws recoverability of a deterministic code means injectivity on support. A recoding $F=g(S)$ gives $I(Y;F\mid S)=0$ even if it simplifies computation. With two independent fair source bits $S=A,F=B$, the gain is one bit for $Y=B$ and zero for $Y=A$. The second reading requires fresh source contact.

## Relational degrees and the three wavefronts

For finite realized edges $E=C$ orient the bipartite incidence matrix $B$ from $S$ to $F$. On signed arrays with counting inner product, two edge laws agree marginally iff their difference lies in $W=\ker B$. The kernel of $B^*$ consists of constants on each connected component, giving

$$
\dim W=|E|-|S|-|F|+\#\text{components},\qquad
P_W=I-B^*(BB^*)^+B.
$$

SVD gives this projector and $B^*B P_W=0$. A forest has no such contrast. A nonzero real contrast permits small opposite perturbations of a strictly positive law. A particular boundary law may be unique. An accessible effect $z$ sees a contrast $d$ iff $\langle z,d\rangle\ne0$. A signed vector needs a baseline to become a probability perturbation. A change of inner product changes the projector. See [CNJ-02–04](../research/2026-12-11/principia_coniunctionis/CORE.md).

For triples take the actual three pair-sum maps stacked as $M$. The pure three-way sector is $\ker M$, of dimension $|E|-\operatorname{rank}M$. On complete support only, it is the tensor product of three zero-sum spaces. The even and odd parity laws on a binary cube agree on every pair. Removing one vertex kills this contrast. [SOCIETATIS SO-01 and SO-04](../research/2026-12-11/principia_societatis/COLLATZ.md) realize all eight cells with positive odd seeds, two-step valuation sum, endpoint modulo 3 and seed modulo 5 restricted to 0 or 1. They compare ensembles of seeds. No orbit sampling law is inferred.

### Three orders of activation

[ACTIVATIONIS](../research/2026-12-09/principia_activationis/WAVEFRONT.md) and [DIAGONALIS DG-111–117](../research/2026-12-12/principia_diagonalis/THREE_ACTIVATION_WAVEFRONTS.md) support the following local results.

* **SUCC** exposes positive addresses through $N$. **FUCC** opens divisor channels $2\le d\le D$, each with local address $q\ge1$. Joint events are $(n,d,q)$ with $n=dq\le N$. The sets increase in both cutoffs and generate nested record filtrations. Their count is $\sum_{2\le d\le D}\lfloor N/d\rfloor$. Taking the mixed first difference gives $1_{D\mid N}$. Composite $d$ denotes a labeled product. Keep the successor channel separate.
* **Transport.** Uniform steps in $q$ arrive at $d,2d,\ldots$ on SUCC. Two channels first coincide at their lcm. For odd Collatz endpoint $y$ coprime to 3, a different reciprocal clock $t$ produces $x_t=(2^{k_0}4^t y-1)/3$, with $k_0=2$ for $y\equiv1\bmod3$ and 1 otherwise. Retain $x_t\le H$ and $k_0+2t\le K$. For $t>u$, factoring the difference gives binary depth $k_0+2u$ and ternary depth $v_3(t-u)$ by lifting $4^{t-u}-1$. The projection of this front is exponentially spaced.
* **CUCC** tracks simultaneous availability and the rank of new joint contrasts. On $N$ consecutive source indices $h$ observed modulo $A,B$, for $0\le N\le\operatorname{lcm}(A,B)$, the rank equals $\max(0,N-A-B+\gcd(A,B))$. For coprime $A\le B$ the first $B$ edges form a forest. The next $A-1$ edges connect the $A$ classes by the cycle of adding $B$ modulo $A$ with one link removed. Further edges contribute one mode each. For gcd $g>1$, split into $g$ congruence classes, each reaching its coprime tree threshold by $N=A+B-g$. Beyond one period declare whether parallel marks are retained. On a full $2^a\times3^b$ period the mixed characters of exact conductors $2^i,3^j$ have dimension $2^i3^{j-1}$ for $1\le i\le a,1\le j\le b$. Partial support need not resolve those characters.

In a **shortened** Collatz parity word of length $m$ with $s$ odd steps, put $P=2^m,G=3^s$. The least residue $v\in[0,P)$ has endpoint $z\in[0,G)$. To see the upper bound inductively, appending a bit chooses a lift with endpoint $z$ or $z+G$ before the next step. Each is below $2G$, so the even update gives a value below $G$ and the odd update at most $3G-1$. The shared report runs through $(v+Ph,z+Gh)$ for $h\ge0$, excluding source zero. Cut it at both height bounds before applying the rank law to the two normalized quotients. These are alternative lifts of one word.

At $A=2,B=3$, starting at $h=0$, row-major labels are $0,4,2,3,1,5$. The binary and ternary marginal supports fill after 2 and 3 observations, connectivity arrives at 4 and the two cycles at 5 and 6. A rectangle-first scan admits one cycle after 4. Thus the order requires the declared scan. The [gate](../research/2026-12-12/principia_diagonalis/PENTADIC_GATE_COMPILER.md) sends $a=3q+c=2d+r$ to $a'=3r+d$, so $2a'=a+5r$. Labels 0 and 5 remain distinct. The radix carry $c_0=0$ computes $3x$ and $c_0=2$ computes $3x+2$.

[DG-118–121](../research/2026-12-12/principia_diagonalis/CUCC_EISENSTEIN_ROOTS.md) identify the two integral generators
$L=(1,-1,0,-1,1,0)$ and $R=(0,-1,1,0,1,-1)$.
For $u=L-R,v=L+R$, the difference $(0,-2,2,0,2,-2)=2R$ recovers twice the second primitive rectangle. Their birth basis $L,R$ has Gram matrix $\begin{pmatrix}4&2\\2&4\end{pmatrix}$, giving the scaled $A_2$ lattice. The gate permutation $U=(1\ 3\ 4\ 2)$ fixes 0 and 5. Direct pairing gives the identity matrix of $\langle L,UL\rangle,\langle L,UR\rangle,\ldots$ so its compression to $W$ is the inverse Gram matrix, with eigenvalues $1/2,1/6$. The full gate satisfies $U^4=I$. Compression after every step gives a different evolution. Neither implies selected descent.

### Can a marginal observer recover the hidden rectangle?

**Main XXIX corollary of DG-105, DG-116 and DG-118, proved locally.** In the fixed six-cell chart, both initial marginals and **only the ternary marginal after one gate** determine every initial weight. This uses the same marked ensemble on both sides of the isolated permutation, with no deletion, carry reset, reweighting or intervening gate. It gives a finite answer to the joint-access question in CNJ-04.

Let $p_0,\ldots,p_5$ be arbitrary real weights in row-major order. Measure the initial top row mass $r$, initial column masses $C_i=p_i+p_{i+3}$ and final column masses $D_i=(Up)_i+(Up)_{i+3}$ for $0\le i<3$. Since $U|a\rangle=|\pi(a)\rangle$ with the permutation above, $D=(p_0+p_1,p_2+p_3,p_4+p_5)$. The reconstruction is triangular.

$$
\begin{aligned}
p_2&=r-D_0,& p_3&=D_1-p_2,& p_0&=C_0-p_3,\\
p_1&=D_0-p_0,& p_4&=C_1-p_1,& p_5&=C_2-p_2 .
\end{aligned}
$$

Check total masses, the remaining reported entries and nonnegativity before accepting a probability law. If every measured scalar differs from its true value by at most $\epsilon$, successive triangle inequalities in that order give coordinate errors at most $(2,3,4,5,6,3)\epsilon$. This is a sufficient stability bound.

Equivalently, the last ternary readout sends $mL+nR$ to $(-n,n-m,m)$, with trivial kernel. The last **binary** readout alone sees only $2(m+n)$ in its top row, missing $L-R$. Omitting the first binary readout leaves $(1,-1,1,-1,1,-1)$ invisible to both ternary reports. Small perturbations of the uniform law along each missed direction give distinct actual probability tables with identical restricted data. These are controls for the readout family.

For a general known linear transfer $K$, initial marginal map $M$ and later probe $N$, the surviving ambiguity on signed weights is exactly $\ker M\cap\ker(NK)$ by subtraction. For a restricted law class intersect with actual pair differences. The next result evaluates this map on adjacent gates with a shared carry. The isolated inverse proves no availability of repeated measurements on a single selected path.

### What survives a whole ripple of gates?

**Main XXIX · PROVED LOCAL for the DG-105 gate.** Suppose a $k$-bit register and an initial trit have an arbitrary joint law. Run the gate once per bit, least significant first, keeping each output bit in place and passing the trit to the next gate. At every stage, including both endpoints, observe the distribution of the **entire binary register** and separately the distribution of the current trit. Keep the ensemble, weights, clock, basis and gate orientation fixed. These reports do not pair the two values, or identify individual samples across stages.

At width one these data determine the law by the preceding inverse. **At every width $k\ge2$ exactly one signed direction remains invisible.** A single additional joint event resolves it at all widths. This provides an exact access test for [CNJ-02](../research/2026-12-11/principia_coniunctionis/CORE.md) on the [DG-105 ripple](../research/2026-12-12/principia_diagonalis/PENTADIC_GATE_COMPILER.md).

Let $M=2^k$, with input address $0\le x<M$ and trit $c\in\{0,1,2\}$. Store a signed difference of laws in the order $j=3x+c$. The invisible direction consists of the following four rows repeated $M/4$ times, each row indexed by the initial trit.

$$
\begin{array}{c|rrr}
x\bmod4 & 0 & 1 & 2\\\hline
0 & -1 & 1 & 0\\
1 & 0 & 1 & -1\\
2 & 1 & -1 & 0\\
3 & 0 & -1 & 1
\end{array}
$$

**Proof by the arithmetic of the partially written register.** After $t$ steps put $w=2^t$ and $a=3(x\bmod w)+c$. The binary and trit labels then equal

$$
Y_t=w\lfloor x/w\rfloor+(a\bmod w),\qquad C_t=\lfloor a/w\rfloor .
$$

Indeed each step replaces the next bit $q$ and incoming trit $d$ by $r,d'$ with $3q+d=2d'+r$. Summing these identities at their binary place values proves the formula, including the untouched high bits. Therefore within each consecutive aligned block of $3w$ weights, the binary marginal sums the three consecutive length-$w$ chunks coordinatewise. The trit marginal sums each chunk across all blocks.

First impose only the binary constraints, meaning that all these coordinatewise sums vanish. At width two, stage zero imposes zero row sums. At stage one the even and odd sums in each pair of rows vanish, forcing equal middle entries in the pair. At stage two the four sums at stride four then give the following general form, with free $d,e,b_0,b_1$ and $i=0,1$,

$$
p_{2i,\bullet}=(d-b_i,b_i,-d),\qquad
p_{2i+1,\bullet}=(e,b_i,-e-b_i).
$$

In detail, had the parameters $d,e$ varied between the two pairs, the sums at residues 0 and 1 modulo 4 would give $d_0-d_1=0$ and $e_1-e_0=0$. The other two sums give the same conditions. The middle chunk of the full vector is $(b_0,-e-b_0,d-b_1,b_1)$ and hence determines the entire vector. Now impose the trit constraints. At stage zero they give $b_0+b_1=0$ and $d+e=0$. At stage one the first trit sum is $2d$, so $d=e=0$. The last trit sums vanish by substitution, leaving the displayed table times $b_0$.

For induction, suppose at width $k\ge2$ the binary constraints alone leave a four-dimensional kernel determined by its middle chunk. At width $k+1$, the first $k+1$ sets of binary constraints, stages $0$ through $k$, act separately on the two halves $A,B$ indexed by the high bit. Write each in three length-$M$ chunks, with $A_0+A_1+A_2=B_0+B_1+B_2=0$. At the last stage the two halves of the binary sum are

$$
A_0+A_2+B_1=B_1-A_1,\qquad A_1+B_0+B_2=A_1-B_1 .
$$

Thus $A_1=B_1$, forcing $A=B$. Conversely every such repeated vector qualifies. Its new middle chunk $(A_2,A_0)$ determines $A_1=-A_0-A_2$, proving the induction for the binary kernel. Each earlier trit sum is twice the old one. The final trit sums are pairwise sums of the three old final trit sums. Hence the full invisible space repeats exactly the width-two direction. This proof uses real signed weights.

**What one extra observation buys.** Write $v$ for that repeated table. For $0<\delta\le1$, the distinct probability laws $p^\pm_j=(1\pm\delta v_j)/(3M)$ have identical recorded marginals. Yet the joint event “initial bit at place $2^1$ is zero and initial trit equals 1” has signed sum $M/2$ on $v$, hence probability difference $\delta/3$. Its probability identifies the missing coefficient without a shrinking contrast as width grows. This requires an actual pairing. If the input trit is fixed and known, the initial binary marginal already determines the input law. The ambiguity concerns a general ensemble with uncertain incoming carry. It gives no randomness or descent result for a fixed Collatz seed.

**Finite replay.** Run the following with Python 3 and assertions enabled. It constructs the observations by gate execution, compares the arithmetic formula at every step, and uses rational row reduction to check the two ranks, hidden direction and added probe. The finite test is independent of the induction argument.

~~~python
from fractions import Fraction as Q

def rank(rows):
    basis = {}
    for row in rows:
        v = {j: Q(1) for j in row}
        while v:
            i = min(v)
            s = v[i]
            if i not in basis:
                basis[i] = {j: a/s for j, a in v.items()}
                break
            for j, a in basis[i].items():
                w = v.get(j, 0) - s*a
                if w:
                    v[j] = w
                else:
                    v.pop(j, None)
    return len(basis)

for b in range(1, 8):
    M = 2**b
    binary = [[] for _ in range(M*(b+1))]
    trit = [[] for _ in range(3*(b+1))]
    for j in range(3*M):
        x, c = divmod(j, 3)
        y = x
        for t in range(b+1):
            w = 2**t
            a = j - 3*w*(x//w)
            assert (y, c) == (w*(x//w) + a % w, a//w)
            binary[t*M+y].append(j)
            trit[3*t+c].append(j)
            if t < b:
                q = (y//w) % 2
                c, r = divmod(3*q+c, 2)
                y += w*(r-q)
    rows = binary + trit
    assert rank(binary) == 3*M - (3 if b == 1 else 4)
    assert rank(rows) == 3*M - int(b >= 2)
    if b >= 2:
        v = [-1, 1, 0, 0, 1, -1, 1, -1, 0, 0, -1, 1]*(M//4)
        anchor = [3*x+1 for x in range(M) if x % 4 < 2]
        assert all(sum(v[j] for j in row) == 0 for row in rows)
        assert sum(v[j] for j in anchor) == M//2
        assert rank(rows + [anchor]) == 3*M
print("Widths 1 through 7 passed")
~~~

## The fellowship as a typed protocol

[SOCIETATIS](../research/2026-12-11/principia_societatis/README.md) assigns leadership by investigative function. [ANULI](../research/2026-12-11/principia_anuli/CORE.md) assigns names to registers and readouts. Preserve both by specifying the role at each use.

| Role | Lawful operation | Failure control |
|---|---|---|
| Frodo | Advance the actual forward register or check a supplied word | Preserve the starting mark and all branch predicates |
| Sam | Hold the talisman, transcript, clocks, anchor and error bounds. In ANULI this includes the retained reciprocal register | A deterministic copy adds no independent contact |
| Sméagol | Guide a reciprocal search. In ANULI read the path-adapted joint syndrome | Check the proposed preimage by forward replay |
| Gollum | Diagnose a misleading or uninformative readout, including a misaligned joint basis | Separate mismatch, absent access, persistent alias and true local decorrelation |
| Ring | Record exactly which blind fiber or recurring signature survives the chosen test | A zero syndrome can hide a wrong state. Periodicity is a separate dynamical claim |
| Gandalf | Audit viability, supply a missing lawful transport or schedule intervention | No hidden-world deadline or unrestricted halting oracle |

**Intervention rule.** Maintain an information state containing the surviving worlds, controller, transcript, budget and time. An authenticated deterministic answer intersects the candidate set with its answer fiber. Empty means conflict. A singleton identifies the candidate under the source contract. Otherwise seek a lawful separating probe or return ambiguity. If the true state is retained, at most $|V|-1$ strict reductions are possible from a finite set $V$. Lack of a splitting probe can stop progress earlier.

For finite deadlines with safe sets $S_t$, terminal objective $V_T=S_T$ and complete nonempty successor sets $F_t(v,a)$ for each available action, compute

$$
V_t=\{v\in S_t:\exists a,\ F_t(v,a)\subseteq V_{t+1}\}.
$$

Backward induction gives the winning states. Wait while waiting is available and every outcome remains viable, then take a witnessing intervention. This gives the latest safe first intervention on the waiting history. Two indistinguishable worlds with incompatible exact deadlines refute a stronger guarantee. A model that omits the losing successor can return a false certificate. [TEMPESTIVITATIS TE-01–03](../research/2026-12-11/principia_tempestivitatis/INTERVENTION.md) also gives the sharp modular resolution test. On $N$ consecutive candidates $x_0+Dj$ straddling a monotone cut, a fixed residue modulo $q$ resolves the predicate for all outcomes iff $q/\gcd(q,D)\ge N$. Any shorter period admits two indices one period apart across the cut.

**Projection repair.** For fixed finite orthogonal compatibility and anchor projectors $P,Q$, intersection projector $R_0$ and $c=\|QP-R_0\|$, [SO-02](../research/2026-12-11/principia_societatis/CORE.md) and TE-02 give

$$
H_G=2I-P-Q\ \ge (1-c)(I-R_0),\qquad
\|(QP)^k-R_0\|=c^{2k-1}\quad(k\ge1).
$$

On the complement the angle between ranges bounds $\|P+Q\|$ there by $1+c$. Equality in both projection contractions would force a common vector, hence $c<1$ in finite dimension. Squaring the sweep norm reduces it to the norm of the $(2k-1)$st power of $(Q-R_0)(P-R_0)(Q-R_0)$. For calibrated sweeps and tolerance $\eta$ take the first $k$ meeting the inequality $c^{2k-1}\le\eta$. Reject annihilation. The bound gives neither a uniform gap over growing apertures nor source identity. This dissipative repair, the incidence Green operator and relative unitary dynamics have different generators.

### Worked alias and a legitimate repair

For a **positive odd accelerated** word $w=(a_1,\ldots,a_m)$, $K_j=\sum_{i\le j}a_i$, write $A=2^{K_m},B=3^m,C=\sum_{j=0}^{m-1}3^{m-1-j}2^{K_j}$. [CNJ-05–09](../research/2026-12-11/principia_coniunctionis/COLLATZ.md) give $Ay=Bx+C$. The exact cylinder $x\equiv B^{-1}(A-C)\pmod{2A}$ forces odd integral endpoints at every prefix by reducing the numerator at each binary depth. The two accelerated branches generate the virtual affine group on $\mathbb Z[1/6]$ with scales $2^r3^s$. Virtual inverses do not preserve those cylinders automatically.

For a fixed legal word, all positive odd pairs differ by $(2Aq,2Bq)$ because $A,B$ are coprime and endpoint differences are even. For $w=(1,2)$ both $(11,13)$ and $(27,31)$ pass. The anchor $x\bmod5$ splits this pair but misses translation by five periods. With reported odd endpoints and syndrome $D=A\tilde y-B\tilde x-C$, the even error on $x$ is $-B^{-1}D\bmod 2A$. A certified $|e_x|<A$ identifies it. Alternatively use the even lift of $A^{-1}D\bmod B$ with $|e_y|<B$. Knowing that *some* bank is reliable without specifying which can leave two answers.

[FIDELITATIS FD-01–03](../research/2026-12-11/principia_fidelitatis/FAULTS.md) treats unknown errors. Pull every observed affine residue back to $q$ only when its multiplier is a unit. Suppose $q$ lies in a certified interval of $W\ge2$ consecutive integers, with $k$ pairwise coprime moduli $M_{(i)}$ in increasing order, at most $t$ bad and $e$ erased. Worst-case unique correction holds exactly when

$$
k>2t+e,\qquad \prod_{i=1}^{k-2t-e} M_{(i)}\ge W .
$$

A pair of different coordinates agreeing on a given subset exists iff the product of its moduli is less than $W$. Thus the maximum agreement count gives minimum Hamming distance $d$, and $d>2t+e$ is necessary and sufficient by splitting disagreements between two candidate transcripts. The mismatch-energy gap is at least $d-2t-e$ under the contract. For width 4, banks 3, 5, 7 and one arbitrary fault, coordinates 0 and 3 are already confusable. A false interval can return a confident wrong answer.

[FD-04–07](../research/2026-12-11/principia_fidelitatis/SURVIVORS.md) protect swaps between $(1,1,1,2)$ and $(1,1,2,1)$ in end-aligned blocks with $2^{K_j}<3^j$ at all prefixes. Unique least valuations give binary visibility from the first differing gate and ternary visibility from the last. These are different seed cylinders. Anti-concentration and averaged primitive power hold under the specified tilted reference with weights $2^{-sK_m}$ on that strict prefix language, $0\le s\le-\log_2(1-1/\log_2 3)$. A uniform law on $o(3^q)$ consecutive residues of diverging length has small atoms and first coefficient tending to modulus one. A selected-source transfer needs its own likelihood and frequency bounds.

**Halt relay.** [DG-100](../research/2026-12-12/principia_diagonalis/WAVEFRONT_FELLOWSHIP.md) gives a sharp use of the height guard. If $x+1\le2^{m+1}$, then $y+1\le(3/2)^m(x+1)\le2B$. Oddness and $y\equiv A^{-1}C\bmod B$ identify the endpoint. In particular $y=1$ iff $C\equiv A\bmod B$ under this word and height contract. [NORMAE CYCLI NC-01–03](../research/2026-12-12/principia_normae_cycli/COMPLETION.md) instead pull 1 back to $\xi_m=(A-C)/B$. The difference $x-\xi_m=A(y-1)/B$ vanishes 2-adically along every actual infinite journal. If $m\ge1$ and $y\ne1$, then $y\ge5$ and $Ay/B>x$, so the real gap exceeds $4x/5$. Neither check guarantees a successful future word. [TE-04–06](../research/2026-12-11/principia_tempestivitatis/COLLATZ.md) give terminating lifts of every finite valuation word. Even the rare-event alarm fires for the terminating seed 27.

### Direction depends on the instrument

[DIODORUM, DI-01–03](../research/2026-12-12/principia_diodorum/README.md) separates four questions. Is the reverse path legal? Can the observed endpoint recover the other report? What does it cost? Does the construction commute with the requested limit? A marked converse alone settles none of them. For instance the one-sided successor on counting space has an adjoint, but the product of the shift with its adjoint misses the origin.

For the full integral lattice $by=ax+c$ with $a,b>0$ coprime, write $(x,y)=(x_0+bh,y_0+ah)$. Modulo $M$ the pair identifies $h$ modulo $M$. The first report determines only $h\bmod M/\gcd(M,b)$, and the second determines only $h\bmod M/\gcd(M,a)$. These moduli have lcm $M$. Thus the smallest fixed alphabet for recovering $y$ given $x$ has $\gcd(M,b)$ symbols. Each first-report fiber has that many distinct second reports. Storing the quotient index attains the bound. Reversal costs $\gcd(M,a)$ symbols. Restricted support can lower the costs. Under uniform $h$ the two conditional expectations project onto Fourier indices divisible by the respective gcds. They commute in that reference law. The joint report can carry modes missing from both linear spans.

On a marked shortened Collatz word with $t$ ticks and $w$ ones, differences change valuation by $-t$ at 2 and $+w$ at 3. At $M=2^u3^v$ the two alphabets have sizes $2^{\min(t,u)}$ and $3^{\min(w,v)}$. These formulas cancel the additive term. Sam still needs the actual signal and lift for replay. A sign reversal on the binary valuation vector for BBP seed differences supplies no conjugacy of the selected states. See [synchronous modular reachability](COLLATZ_FRONTIER.md#a-common-clock-for-all-admissible-modular-endpoints) for many reachable words at one vector.

### When a parity mark controls a ternary readout

[SEMICONDUCTORUM, SC-02](../research/2026-12-12/principia_semiconductorum/README.md) gives a specific projection on a **uniform** input modulo $3^k$. The fixed parity word with $s$ odd ticks identifies the input up to translations by the subgroup of order $d=3^{\min(k,s)}$. Conditional expectation preserves the character of index $h$ exactly when $d\mid h$. Even on this reference model do not compose projections as if they were arithmetic transitions. At modulus 9 the index 3 survives two applications of the same one-step projection. It fails for two consecutive odd steps, since the composed endpoint has a larger kernel. The actual observer needs both the source word and the changing carrier map. For independently sampled controller bits the character survival probability is a binomial tail under the fair law. The selected Collatz history requires its own law. See [the finite return calculation](GEOMETRY_FRONTIER.md#what-a-finite-hidden-sector-has-to-return) before interpreting the loss as permanent.

### Safe forgetting under a declared family of future tests

[DAEMONIS, DM-01–07](../research/2026-12-12/principia_daemonis/README.md) gives a finite counterpart of relative objective completion. Two states can share a deterministic summary only if every allowed future experiment sees the same trace. In a finite marked deterministic system include unavailable moves, costs and mandatory labels, then refine by successor classes until stable. The resulting class $Q$ updates autonomously. Any exact summary $R$ determines $Q$, so $H(X\mid R)\le H(X\mid Q)$ under the declared law. A newly admitted action can separate formerly equivalent states. A fixed finite horizon also needs its remaining time recorded.

**Nonuniform packing extension to DM-03.** Fix a retained report $y$. Suppose the positive conditional history masses are $p_1\ge\cdots\ge p_d$, and the coarse cells have microscopic capacities $c_1\ge\cdots\ge c_m$ with total at least $d$. Require exact decoding from the microscopic state and $y$. Allow arbitrary routing and reuse across different retained reports, with no marginal constraints, locality condition or extra key. Fill the largest cell with the largest masses, then the next largest with the next masses, and continue. This minimizes the conditional entropy of the coarse output, **including among randomized encoders**.

Indeed the microscopic supports for different histories are disjoint by exact decoding. Any $j$ coarse cells can touch at most $\sum_{i=1}^j c_i$ histories. Their total mass is at most the sum of that many largest $p_i$, capped at one. The indicated deterministic packing attains every upper bound simultaneously, with nonincreasing cell masses. Its probability vector majorizes every competitor. Concavity of $-t\log t$ gives the minimum. Average the minima over $y$. The conclusion is about visible uncertainty. Preserving a prescribed background distribution is another optimization problem.

**Bath support correction to DM-01.** With a Gibbs bath of fixed alphabet, the cardinality obstruction as written needs full **joint** input support on the Cartesian product of the system support and bath alphabet. Independence and a full-support bath suffice. Full bath marginal alone does not. Take a fair bit $X$ and a two-state flat bath $B=X$. The permutation $(x,b)\mapsto(x\mathbin{\mathrm{xor}} b,b)$ sends the supported pairs to $(0,b)$ and is globally invertible. The system forgets a bit, the bath marginal is unchanged and the initial mutual information pays exactly that bit. The corrected entropy balance is the one in the manuscript with its initial correlation term. No physical heat unit is assigned to an arithmetic experiment.

**Anchor control.** Affine charts transport both the origin and the metric. A loop with identity derivative can translate the origin. Compare $2(3x+1)$ with $3(2x)+1$. A spanning-tree test must verify both the fixed point and the Gram equation on each fundamental loop. For the BBP recurrence, changing the initial state by $16^{-N}$ changes the unwrapped history yet agrees on all circle reports from tick $N$ onward. Likewise an equal inverse-branch lift preserves relative entropy under a common decoder while multiplying the Green discrepancy by $b^{-2}$ per lift. These are explicit alternatives to selected-source whitening.

[Finite tests](integration/main_xxix/VALIDATION.md#future-tests-and-the-hidden-record) · [A native retrieval clock](COLLATZ_FRONTIER.md#how-long-a-ternary-label-can-disappear)

## What the programmable layer computes

[SPECULI SP-01–03](../research/2026-12-11/principia_speculi/MIRROR.md) identifies absolutely summable configuration coefficients with generating series. Increment is multiplication by $z$, the zero test is evaluation at zero and the positive decrement is $(f(z)-f(0))/z$. The coefficient norm is $\ell^1$. For substochastic kernels, push states forward and pull bounded effects backward. The effect pullback reverses composition. Routes merging at one label add their coefficients.

[CIRCUITUS CI-01–02](../research/2026-12-11/principia_circuitus/RAILS.md) realizes two counters on the Fourier modes $r2^a3^b$ with fixed $r>0$ coprime to 6. On finite Fourier sums $U_p^*HU_p=p^2H$ for $H=-\tfrac12\partial_x^2$. Norm preservation does not conserve this energy. For a finite acyclic proof computation, include a failure leaf for rejected mass. If $d_v=f_v-\sum_{e:v\to w}K_e^*f_w$, cancellation of incoming and outgoing terms yields

$$
\langle\mu_{\rm root},f_{\rm root}\rangle
=\sum_{\rm leaves}\langle\mu_l,f_l\rangle
+\sum_{\rm internal}\langle\mu_v,d_v\rangle .
$$

Charge all residuals and unprocessed mass before passing to any limit. For [CI-07](../research/2026-12-11/principia_circuitus/WEIL.md), the signed completed Weil form on real smooth compact tests with both pole moments zero splits as $\|Af\|^2-\|Bf\|^2$. Positivity would give the well-defined contraction $Af\mapsto Bf$ by the norm inequality. Constructing it on every required support remains open. Adding a fake positive weight at 6 changes the form by $-2w\|u\|^2$ on its two-bump test.

[INSTRUCTIONIS IN-01–03,07](../research/2026-12-11/principia_instructionis/INSTRUCTIONS.md) supplies two label encodings for $L$ instructions. Use $n=c2^a3^b5^i$ with $\gcd(c,30)=1$, or $n=2^d c2^a3^b+i$ with $\gcd(c,6)=1$, $2^d\ge L$, $d\ge1$, $0\le i<L$. The first tests the exact 5-valuation. The second subtracts $i$ and requires exact division by $2^d$ to a positive quotient. Both execute increment, guarded decrement with separate zero/positive jumps and absorbing halt. The classical universality input in IN-01 requires these operations, writable unbounded registers and time. An isolated $U_{16}$ and its adjoint preserve each closed radix rail, so cannot supply $U_2$ or $U_3$. No universality follows for a fixed Collatz orbit, a finite device or all mathematical proofs.

**Mark every branch.** For partial injections $B_j$ with disjoint domains, $\psi\mapsto\sum_j B_j\psi\otimes|j\rangle$ is isometric on the admitted subspace. Without marks the counting $\ell^2$ norm of the pushforward equals the square root of the maximum predecessor count by orthogonality of rows. For shortened Collatz this is $\sqrt2$ since 3 and 10 both reach 5. For odd acceleration the norm is unbounded. On $\ell^1$ the killed pushforward $K$ remains contractive. [IN-04–06](../research/2026-12-11/principia_instructionis/RESOLVENT.md) give mass $1-r^\tau$ for the normalized Abel occupation $(1-r)(I-rK)^{-1}e_x$ when the hitting time $\tau$ is finite, and 1 otherwise. Escape can lose all fixed-coordinate mass. Powers of two keep the global operator norm at 1 for every $0<r<1$. A total computable sufficient Abel rate for all halting programs would decide halting by bounding $\tau$.

### Implementation map

| Source and regression | Admitted interface | Boundary |
|---|---|---|
| [cucc](../observational_succ/cucc.py) · [tests](../tests/test_cucc.py) | Context, CouplingSheet, exact rational pushforward, cycle rank, odd word and suffix arithmetic | The context is a declaration. Recovered offset need not identify every letter |
| [cucc_fellowship](../observational_succ/cucc_fellowship.py) · [tests](../tests/test_cucc_fellowship.py) | ResidueGuard, unit pullback, protected gate skeleton and visibility | Requires independently paid word, width and fault budgets |
| [cucc_instruction](../observational_succ/cucc_instruction.py) · [tests](../tests/test_cucc_instruction.py) | Prime labels 2, 3. Decrement arguments are zero target then positive target. Retain branch index for inversion | A zero ket is represented by Python None. The killed branch can remove mass |
| [cucc_vacuum](../observational_succ/cucc_vacuum.py) · [tests](../tests/test_cucc_vacuum.py) | Literal BBP rails, exact interval exchange and relative digit table | Supply all clocks and exact rational data. The finite kernel alone gives no limiting rate |
| [ANULI lab](../research/2026-12-11/principia_anuli/anuli_core.py) · [tests](../tests/test_principia_anuli.py) | Shortened journal, parity portrait, Weyl overlaps and fixed-depth controls | Historical cyclic block results use $2L\le n$. For longer blocks wrap repeatedly |
| [PORTARUM lab](../research/2026-12-11/principia_portarum/portarum_core.py) · [tests](../tests/test_principia_portarum.py) | Counter indices 0, 1. Decrement arguments are positive target then zero target. Explicit emit port | Translate syntax before comparing with IN-01. Use radix $\ge2$ and units for multiplicative orders |

[Boundary regressions](../tests/test_cucc_boundaries.py) cover partial words and streams, zero-mass or negative probability tables, long cyclic windows and invalid multiplicative orders. Materialize finite programs once per transfer. A killed state cannot exempt the suffix from validation. The table distance is from the uniform *rectangle*. Interpreting it as dependence alone requires both marginals to be uniform.

These are opt-in reference instruments. The finite programs check declared models. Source authentication, physical preparation and a complete objective observer are outside their API.

## Audit of competing readings

These scope corrections govern uses of the original manuscripts. The claims below distinguish proved identities, imported theorems, finite observations and open estimates.

### ANULI and the path basis

* **AN-01–02, local with a sign and chart correction.** For $Z|x\rangle=\omega^x|x\rangle$, $X|x\rangle=|x+1\rangle$ and $\omega=e^{2\pi i/d}$, the phases of $Z\otimes Z^{-1}$ and $X\otimes X$ cancel under interchange. Their $d^2$ Bell eigenvalue pairs are distinct. Conjugating the second register by $U_\alpha|x\rangle=|\alpha(x)\rangle$ makes the first observable's exponent **$s-\alpha^{-1}(f)$**, by applying $U_\alpha^*$ first. The classical residual $f-\alpha(s)$ has the same zero set but need not give the same nonzero label. At $d=5,\alpha(x)=2x,s=0,f=1$ they read 2 and 1 respectively. The zero-syndrome support agrees with a path graph. The syndrome alone does not retain every paired label. For the special mirror $\alpha(x)=-x$, common Weyl monomials satisfy $2i=2j=0\bmod d$, giving intersection dimension one for odd $d$ and four for even $d$. The two shared parity bits describe this mirror comparison. Correction of a known Weyl displacement uses the transpose identity on the maximally entangled state. Dephasing changes the joint spectrum and cannot be undone by local unitaries.
* **AN-03–05, local vs conjectured.** [Binary portrait](../research/2026-12-11/principia_anuli/COLLATZ.md) writes $Q_n(x)_j=x_j\oplus g_j(x\bmod2^j)$. For uniform input, conditioning on lower bits gives zero off-diagonal cross-covariance and diagonal $\varepsilon_j/4$, where $\varepsilon_j$ is the mean of $(-1)^{g_j}$. The two low bits agree for $n\ge2$. The journal is bijective, so the pair still has $n$ bits of mutual information. Small measured linear correlation cannot certify independence. The ternary recursion is exact, while asymptotic bias and Walsh decay (AN-C1) remain conjectured. An eventually zero input ray must represent a **positive** seed in the Collatz reformulation. The all-zero ray is fixed.
* **AN-06–07, scope.** [Horizon](../research/2026-12-11/principia_anuli/HORIZON.md) bounds the limsup repeat ratio for an irrational digit tape by its irrationality exponent minus one. The π exponent is an external input. A logarithmic repeat bound is **not necessary** for normality. In a normal tape overwrite $\lfloor\sqrt{2^k}\rfloor$ consecutive digits by zeros at positions $2^k$ for $k\ge4$. Through position $N$ only $O(\sqrt N)$ digits change, preserving every fixed block frequency, while starts $2^k,2^k+1$ share a superlogarithmic run. Periodicity implies zero entropy rate. The converse fails, as witnessed by the sparse growing-gap output of PT-03 under its limiting block law. The dyadic normality criterion requires fair one-digit frequencies **and** asymptotic independence of adjacent length-$2^k$ blocks for every fixed $k$. Doubling length and marginalizing proves sufficiency.
* **Regression boundary.** At the [authored ANULI helper](https://github.com/femboy2112/SUCC/blob/6f23b7a849c7c05c8167bed4018bc7b25865b7d7/research/2026-12-11/principia_anuli/anuli_core.py), a single copied prefix was too short on cyclic tape 0101 at $L=3$. It counted six defective product cells. The two possible triples 010 and 101 alternate, so exactly four joint cells differ from the product. This tests the wrapping rule independently of the historical short-window examples.

### PORTARUM and the distinction between an operator and a state

[PT-01–05](../research/2026-12-11/principia_portarum/THEOREMS.md) import Coburn and Wold for a proper isometry. This transfers operator identities within that generated algebra. A particular orbit functional on continuous circle functions is extra data. The programmed coefficient intertwiner still needs the explicit SP-02 calculation. Uniform finite-window prediction success for every fixed window and predictor follows from word normality. Conversely a biased limiting word law on a subsequence gives a winning conditional-most-frequent-symbol predictor, inducting from length zero. Arbitrary side information and unbounded precision real registers fall outside that test.

Constant and growing-gap outputs refute normality from programmability. Even with a promise of infinite output, a general normality decider would decide halting. Emit a zero at each simulated step and switch permanently to a computable normal tape on halt. This uses universality and existence of a computable normal tape as imported in PT-03. At $q\uparrow1$ use **radial Abel weight** $(1-q)I_w(q)$ for the word generating function. A complex-analytic residue requires additional continuation hypotheses. Eventual zero output can even give a polynomial with no poles.

**PT-06(a,d) correction.** The [STREPITUS audit](../research/2026-12-11/principia_strepitus/FRONTIER.md) distinguishes $t_k=r_{k+1}$ from the completed orbit. The zero-seeded recurrence first gives $\{t_0\}=2/15$, while $\{\pi\}=2/15+T_1$. The periodic experiment sums $k=1,\ldots,K$ after the even transients, beginning at $n=K+2$. It omits $\{16^nt_0\}=2/15$. A translation can change star discrepancy. The reported $P_K(D_K^*)^2<1$ covers $5\le K\le8$. The lcm of rail orders is a joint period and may exceed the scalar period. A full frozen period does not represent the moving source. PT-07 supplies no new positivity or physical conclusion.

### An actual joint observable for the π campaign

Use the [source passport](principia/SOURCE_PASSPORT.md) and [proof spine](principia/PROOF_SPINE.md). With $b=16$ and $n\ge1$,

$$
r_n=\frac4{8n-7}-\frac2{8n-4}-\frac1{8n-3}-\frac1{8n-2},\qquad
U_0=0,\quad U_n=16U_{n-1}+r_n,\quad
z_n=\{16^n\pi/16\}=\{U_n+T_n\}.
$$

Keep the full rational state, history and carry. The genuine tail satisfies $0<T_n\le(8n+1)^{-2}$. [VG-01–03](../research/2026-12-11/principia_vacui_generationis/GENERATION.md) accept a Haar input in the disjoint intervals $[16^{-n},(1+r_n)16^{-n})$. Their total length is $\pi/16$ by BBP. The $k+1$ unresolved hexadecimal cells after $k$ digits comprise one threshold per past force and the zero cell. [CONFLUENTIAE CF-01–04](../research/2026-12-11/principia_confluentiae/README.md) also uses a separate auxiliary bank. Conditioning on the clock alone and conditioning on every consumed bit have different costs. [VG-04](../research/2026-12-11/principia_vacui_generationis/NOISE.md) approximates independent replicas at favorable clocks. Lattice phase survives that approximation.

For $n$ uniform on $[B,2B)$ and independent Haar $u$, let $v=\{u+U_n\}$. Both marginals are Haar for **any** tape, even a constant one. The lawful relative character is

$$
\mathbb E\exp(2\pi i h(v-u))=B^{-1}\sum_{n=B}^{2B-1}\exp(2\pi i hU_n).
$$

[VG-06](../research/2026-12-11/principia_vacui_generationis/COUPLING.md) identifies the Pearson divergence of $(u,\lfloor bv\rfloor)$ from its product law with the primitive tent statistic. For $m\ge b$ equal bins of $u$ the divergence loss is at most $b^2/(2m)$. The primitive statistic misses divisible frequencies on arbitrary snapshots. For the **completed** orbit multiplication by $b^j$ shifts the window and costs at most $2j/B$ on a Fourier mean. The corresponding raw-to-completed cost at fixed $h$ is at most $2\pi|h|/(8B+1)^2$. [IN-08](../research/2026-12-11/principia_instructionis/ABEL_BBP.md) gives the Abel version and chronological transfer. [SO-07–09](../research/2026-12-11/principia_societatis/NORMALITY.md) retain the fractions edited and erased. The three-digit sum-zero control defeats merely pairwise checks.

[ROTATIONIS TERNARIAE](../research/2026-12-11/principia_rotationis_ternariae/README.md), [DEALBATIONIS](../research/2026-12-11/principia_dealbationis/README.md) and [RESTITUTIONIS](../research/2026-12-12/principia_restitutionis/README.md) progress from special ternary windows to joint moving local observations at 3, 5 and the three Fermat primes 17, 257, 65537. Retain the finite leading-residue certificates and declared excluded clocks. An omitted-7 rational completion preserves these projections while changing the source. Computing and uncomputing the workspace can also leave any prescribed diagonal phase. For a retained cycle with target character $\chi_\ell$ and residual $g$, setting $g=\overline{\chi_\ell}$ gives maximal bias. The signed test is $\mathbb E_d\chi_\ell(d)g(d)$, transported with its actual cycle phase before aggregation. [RS-06](../research/2026-12-12/principia_restitutionis/SELECTED.md) is a mode identity. Its real selected bound remains open.

## Next discriminating checks

1. Compare complete radix reports, residue erasure and a fresh lawful source query on the same marks. Demand exact round trips for the complete code, documented alias fibers after erasure and target-specific information gain only with new contact. A copied source label must fail external calibration.
2. Carry the two signed birth rectangles through neighboring gates on literal shortened words, retaining trit append, terminal carry, width and seed. Compare the full gate with repeated compression, translated endpoint aliases and long growth prefixes. Require a well-founded terminal certificate on each selected source before claiming coverage.
3. Test an arithmetic estimate of the selected real complement against the omitted-7 shadow and the conjugate-character lock. Charge discarded mass and calibration errors. An upper bound that ignores both controls cannot establish TARGET PS.

Record contact, source adequacy, probe access, tool-relative discrimination, commitment, shared provenance and phase calibration separately. Report missing access or indistinguishability at a declared aperture explicitly. None of these diagnostics is a truth probability.
