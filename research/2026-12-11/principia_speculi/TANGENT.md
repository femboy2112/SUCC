# SP-06 — Gandalf as a half-angle tangent coordinate (PROVED LOCAL)

Retain SO-02/TE-02: finite-dimensional orthogonal P,Q, common range projector R, P0=P-R,Q0=Q-R, c=||Q0 P0||<1. Assume a nonzero noncommon principal pair with 0<c<1, so c=cos θ for θ∈(0,π/2). Let H_G=2I-P-Q, reciprocal H_G^+ on positive spectrum, zero on its kernel. SO-02's guard lower bound H_G≥(1-c)(I-R) gives norm bound 1/(1-c).

It is sharp for c>0. Choose a unit u∈ran P0 attaining ||Q0u||=c, equivalently P0 Q0 P0 u=c²u (finite spectral theorem). Set v=Q0u/c, then <u,v>=c, P0v=cu, Q0u=cv, Q0v=v. The plane span(u,v) is invariant under P,Q and H_G. In orthonormal coordinates u and (v-cu)/s with s=sqrt(1-c²),

    P=diag(1,0), Q=[[c²,cs],[cs,s²]],
    H_G=[[1-c²,-cs],[-cs,2-s²]].

Trace 2, determinant 1-c², eigenvalues 1±c. Combine lower bound and attained lower eigenvalue: ||H_G^+||=1/(1-c) in this case. At c=0 use separate orthogonal/no-noncommon-mode cases; no assertion that every such guard has gap 1.

Define Gandalf coordinate g=s/(1-c)=cot(θ/2)=tan((π-θ)/2). Exact identity:

    1/(1-c) = (1+g²)/2.

It follows from s²=(1-c)(1+c). As θ→0+ (across a family with the noncommon principal angle shrinking), g~2/θ, susceptibility~2/θ². At θ=0 the intersection can increase; recalculate R. The pseudo-inverse can be discontinuous because the kernel changes. It is a chart/conditioning pole, not automatic physical catastrophe. The real coordinate is a half-angle tangent of a complementary angle, not a claim that every Gandalf event is literally tan(t). In a common unitary basis transport c,g are invariant; changing the constraints physically or reselecting source is not such a coordinate change.

Example: P=span(e1), Q_θ=span(c e1+s e2). For θ>0, R=0 and guard norm diverges as θ↓0, but at θ=0, P=Q, R=P and H_G=2(I-P) has pseudoinverse norm 1/2. Even a perfectly conditioned intersection can be the wrong source alias (SO-R1); even a singular global resolvent can coexist with every seed terminating (SP-04). These are genuine countermodels to a universal catastrophe reading.

Timing is separate: with calibrated one-sweep ticks, TE-02's exact residual c^(2k-1) gives deadline start T-k_min. The tangent coordinate parameterizes susceptibility and predicts growing required worst-case correction cost; a real intervention requires an independently authenticated constraint, viability and clock. Need native arithmetic P,Q derived from selected Collatz or BBP report maps, not arbitrarily chosen angle to fit desired behavior. No Einstein metric or physical tangent field inferred. Probe exact rational Pythagorean blocks plus asymptotic small-angle behavior; independent Python computes matrices and determinant. 

