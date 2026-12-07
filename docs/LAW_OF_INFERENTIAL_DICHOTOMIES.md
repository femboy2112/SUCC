# The Law of Inferential Dichotomies

**Leah's proposed law.** A reasoner who treats two named explanations as an exact binary choice owes a proof that they are complements in the declared space of possibilities. A reasoner who selects one from an observation also owes a proof that the observation distinguishes the two. Both obligations are relative to what counted as a possible cause, including the relevant context and source interpretation.

Classical excluded middle applies to every proposition, including an explanatory proposition. The additional move is replacing its negation by a *named rival*. A disjunction permits overlap. Two alternatives intended as an exclusive decision carry a stronger obligation. The phrase *causal reverse dual* has a precise reading below: an effect is pulled back to its compatible causes, and universal and existential claims on that inverse fiber are Boolean duals.

## 1. What each inference costs

Let the nonempty set $X$ comprise the admissible histories or models under the declared premises. Interpret the explanations $P,Q$ by freely specified subsets $A,B$ of $X$. Put $G=X\setminus(A\cup B)$ for the uncovered cases and $O=A\cap B$ for the cases satisfying both.

| Intended classical inference throughout $X$ | Exact condition | Refuting witness |
| --- | --- | --- |
| $P\lor Q$, equivalently $\neg P\Rightarrow Q$ | $G=\varnothing$ | A case where neither applies |
| $Q\Rightarrow\neg P$, equivalently $P\Rightarrow\neg Q$ | $O=\varnothing$ | A case where both apply |
| Substitute $Q$ for $\neg P$ in every propositional context | $B=X\setminus A$ | A case in $G\cup O$ |

**Proof.** A point of $X\setminus A$ missing from $B$ is precisely a point of $G$. A point of $B$ lying in $A$ is precisely a point of $O$. Hence $B\mathbin{\triangle}(X\setminus A)=G\sqcup O$. Equal interpretations of $Q$ and $\neg P$ preserve truth under each Boolean operation and thus in every propositional context. Conversely the context consisting only of the substituted proposition tests equality itself. Exact complementarity allows an empty side. If *two genuinely possible explanations* are claimed, each side additionally needs a witness.

For an exhaustive but overlapping example take $X=\{a,b,c\}, A=\{a,b\}, B=\{b,c\}$. Eliminating $P$ selects $Q$, but observing $P$ leaves $Q$ possible. For disjoint but incomplete explanations use $A=\{a\}, B=\{b\}$ on the same $X$. Collecting evidence against $P$ at $c$ also leaves $Q$ false. Restricting $X$ to $A\cup B$ makes exhaustiveness a premise. Any application to a broader source class must justify that restriction or represent the residual cases.

