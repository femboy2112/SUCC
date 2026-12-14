# What makes the joint observation faithful?

**Question.** After two observers forget different things, what is the smallest record from which we can still lawfully translate, predict and pay to distinguish their reports? A cost belongs to a specified instrument. Even an ideal inverse of that instrument can leave the original source ambiguous.

**Dependencies.** [Main XXIX CUCC](../../../docs/CUCC.md), [FOUNDATIONS](../../../docs/FOUNDATIONS.md), [CP-01–04](../../2026-12-12/principia_completionis/README.md), [CNJ](../../2026-12-11/principia_coniunctionis/CORE.md), [DAEMONIS discussion](../../../docs/CUCC.md#safe-forgetting-under-a-declared-family-of-future-tests). Read-only [GANDALF #921](https://github.com/femboy2112/SUCC/tree/4045a42531935e2a241469dacc722cfac2da7f68/research/2026-12-13/principia_gandalf) GA-01–12, 31, 42–43, 56–59 and [MODULATIONIS #924](https://github.com/femboy2112/SUCC/tree/75666b5b387e74ad40cff807497a024f7afaae4b/research/2026-12-13/principia_modulationis) NX-01–05, CRL-01,09. Results below are DISCLOSED in their stated models. The proofs specialize classical category, conditional expectation, least-norm and Fourier methods. No claim of priority or physical implementation.

## UC-01. A joint object stable under later contacts

Take objects $X$ of marked histories, including legality, origin, actual clock, version, orientation and declared winding. Use a **small** category of lawful deterministic continuations $u:X\to Y$. Totalize partial actions with an absorbing failure value and include legality among tests. At each object list allowed reports $a:Y\to D_a$. Joint effects require an actual joint contact. Predictions, past observations and counterfactuals carry separate labels.

Define
$$
c_X(x)=(a(ux))_{u:X\to Y,\ a\in A_Y},\qquad C_X=c_X(X).
$$
**Universal property.** This is the terminal object among surjective families $q_X:X\to Q_X$ carrying all current reports and a descended action of all continuations, with arrows commuting with the quotients. Equivalently, it is the coarsest dynamically stable refinement. It is faithful on points exactly when the tests after allowed continuations separate points. It is faithful on arrows exactly when distinct parallel continuations differ on some input in at least one downstream test.

**Proof.** Equality of the tuples implies equality after $v$ by indexing at $u v$. Thus $C(v)c_X(x)=c_Y(vx)$ descends. Identity and composition hold on representatives. Every competitor can compute each coordinate from $q_X(x)$ by its continuation followed by its test. The induced $Q_X\to C_X$ is unique by surjectivity and natural by evaluation. The two faithfulness tests follow by applying equality of tuples. If context tags or temporal order are absent from the tests, faithfulness to those marks needs a separate proof.

Full Yoneda uses all incoming probes $\mathrm{Hom}(-,X)$. A natural transformation into $\mathrm{Hom}(-,Y)$ is postcomposition with its value at $1_X$, by naturality on every $f:Z\to X$. UC-01 uses designated outgoing reports after continuations. The Yoneda proof cannot create missing experiments. A fixed finite mask only sees its tested coordinates. For nested finite masks their realized images form an inverse system. The realized tuple embeds, and is onto if $X$ is compact and the coordinates continuous into Hausdorff spaces, by the finite intersection property of closed fibers. Eventually-zero tapes on finite prefixes admit a formal all-ones point without any such realization. Limits do not buy an infinite computation.

**Which structure is earned?**

- A marked step is a span $X\leftarrow E\to Y$. Its converse exists by exchanging legs and reversing the direction mark. Composition takes the pullback of events over the common **full** intermediate state, retaining the path. Associativity holds by the canonical identification with triples. A hidden compatibility restriction must be included at the interface or imposed on the pullback. At an interface compressed to one value, two equal-bit histories 00 and 11 would also permit 01 and 10 if matched just by that value. Binary relations forget multiplicities. Counting or weighting composable paths needs extra data. For a relation $R$, existential image of sets is left adjoint to $B\mapsto\{x:R(x)\subset B\}$ by inclusion. This universal test differs from existential converse at a fork.
- A finite stochastic experiment fixes a conditional joint kernel $p(s,f,t\mid x)$ and prior. Reports of this kernel, including adaptive continuation laws, fit UC-01 as deterministic reports of **laws**. To descend actual stochastic dynamics on classes requires equal transition masses into every destination class for each pair of identified inputs. This condition is necessary by reading out the next class, and sufficient by defining its transition from a representative. A common sample law need not exist for arbitrary pairwise reports. Three fair bits cannot be pairwise opposite almost surely. Even when a law exists it can be nonunique. For a fair bit, $(b,b)$ and $(b,1-b)$ have equal marginals and disjoint joint support.
- In a single experiment, after observing $z=(s,f,t)$, retain $r(z)=p(X=\cdot\mid z)$ on positive-mass outcomes. This is the coarsest deterministic compression sufficient for all **source** predictions. Indicator predictions recover its entries, and summation recovers every prediction. If later probes can query the original mark $t$ even at fixed $X$, this compression need not suffice. A fair independent tag gives a one-point posterior family while the tag itself still has two possible answers.
- For noncommuting quantum tests, use outcome probabilities for each actually implemented instrument and continuation, including disturbance. Treating all sharp values as a pre-existing jointly observable record is an extra hypothesis. See [UA-03–04](OBJECTIVE_ALGEBRA.md) for the operator distinction.

## UC-02. Reverse inference, aliases and real loss

Use finite probability spaces, omit null outcomes and let $K_{y x}=p(y\mid x)$ send $p$ to $q$. The Bayesian reverse is $K^\flat_{x y}=p_x K_{yx}/q_y$. It obeys $(LK)^\flat=K^\flat L^\flat$ with updated intermediate law and $(K^\flat)^\flat=K$. Both follow by cancelling the intermediate mass. This is the finite form of [Fritz on Markov categories](https://arxiv.org/abs/1908.07021). On $L^2(q)\to L^2(p)$ the pullback $U_K g=K^*g$ is contractive by Jensen and the weighted adjoint is posterior expectation of the input function. A measure-preserving deterministic evolution gives an isometry, unitary when invertible modulo null sets with measurable inverse. Its spectral theorem then concerns that operator. General contractions may be nonnormal. For a many-to-one deterministic map, $U_K U_K^\dagger$ projects onto functions constant on realized fibers. A Bayesian sample reconstructs a possible input. Exact reconstruction of each original input requires disjoint output supports across different inputs, directly by the decoder rule.

For a target $Z$ and the **same trial**, let $A$ be accessible, $B$ retained elsewhere, with full input $X$. Assume $Z-X-(A,B)$ Markov. Entropies use bits. Then
$$
I(Z;X)=I(Z;A)+I(Z;B\mid A)+I(Z;X\mid A,B).
$$
The middle term is retrievable by the additional contact. The last term is inaccessible even from the whole output of this specified channel, by the chain rule and data processing. This is destruction relative to that model boundary. A larger environment requires a new ledger. For a fair bit $Z=X$, masking it as $A=X\oplus B$ by an independent fair bit transfers all one bit to the middle term. Erasing the mask from the entire output moves it to the last term. A deterministic recoding of $A$ alone cannot recover it. In a chain of full outputs $V_0=X\to\cdots\to V_k$ conditionally independent of $Z$ given each preceding state, losses telescope as $\sum_i I(Z;V_i\mid V_{i+1})$. A new measurement of the original source breaks that Markov hypothesis.

A compositional **amplitude** ledger is also available. For a contraction $T:H\to K$ retain $D_T h=(I-T^*T)^{1/2}h$ beside $Th$. Their direct sum is isometric. For $S:K\to L$,
$$
I-(ST)^*ST=D_T^2+T^*D_S^2T.
$$
The detailed record $D_T h\oplus D_S T h$ and the single residual $D_{ST}h$ have identical Gram matrices by polarization, hence a unique identifying unitary on their closed realized spans. For three stages the identifications agree on every realized vector, proving coherence there. This offers a **construction** of a retained ledger. Merely observing $Th$ supplies no proof that anyone stored the defect. Conditional expectations along nested partitions recover the NX-02 orthogonal Haar packet law. CRL-01 rotating frames require transporting the projection along with the state. A heat semigroup may lose norm while remaining injective, with unbounded inverse. Neither this squared norm nor a bit count fixes thermal units.

| Role | Typed operation | Information and price |
|---|---|---|
| Frodo | $x\mapsto (x,u(x))$ or witnessed instrument outcome | Keep chronological mark and lawful action cost. A marginal endpoint can alias inputs |
| Sam | Full joint outcome $\to(A,B)$, or $h\to(Th,D_T h)$ | Retain labels or amplitudes, storage and access charged separately. Adjoint decodes an isometry on its range |
| Sméagol | Converse span, $K^\flat$, or UC-03 lift | Record domain, induced law or quadratic budget. Check the candidate by forward replay |
| Gandalf | Source contrast and instrument $\to$ minimum action, probe and viability test | Require available effects, noise calibration and deadline. Price formulas below assume unrestricted linear tests |
| Gollum | Proposed decoder $\to$ equal-reading pair with different targets, or failed source check | An explicit rival refutes that decoder. Lack of a witness proves nothing |
| CUCC | Compose witnessed contacts, retain realized support and chosen quotients | Add actual sequential costs and propagate uncertainty. No assumed independence, zero-cost oracle or physical implementation |

For a deterministic finite ambiguity set and paid exact tests, the minimum worst-case additional cost with horizon $k$ is zero on target-constant cells, infinite on unresolved cells at $k=0$, otherwise $\min_a[c(a)+\max_d V_{k-1}(B\cap a^{-1}d)]$ on nonempty outcomes with allowed tests. The first test and its worst continuation give both inequalities by induction. In the mask example, reading $B$ for one unit versus arbitrary free functions of $A$ costs exactly one when the query exists. With no query the cost is infinite. An algorithmic inverse can exist while its cost is prohibitive. A predictive gain also depends on the target, and physical access remains an independent premise.

## UC-03. Transporting an inverse Hamiltonian through an observer

The following construction lets Gandalf choose a reciprocal **minimum-action** lift without pretending it is the source. Work in finite real coordinates with a prescribed positive semidefinite matrix $H$ on tests. The feasible signed sources are $S_H=\mathrm{ran}\,H$. Set $J_H(\sigma)=\langle\sigma|H^+|\sigma\rangle$ there, $+\infty$ outside. The pole check is essential. A linear report $C$ maps sources forward, effects backward by $C^*$. Preserving every pulled-back test price forces by polarization
$$
H_C=C H C^*,\qquad L_C=H C^* H_C^+ .
$$
For every feasible $\sigma$,
$$
J_H(\sigma)=J_{H_C}(C\sigma)+J_H(\sigma-L_C C\sigma).
$$
For any next report $D$, on feasible outputs $L_{DC}=L_C L_D$, where $L_D$ is built from $H_C$. Thus the hidden terms of any chain telescope, and on lifting back to the original space the residuals are mutually orthogonal in the Green metric.

**Proof.** $\mathrm{ran}\,H_C=C S_H$ follows from the range of $C H^{1/2}$ times its adjoint. Then $CL_C=I$ on feasible outputs. For $v\in S_H\cap\ker C$, $\langle v|H^+ L_C y\rangle=\langle C v|H_C^+y\rangle=0$. Direct multiplication gives $J_H(L_C y)=J_{H_C}(y)$. These yield Pythagoras and the unique least-action lift. Sequential minimization gives the composite minimizer, and each lift preserves its metric by polarization. This proves orthogonality. In GA-12 the equal lift on an $r$-fold cycle covering works because $CHC^*=r H_{\rm small}$. In general an equal lift changes the answer.

For two known hypotheses differing by $\sigma$, admissible pulled-back tests of price at most $b$ attain squared contrast $b J_{H_C}(C\sigma)$ by Cauchy–Schwarz, with test proportional to $H_C^+ C\sigma$ when visible. Worst-case additive error $\epsilon$ requires strict contrast $>2\epsilon$ to guarantee discrimination. This is an acquisition threshold under GA-10's test class, separate from signed correction cost or time spent computing the probe. A bounded-effect constraint can change it.

**Two different reciprocals.** Put $H=\operatorname{diag}p-pp^*$, with $p>0$. On zero-mass sources $J_H(\sigma)=\sum_x\sigma_x^2/p_x$ by solving $Hf=\sigma$. For a deterministic quotient $C$, $H_C=\operatorname{diag}q-qq^*$ and $L_C$ agrees with the Bayesian lift there. For a stochastic $C$ with columns $c_x$,
$$
\operatorname{diag}q-qq^*-H_C
=\sum_x p_x(\operatorname{diag}c_x-c_x c_x^*)\succeq0.
$$
Each summand is conditional noise. Equality holds exactly for deterministic columns, by the diagonal variances. A symmetric binary flip of probability $1/4$ at the fair prior multiplies differences by $1/2$. Its Bayesian reverse multiplies them again by $1/2$, while the minimum-action lift inverts by $2$. If the report counts the random draw as part of the source, enlarge the original probability space before pushing. Even with a deterministic quotient a graph metric can give signed rearrangement. On the unit path $1-2-3-4$, merge 2 and 3. The quotient dipole $(1,0,-1)$ has lifted potential $(1,0,0,-1)$ and lifted source $(1,-1,1,-1)$. A conditional redistribution of that dipole would leave the middle pair untouched. This difference is tested below.

For an accessible treatment of how a genuine positive-integer source can pass through **only connected** finite observers yet retain evidence of a disconnected component, see [UA-05](OBJECTIVE_ALGEBRA.md#ua-05-an-arithmetic-test-on-connected-observers).

## UC-04. Circle, line and the transported generator

Take $z=e^{2\pi i x}$ on $\mathbb R/\mathbb Z$, positive orientation and marked seam $z=1$. In $g=\cot(\pi x)$ the measure is $d\nu=dg/[\pi(1+g^2)]$ and orientation reverses. Pullback $U f(g)=f(\operatorname{arccot}(g)/\pi)$ is unitary to $L^2(\nu)$. With $P=-i\partial_x$, $H=P^2/2$,
$$
UPU^{-1}=i\pi(1+g^2)\partial_g,\qquad
UHU^{-1}=-\tfrac{\pi^2}{2}(1+g^2)\partial_g((1+g^2)\partial_g).
$$
The domains are $U H^1_{\rm per}$ and $U H^2_{\rm per}$. In particular the traces at both infinities agree, and for the second domain so do traces of $(1+g^2)\partial_g f$. These follow by change of variables and periodic Sobolev traces. Thus the inverse on the complement of constants transports exactly, with trace $2\sum_{n\ge1}(2\pi^2 n^2)^{-1}=1/6$. Replacing this operator by free line momentum and its square loses the seam and the spectral gap. For example dilating a fixed unit smooth compact packet to width $a$ on Lebesgue space drives its kinetic energy to zero as $a^{-2}$, while the circle mean-zero gap is $2\pi^2$.

The cotangent lift $q'=F(q),\,p'=p/F'(q)$ preserves $dq\wedge dp$ by differentiation. The corresponding point change on Lebesgue half-densities uses the square root of the **inverse absolute** Jacobian. Real projective matrices of determinant one act by $q'=(a q+b)/(c q+d)$. By the discriminant $\mathrm{tr}^2-4$, elliptic, hyperbolic and nonidentity projectively parabolic actions have respectively no, two or one fixed real directions. Representatives are a rotation, reciprocal diagonal dilation and a shear translating $q$. On the underlying two-vector plane only orthogonal matrices preserve the fixed Euclidean price. More generally $M$ preserves a positive metric $G$ exactly when $G^{1/2}MG^{-1/2}$ is orthogonal. A genuine boost has an eigenvalue of modulus above one and a nontrivial shear has unbounded powers, excluding either. For transport of a contrast by $M$ one should instead push the test form to $M H M^*$ as in UC-03. In GA-43 the affine word $q'=(3^s q+c)/2^m$ still requires the offset, discrete input congruence and legal output. The continuous canonical lift alone cannot pay that debt.

## UC-05. Exact residual orientations of an arithmetic clock bank

For a finite list of moduli $m_i\ge2$ and one underlying **integer** $n$, keep only the unoriented quadratures $\cos(2\pi n/m_i)$, equivalently GA-03 susceptibilities with a separate pole flag. Equality to the measured values means precisely $n'\equiv\pm n\bmod m_i$. Identity of an orientation at a modulus with $2n\equiv0$ is immaterial. On remaining vertices draw an edge $ij$ iff
$$
\gcd(m_i,m_j)\nmid 2n.
$$
Then there are exactly $2^c$ possible residues of $n'$ modulo $M=\mathrm{lcm}_i m_i$, where $c$ counts connected components of this graph. One authenticated sine sign per component is sufficient and necessary among individual-clock sign probes. A seam flag is indispensable if an unavailable chart value can mimic a regular report.

**Proof.** The generalized Chinese remainder criterion is agreement on each pairwise gcd. To see sufficiency, for each prime choose a modulus bearing its largest exponent. The chosen prime-power residues agree with every smaller prescription by pairwise compatibility, then combine across distinct primes. Opposite signs agree at a gcd exactly when it divides $2n$. This forces constant signs along each edge and leaves all other choices free. Flipping an active component changes at least one residue, proving the count. Edge membership is readable from either sign representative. No observation in another component can distinguish a flip. A signed residue still leaves unbounded winding $kM$. On a restricted window intersect the candidate set with the actual admissible lifts before pricing probes.

For $n=1$ and moduli $3,5$ the candidates modulo 15 are $1,4,11,14$. A joint modulus 15 leaves $1,14$ before the single sign test. With $6,10$, shared factor 2 alone pays no orientation. For $2^j$ the active clocks are nested and synchronized. The curvature of $\sin(2^j t)/(2^j\sin t)$ read as minus the second log derivative at zero is $(4^j-1)/3$ by Taylor expansion, the GA-31 binary variance. This scalar loses every orientation. Similarly a phase of exact order $d$ has $\chi=2/[(1-z)(1-z^{-1})]$. For $d=p^a$ the primitive product $\prod(1-z)=\Phi_d(1)=p$ follows from the geometric sum. In a normalized place above $p$, reduction gives $z=1$ in the residue field, and unit-index conjugates have equal valuation by the geometric sum ratio, hence $v_p(\chi)=v_p(2)-2/\varphi(d)$. These place and conductor data cannot split conjugates.

The conjugation loss also affects GA-57's shifted activation clock $0<\alpha<1$. [DLMF 25.11.13–14](https://dlmf.nist.gov/25.11#E14) gives $\zeta(-1,\alpha)=-(\alpha^2-\alpha+1/6)/2$, unchanged under $1-\alpha$, whereas $\zeta(0,\alpha)=1/2-\alpha$ changes sign. The latter requires a **marked** half-ray. Extending a symmetric finite part to a signed winding would be an extra measurement. Neither an activation value nor an orientable chart authenticates a zero seed.

## Tests and exposure

[Exact probe](probes/unitatis_observer.py) and [raw receipt](probes/unitatis_observer.json) test finite matrix identities, masks, quotient lifts, orientation and transport. A disagreement in the lifted source, feasible price, orientation count or sibling arithmetic law refutes that finite instance. The probe enumerates 5,622 residues across all 92 banks with one to three distinct moduli from 2 through 9. It compares actual fibers to sign-component predictions, including the 186 eight-lift fibers. It also checks 125 signed path contrasts and three matrix transports. These are finite observations. A matched chart cannot distinguish shifted lifts. This is a logical counterexample to unauthenticated uniqueness, independent of precision. Next use a declared **positive** restricted effect family and price the first successful joint observation. The unrestricted optimum above remains a bound until the laboratory or arithmetic implementation earns that family.
