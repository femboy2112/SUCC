# CH-05–07 — Localized carry collision and fixed-width positive lag gate

Use the original literal recurrence, b=16, beta=b^4, stride-four shell I_B, N=|I_B|~B/4. The previous #739 BF-8 target uses all pairs within clock classes at increasing resolution. Here the source-attached cut and the stronger return clock CH-2 yield a LOCAL window test. Credit #741 PRIMITIVE_COLLISIONS / ARC_DISCREPANCY for the every-tick fixed-width tent criterion and positive origin averaging, and #739 BF-05/06 for the carry cut. This is a new restricted-lag transport/comparison, not an independent proof of normality or a scholarly priority claim.

## CH-05. The clock-blind collision is exactly an oriented lag residue

Choose Y_n=U_n (state case), or Y_n=D_n^16 (return case). Both are genuine 2-integral rational states. Put V_n=frac Y_n, Z_n=[V_n]_q for q a power of two. Choose physical window step g divisible by four such that [Y_(n+g)]_q=[Y_n]_q for every stride-four clock. In the state case q>=4 permits g=q by #646; in the return case CH-2 permits g=4 max(1,q/256). For q=beta^r, r>=1, the return step is q/64.

For positive d'=k g define the literal lag difference and its fractional part
    A_(n,d')=Y_(n+d')-Y_n,  v_(n,d')=frac A_(n,d'),
    B_(n,d')=1_{V_(n+d')<V_n}.