These are classical set statements. Even constructively, a supplied proof of $P\lor Q$ and of $\neg(P\land Q)$ yields $Q\leftrightarrow\neg P$ by cases. In the other direction an asserted $Q\leftrightarrow\neg P$ alone gives $P\lor Q$ only with $P\lor\neg P$ (decidability for that proposition). [Stanford Encyclopedia of Philosophy, *Disjunction*, §2.1](https://plato.stanford.edu/entries/disjunction/)

## 2. What reversing a causal relation actually gives

Fix an admissible intervention or policy $i$. Let $R_i\subseteq X\times Y$ record which effects or transcripts each cause can generate. For a reported $y$, its feasible causes are $F_y=\{x:(x,y)\in R_i\}$. Retain only feasible outcomes $Y_*=\{y:F_y\ne\varnothing\}$ for inference. An empty fiber reports incompatibility of the evidence and premises. This is the transcript construction of [Principia Book I, PO-D1](principia_observatoris/01_source_observer.md).

For $A\subseteq X$ define
$$
\mathsf{May}(A)=\{y\in Y_*:F_y\cap A\ne\varnothing\},\qquad
\mathsf{Must}(A)=\{y\in Y_*:F_y\subseteq A\}.
$$
Then $\mathsf{Must}(A)=Y_*\setminus\mathsf{May}(X\setminus A)$. Indeed all compatible causes belong to $A$ exactly when no compatible cause belongs to its complement. This gives the causal reversal a quantifier and a domain without assuming a unique inverse cause. For a genuine partition $A,B$, the possible-effect sets always cover $Y_*$ and their overlap is the exact ambiguity set. A classifier of every realized transcript exists iff this overlap is empty. If two different causes on opposite sides can both produce the effect, either assigned label makes an error on some compatible execution. Otherwise the unique side of its nonempty fiber defines the classifier. For a deterministic evidence map $f$ this is [Principia PO-K1 applied to the binary target](principia_observatoris/03_knowledge_proof.md). For a single effect use exactly the same test on its own fiber. [Prior SUCC may/must resolver](../research/2026-11-07/driven_pinbed_observability/PROTOCOL_AND_TRUTH.md) · [Pearl, *Probabilistic and Causal Inference*, identification](https://ftp.cs.ucla.edu/pub/stat_ser/ACMBook-published-2022.pdf)

The causal relation also has a forward–backward adjunction. For an effect constraint $E$ let $R_i^\forall(E)$ comprise the causes whose every possible effect lies in $E$. For any $A\subseteq X$, its forward image $R_i[A]$ lies in $E$ exactly when $A\subseteq R_i^\forall(E)$, by expanding the two quantifiers. This statement concerns the fixed relation and interventions. An inverse inference about a realized effect uses its nonempty fiber above. Naming these maps specifies the sense in which “reverse” is causal.

Additional jointly executable observations shrink the feasible fibers. With fixed labels, each pair of opposite explanations sharing the original evidence must be split by the combined transcript. A menu of counterfactual interventions on a single destructively measured system need not produce their joint transcript. Book III gives a three-state example in which every pair is separable by some probe yet no policy on one copy decides the target. For competing observation dictionaries take the disjoint union of their admissible worlds *before* computing the fibers. SUCC's identity/flipped-bit example has a perfect decoder for each known dictionary and no common decoder until calibration. An omitted rival dictionary is a source-adequacy ($\sigma$) issue; an unresolved distinction within the admitted class is toolkit-relative ($\phi$). A geometric, biological, or physical source interpretation requires its own evidence. [SUCC CL-01 and calibration control](../research/2026-10-13/TLICA_GENIE_SELF_ANCHOR_GAUGE.md)

## 3. An exact finite error budget

Assume $X$ is finite and the evidence $f:X\to Y$ is deterministic. Supply explicit nonnegative weights $w_x$ with total one. Write $w(S)=\sum_{x\in S}w_x$. Score a forced answer correct only when its named explanation is uniquely true. Put $A_0=A\setminus B$ and $B_0=B\setminus A$. Then the least possible error over every binary decoder of $f$ is
$$
w(G)+w(O)+\sum_{y\in f(X)}
\min\{w(F_y\cap A_0),\ w(F_y\cap B_0)\}.
$$
Every answer fails on $G\sqcup O$ under this scoring rule. In each remaining fiber choosing $P$ loses the mass of $B_0$, while choosing $Q$ loses the mass of $A_0$. Optimizing each fiber separately proves the formula and attains the bound. Randomizing the forced answer gives a convex combination of the two losses and cannot decrease their minimum. Refining evidence decreases the sum weakly because $\sum_i\min(a_i,b_i)\le\min(\sum_i a_i,\sum_i b_i)$. The gap and overlap terms persist under observation refinement if the source class and the two predicates remain fixed. Zero error for all worlds is equivalent to zero measured error with full-support weights. The formula is a weighted decision loss for this scoring convention; a policy accepting either label when both apply has a different loss. No distribution on source explanations is implied by LEM.

## 4. Can locally valid binary partitions share one global pair of names?

Suppose $X$ is covered by finitely many nonempty observation contexts $C_i$. Each carries an actual local binary labeling $c_i:C_i\to\{0,1\}$. If the two names can be freely exchanged within each context, there is a global binary labeling agreeing up to such exchanges exactly under two conditions.

1. On each nonempty overlap $C_i\cap C_j$, the difference $c_i(x)\oplus c_j(x)$ is constant, say $e_{ij}$.
2. Around every cycle in the graph of nonempty overlaps, the XOR of the $e_{ij}$ is zero.

**Proof.** A compatible choice of exchanges $s_i\in\{0,1\}$ requires $s_i\oplus s_j=e_{ij}$ on each edge. Summing around a cycle yields zero. Conversely fix $s$ at one root of each connected component and propagate it along paths with those edge differences. Zero cycle sums make the result path-independent. The functions $c_i\oplus s_i$ agree on all overlaps, hence define a function on their union. The only remaining freedom is one simultaneous exchange per connected component. If names already have absolute semantic meanings, the allowable exchanges must also respect those anchors. This is the signed-graph balance criterion, applied to explanatory labels. [Harary, *On the notion of balance of a signed graph*](https://doi.org/10.1307/mmj/1028989917)

For example, take the overlapping contexts $(x,y),(y,z),(z,x)$ and assign local labels $(0,1)$ in each ordered pair. All three local partitions satisfy coverage and exclusivity. Each overlap requires a flip, and the three flips sum to one. A single global binary label cannot express all three declared distinctions. If the distinctions must be retained, at least three global labels are needed, and three suffice. This conclusion uses the premise that each edge records *different explanatory labels*. Merely being able to tell two sources apart experimentally does not require them to have different explanatory labels.

SUCC already proved the closed-walk criterion and exhibited the odd triangle in MCD-05/06. Its earlier executable independently enumerates the same 729 signed four-vertex graphs (393 consistent, 336 obstructed). Here the edge signs come from the explanatory names on the actual context overlaps. The common graph counts reproduce that earlier result. MCD-04 also gives the existing empty-fiber control needed for the causal reading in §2. [Generative choice and descent](CLAIM_SUPPLEMENT_META_CHOICE_DESCENT.md)

## 5. Audit the alternative in the π problem

For $x\in[0,1)$ let $T(x)=16x\bmod1$ on the circle. Let $\mathcal V(x)$ be the set of weak subsequential limits of the empirical orbit probabilities. Compactness makes this set nonempty, and every limit is $T$-invariant by telescoping. Real base-16 normality is equivalent to $\mathcal V(x)=\{\lambda\}$ for circular Lebesgue probability $\lambda$. Thus the exact rival is
$$
\exists\nu\in\mathcal V(x)\quad\nu\ne\lambda .
$$
Specifying a periodic or concentrated limit as the sole explanation for failure leaves a gap. Take independent base-16 digits with probabilities $p_0=1/8$ and $p_j=7/120$ for $1\le j\le15$. The pushforward digit law is invariant, atomless and has full support (every digit cylinder has positive mass; any nested point cylinders have mass at most $(1/8)^k$). Typical orbits have zero-digit frequency $1/8$, and all word frequencies equal their products: split the occurrences of each fixed word by starting position modulo its length to apply the strong law to disjoint digit blocks. Countably many words suffice. Typical points therefore have a unique nonuniform limit. Another mechanism occurs when successive runs of digits 0 and 8 each dominate the total preceding length, alternating forever. The empirical laws at alternate run ends approach the distinct fixed-point masses at $0$ and $8/15$: for fixed $r$, all except the past and the final $r$ positions start with $r$ identical digits. Thus even existence of a single limiting law needs proof when claiming a particular failure mechanism.

These are witnesses for the space of radix orbits. The authentic zero-seeded BBP path selects one particular real endpoint. Its clock-recovery theorem identifies a cutoff and allows replay; an exhaustive arithmetic proof must exclude every non-Haar empirical subsequential limit on that selected path. A local clock permutation or a hostile rival obtained by changing the forcing cannot settle that global quantifier for $\pi$. [Original clock/replay theorem](../research/2026-12-06/interferentia_decimal_place/BINARY_PREFIX.md)

**Status and falsification.** Sections 1–4 are finite or set-theoretic deductions under their stated hypotheses, including existing SUCC target factorization and classical signed-graph balance. Section 5 gives general countermodels and the exact open source question. The finite [probe](../research/2026-12-07/inferential_dichotomies/inferential_dichotomies_probe.py) checks covered-but-overlapping, disjoint-but-incomplete, infeasible, ambiguous and transported-label cases. A missing source model, incompatible causal intervention, unanchored dictionary, or unequal pair of explanations on one feasible fiber can invalidate a proposed application.

[Application and proof receipts in the π research packet](../research/2026-12-07/inferential_dichotomies/README.md)

## 6. Which observer can resolve the alternatives, and at what depth?

Fix a class of source laws, a family of allowed measurements, and a competing explanation. Saying that *each rival has a distinguishing measurement* has quantifiers ∀ rival ∃ measurement. Promising a decision at one prescribed resolution requires an instrument that works for every eligible rival. Even a pair of genuine complementary explanations can have identical readouts at a given resolution. Multiple matching readouts from the same law still leave that law in the feasible fiber.

There is an exact radix example. Observe the joint leading words of a carrier, its residual and their sum through any fixed depth r, the sub-bin carry, and all joint input character frequencies in a fixed finite box. One stationary model produces independent Haar strands and a Haar sum. A second stationary model matches **all** of these measurements exactly and always produces a periodic sum. Its two strands each look Haar individually and share four bits per hexadecimal digit in the entropy-rate limit. The witness for the second model can always be found at some finite resolution once that model is specified. The construction gives a different model when the measurement bank is enlarged. Both models concern possible arithmetic processes; identifying the one selected by a particular recurrence requires a source-specific argument. [Exact periodic-word construction](../research/2026-12-07/ordinal_carrier/COMPLETE_FINITE_MASK.md)

For the actual BBP chronology a further distinction is measurable. Re-pairing primary and residual times within the same observation cell preserves both individual observed laws. On a nonnormal shell subsequence, a positive fraction of the true pairs would realize an event exponentially rare under that re-pairing. A third hypothesis can retain extensive paired information while producing a uniform sum. Consequently the alternatives “independent” and “nonnormal” leave a gap even at infinite depth. [Same-cell test and positive-copy control](../research/2026-12-07/ordinal_carrier/CONDITIONAL_SHUFFLE.md)

The authentic recent-injection split supplies a second application. The deep carrier, the fresh same-prime injections, and all other prime sectors are arithmetically defined. Even a strict gap between their denominator sizes leaves a third possibility: the fresh and outside channels can each look independent of the carrier when viewed alone and jointly determine its cancellation. The two standalone explanations therefore fail to cover the feasible models. Conditional likelihood after the other channel is read measures exactly the omitted case. [Source decomposition and two-prime control](../research/2026-12-07/ordinal_carrier/RECENT_INJECTIONS.md)
