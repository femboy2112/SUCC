# ET-01–04 — scalar-normalized computational twin and exact causal restoration

Parent #726 at be4e19d042c1b3e4ab671ce55259a499d9626117. Authorial hypothesis: construct a mirror with the same computational support, arrows and structural rank but normalized scalar differences; restoration should inject the correct differences at the correct stages. This is a mathematical support/history construction, not an assertion of physical equivalence. Preserve the original P=(4,-2,-1,-1), offsets x=(0,3,4,5), a_n=8n-7, original U_0=0 and U_n=16U_(n-1)+r(n), r(n)=sum_i w_i/(a_n+x_i).

## ET-01. Exact structural equivalence on the unmerged event space

At each positive event n retain four independently addressable input lanes u_i(n). The actual source evaluates every u_i(n)=1. Let d_i(n)=1/(a_n+x_i). The normalized twin retains the unit kernel and all event addresses:
    Z_i(n)=16 Z_i(n-1)+u_i(n),
    A_i(n)=16 A_i(n-1)+d_i(n)u_i(n).
The original scalar readout is U_n=sum_i w_i A_i(n); the normalized scalar readout is sum_i w_i Z_i(n). All lanes start at zero. The latter vanishes identically for the literal common unit inputs because each Z_i(n)=J_n=(16^n-1)/15 and sum w_i=0. The four lane inputs and the readout arrow are retained even when this evaluation is zero. Equivalently split w into four positive and four negative unit-multiplicity contributions, keeping the original address labels.

For a fixed finite horizon N, let K be the lower triangular Green matrix K_(n,t)=16^(n-t) for t<=n and zero otherwise, S the lag matrix, K^-1=I-16S. D_i=diag(d_i(1),...,d_i(N)) is nonsingular. The full-lane history maps K and KD_i have rank N, and the four-lane maps have rank 4N. The weighted and unweighted merged history maps from arbitrary four-lane event inputs both have rank N (any one nonzero signed lane is sufficient for surjectivity). The observed trajectory for the specified all-one inputs need not have the same evaluated numerical rank. We do NOT assert that all original numerical arrows are equal or that the merged normalized scalar is sufficient.

The exact invertible causal history transformation is
    A_i=G_i Z_i, G_i=KD_iK^-1, G_i^-1=KD_i^-1K^-1.   (ET-1)
Its lower triangular kernel is
    (G_i Z)_n=d_i(n)Z_n+
              sum_(t<n) 16^(n-t)(d_i(t)-d_i(t+1))Z_t. (ET-2)
Proof: substitute u_t=Z_t-16Z_(t-1), collect coefficients with Z_0=0. The differential weights in ET-2 are positive:
    d_i(t)-d_i(t+1)=8/[(a_t+x_i)(a_t+8+x_i)].
The same input/propagation support and all structural ranks survive the normalization while the authentic scalar realization moves into a causal restoration operator. The exact map is a conjugation of the diagonal weight operator on input histories, not conjugation of the source output's scalar dynamical system to zero.

A local state-space realization is B_i(n)=A_i(n)/d_i(n), with
    B_i(n+1)=16[d_i(n)/d_i(n+1)]B_i(n)+u_i(n+1).
The injection is now unit-normalized, but the transport acquires ratio 1+8/(a_n+x_i); the output multiplies by d_i(n). This explicitly pays the change of scalar normalization on the state arrow. It is an equivalent nonautonomous four-lane system with retained clock, not the constant-16 twin alone. All weights are exact rational functions of the clock; an independent arbitrary tape is not needed to generate them.

## ET-02. Rank-one normalized source equation, and the nonseparable scalar chart

The reciprocal source matrix C_(n,i)=1/(a_n+x_i) obeys
    diag(a_n) C + C diag(x_i)=1 1^T.                   (ET-3)
This is a rank-one Sylvester displacement, unique entrywise since a_n+x_i>0. The all-unit right-hand side is the normalized forcing table, and the original matrix is its unique solution under the declared source clock and lane labels. Distinguish entrywise displacement rank from ordinary matrix rank. Every four distinct time rows of C give a nonsingular Cauchy matrix:
    det C=prod_(n<m)(a_m-a_n) prod_(i<j)(x_j-x_i)
            /prod_(n,i)(a_n+x_i)