This integer B is a borrow, not the original shell horizon. The unwrapped A is zero mod q. Exact real subtraction gives floor A=floor Y_(n+d')-floor Y_n-B. The rational primary residue thus satisfies
    [v_(n,d')]_q = [Z_(n+d')-Z_n+B_(n,d')]_q,
    Z_(n+d')=Z_n iff [v_(n,d')]_q=B_(n,d').            (CH-4)
This uses q>=2 and the actual oriented comparison of two real fractions. Omitting the borrow would test a different event. The equal-clock event requires no additional clock label once g is chosen by the source. All terms are exact rational; for v=a/L reduced with L odd the event is simply a=B L mod q. In the return case the lag state A is the double difference
    U_(n+d'+16)-U_(n+d')-U_(n+16)+U_n.
The stronger identity CH-3 pays the q-divisibility of A before taking its real fractional part. Its floor cannot be dropped: it contains the unknown carry information. The real completion error for Y_n is O(B^-2) (state) or O(B^-3) (fixed return); for a difference of two such states it is still that order uniformly over ALL nonnegative lag lengths as n>=B. There is no amplification of the tail by an artificial unpaid future step here.

## CH-06. A localized positive collision energy controls the source entropy deficit

For q=beta^r, r>=1, take L>=2 consecutive local samples n+jg, j=0,...,L-1, for each n in I_B. It is not necessary to truncate windows at the right shell edge: use the actual subsequent states. Let N_(n,a) count Z in each local window and define
    A_(B,q,L)=q/(N L^2) sum_(n in I_B) sum_(a mod q) N_(n,a)^2.
This is q times the mean conditional collision probability given the actual window start. It is >=1 by Cauchy–Schwarz. The exact diagonal is q/L. Define P_(B,k)=E_(n in I_B) 1_{[v_(n,kg)]_q=B_(n,kg)}. Expanding the ordered pairs and using CH-4 gives exactly
    A_(B,q,L)=q/L+(2q/L^2) sum_(k=1)^(L-1) sum_(j=0)^(L-1-k)
                              E_B 1_{[v_(n+jg,kg)]_q=B_(n+jg,kg)}.
Reindexing each shifted shell changes a bounded [0,1] expectation by at most jg/(4N). Hence
    |A_(B,q,L) - (q/L+(2q/L)sum_(k=1)^(L-1)(1-k/L) P_(B,k))|
      <= q g (L-1)(L-2)/(12 N L).                    (CH-5)
The diagonal and short-range boundary charges are explicit. One can use the larger event [v]_q in {0,1} for an upper bound, but not claim exact equality for that unsigned event.

Let W_r(n) be the genuine preceding r-word of the completed state phase (or completed fixed return), given by the completed integer winding modulo q. The actual binary residue plus its clock and a single endpoint seam bit recover W_r, by DC-0/#728 for U or BF-6 for the return. For each fixed window start its clock residue is constant at all its points. Hence the entropy of the word in the uniform local window differs from H(Z | start=n) by at most one bit. Jensen's entropy-collision inequality and concavity of Shannon entropy for the mixture over window starts give
    log2 q-H(W_r under the mixture) <= log2 A_(B,q,L)+1.
The mixture law differs in TV from the original shell word law by at most t_B=min(1,(L-1)g/(4N)), by averaging the shifted chronological windows. Therefore, for t_B sufficiently small, the original shell deficit is at most
    log2 A_(B,q,L)+1+h_2(t_B)+t_B log2 q.             (CH-6)
No independence of window samples was used. If r(B)->infinity, gL=o(B), and log A_(B,q,L)=o(r(B)) on every late shell, then normality follows by the same chronological fixed-word deficit amplification as BF-9. Indeed any nonnormality witness yields fixed k-word deficit delta>0 on some shells; preceding r-word law then has deficit >=floor(r/k)(delta-o(1)) by partitioning into k-blocks and paying O(r/N) shift cost for each fixed-k law. For the state use the base-power/stride-four criterion; for the fixed return also use the nonzero integer multiplication invariance established in #725/#739.

A concrete schedule is q=beta^floor((1/8) log_beta B), L=floor(B^(1/4)). Then q/L=o(1), gL=o(B), and q g L/B=o(1) in both cases. Thus it suffices to prove the triangular weighted arithmetic estimate
    (2q/L) sum_(k=1)^(L-1)(1-k/L) P_(B,k) = exp(o(r(B))).  (TARGET CH-M)
Here equality notation means an upper bound <=exp(o(r)), not a lower asymptotic assertion. Replacing the exact indicator by its two-residue upper event is sufficient as well. This estimate concerns only sublinear lags (g L=O(B^3/8)), not all pairs over the whole shell. Compared to the old BF-8 gate the local mixture can be more restrictive; its benefit is access to the explicit lag convolution and exact q-divisibility at the smaller g. There is no proof of this upper estimate. Even exact binary equidistribution of the lag quotient does not settle its fractional residue.

## CH-07. A simpler fixed-width, earlier-history positive lag gate (recommended first attack)

The growing q gate may be stronger than necessary. Following #741's one-width primitive collision criterion, use one fixed history resolution q0=beta and the genuine fixed return Y=D^16. Put g=q0/64=1024, and
    y_n=p_-1([D_n,0])=frac(D_n/q0).
This is the source-relative earlier-history port of CH-1 with error O(B^-3/q0) from the completed return at n-4. Along any fixed window n+jg the differences of the LIFTED values D/q0 are binary integral; CH-3 also gives their exact difference valuations. For the fixed real tent let
    Lambda_beta(t)=beta*(1-beta*dist_circle(t,0))_+.
It is the positive normalized overlap kernel of two intervals of width 1/beta on the circle (beta>=2), has integral 1, maximum beta, and diagonal value beta. For any probability mu its double integral against Lambda_beta equals beta^2 int mu([t,t+1/beta))^2 dt, hence >=1. This is the same classical overlap and Cauchy-Schwarz identity used in #741; here we use the earlier-history port and restricted local lag.

Define the exact local statistic
    T_(B,L)=(1/(N L^2)) sum_(n in I_B) sum_(i,j=0)^(L-1)
                 Lambda_beta((D_(n+jg)-D_(n+ig))/q0).
This is a rational positive energy. It is >=1 and its diagonal is beta/L. The exact expansion and paid unshifted approximation are
    T_(B,L)=beta/L+(2/L^2)sum_(k=1)^(L-1)sum_(j=0)^(L-1-k)
                 E_B Lambda_beta((D_(n+(j+k)g)-D_(n+jg))/q0),
    |T_(B,L)-[beta/L+(2/L)sum_(k=1)^(L-1)(1-k/L)
                 E_B Lambda_beta((D_(n+kg)-D_n)/q0)]|
        <= beta g (L-1)(L-2)/(12 N L).               (CH-7)
The second inequality uses the [0,beta] bound and the same shift cost as CH-5. No singular indicator or high precision carry seam is required for this real tent; its rational argument is the actual return quotient, not an arbitrary circle rotation.

There is a necessary-and-sufficient fixed-width criterion in the following order:
    pi normal in base 16
      iff limsup_(L->infinity) limsup_(B->infinity) T_(B,L)=1. (TARGET CH-F)
Sufficiency also follows from T_(B,L_B)->1 at one chosen growing L_B with g L_B=o(B), without claiming necessity for that prescribed growth schedule.

Proof of necessity. Fix L. Diagonal contributes beta/L. For i!=j, the completed earlier-history difference is (b^((j-i)g)-1) times the completed return phase at n+ig-4, modulo one (reverse orientation for j<i, tent even). This is an integer nonzero multiplier of the actual earlier return; under normality the latter is Haar on the stride-four chronological shell, by the base-power and rational multiplier theorem. Since the tent is continuous, every fixed off-diagonal average tends to its integral 1. CH-1 pays the tail (L fixed suffices; the real error itself is uniform for nonnegative shifts). Thus T_(B,L)->1+(beta-1)/L. Taking L->infinity gives the target. Normality alone is not a uniform estimate for a preassigned growing L.

Proof of sufficiency. The local energy is the mean square integrated over window origins. Jensen bounds below it the corresponding energy of the averaged local empirical measure. For fixed L this averaged measure differs from the unshifted shell y_n measure in TV by O(g L/B); the same holds for a growing L_B with gL_B=o(B). Since the tent is bounded, its double integrals differ by o(1). Thus the target forces the unshifted empirical tent energy to converge to 1 (its universal lower bound). Any weak subsequential limit mu on the circle has energy 1 by continuity of the kernel and is beta-invariant: the completed earlier-history phase obeys exact stride-four multiplication and CH-1 gives vanishing real error. Equality in Jensen implies beta mu([t,t+1/beta))=1 for almost every origin t. Its Fourier coefficients therefore vanish at each integer h not divisible by beta, since the corresponding interval Fourier coefficient is nonzero. By invariance muhat(h)=muhat(beta h), so divide out powers of beta from every nonzero integer h to prove mu=Haar. All shell limits are Haar. Shift from the earlier port by four clocks and use the usual stride-four and fixed multiplier normality transport. No unjustified interval indicator convergence at a possible seam atom is used in this proof.

The exact missing estimate is thus a positive one-width triangular mean of genuine short-lag double-return quotients, with their exact binary valuations from CH-3. It is enough to upper-bound the iterated limsup of the unshifted off-diagonal term in CH-7 by 1; its diagonal vanishes in the outer L limit. There is no need to solve all moving-depth inequalities or independently prove each individual lag is Haar. At fixed width this is close to the simpler #741 gate; the source-specific advantages here are localized lags, the integral binary quotient with known valuation, and exact earlier-history transport. It is not claimed to be logically stronger than #741 or an independent route to the statistical conclusion.

Research recommendation: attack TARGET CH-F first with the actual finite mixed source Green convolution for D_(n+kg)-D_n and its binary-integral quotient. Compare that against #741's fixed-width every-tick tent and the positive symmetric commutator of #738. Use CH-M as a stronger growing-depth diagnostic if the proof can support it. The decisive missing bound is on the selected real probability of the actual lag quotient landing near the tent's peak, or on its signed primitive modes. Do not replace that quotient by a uniform random residue merely because the lag valuation is exact. The full-support biased stationary lift of CH-03, the coherent irrational seed lock, and the actual finite source constraints are the necessary hostile controls. No selected upper bound is proved here.

