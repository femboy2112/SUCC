# SW-04–05 — A genuine zero-period winding probe and the signed delayed commutator

Use b=16, d=16, x=pi/16 and I_B={B<=n<2B, n=0 mod4}, N=|I_B|. Let D^W_n=U^W_(n+d)-U^W_n, V_n=frac(D^P_n). This uses original source plus the genuine null chart Z, not an added arbitrary tape or a changed endpoint. The old #708 MP-01–07 theorem concerns fixed-frequency or entropy-scale transport at the ORDINARY observation clock. Here we retain the delayed correction explicitly and exhibit a new moving-frequency experiment.

## SW-04. Exact delay, marker and replay

Set g(t)=Z(t)/(16-t^8). From #708 MP-01,
    g(1)=-1, |g(t)|<=1, 0<=g(t)+1<=4(1-t) on [0,1].
Since I(Z)=0, its actual zero-seeded state is -T^Z_n and
    D^Z_n=int_0^1 t^(8n)(1-t^(8d)) g(t)dt.
Using the stated bounds and 1-t^(8d)<=8d(1-t),
    D^Z_n=-d/(8 n^2)+O_d(n^-3),
    |D^Z_n|<=d/(8n^2).
In fact the first term comes from -[1/(8n+1)-1/(8n+8d+1)], with remainder bounded by 32d int t^(8n)(1-t)^2 dt. The inherited signed increment estimate MP-1 gives, for B>=max(2,d) and B<=n<m<2B,
    d(m-n)/(512 B^3) <= D^Z_m-D^Z_n <= d(m-n)/(4 B^3).

Choose the delay
    ell_B=4 floor(log_(16^4)(B^2)),  Q_B=b^ell_B,
so B^2/16^4 < Q_B <= B^2 and ell_B=O(log B), divisible by four. Define the rational null marker
    xi_(B,n)=B^2 D^Z_n/d.
It satisfies
    xi_(B,n)=-(1/8)(B/n)^2+O_d(B^-1),
    (m-n)/(512 B) <= xi_(B,m)-xi_(B,n) <= (m-n)/(4B). (SW-3)
In particular for all sufficiently large B it is in [-1/7,-1/40], an arc bounded away from zero modulo one. The derivative in the clock is signed and paid, not inferred from a digit distribution.

For integer j choose the rational scalar
    mu_(B,j)=j B^2/(d Q_B),  W_(B,j)=P+mu_(B,j) Z.
Compute the entire zero-seeded W history with this one coefficient. All W have exact real period x and exact binary zero anchor; the null coefficient is recorded by J'_W(1)=-mu. They need not satisfy the original four-lane support, positivity or J'=0 contract. They are genuine same-period BBP paths in the enlarged regular seven-lane grammar.

Define the unpaid delayed phase and causal correction:
    H_(B,j,n)=frac(Q_B D^W_n)
             =frac(Q_B D^P_n+j xi_(B,n)),
    K^W_(n,ell)=sum_(a=1)^ell b^(ell-a)
                         [r_W(n+d+a)-r_W(n+a)],
    C_(B,j,n)=frac(K^W_(n,ell_B)).
The actual return recurrence gives exactly
    D^W_(n+ell)=b^ell D^W_n+K^W_(n,ell),
    frac(H+C)=frac(D^W_(n+ell)).                       (SW-4)
These are raw rational identities, with a signed correction, not the operation of exponentiating a completed phase and guessing the next digits.

The literal P polynomial is nonnegative and <=15(1-t) on [0,1]. Hence for n>=B and a>=1,
    |r_P(n+d+a)-r_P(n+a)|
     <=120d int_0^1 t^(8(n+a-1))(1-t)^2 dt
     <=d/B^3.
Summing the geometric weights gives |K^P_(n,ell)|<=d Q_B/B^3=O_d(B^-1) at the prescribed delay. For the null source the exact identity
    K^Z_(n,ell)=D^Z_(n+ell)-Q_B D^Z_n
pays the potentially large correction. Put S_n=V_(n+ell_B), X_(j,n)=frac(j xi_(B,n)). Then as circle phases, with explicit lifts for the small errors,
    H = S + X - K^P_(n,ell_B) mod1,
    C = -X + K^P_(n,ell_B)+mu_(B,j) D^Z_(n+ell_B) mod1. (SW-5)
The sum has the original phase up to O_d(|j|/B^2). Neither summand need be close to its original value. When j=0, the comparison reduces to a delayed original raw return; the O(B^-1) original future correction is paid. For ell=0 no replay correction is needed, a useful small-clock negative control.

