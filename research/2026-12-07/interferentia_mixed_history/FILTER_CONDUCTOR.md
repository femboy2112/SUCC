# MH-03 — A uniform short-filter conductor dichotomy

Read #709 CC-03/04 at fb14cbfab8d83c2069d1bf9f1abb9588cf427035: the original and complementary paths P,Q are zero-seeded, 2-integral and their actual reduced denominators satisfy log den U_n^W=(6+o(1))n. Their active lane envelopes have the same logarithmic rate, with common odd envelope G_n of logarithmic rate 4n. CC-04 proves actual saturation by its finite prime-Frobenius source prefix. We inherit that theorem, not a numerical fit. The present argument uses only the inherited denominator rate and a new finite interval-lcm bound. The exact arithmetic also applies to other rational forcing models with their respective denominators, but the rate 6 comes from these genuine paths.

## Exact history versus fresh forcing

Let A(X)=sum_(j=0)^H a_j X^j be any integer polynomial; allow coefficients to depend on n or the shell, subject to the bounds below. On either genuine W,
    Y_n(A)=sum_j a_j U_(n+j)^W
          =A(b) U_n^W+E_n(A),
    E_n(A)=sum_(l=1)^H (sum_(j=l)^H a_j b^(j-l)) r_W(n+l). (MH-3)
This is exact finite Green replay. The same formula applied to arbitrary starting states shows that A(b)=0 is exactly the condition that eliminates the old-state input as a variable. The integer coefficients of fresh forcing have not been dropped.

Let J_(n,H)^W be the lcm of the odd parts of active source addresses in those next H injections (J=1 at H=0). Both genuine charts have 2-integral forcing so den E divides J. Write D=den U_n^W. If A(b)!=0, den(A(b) U_n^W)=D/gcd(D,A(b)), with positive gcd. For rational a,b, den(a+b) divides lcm(den a,den b); applying this fact also to a=(a+b)-b gives both inequalities
    D/[gcd(D,A(b)) J] <= den Y_n(A)
                        <= D J/gcd(D,A(b)).           (MH-4)
If A(b)=0 then den Y_n(A) divides J. No assumption about cancellation of real fractional phases was used. A more local exact consequence is: a prime p in den U_n^W but not J survives the output to the same depth if p does not divide A(b); in general its depth is max(0,v_p(D)-v_p(A(b))). New injection addresses are essential to this condition.

## Explicit conductor bound for a short block

For integers X,h>=0, let L(X,h)=lcm(X+1,...,X+h), empty value 1. The integer divisibility
    L(X,h) divides binom(X+h,h) L(0,h)                 (MH-5)
holds. Proof prime by prime: if p^a divides any number in the interval and p^j>h for j<=a, the floor difference floor((X+h)/p^j)-floor(X/p^j)-floor(h/p^j) is at least one, because the interval contains a multiple of p^j and floor(h/p^j)=0. For smaller powers the missing exponent is supplied by L(0,h); other floor differences are nonnegative. This is just the factorial valuation formula.

Every actual odd address in the fresh envelope divides one of the integers in (8n,8(n+H)]. Thus
    J_(n,H)^W divides L(8n,8H)
      divides binom(8(n+H),8H) L(0,8H).
The elementary Chebyshev bound log lcm(1,...,h)=O(h) (or the classical prime number theorem already used in CC-03), and binom(X+h,h)<=(e(X+h)/h)^h give, for H>=1,
    log J_(n,H)^W <= 8H log(e(n+H)/H)+O(H).           (MH-6)
This does not use a uniform prime number theorem for short intervals. The bound is uniform in n,H and includes both charts' actual active support.

Let B->infinity, n in [B,2B), H<=H_B=o(B), and log(1+sum |a_j|)<=u_B=o(B). Then log J=o(B) uniformly, since t log(1/t)->0 as t->0. For A(b)!=0, log |A(b)|<=H log b+u_B=o(B). The actual source denominator saturation of CC-04 and (MH-4) give uniformly
    A(b)!=0 : log den Y_n(A)=(6+o(1)) n;
    A(b)=0  : log den Y_n(A)=o(B).                    (MH-7)
The zero case is a bound, not a lower asymptotic or a statement that every fresh state is zero. This is a genuine two-case history-retention statement for short integer filters, not a computational lower bound for arbitrary algorithms.

For A(X)=prod_i(X^a_i-1), all a_i positive, H=sum_i a_i=o(B) implies log ||A||_1<=m log 2=o(B), even if m grows with B. A(b) is nonzero. Thus every such mixed difference retains the full logarithmic odd conductor uniformly. If all steps are even, division by its exact binary scale MH-1 leaves that odd denominator unchanged. Moreover for fixed n, fixed positive even steps except the last, and positive g even, the difference of two lag outputs is another literal mixed difference at a shifted clock with step g|k-l|. On any window with total physical span o(B), each such distinct-pair difference retains the 6n conductor (for a common 2-power scale if applied). This excludes exact real circle coincidences eventually, but not many phases near one another at a coarse width. Large rational denominators and exact distinctness are NOT a real concentration upper bound.

The compact lag statistic uses precisely these history-retaining filters. Its residual is not merely a short polynomial-denominator source forcing sum; cancellation of the entire old variable would change the observable. A new arithmetic estimate must control the old numerator/denominator phase, not just reduce the number of recent injections. In RIVALS.md we show why this exact fresh denominator budget also distinguishes a strong family of approximate source countermodels.

Status: MH-03 exact finite algebra/divisibility plus uniform asymptotic deduction from CC-04. Exact finite prime survival and denominator comparisons executed. No selected real Weyl or off-diagonal collision estimate, and no claim of a universal lower bound on observer memory.