when both row and column labels increase. Classical Cauchy determinant (e.g. https://mathworld.wolfram.com/CauchyMatrix.html). Thus the scalar table has rank four on at least four rows, while the unit table has rank one. Independent event-history arrow rank was preserved in ET-01; numerical coefficient-table rank was NOT preserved by simply flattening scalars. A single row scaling times column scaling cannot undo the normalization.

More locally its rectangle cross ratio for i<j is
    C_(n,i) C_(n+1,j)/(C_(n,j) C_(n+1,i))
      =1+8(x_j-x_i)/[(a_n+x_i)(a_n+8+x_j)] >1.        (ET-4)
This is an exact witness that time and lane weighting do not factor into one time scalar and one lane scalar. It is NOT a claim of intrinsic nonflat gauge holonomy of the full entrywise weight connection; exact ratios of a globally defined potential around a closed loop telescope. The cross ratio tests separability of this normalized two-axis chart.

For constant unknown taps v_i, four distinct clock observations of sum v_i C_(n,i) identify v uniquely by the determinant. This is a finite parameter recovery theorem, not a lower bound on storage for the already known original rational schedule.

## ET-03. Inject differences before merging: genuine normalized-null rival

No restoration map acting only on the merged normalized readout (or a fixed recent normalized history of arbitrary event inputs) can implement the weighted map. For a constructive witness use the lane x_1=0 and two positive input streams: the literal all-ones stream and its perturbation by +epsilon at t and -16epsilon at t+1, epsilon=1/32. Both inputs remain strictly positive; all event support is unchanged. From t+1 onward their normalized lane states coincide exactly, since 16epsilon-16epsilon=0. Their weighted lane states differ for n>=t+1 by
    16^(n-t) epsilon (d_1(t)-d_1(t+1))
      = 4*16^(n-t-1)/[a_t(a_t+8)].                   (ET-5)
The denominator is odd and at least 9 and coprime to the numerator, so this difference is nonzero modulo one at EVERY such clock. The merged original readout differs by four times this quantity, also nonzero modulo one. At t=1,n=2 the normalized difference is zero but the weighted lane difference is 4/9. The entire future normalized report can agree while a later weighted observation sees the missing distinction. This is a general-event-input countermodel with a changed input schedule, NOT a second literal zero-seeded original BBP run.

The earlier #714 spectral null germ, #718 cofactor zero, and #723 conservation ledger refer to other typed zero observables. Here the zero is in a normalization projection. Its lost distinction survives in the full input history and is recovered by the actual clock-dependent weighting; no statement that every observer port necessarily reveals it is made.

## ET-04. Exact four-lane differential grading

Let f(x)=1/(a+x), a=a_n. Its Newton divided difference on distinct x_0,...,x_j is (-1)^j/prod_(i=0)^j(a+x_i), proved inductively from the divided-difference recurrence. With nodes (0,3,4,5), the evaluation sum with signed taps has Newton coefficients (0,-15,-14,-10), since sum w=0, sum w_i x_i=-15, sum w_i x_i(x_i-3)=-14, and sum w_i x_i(x_i-3)(x_i-4)=-10. Thus
    r(n)=15/[a(a+3)]-14/[a(a+3)(a+4)]
                        +10/[a(a+3)(a+4)(a+5)].       (ET-6)
This is an exact triangular differential restoration of the four-pole source, not a truncated asymptotic. The zero grade annihilates under the merge; the first surviving difference has coefficient 15. The order of the three higher grades depends on the declared Newton node order; the original weighted sum is invariant. Classical Newton formula: NIST DLMF 3.3(iv), https://dlmf.nist.gov/3.3 .

An alternative positive split keeps the original signed branch conservation:
    r(n)=6/[a(a+3)]+4/[a(a+4)]+5/[a(a+5)].
It follows from 2(1/a-1/(a+3))+(1/a-1/(a+4))+(1/a-1/(a+5)). No inference of statistical independence between these alternative regroupings. The actual zero-seeded arithmetic is unchanged by either exact identity.

