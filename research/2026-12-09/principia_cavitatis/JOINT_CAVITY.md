# CAVITATIS IV — mixed 3–5 cavity and the exact low-place-preserving response ledger

Concurrent read-only sibling #778 at 5f02a4eb69fbef51e788fdaea178c21b1dc80593, JOINT_PRIMARY.md RV-04–06. This addendum composes its authenticated quinary conductor and uniform incomplete sum theorem with CA-04/05 and CB-02/03. No sibling merge. The literal R_N, actual primary charges and original zero seed remain fixed. The shifted-port experiment below is an explicitly different observation, not a second realization of the original recurrence.

## CJ-01. Full mixed Green bound with a growing harmonic bank

N=2B+1, b=16. Use the genuine reduced terminal charges c_p/Q_p at p=3,5 and phases X_p(t)=[c_p b^-t]_(Q_p)/Q_p. TC-01 and RV-04 give Q_3,Q_5 asymp B. Set X=X_3+X_5 mod1, A_h=e(hX). RV-05's incomplete two-port bound is uniform for reduced conductors <=C_0 B, provided at least one component is nonconstant. For 1<=h<=sqrt B, the reduced conductors q_p=Q_p/gcd(Q_p,h) both tend to infinity uniformly. Their product satisfies q_3 q_5 >= Q_3 Q_5/h, because the two gcd factors are coprime and their product divides h.

At a lag d in [1,B-1], the reduced conductors are q'_(p,d)=p^max(0,v_p(q_p)-1-v_p(d)). Both derivative phases are constant only if d is a multiple of (q_3/9)(q_5/25), for sufficiently large B. The latter is >=c B^(3/2) uniformly for h<=sqrt B, so this cannot happen. This strengthens the fixed-harmonic check in RV-06 to a growing bank. The finite exceptions at small B must NOT be discarded; they are explicitly recorded in the probe.

For the actual residue-class partition t mod J, the RV-06 same-label pair expansion and RV-INCOMPLETE now give uniformly over that whole harmonic bank
    ||Pi_J A_h||_2^2 <= 2J/B + O(B^(-1/6) log(2B)).
For J>B/2 use the trivial bound 1. Sum positive Green weights 1/(pi^2 h^2) and bound the remaining harmonics by their summable tail O(B^-1/2). Thus the FULL conditional Green energy of the SUM of the two ports satisfies
    D_35,J <= C (J/B+B^(-1/6)log(2B)),                    (CJ-GREEN)
with a constant independent of J and B, for sufficiently large B. This is not a claim about the full selected real BBP phase, nor a bound uniform over two arbitrarily large independent harmonics.

For the CB-02 Collatz output label epsilon,T^m(n) mod3^k, k<=e_3-1, use its exact class periods 2^m3^max(0,k-s). On histories s>=r the common finer period is 2^m3^max(0,k-r); on the other histories use the point cap. Therefore
    D_35,out <= D_35,2^m 3^max(0,k-r) + Pr_actual(s<r)/6.
The CB-03 transition Phi(z)/6 follows by the same binomial/Green upper bound and singleton lower bound, now for the actual summed 3–5 port. In particular m=floor(a log_2 B), k=floor(d m), 0<a<1, 0<d<1/2, gives
    D_35,out=O(B^(a-1)+B^(-1/6)log(2B)+exp(-c_d m)).
This is an actual source-specific quantitative bound even when the naive full input grid 2^m3^k exceeds B.

In CA-05 replace X by the actual sum of the ports and use the genuine MP-01 word w^({3,5}), F_h=e(h w^({3,5})/16^t). All its signed deposition and reference-variance arguments hold unchanged, with D=D_35,out. Thus for M increasing slowly enough that M D^(1/3)->0, the squared unresolved spatial energy is O(M^-2) and the observed conditional cavity trace has ratio tending to one relative to V_M. The remaining exact boundary amplitudes b_j still couple to the full genuine complementary winding; their cancellation is OPEN.

## CJ-02. Exact two-place response ledger under constrained charge rotations

Fix h!=0 and use sufficiently large B so that q_p=p^a_p is the reduced conductor (a_p>=2), with corresponding unit charge c'_p at p=3,5. Put T_p=q_p/p, T=T_3 T_5. The combined chirp A(t)=e(sum_p c'_p b^-t/q_p) has period T. Keep the actual complement F(t)=e(h w^({3,5})/16^t) and define
    C(d)=B^-1 sum_(t=1)^B A(t+d) F(t).
Then W_B(h)=C(0)+O_h(log B/B) by MP-01.

Take u_p between 0 and a_p-1, J=3^u_3 5^u_5, and average d uniformly on the finite subgroup J Z/T. These rotations preserve the original charge modulo p^(u_p+1) by LTE; the binary word, chronological sample and complement remain fixed. Define
    R=3^max(0,a_3-u_3-2) 5^max(0,a_5-u_5-2).
CRT factorizes the two shift coordinates. At each prime p the values b^-d run uniformly through 1+p^(u_p+1) Z mod q_p. The geometric character sum for A_p(t+d) conjugate(A_p(s+d)) vanishes unless
    v_p(b^-t-b^-s)>=a_p-u_p-1.
