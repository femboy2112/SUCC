# BF-05/06 — Authentic BBP binary carry-cut transport and a finite arithmetic energy gate

The branch entropy above must be attached to the actual rational carrier rather than an arbitrary reversed digit code. Use the original recurrence, d=16, beta=16^4, x=pi/16, and define
    D_n=U_(n+d)-U_n,
    R_n^lift=(16^d-1)16^n x,
    E_n=D_n-R_n^lift=T_n-T_(n+d).
The positive source gives 0<E_n=O_d(n^-3) for n>=1 (inherited SW-03/04); in particular E_n<1 for all sufficiently large n. The literal four-pole forcing has odd reduced denominator; U_n,D_n are in Q intersect Z_2. For q=2^k write [a]_q for the ordinary residue of any 2-integral rational a, computed by inverting its reduced odd denominator modulo q.

## BF-05. Exact cut transport, not an identification of different arithmetic states

Let J_n=floor R_n^lift, M_n=floor D_n, v_n=frac D_n, epsilon_n=M_n-J_n in {0,1} for late n. This seam has the indicated positive sign because D_n=R_n^lift+E_n. It is distinct from the two-endpoint return borrow of SW-03. For q=beta^r and n>=4r the genuine preceding word, as integer, is
    W_r(n) = floor(q frac R_(n-4r)^lift)
           = [J_n]_q.
The identity follows from R_n^lift=q R_(n-4r)^lift. By #646 BC-0–4 the backward source clock F(t)=sum_(j>=0)16^j r_P(t-j) is a 2-adic isometry with F(0)=0, and F(n)=U_n on original nonnegative clocks. Thus
    K_q(n)=[F(n+d)-F(n)]_q=[D_n]_q
is computable from n mod q. For n>=4r it is equally the finite sum of the last 4r original return-forcing differences modulo q. Subtracting the rational fractional state and the seam gives the exact identity
    W_r(n)=[K_q(n)-[v_n]_q-epsilon_n]_q.                (BF-6)
This is the source-linked predecessor port. It uses the actual binary residue of the genuine rational fractional return v_n, not a symbolic digit reversal of a real future phase or the unwrapped state U_n. If v_n=A_n/L_n in reduced terms, its residue is [A_n L_n^(-1)]_q, with the odd denominator inversion essential.

Take the same stationary two-sided shell-limit experiment as BF-01, augment it by v_n in Z_2 (only its p-adic coordinate here) and epsilon_n in {0,1}; compactness gives a further common limit. The physical cut clock, including a shift ell_B when used, is retained as in BF-01. For each fixed q, K_q(n) is a continuous finite-valued function of that clock; all word and residue labels are continuous in their respective compact symbolic/adic coordinates. BF-6 passes exactly to the common limit, including seam labels. Write Z_q for the limiting raw fractional-state residue. Given G and the actual future F^+, either W_r or Z_q can be recovered from the other plus the single bit epsilon. Thus
    |H(Z_q|G,F^+) - r h0|<=1.
This is an exact conditional entropy comparison in every such limit (not requiring the raw residue alone to have a stationary digit shift). Therefore the true conditional raw-residue probability p^Z_r has collision energy satisfying
    E[q sum_z (p^Z_r(z|G,F^+))^2] >= 2^(r Delta-1).     (BF-7)
Here the additive one accounts for the entire endpoint seam, not a repeated cost per digit. The same proof as BF-03 applies. If pi is normal, the completed return has Haar marginal, so the seam probability tends to zero: epsilon=1 can occur only when the completed fractional phase lies in [1-E_n,1), and Haar has no atom at zero on the circle. All finite digit windows are independent of the full clock under normality (GO-05 and two-sided stationarity); iid uniform past is independent of the whole future. BF-6 then gives the raw residue Haar conditional on G,F^+ at every finite q in every such limit. Conversely a subexponential conditional collision-energy upper bound in every limit forces Delta=0 by BF-7, hence normality by the inherited stride-four/return equivalence. No such source-specific upper bound is known.

This supplies a precise common real/2-adic boundary instrument for the user’s intuition. The real future plus binary fractional memory and known source clock retain the past word, with a paid seam. The conditional distribution of that memory is exactly what must be estimated. Uniformity of the unwrapped clock F(n) is a different statement and cannot substitute for it.

