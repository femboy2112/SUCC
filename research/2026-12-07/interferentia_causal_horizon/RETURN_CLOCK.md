# CH-04 — A stronger exact binary clock for even BBP returns

This is a new source-specific strengthening of the backward source clock in #646 BC-0–4. No general moment-source assertion is made. Use the original literal r(t) and its analytic extension on Z_2, and F(t)=sum_(j>=0)16^j r(t-j). The inherited exact F(0)=0 and isometry identify F(n)=U_n on the genuine nonnegative clocks.

Expand the actual four poles on Z_2 in the power series r(t)=sum_(i>=0) a_i t^i. For i>=1,
    a_i=2^(i-1)+2^(2i-1)+8^i(3^(-i-1)-4*7^(-i-1)).
Hence v_2(a_i)=i-1 exactly. The constant term is 16/21. This follows directly by expanding the two even-denominator terms as (1/2)/(1-2t) and (1/2)/(1-4t), and the two odd poles around zero. The full series is 2-integral and uniformly convergent. The coefficients b_i of the translated sum F(t)=sum b_i t^i satisfy for i>=1
    b_i=a_i+sum_(j>=1)16^j sum_(l>=i) a_l binom(l,i)(-j)^(l-i),
    v_2(b_i-a_i)>=i+3,
    v_2(b_i)=i-1.
All sums converge in the restricted series norm: translated coefficients have valuations >=i-1, then the 16^j factor provides the extra four powers. No real analytic continuation is assumed.

For a positive EVEN lag d, set v=v_2(d)>=1, and use the actual stride-four return clock
    K_d(c)=F(4c+d)-F(4c), c in Z_2.
Its coefficient at c^i for i>=1 is
    4^i sum_(l>=i+1) b_l binom(l,i) d^(l-i).
At i=1 the l=2 term 8 b_2 d has valuation v+4. All terms l>=3 have valuation >=4+2v>v+4. For i>=2 all terms have valuation >=3i+v>=v+6. Consequently
    K_d(c)=F(d)+2^(v+4) G_d(c),                       (CH-2)
where G_d has zero constant term, odd linear coefficient, and every higher coefficient divisible by four, with coefficients tending to zero 2-adically. Its divided difference is odd for every distinct c,c' in Z_2. Thus G_d is an isometric bijection Z_2->Z_2 (injective modulo every power of two implies surjective modulo that power, and compatibility gives the inverse limit).

In particular the exact valuation law for distinct n,m divisible by four is
    v_2(D_m^d-D_n^d)=v_2(m-n)+v_2(d)+2.              (CH-3)
Here D_n^d=U_(n+d)-U_n; this is a difference of RETURNS, not the state isometry v_2(U_m-U_n)=v_2(m-n). For d=16 the excess is exactly six bits. The range of K_d on Z_2 is the full coset F(d)+2^(v+4) Z_2. For any binary modulus q=2^k, the return-clock label K_d(c) mod q is constant on every progression of physical clocks with step
    g_(d,q)=4*2^max(0,k-v-4).
If q>2^(v+4), equality of labels on stride-four clocks is equivalent to their difference being divisible by g_(d,q); if q<=2^(v+4) the entire stride-four clock has one label. For d=16 and q>=256, g=q/64. This gives 64-times shorter local lags than the state clock when q>=256. It also decreases the number of conditioning classes in BF-8 by that same constant factor relative to n mod q on stride four. It does NOT improve the growth exponent of the original collision gate by itself. The test includes d=1 as an out-of-scope odd-lag control and does not assert the same formula there.

For d=16, q>=256 and g=q/64, CH-3 implies the further exact lag-clock identity
    v_2((D_(n+kg)-D_n)/q)=v_2(k)   (k positive).
Thus the quotient of the double-return difference is binary integral and retains an exact clock isometry as the lag index varies (also for differences of two lag indices by CH-3). This attaches the real local tent statistic in LOCAL_LAGS.md to a genuinely authenticated arithmetic clock. It does not assert a real distribution for that quotient.

Status: all-depth paper deduction from the literal rational source and inherited #646 anchor/isometry; exact finite permutations and signed-pair valuation tests at the declared lags. No claims about all arbitrary source weights, all lag directions, or selected real mixing.