For distinct t,s this is equivalent by LTE to p^max(0,a_p-u_p-2) | (t-s); equality t=s is always included. If this holds every shifted difference character equals its value at d=0, not just its modulus. Thus the joint Gram matrix over the shift subgroup is exactly zero except on t=s mod R, where it equals A(t) conjugate(A(s)). Expanding the squared response proves the exact signed ledger
    mean_(d in JZ/T) |C(d)|^2
      = (1/B^2) sum_(r mod R) |sum_(t=r mod R) A(t)F(t)|^2.    (CJ-LEDGER)
This requires no independence of the actual chronological port values. It is a reference average over an explicit, constrained *perturbation family*, not over the true source.

In particular for arbitrary F with |F|<=1,
    mean |C(d)|^2 <= (1/B^2) sum_r N_r^2 <= 1/B+1/R,
where N_r is the number of sample clocks in the residue class. For the unit actual F and R>=B the answer is EXACTLY 1/B. If R<B the first upper bound is sharp over arbitrary F: F=conjugate(A) aligns every residue sum. Since R>=q_3 q_5/(225J) asymp_h B^2/J up to constants, J=o(B) guarantees exact 1/B eventually, and even J=o(B^2) guarantees vanishing averaged response, with an explicit bound O_h(1/B+J/B^2). This works despite arbitrarily large low-place readout precision in one of the two ports, provided the combined budget is respected. The shift subgroup is over its full modular period, not an in-shell chronological difference; no physical time interpretation or unconditional replacement of d=0 by the average is licensed.

Subtract the literal response:
    S_J=mean |C(d)-C(0)|^2
       =|C(0)|^2+O(sqrt(1/B+1/R)+1/B+1/R).
This follows by expanding, using |C(0)|<=1 and Cauchy-Schwarz on the exact ledger. Hence in any J=o(B^2) regime, S_J->0 for all fixed h on dyadic shells is equivalent to selected normality by the inherited Weyl transport. The difference from CC-01 is the exact two-place constrained Gram and much larger local-information aperture. It supplies a calibrated inverse restriction: persistent bias entails order-one response to nearly every allowed perturbation of the two charges, even though their low observed digits agree. It is not a proof that this response is stable. The lock F=conjugate(A) gives C(0)=1 despite the small average power; the same-forcing/denominator controls of #773 and the 7-primary lock in RV-06 remain relevant. The source-specific relative stability estimate, or the actual signed flux estimate of CJ-01, is still OPEN.

## Validation

Executed joint_probe.py (inside joint_replay.zip) after extracting the original exact_replay.zip in the same directory. It replays six actual shells B=64,127,256,513,1024,2048, with 4,032 exact joint CRT reciprocity checks, 142,085 growing-bank lag/conductor checks (including 87 finite constant-lag incidences), and 955 signed rational weighted mixed cavity checks. All arithmetic exact. The weights in the cavity tests are rational witnesses made from actual complementary digits, NOT certificates of the complex selected overlap. The separately executed response_probe.py checks 2,720 local subgroup cyclotomic identities for p=3,5, exponents 2..5, both unit orientations and every retained subgroup depth (1,452 nonzero cases). It certifies the prime-power local Gram algebra, not a computed full mixed modular-period average at large B.

Replay:
    python -m zipfile -e exact_replay.zip /tmp/succ-cavitatis-replay
    python -m zipfile -e joint_replay.zip /tmp/succ-cavitatis-replay
    cd /tmp/succ-cavitatis-replay
    python joint_probe.py > joint_replay.json
    diff joint_receipt.json joint_replay.json
Run response_probe.py from the repository directory and compare response_receipt.json.

| File | Git blob | SHA-256 |
|---|---|---|
| joint_probe.py | 610784be40cdfeaaae7a09b61925560b66cbe0e6 | 1797e058e88a878946d3c83486c005a34ff2ebf63197c4028e75fe437cfed144 |
| joint_receipt.json | 02b89db2f68449b5a26345d7c157da417213446d | de5655d412eab90a22f0e4de9f75cb87ecd690cbed24e3bb9a0232e50dda7a30 |
| joint_replay.zip | b535e0a03f8af5c03a223f97336159c5e7abe005 | 28ded4c2aeab58a44f5c4fecb7449f40161df576ca3d7bfc17b4bac5bf1b5585 |
| response_probe.py | c1455ff4743fd67cce66ae6797180d3a70efd8fb | 89eb78e970ae40113ceea996456b18be2112a21c117f1c4b5c88b583d5086f21 |
| response_receipt.json | ff2ca5aee50ce9d6be4f519611b1ffddf2ec0968 | 50bdd85ee7fa9c34be2af029e349cb692bbd5ea1ecdbd0bf326a3d4389104b37 |

CJ-01 paper deduction from RV-04/05/06, DA and CB, with exact finite checks. CJ-02 exact paper deduction from CRT, LTE and the finite geometric sum; local cyclotomic replay. No root suite, provenance replay, independent referee or Lean run. Selected susceptibility, boundary flux, pi normality, Collatz and RH remain OPEN.
