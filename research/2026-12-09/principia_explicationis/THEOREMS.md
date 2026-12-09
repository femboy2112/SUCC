# EXPL-01–05 — the knowledge volume as a retrospective inverse problem

## Source and model

Use PT-02/03/04 of #809 (RAIL.md and NEUTRAL.md), b=16, original four-pole forcing g_+ and the declared companion g_-. Inherit their zero-root bilateral 2-adic isometries F_+, F_- and the source-specific restricted-series identity
    D(x)=F_+(x)+F_-(x)=4x^2 U(x), U in Z_2<x>, U=1 mod 2,
    H(x)=(F_+(x)-F_-(x))/2.
The companion and negative rational continuation have the declared domains of PT-03. All theorems about this fold are deductions conditional on PT-04. No probability law is assigned to the literal source. Knowledge volume means a feasible set of histories, or its finite-resolution log-cardinality. Virtual field means a declared set/measure of candidate completions, not a physical field or an oracle for unknown observations.

## EXPL-01. Exact historical observation aperture (paper proof)

With the calibrated affine recurrence R_t=b R_(t-1)+g(t), suppose a nonempty family of compatible histories has integral lifted state R_n at reference n and observes residues R_(t_i) mod 2^k_i at finitely many integer times, k_i>=0. Such a record also requires integrality at t_i. The source must be known at the relevant clocks. For any two solutions their differences satisfy e_t=b^(t-n)e_n, with division in Q_2 when t<n. Thus the feasible values of R_n form exactly one coset modulo 2^K within Z_2, where
    K=max(0, max_i (k_i-4(t_i-n))).
Indeed each observation pulls back to one affine coset of 2^(k_i-4(t_i-n)) Z_2. Given compatibility, translate by a common solution and intersect these nested subgroups with Z_2. Additional restrictions on the admissible history may further reduce the feasible set; they cannot increase it. No compatibility is presumed when records contradict the model.

Repeated records of one deterministic lifted trajectory do not add independent precision bits; the tightest pulled-back constraint wins. In particular, a present K-bit reading loses four bits per backward clock in the unrestricted affine inverse. A future reading may compensate by higher precision. Imposing integral negative-rail regularity is a separate modeled restriction (PT-02); it does not follow from a fractional forward readout. If a finite prior samples a residue aperture uniformly, the resulting cardinality/entropy follows exactly from the coset. Actual source residues are reproduced by the two replay algorithms.

## EXPL-02. Opposite stability of real and 2-adic retrospective transport (paper proof)

From present lifted state z at o and source g, the model predicts at n<o
    X_n=b^(n-o) z - sum_(j=n+1)^o b^(n-j) g(j).
If state and source errors are e_o=hat z-z and delta_j=hat g(j)-g(j), the exact error is
    e_n=b^(n-o)e_o - sum_(j=n+1)^o b^(n-j) delta_j.
In R its magnitude is bounded by b^(-(o-n)) |e_o| + sum_j b^(n-j)|delta_j|; uniform source error epsilon contributes <=epsilon/(b-1). In Q_2,
    v2(e_n)>=min(v2(e_o)-4(o-n), min_j [v2(delta_j)-4(j-n)]).
A unique minimal term attains this valuation exactly. Equal-minimum cancellation is possible, not assumed. These are sharp for single-error mutations. Thus the backward real inverse can be stable even while the 2-adic inverse loses precision. Neither observation quality nor source calibration is free. There is no reverse physical signalling here.

## EXPL-03. Exact neutral fold and orientation bit (paper proof)

For r>=1 let A_r={x in Z_2:v2(x)=r}. Since U=1 mod 2 in the restricted integral series ring, U(x)-U(y) is divisible by 2(x-y), using divided differences of monomials and passage to the convergent series. For x in A_r, x-2^r is divisible by 2^(r+1). Hence U(x)/U(2^r)=1 mod 2^(r+2), in particular mod 8.

Each unit congruent to 1 mod 8 has a unique square root congruent to 1 mod 4 in Z_2. Lift from the root 1 mod 4: at step j>=3 adding 2^(j-1) to an odd root changes its square by 2^j modulo 2^(j+1). Choose the next bit, then take the compatible limit. Uniqueness follows from the two roots differing by sign in Q_2. Equivalently use the convergent binomial series at this unit. Define
    s_r(x)=sqrt_(1 mod 4)(U(x)/U(2^r)),
    q_r(x)=x s_r(x).
Since s_r(x)+s_r(y) has valuation one, subtracting the squared-root identities gives v2(s_r(x)-s_r(y))>=v2(x-y). In the difference q_r(x)-q_r(y)=(x-y)s_r(x)+y(s_r(x)-s_r(y)), the second summand has strictly higher valuation, because r>=1. Therefore q_r is an isometry onto A_r: its finite compatible reductions are injections of each finite annulus quotient into itself, hence permutations, and inverse limits give surjectivity. Exactly,
    D(x)=4 U(2^r) q_r(x)^2.
