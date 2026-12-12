# ST-05–06 — The integer source still has to be attached

## ST-05. Exact capped realization and long-box versus short-box

For valuation word w of length m, define K_j, C_j=sum_(i=0..j-1)3^{j-1-i}2^{K_i}. The inherited affine recurrence is
    2^{K_j} n_j=3^j n_0+C_j.
C_j positive for j>=1. Exact odd output means
    h(w) = least positive odd residue 3^-m (2^{K_m}-C_m) mod 2^{K_m+1}.
All positive odd realizers are exactly h(w)+ell 2^{K_m+1}, ell>=0. Proof: reduce final congruence modulo each 2^{K_j+1}; suffix contribution after j is 2^{K_j} times an odd integer, forcing 3^j n_0+C_j to have valuation K_j. Dividing by 2^{K_j} gives odd n_j; adjacent affine identities verify each exact valuation. At j=m use final congruence directly. This is the inherited cylinder/jump machinery RV4-E1/E2, not a new conjugacy proof.

Let S_m={odd n_0>=3: n_j>=n_0 for 1<=j<=m}. For each word put
    H_cap(w)=min_(j:2^{K_j}>3^j) floor(C_j/(2^{K_j}-3^j)),
with +infty if no such j. Exact actual survival is h+ell modulus <=H_cap and >=3. The cap does not disappear merely because first homogeneous crossing occurs. For any X, number of surviving seeds through X from that word equals
    max(0, 1+floor((min(X,H_cap)-h')/2^{K_m+1})),
where h'=h unless h=1, in which case h'=1+2^{K_m+1}. Different exact words have disjoint realized seeds. For survivors from n>=3, log identity in ST-06 implies K_m<=floor(m log_2(10/3)); finite enumeration, so formula gives a finite sum. Direct exact probes through m=8 on three boxes (not a new exhaustive stopping range). For fixed m the capped sector is finite since finitely many words and finite cap on each nondeficient word. Hence the limiting density among positive odd integers of S_m equals
    Z_m(1)=Theta(m^-3/2 2^{-delta m}).
Density relative to all integers is half that. The limit in X is taken at FIXED m. This is a quantitative refinement of symbolic survival density; it cannot be exchanged with m->infinity for fixed X.

For the first coefficient crossing at j, all preceding K_i<theta i, so C_j<=j 3^{j-1}; since 2^{K_j}>=2^{ceil(theta j)},
    H_cap(w)<= j 3^{j-1}/(2^{ceil(theta j)}-3^j).
This is the older RSS ceiling. Thus above max of these finite ceilings for j<=m, only deficient words contribute. On an interval of N consecutive odd starting values, each deficient word is one class mod 2^{K_m} in odd-label coordinate and contributes N 2^{-K_m} with absolute counting error <=1. Summing gives
    |#deficient-N Z_m(1)| <= |D_m|.
Using ST-02, ratio of additive error to main term is O(2^{theta m}/N) (both polynomial factors cancel). Large boxes with N>>2^{theta m} are controlled; the fixed-source/short-box limit is not. This remains true in a prefix cylinder: for a fixed past w, n_m(h+ell 2^{K+1})=n_m(h)+2*3^m ell. On consecutive lift indices ell in any interval of length N, every subsequent valuation cylinder of total K' occurs in exactly one residue of ell mod 2^{K'}, since 3^m is odd. The same +/-1 discrepancy per suffix word is valid, even if the old source has nonzero carry. This is a precise hereditary fresh-bit regime; when N is small the bound is too weak. Actual survivor caps in past or future may restrict the lift range; use the actual remaining consecutive interval or carry all components, do not impose Haar on a nonuniform selected lift set.

For a prefix with accumulated slack y>=0, suffix deficiency relative to y means K'_i<theta i+y for every i; for any fixed y the weighted endpoint tilt of PRESSURE yields P(suffix survives | fresh Haar)<=2^{t0 y} 2^{-delta r} at depth r under p=Geom(1/2). Indeed the tilted law q of mean theta gives p^r/q^r=2^{-delta r-t0(theta r-K'_r)}, and endpoint slack >=-y. This is an elementary exponential bound, not the sharp polynomial estimate uniformly in y. With N consecutive lifts, the finite-box version adds the count of such possible suffix words divided by N, from the exact class argument. No source freshness after freeze is presumed.

## ST-06. The actual survivor's entropy barrier does not require coefficient deficiency

For EVERY genuine positive odd trajectory,
    log_2(n_m/n_0)=theta m-K_m+sum_(i=0..m-1) log_2(1+1/(3 n_i)).
If all n_i>=n_0>=L>=3 and n_m>=n_0, then K_m<=alpha_L m where alpha_L=log_2(3+1/L)<2 (alpha_L>=theta). No first-crossing conjecture needed. If an infinite orbit avoids 1, choose its least element as a new start (well ordering); that is a survivor at every horizon. If its trajectory is simple, n_i->infty because it never repeats and finite intervals contain finitely many integers, so the correction sum is o(m); limsup K_m/m<=theta. If a nontrivial cycle, mean K/m equals theta plus positive cycle average log correction, at most alpha_L for its minimum L. These cases cover every hypothetical counterexample to Collatz. The trivial cycle at 1 has valuation 2 and is exempt from the L>=3 hypothesis.

For ANY law nu on m-letter valuation words with E_nu K_m<=alpha m, 1<alpha<2, its KL to independent geometric reference p=2^-a satisfies
    D_bits(nu||p^m)>= m [alpha-E(alpha)].
Proof by comparison with the product geometric law of mean alpha, q_alpha(a)=alpha^-1(1-1/alpha)^(a-1). Nonnegativity of D(nu||q_alpha^m) and explicit affine log(q_alpha^m/p^m) gives the inequality, since the coefficient of K is 1+log_2(1-1/alpha)<0. The mean and entropies are finite under the hypothesis (entropy of positive integer with finite mean bounded by geometric maximum; or use Gibbs variational inequality directly). At alpha=1 take the all-one law. In particular on ANY probability law supported on actual survivor words from seeds >=3, KL cost >=delta_3 m, delta_3=alpha_3-E(alpha_3)>0, about 0.02884 bits/accelerated step. This is independent of CRT, symbolic deficiency, and CSTC. For a single fixed survivor word the law is a point mass; KL exactly K_m, not an assumption of randomness. To extract a stronger information-theoretic diagnostic on an individual infinite nonterminating trajectory, use overlapping r-block empirical laws in a prefix of N starts. Each valuation occurs at most r times and the total K_(N+r) <=alpha_3 (N+r)+O(1); hence average word cost <=r alpha_3+O(r²/N)+O(r/N). Apply the inequality with alpha slightly larger than alpha_3 (still <2), for r=o(N), fixed start; for a divergent simple path replace alpha_3 by theta+o(1). Thus normalized block KL has a positive lower limit, even with actual temporal correlations. This is a conditional obstruction on nontermination, not a proof that the actual source satisfies a sublinear KL upper bound. Even a terminating orbit is eventually periodic with high KL relative to geometric reference; the claim is about a candidate which never hits the terminal set, not every time average of a terminating path.

This makes a potential SUCC-style proof obligation precise: an independently derived finite defect resource for all PRETERMINAL survivor observations would contradict the linear lower bound. The resource law itself remains OPEN and must not impose the desired conclusion. There is no universal information-to-energy theorem.