The finite source probe uses original rational U through 193 and certified endpoint from 192 positive terms plus monotone tail. It separately certifies the prior word from the completed real interval at n-4r and the actual 2-adic residue with backward forcing. No canonical seam is encountered on the small declared cuts. To test the load-bearing bit, use the targeted comparison seed s rational with odd denominator such that D_n(s) is an integer: set C_d=16^d-1, J*= [D_n]_(16^n), s=(J*-D_n)/(C_d 16^n), then reduce s modulo one if desired. Its denominator is odd since the numerator before division is divisible by 16^n in Z_2; this seed changes the unwrapped return by C_d 16^n s. The completion error is unchanged and positive, so epsilon=1 at that chosen cut. At q<=16^n the original clock residue is unchanged, and omitting epsilon shifts the prior word by one. This is a targeted same-source different rational-seed seam control, not an alternate zero-seeded execution or an opposite-normality endpoint. See the exact receipts.

## BF-06. Finite conditional binary collision gate for the literal source

One can bypass the infinite future conditioning when deriving a sufficient upper bound on the source. On each original stride-four shell I_B retain a growing q=beta^r with r=r(B)->infinity and q<=B^kappa for fixed 0<kappa<1/2. In particular r=O(log B), n>=4r eventually. Put Lambda=n mod q, Z=[v_n]_q. Since F is an isometry, K_q(n) is constant on each clock cell. For the finite uniform sample law define the exact positive collision quantity
    A_B=q sum_lambda P(lambda) sum_z Pr(Z=z|lambda)^2
       =(q/N) sum_lambda (1/N_lambda)
              sum_(n,m in cell lambda) 1_{[v_n]_q=[v_m]_q},       (BF-8)
where N=|I_B| and N_lambda>0 are actual counts. No random seed, parameter average, prime-bank independence or complex numerical phasor equality enters this quantity. If v_n=A_n/L_n in reduced form, the indicator is precisely
    A_n L_m - A_m L_n = 0 mod q.
The finite probe checks this numerator-cross-multiplication identity and the equality of the histogram and pair-count implementations. It also checks the source-clock residue agreement and the seam ledger. The diagonal contribution is exactly q*(number of occupied clock cells)/N=O(q^2/B)=o(1) in this schedule, so unavoidable singleton/diagonal occupancy does not itself obstruct a meaningful estimate. This does not control the off-diagonal source collisions.

From BF-6 and Jensen's conditional relative entropy inequality,
    log2 q-H(W_r(n)) <= log2 q-H(Z|Lambda)+1
                      <= log2 A_B+1.                 (BF-9)
Consequently the concrete arithmetic sufficient target
    log2 A_B=o(r(B))                                 (TARGET BF)
on every sufficiently late integer shell implies base16 normality. Proof: if the original completed stride-four return is nonnormal there is a fixed k-digit entropy deficit delta>0 on witnessing shells (as in AC-07/OS-06). The preceding r-word begins r sampled clocks earlier. Its finite-word marginal at any of the disjoint k-word positions differs from the original fixed k-word shell marginal by TV at most O(r/N), uniformly in those positions, by the actual chronological shift. Finite-alphabet entropy continuity and subadditivity give log2 q-H(W_r)>=floor(r/k)(delta-o(1)). Combining with BF-9 forces A_B>=2^(floor(r/k)(delta-o(1))-1) on those shells, contradicting TARGET BF. The delay in SW-04 changes fixed-word sample counts by O(log B/B) and does not affect this verdict. The usual integer-multiple and radix-power invariance transfer the completed return verdict to pi. No necessity of the particular moving-depth upper bound is asserted even for a normal number, since convergence can be very slow.

This is a positive, purely rational conditional-collision formulation of the needed energy bound. Its novelty is the actual carry-cut/modular-inverse port and finite binary clock correction; it is not asserted to be a weaker assumption than every earlier Weyl, HARMONICA or conditional word-energy gate. In the same clock cell the residue test is also equivalent to congruence of the raw integer windings, by BF-6 without epsilon. That exposes exactly the difficult information rather than claiming that it has disappeared. A proof of TARGET BF must bound the off-diagonal cross products of actual reduced numerator/denominator histories and their real integer carries. The exact isometry of F, simple positive source moments, and finite source identification do not prove it. All the small finite collision tests are only algebra/occupancy calibration; many have singleton cells and their upper bound is trivial.

Status: BF-05 is exact arithmetic transport and conditional entropy deduction under inherited #646/#736; BF-06 is an exact finite gate and sufficient conditional implication. Actual selected-source bound UNVERIFIED. No canonical source changes, no normality/RH proof.

