# CVL-06 — Native arithmetic instrument and receipts

Original scaled R=15 U, N=2B+1, Q complete 3/5 factor of reduced denominator q, E=q/Q, c,u,z from CM-05. Z(t)=(zQ+c)/(Q16^t) mod1; deleted winding z=0 with same c,Q. Common conductor D=Q16^B, x_t=[(zQ+c)16^(B-t)]_D. Exact forward radix restriction T Z(t)=Z(t-1), including t=0 boundary. Reverse-depth sample obeys the chronological endpoint bound. Retrospective terminal chart, not free access to a future observer state.

Efficient exact Green evaluation: sort residues a_i in [0,D), S_1=sum_(i<j)(a_j-a_i), S_2=sum_(i<j)(a_j-a_i)^2. Then

    J=(B²D²+12 S_2-12 D S_1)/(6 B²D²).

For each j use prefix sums to add j a_j-sum_prev a_i and j a_j²-2a_j sum_prev a_i+sum_prev a_i². Proof: expand B2 for both pair orientations. O(B log B) comparisons plus linear BigInt operations, nonconstant bit costs. Compare with independent double loops and explicit signed inverse-branch lifted measures.

Paid completion: actual y_(N-t)=Z(t)+(u/E+T_N)16^-t mod1, 0<T_N<=tau_N=15/[(8N+1)(8N+2)] from CM-05. For coupled laws with mean circular distance e, B2 is 1-Lipschitz on circle, so |J(mu)-J(nu)|<=2e and |J(T_*mu)-J(T_*nu)|<=2be. Hence |D_b(mu)-D_b(nu)|<=2(1+1/b)e<=4e. Native e<=((u/E)+tau_N)(1-16^-B)/(15B); use this exact rational bound. The error is for selected completed detail, not a bound on actual asymptotic decay. For lock Z=c/(Q16^t), J>=1/6-2/(15B) and D tends to (1-b^-2)/6. Cofinal fixed Q=15,c=1 improves the root error to 2/(225B). The false friend is detected at the selected signed primitive port even when its Galois trace decays.

Six dyadic shells B=8..256, through literal clock 513. Exact source recurrence compared termwise to positive difference formula; native CRT, radix restrictions, selected/deleted detail, endpoint and transport bounds, conditional histogram chi-square at suffix lengths 0,1,2. Histogram is of terminal chart, not completed digits; seam requires separate certified bin transfer. Sparse counts dominate at high resolution. Ratios exact; decimal displays truncated, not directed bounds. No pi digit input or claim of conditional defect convergence.


## CVL-06B — Full-terminal certified completion (stronger replay)

Do not discard the odd complement u/E if the entire terminal rational is already paid. On common conductor q16^B take full residues [A16^(B-t)]_(q16^B), i.e. ytilde_t={R_N/16^t}. The actual completed orbit differs by T_N16^-t alone, so mean circular distance <=tau_N(1-16^-B)/(15B). The Green detail error is at most 4 times this amount, an exact rational bound. Compare full-terminal detail against the CRT chart using separately paid u/E and compare against direct pair sum at small B. For every tested shell the certified completed detail upper bound is strictly smaller than the deleted-winding lock. The raw receipt contains full-terminal root, detail, exact interval and bit cost. This is a much sharper retrospective finite certificate, not a proof of decay or free causal access to the terminal state. The six original CRT rows are unchanged.
