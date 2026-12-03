# Adversarial audit — Curvatura continuation

Reviewed parent PR #697 at `0ba55f26145d92fcfae17cb6d9d9470210a1b11e` and the new `OBSERVER_DEFECT_TRANSFER.md` on 2026-12-03. This is an independent same-model review, not an external referee or a formal-kernel check. The principal checked these results and replayed the supplied probe for this additive dossier.

## 1. Verdict on the inherited mathematical core

No fatal error found in UD-01–04 or UD-05–09 under their stated hypotheses.

* UD-01 correctly charges a sufficient block header, uses entropy chain rule on actual future digits, and pays the two marginal endpoint discrepancies. The limiting hypothesis is ordered: take shell location to infinity at a fixed block length, then increase the block length. Sublinear memory in elapsed time does not imply that hypothesis.
* UD-02's finite-state conditional uniformity includes context occupancy weights. It does not falsely give conditional laws in arbitrarily rare states. The invertible causal symbol-recoding corollary is valid.
* UD-03's one-sided forbidden-mask criterion really is equivalent to normality: a persistent conditional total-variation defect chooses one recurring deficient mask from a finite mask bank. It is not a weaker arithmetic sufficient condition.
* UD-04's advice cost and sharp channel are correct. The channel's optimality is a joint probability-law statement, not evidence that the original BBP stream supplies that channel.
* UD-05's dyadic periodicity follows from the combined odd denominator and finite backward recurrence depth.
* UD-06's infinitely-many-pulses theorem on every fixed progression is valid; it gives no positive lower density.
* UD-07's endpoint counting is safe: each endpoint services at most two return edges, and at most d chosen endpoints lie outside the shell. The constant is not overclaimed.
* UD-08's one-sector converse works: if integer multiplication sends an invariant limit to Haar, the original limit has bounded density, and expansion invariance plus Riemann–Lebesgue makes it Haar. Entire phase samples, not only one digit at each spaced time, are essential.
* UD-09's fixed-resolution-first double limit is valid. Its reverse proof uses symbolic compactness, clopen cylinder probabilities, collision-to-Shannon entropy, and stationarity; it does not assume empirical pairwise temporal independence. Diagonal pairs must remain.

The source-specific estimate remains open. None of these inherited structural implications proves it.

## 2. Audit of the new return-to-observer bridge

Let Q=b^L, A=floor(Qz), B=floor(Q{Mz}), for an arbitrary law on z in [0,1), with integer M>=1. Write z=(A+t)/Q, 0<=t<1. Exactly

    B = (M A + floor(M t)) mod Q.

Thus the conditional support of B given A has size at most min(M,Q), and

    H(B|A) <= log min(M,Q),
    L log b-H(A) <= L log b-H(B)+log min(M,Q).

The cap M is sufficient, not M+1: the half-open radix cells align under integer multiplication. For an empirical law of N points, the inequality is still exact and requires no stationarity or normality. If paid raw-return collisions give E >= Q sum p_B^2, then

    D_original,L <= log E + log min(M,Q).

For L=p ell and m=ceil(k/p)<=ell, regard the original digits along one p-stride sector as base-b^p superdigits. The original automaton advances by p legal transitions per superdigit. UD-01 gives

    Delta_sector,k <= (ell-m)/N
      + sqrt(m [log E + log min(M,b^L) + log s] / [2(ell-m+1)]).

Marginalizing pm future digits to k cannot increase TV. Replace log s by the actual I(W;Z) for a general sufficient header. The tail bound must cover the earliest selected source index; W consists of completed original digits, not floor(U_n). The required future digits cannot be manufactured by wrapping a finite source file.

Independent exact tests passed 2,700 rational-orbit fixtures with b in {2,3,5,16}, stride/lag/group-depth each in {1,2,3}, and 25 varied rational seeds/starting indices/lengths per combination. The code compares entropy inequalities by exponentiation into exact integer/Fraction comparisons. It does not test an infinite claim about pi.