A nonzero neutral value has two preimages in its annulus, related by q_r^{-1}(-q_r(x)). Their difference has valuation r+1. This involution is not necessarily the real reflection x->-x.

Suppose an actual neutral observation D(x) mod 2^m has r>=1 and m>=2r+5. Its nonzero valuation 2+2r determines r. Put l=m-3-r>=r+2. The observation fiber is exactly two disjoint congruence classes modulo 2^l:
    q_r(y)=+q_r(x) or -q_r(x) mod 2^l.
Proof: after dividing the squared congruence by 2^(2+2r), the two remaining odd integers have the property that the smaller valuation of their sum and difference is one. Thus their squared difference vanishes mod 2^(m-2-2r) iff one of these two valuations is >=m-3-2r. Rescale and pull back by the isometry. At finite clock resolution 2^T with T>=l the fiber has exactly 2^(T-l+1) members, two classes each of size 2^(T-l). Across branches the difference has valuation r+1; within one branch it has valuation at least l.

H=F_+-D/2 reduces to x mod 2 as a restricted integral series (D/2 is divisible by 2). The divided difference is a unit, hence H is an isometry with compatible permutations and H(0)=0. The two branches agree in H modulo 2^(r+1) and differ in bit r+1, numbering bits from zero. That one calibrated signed bit selects a unique clock residue modulo 2^l. A neutral-only observation cannot do so. Nothing here asserts the same fold on odd annuli or an identification with physical spin.

## EXPL-04. A remembered neutral bit can replace the separate signed detector (paper proof)

Let r>=2, 1<=a<r, and d>0 an integer lag with v2(d)=a. Let x,y lie in the two different branches of the current neutral fiber in EXPL-03. Then v2(x-y)=r+1 and v2(x-d)=v2(y-d)=a. Apply the square chart q_a on the earlier annulus. Its isometry gives valuation r+1 of the difference of the two chart values. Because r+1>=a+2, their sum has valuation a+1. Thus
    v2(D(x-d)-D(y-d))=2+(r+1)+(a+1)=r+a+4.
Within a single branch the difference has valuation >=l+a+3>=r+a+5, by the same argument. Consequently bit r+a+4 of the earlier neutral observation D(x-d) is constant within each branch and opposite across the branches. Lower bits cannot distinguish them. If d=2, a=1, the bit index is r+5. This is a sharp remembered-bit aperture. The lag must be known, calibration preserved, and the bit genuinely retained or obtained through another admitted observation. Computing it from a chosen hypothetical past does not authenticate that past. For r=1 this particular earlier-annulus proof has no allowable a; the signed detector result still holds.

For a finite clock window of length <=2^l, resolving the residue identifies at most one event in that window; otherwise lifts can remain. Example (actual literal-pole oracle): r=4, m=17, l=10; D(x)=29696 mod 131072 permits exactly x=16 or 496 mod 1024. The bit at index 9 of D(x-2) is 0 on the first branch and 1 on the second. The observer's earlier record thus resolves the otherwise ambiguous current neutral reading. It does not observe the past anew. The literal recurrence and its declared companion, rather than arbitrary fitted functions, generate both branches. Two independent algorithms agree on the finite folds; the remembered-bit checks use the literal-pole forward oracle.

## EXPL-05. Virtual completion and knowledge ledger (paper proof in finite reference model)

Let X be a finite compatible history family or a finite-resolution quotient, and Y the actual transcript (including frame and retained records). Define K(Y)={x in X:Obs(x)=Y}. The model's virtual field is a set of negative-rail completions, or a declared reference measure supported on that set. A deterministic calibrated prediction V=V(Y,model), with model fixed, obeys H(X|Y,V)=H(X|Y) for any finite reference law. Computing V cannot split a fiber of the full transcript. A genuinely discriminating additional record can split it; on the uniform finite EXPL-03 fiber the signed/remembered bit reduces its cardinality by exactly two, hence one bit of conditional entropy. For nonuniform priors the average information gain need not equal one bit. If the distinguishing bit was already retained but unprocessed, computing the inverse makes latent information operationally available, without acquiring additional Shannon information from the carrier.

Reconstruction protocol: transport all compatible present states backwards using EXPL-01/02; reject contradictory histories using actual records and independently justified constraints; locate a discriminator that differs across the surviving branches (EXPL-04); update and propagate. The virtual field directs the inquiry but cannot certify its own chosen completion. This is model-relative inference, not physical reverse causation.

Next gate: couple the recovered clock/frame to the authentic complementary binary carry state; do not substitute a clock residue for the signed winding. Full source plus full zero boundary determines the trajectory in principle; neither this fact nor these new finite clock observations prove a small-cost reconstruction or signed cancellation. A real carry intertwiner must be tested against the finite-depth old-charge aliases of PT-07 and same-odd-charge dyadic controls of #808. Preserve signed phase, root provenance, and operational precision. No normality or physical GR/QED/QCD/RH claim.
