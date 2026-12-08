# AC-11 — Potential deficit, active carrier transport, and information hidden by the boundary

This extends AC-02 (a fixed target conditioned on observations) to an actual declared state transfer. It is the standard KL chain rule for a joint channel, assembled here as the mathematical version of the author's potential/kinetic distinction. The unit is nats, not joules; AC-04 specifies a special physical free-energy bridge.

Let p,q be finite source laws with p absolutely continuous with respect to q, and K(y|x) the SAME stochastic kernel for both laws. Denote the joint transfer laws P(x,y)=p(x)K(y|x), Q(x,y)=q(x)K(y|x), and outputs p'=pK,q'=qK. Conditional distributions are evaluated only where the averaging law has positive mass.

The exact identity is

    D(p||q)
       = D(p'||q')
       + E_(Y~p') D(P(X|Y)||Q(X|Y)).                        (AC-11)

Proof in two directions. In the joint likelihood ratio P(x,y)/Q(x,y), K cancels on the support of P, so D(P||Q)=D(p||q). Factor the same joint ratio in reverse order, P_Y(y)/Q_Y(y) times P(X|Y=y)/Q(X|Y=y), take logs and average. This gives the displayed identity. The second term is nonnegative. A reference stationary under K (qK=q) therefore yields a dissipating relative-entropy potential for this observation chart. Equality holds iff the two conditional source-state laws coincide for p'-almost every output. A bijective deterministic update preserves the potential; a many-to-one constant report sends it all into the hidden reverse conditional ledger. This is not physical dissipation merely because a mathematical boundary forgets information.

Interpretation: current distinguishability relative to a reference is the potential ledger; an actual transfer event is the kinetic-style oriented joint record. The distinguishability not present in the destination marginal is exactly accounted for in the difference of reverse conditionals. Preserving the source/destination joint path prevents counting that difference as intrinsic destruction. Retaining it in an E-tower requires an authenticated joint record, not a reconstructed hypothetical path. If the channel changes between compared laws (intervention or policy change), the channel no longer cancels; a conditional channel-divergence term must be charged. In particular, for different kernels K,L with the appropriate support,

    D(p K_joint || q L_joint)=D(p||q)+E_(X~p) D(K(.|X)||L(.|X)),

which equals destination divergence plus reverse conditional divergence by the same chain rule. A new action can inject distinguishability; no automatic conservation under differing control or an unrecorded reference change.

## Native radix action

For a finite word W=(A_1,...,A_m), take reference uniform on b^m and a deterministic channel deleting its first symbol. The output reference is uniform on b^(m-1), and AC-11 reads exactly

    D_m - D_(suffix,m-1) = log b - H(A_1|A_2,...,A_m) >=0.

If the carrier is b-invariant, the suffix and prefix (m-1)-word laws agree. Thus D_m-D_(m-1) is precisely the erased leading-branch deficit relative to a uniform reverse action. The forward chain gives the equal quantity log b-H(A_m|A_<m). By stationarity and conditioning, H(A_(m+1)|A_1,...,A_m)<=H(A_(m+1)|A_2,...,A_m)=H(A_m|A_1,...,A_(m-1)). Therefore these increments are nondecreasing in m. Any strictly positive increment forces a persistent positive rate of cumulative deficit. This is the invariant boundary-transfer mechanism behind AC-07/08/09, not a new BBP cancellation bound.

For a finite selected shell the suffix law is the prefix law over I_B shifted one stride, with TV<=1/N; their entropy difference must be paid, not set to zero. At depth m the same finite-alphabet coupling as AC-07 bounds it by h_2(1/N)+(m-1)log(b)/N for N>=2. The identity with the actual suffix law is exact. Iterating on a retained joint record, then passing to an invariant limit, is different from assuming the observed word samples independent.

## Executed controls

transfer_probe.js uses prime-log exponent arithmetic to check 135 two-state rational-channel models, including 60 deterministic cases (30 bijective, 30 mergers) and 25 cases with stationary reference. In 84 cases the mutation "destination KL equals source KL" fails. These are overlapping finite controls of AC-11, not physical thermodynamic measurements or independent mathematical reviewers. See VALIDATION.md.