### Important finite limitation

For d=16, M=16^16-1=18446744073709551615. If N<=M, the worst-case entropy lower bound obtained this way is nonpositive: for Q>M, E>=Q/N implies log Q-log E-log M<=log(N/M)<=0; for Q<=M the cap Q gives the same vacuity immediately. Therefore the parent's small finite return tables cannot certify positive original-word entropy through this bridge. Small d, joint returns, or a genuinely sharper authenticated conditional branching law are needed for a useful finite instrument. The theorem itself remains correct.

### Wording correction incorporated

The new note allows E to be any upper bound. The double-limit condition is equivalent to normality only when E denotes the actual normalized count. A subexponential upper bound is a sufficient certificate of that condition; the condition on an arbitrary gratuitously inflated bound is not necessary. OBSERVER_DEFECT_TRANSFER.md distinguishes these statements.

## 3. New exact boundary: optimal logarithmic state growth for passive perfect prediction

### Statement (PROVED PAPER)

Let a_n be a non-eventually-periodic infinite sequence on a finite alphabet. A deterministic predictor has a complete internal configuration q_n, a time-homogeneous forecast map f, and a time-homogeneous update map F:

    prediction at n = f(q_n),
    q_(n+1) = F(q_n,a_n).

The complete configuration includes every mutable memory, internal clock, program-control/head position, policy version and other source of time dependence. There is no external time oracle, advice stream, uncharged randomness or side input. If the predictor is correct at every n>=n0, then the q_n for n>=n0 are pairwise distinct. In particular its first N configurations after n0 require a state space of cardinality at least N. Under a fixed-width binary representation the capacity is at least ceil(log2 N) bits. If variable-length strings of length at most m are allowed, the corresponding bound is 2^(m+1)-1>=N; the same logarithmic order follows.

### Proof

On the perfectly predicted tail, define G(q)=F(q,f(q)). Then q_(n+1)=G(q_n). If q_i=q_j for n0<=i<j, induction gives q_(i+t)=q_(j+t) for every t>=0 and therefore a_(i+t)=f(q_(i+t))=a_(j+t) for every t>=0. This makes the source eventually periodic, a contradiction. The counting bound follows.

The premise is **eventual perfect prediction of the entire nonperiodic tail**. Merely observing a finite run of N correct predictions does not establish N distinct states: an eventual error may break a repeated predicted cycle. Nor does the argument prove a positive error density for sublogarithmic or finite memory.

### Matching normal-source example (classical normality; elementary memory analysis)

For each fixed b>=2, concatenate the positive integers written in base b to obtain the base-b Champernowne stream C_b. Its normality follows from the classical Copeland–Erdos theorem applied to the sequence 1,2,3,...; the sequence is dense enough in every base. The 1946 primary paper states the theorem for the base in which the integers are expressed.

A passive predictor keeps the digit index n and computes the nth digit directly. Locate its length-l integer block using the block size l(b-1)b^(l-1); subtract whole blocks, then compute

    number = b^(l-1) + remaining_index // l,
    position = remaining_index mod l,
    digit = floor(number / b^(l-1-position)) mod b.

Only a constant number of integers of O(log(n+2)) bits is needed, plus the loop counter; fixed-b arithmetic can be implemented in O(log(n+2)) workspace. This predictor has fixed program text, no feedback into the source, and is correct everywhere. Its order of state growth matches the lower bound. It reads the same deterministic clocked construction as the source; it does not exert causal control over the source.

Two separately implemented finite versions, direct positional arithmetic and sequential integer conversion, agreed on 100,000 digits in each of bases 2,3,10,16 (400,000 comparisons total). Four one-digit mutations were detected. These checks validate the implementation, not the classical normality theorem.

For a sampled index i, a sufficient full configuration Z determines every future block W in this example. Consequently I(W;Z)=H(W) exactly and

    [L log b-H(W)] + I(W;Z) = L log b.