In later SW-06/07 take L_B=max(1,floor(B/(1+floor(log_2 B))^2)) and 1<=j<=L_B. Then mu=O(L_B)=o(B), |U^W_n-U^P_n|=O(L_B/B)=o(1) on the original shell, and |D^W_n-D^P_n|=O(L_B/B^2). By #708 MP-7, the actual HARMONICA critical-window verdict is unchanged at the ORDINARY scale: H_B<=B gives H_B |mu|/B^2=o(1), and the normalized transport cost is O(1/log H_B) when H_B->infinity. This does NOT justify transporting the delayed raw frequency Q_B h without its causal correction. In fact SW-06 gives a precise counterexample to that shortcut, entirely within these same-period charts.

The genuine original return phase at n+ell differs in shell average from that at n by O(ell/B), since ell is divisible by four. Thus all its original fixed-mode limits are unchanged. At the moving bin depth q=O(B^kappa), kappa<1 used below, the raw/completed return difference O(B^-3), original delay error O(B^-1), and final replay-vs-original difference O(L_B/B^2) are all o(1/q). SW-03 pays the remaining finite bin seams.

## SW-05. A single calibrated signed commutator is equivalent to the missing real estimate

For fixed h in Z\{0}, set a_n=e(h Q_B D^P_n). In this diagnostic ONLY use the rational chart coefficient mu_(B,j)/h instead of mu_(B,j), so the phase difference at frequency h is j xi_(B,n), independent of h. For any contiguous subinterval I of the ordered stride-four shell define
    A_(B,h,j)(I)=N^-1 sum_(n in I) a_n e(j xi_(B,n)).
For j=0 this is the original delayed raw Weyl sum. For j=1 the difference is the same actual signed sum multiplied by w_n=e(xi_(B,n))-1. By SW-3, w_n is bounded away from zero, has bounded total variation, and so does its inverse, uniformly in B (use |e(t)-e(s)|<=2*pi*|t-s| and a fixed lower bound on |w_n|). Discrete Abel summation, first with w and then with 1/w, gives absolute constants c,C>0:
    c max_I |A_(B,h,0)(I)|
       <= max_I |A_(B,h,1)(I)-A_(B,h,0)(I)|
       <= C max_I |A_(B,h,0)(I)|.                    (SW-6)
This is a quantitative equivalence on the actual chronological record, not an assumed statistical independence. The one nontrivial chart and delay are specified. The difference is precisely a missing-weight signed observation, not a comparison of two completed endpoints (those agree).

By SW-4/5, the original delayed raw sums differ from completed real return sums on the shifted shell by O_h(B^-1); translating the index interval back costs O(ell_B/B). Normality implies all such subinterval sums tend to zero by subtracting two prefix sums: for fixed h the prefix sums are o(T) in the stride-four completed orbit. Conversely the full-shell bound implies prefix convergence by geometric subdivision. The standard finite integer multiplication invariance and base-power normality equivalence are as in #725 RO-04 / #722 OS-06. Thus normality is equivalent to vanishing of the signed delayed commutator norm in (SW-6) on all late shells, for every fixed nonzero h. The quantitative comparison is proved; the source-selected commutator estimate is OPEN. This is an exact specification of a new source-sensitive gate, not a proof of its vanishing.

There is also a finite unweighted diagnostic. Since xi lies in an arc bounded away from Z, for every positive integer M
    |M^-1 sum_(j=1)^M A_(B,h,j)(I_B)| <= C_0/M,
by summing the geometric progression at each n. Consequently
    |A_(B,h,0)(I_B)| <= max_(1<=j<=M)
              |A_(B,h,j)(I_B)-A_(B,h,0)(I_B)| + C_0/M. (SW-7)
If a single fixed frequency has a nonzero persistent original witness, choose M once, sufficiently large relative to its magnitude. Some fixed j among the first M then has a persistent nonzero signed chart discrepancy on a subsequence. Conversely normality implies each fixed j discrepancy vanishes by Abel summation with the bounded-variation weight e(j xi)-1. Thus one can equivalently test all fixed j on full shells without a growing bank. No mere unsigned absolute norm of local differences is substituted for these signed chronological averages.

The null marker is entirely constructible from the known exact source. Its monotonicity and delay law are the new ingredients. The actual π obstruction has not been estimated away: a synthetic coherent lock a_n=1 makes (SW-6/7) visibly nonzero, even though the marker is unchanged. Normality must be proved for the selected original a_n, not for an averaged population of charts.