The information budget correctly becomes vacuous even though memory is only logarithmic in elapsed time. There is no contradiction between a normal source and a perfectly predictive, passive, increasingly capable E-tower. A normality theorem constrains specified observer classes, not all computable observers.

Primary sources checked in this bearing:

* D. G. Champernowne, The Construction of Decimals Normal in the Scale of Ten, J. London Math. Soc. s1-8 (1933), 254–260. DOI https://doi.org/10.1112/jlms/s1-8.4.254. Publisher metadata retrieved; direct DOI opening failed. Do not claim the paper's entire proof was independently verified here.
* A. H. Copeland and P. Erdos, Note on Normal Numbers, Bull. Amer. Math. Soc. 52 (1946), 857–860. Primary four-page paper opened at https://users.renyi.hu/~p_erdos/1946-01.pdf ; base-general theorem on first page. DOI https://doi.org/10.1090/S0002-9904-1946-08657-7. The principal separately retrieved this source for the final source audit.

## 4. Explicit curl counterexample and faithful repair

On the fixed unit disk let r^2=x^2+y^2 and

    F(x,y)=(-y(1-r^2), x(1-r^2)).

Its scalar curl is 2-4r^2, nonzero on an open subset. Yet F is identically zero on the whole outer boundary, so the total outer circulation is zero. Direct integration agrees: integral_(unit disk)(2-4r^2) dA=0. Thus nonzero intrinsic curl need not force even nonzero **global** boundary circulation, much less movement of a physical boundary.

For every centered circle of radius 0<r<1 the circulation is 2*pi*r^2*(1-r^2)>0. These local loops refute a globally exact-potential model of F. A knowledge-state refinement follows only when the admissible loop response separates a pair in an old observational fiber, as PC-02 requires. Nonzero curl already represented faithfully by the observer need not enlarge its knowledge plane. Opposite signed curls can cancel at a chosen enclosing boundary; preserve local or signed probes instead of throwing away that distinction.

## 5. Provenance trap to avoid

The finite-filter identity P(E)U=P(16)U+Q(E)r and the seed-charge dichotomy already occur in the November 15 `pi_carrier_collision`, `carry_quadrature_assault`, and `pi_interference_atlas` dossiers. Their rediscovery is a useful crosswalk, not a new arithmetic step. A fixed nonzero-charge character is an integer-multiplied radix orbit; zero charge removes the selected seed. Raising tap order inside either family alone does not create a new source-selected cancellation estimate.

## 6. Suggested final truth states

* PROVED PAPER: finite return-to-original entropy transfer and the resulting bounded-context defect certificate; full-configuration logarithmic lower bound for eventual exact prediction.
* CLASSICAL INPUT: normality of C_b, giving the matching passive logarithmic-memory counterexample.
* VERIFIED_FINITE: the 2,700 entropy fixtures, 400,000 digit comparisons and four mutation detections, with their exact scopes.
* REFUTED: normality plus no feedback forces defects for all growing computable observers; nonzero curl forces global enclosing-boundary circulation/motion.
* OPEN: source-specific asymptotic return collision estimate, R0, and base-16 pi normality.

## 7. Finite-bound dominance audit

The new return-to-observer transfer certifies at least 2159 errors on the
original BBP shell `16384<=n<32768` for every deterministic next-symbol
predictor with at most two complete states. It is not the strongest finite
bound on that class. Such a fixed forecast can output at most two symbols;
the certified two largest digit frequencies are 1073 and 1062, so even
perfectly exploiting those symbols leaves at least 14249 errors. This
elementary support bound strictly dominates the transfer certificate here.

The transfer theorem remains useful as a general quantitative composition
with arbitrary state budgets, future words, strides and charged headers.
The finite example validates that composition on the selected source; it
must not be marketed as an improved two-state arithmetic bound. Both source
implementations and the rational certificate record this comparison.
