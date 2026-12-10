# BF-01–03. Causal depth, reciprocal mirrors and informational bifurcation

## BF-01. FUCC as an operator along causal computational depth

On H=ell²(N_{>0}), with finite-support common core, let S|n>=|n+1>, V_p|n>=|pn> (genuine primes are authenticated separately), N|n>=n|n>, L=log N. Direct basis evaluation gives
\[
V_p S=S^p V_p,\quad V_p^\dagger S^p=S V_p^\dagger,\quad
[N,V_p]=(p-1)V_pN,\quad [L,V_p]=(\log p)V_p.
\]
Also [L,S]|n>=log(1+1/n)|n+1>, hence [L,S] is compact (weighted shift with weights tending to zero), while [L,V_p]=log(p)V_p is noncompact: an orthonormal sequence has images with constant nonzero norm. This is a sharp operator distinction between vanishing local log-step size and persistent FUCC log-scale displacement.

For positive integers m,n with m>=n, in the forward-only S model (no arbitrary jumps or precomputed oracles) the unique primitive length is m-n. Thus the cost of V_p on n is exactly C_S(n,pn)=(p-1)n; the relative logarithmic depth is log p. Repeating V_p k times costs n(p^k-1) in forward S steps and k in the declared FUCC gate model. For p,q the costs compose: C_S(n,pqn)=(q-1)n+(p-1)qn, and both orders telescope. This is an exact causal path-length accounting, not a complexity-theoretic lower bound for every computation or a physical proper time. Clock dilation is not a Euclidean rotation: S has range codimension 1, V_p has infinite range codimension, so no unitary conjugacy between them. RSFP-02 repairs the partial inverse using the actual p-residue register, not deletion of its phase.

On the literal BBP history U_0=0, U_j=16 U_(j-1)+r(j), define the affine transport for m>=n:
\[
F_{n,m}(u)=16^{m-n}u+\sum_{j=n+1}^m16^{m-j}r(j).
\]
F_{m,k}F_{n,m}=F_{n,k} by splitting the sum. The lifted S and V_p on (n,u) use F_{n,n+1} and F_{n,pn} respectively. Their affine square commutes for every initial u, not just the selected seed. In particular FUCC does NOT mean multiplying the BBP value by p.

Let a_h(n)=exp(2pi i h U_n), D_h|n>=a_h(n)|n>. D_h S D_h^* and D_h V_p D_h^* carry the authentic endpoint phase differences. They still obey the exact affine square by simultaneous conjugation. Each endpoint-phase product telescopes; the relative plaquette phase is one. The same holds for every deterministic phase tape including a locked seed. This is a useful negative theorem: an endpoint dressing by itself is a flat connection, not a proof of intrinsic curvature or mixing. A nontrivial loop response requires an independently defined interaction, projection, or non-flat transport. Do not interpret gauge choice as gravity.

## BF-02. Arithmetic EPR, weighted mirror and actual FUCC overlap

The archivable arithmetic TFD at beta>1 is
\[
|\Omega_{\beta,h}\rangle=\zeta(\beta)^{-1/2}\sum_{n\ge1}n^{-\beta/2}a_h(n)|n,n\rangle.
\]
Reduced states equal diag(n^-beta)/zeta(beta), independent of h and the phase tape. Their entropy is log zeta(beta)-beta zeta'(beta)/zeta(beta), by absolute convergence. Both sides have H=log N and (H_S-H_F)Omega=0. The normalization fails at beta=1. With D=diag(n^-beta/2 a_h(n)), on operators for which the state-conditioned mirror is bounded (or on a verified common domain),
\[
(A\otimes I)\Omega=(I\otimes D A^{\mathsf T}D^{-1})\Omega.
\]
This follows by matching each basis coefficient; D^-1 is unbounded, so not an unrestricted bounded-operator identity. For V_p the mirror maps |pn> to p^(beta/2) a_h(n)/a_h(pn)|n>, and zero off its image. Norm p^(beta/2). Composition reverses, not physical time or signaling.

Let M>=qN,pN and Gamma=M^-1/2 sum_(j=1)^M a_h(j)|j,j>. Define W=sum_(n=1)^N |qn><pn| for distinct positive primes p,q. Then
\[
\langle \Gamma|W\otimes W|\Gamma\rangle
=\frac1M\sum_{n=1}^N a_h(pn)\overline{a_h(qn)}.
\]
One-sided means vanish because W has zero diagonal. The connected correlation is N/M times the actual FUCC average, with the normalization explicitly paid. The entropy log M is identical for all phase tapes. All phase-twisted states are related by a one-side unitary: they have no intrinsic entanglement invariant distinguishing them; it is the FIXED marked source operators, clocks and locality contract that distinguish their correlations. No local unitary on one exterior changes the other's marginal. Joint measurements require permitted causal communication or a common future as in PO-01. None of this identifies the arithmetic TFD with the HHI state.

For a finite bank P of m primes define |F_p>=N^-1/2 sum a_h(pn)|n>, and |Xi>=m^-1/2 sum_p |p>|F_p>. Then rho_T has entries <F_q|F_p>/m, with purity 1/m+m^-2 sum_(p!=q)|<F_q|F_p>|². Thus vanishing off-diagonal correlations is equivalent to maximal mixing of the orientation register for that fixed bank; total state stays pure. BF-04 supplies a sufficient criterion for normality, not a necessary condition on every pair.

## BF-03. Seam and influence-functional model, and its falsifiers

On a finite path-label space and a hidden rail space with density rho, a controlled unitary U=sum_gamma |gamma><gamma| tensor U_gamma gives a dephasing channel with coefficient
\[
G_{\gamma,\gamma'}=\operatorname{Tr}(U_\gamma\rho U_{\gamma'}^\dagger).
\]
It is a Gram matrix of Hilbert–Schmidt vectors U_gamma sqrt(rho) (orientation convention as displayed), positive semidefinite and diagonal one. The observed density has entries rho_obs(gamma,gamma') G_gamma,gamma'. For two equally weighted pure branches with conditional record states R_S,R_F the eigenvalues are (1±|gamma|)/2, gamma=<R_F|R_S>. The total purification remains pure; decreasing visibility increases bipartite entropy from 0 to log 2. This is the mathematical meaning of informational bifurcation. For mixed environments the purification must include the reference; do not equate reduced entropy with distillable entanglement. Generic unitary dynamics need not generate a unique measurement outcome, and horizon crossing need not produce decoherence.

For independent fresh pure record factors, gamma_L=product_j <r_j^F|r_j^S>, so D_L=-log|gamma_L|=sum_j D_j (allow infinity). Divergence gives local decoherence. For interacting/reused records this fails: controlled X on a qubit initially |0> writes orthogonal records, and a second controlled X erases them exactly. Arbitrarily many identical gates on both branches give relative operator I and visibility one; one controlled X can give visibility zero. Relative gate complexity C_G(U_F^dagger U_S) and return amplitude are distinct quantities. No general monotonicity of decoherence with computation, seam number or complexity follows.

More directly, for any unit tape f(n)=a_h(pn)overline(a_h(qn)), a deterministic retained record partition A defines the observable conditional amplitude E(f|A). Along nested A_k the exact nonnegative information ledger is
\[
\|E(f|A_{k+1})\|_2^2-\|E(f|A_k)\|_2^2
=\|E(f|A_{k+1})-E(f|A_k)\|_2^2.
\]
At the trivial partition it is |C|², at the full clock partition it is one. This is an orthogonal conditional projection identity, not independent fresh physical records. It is compatible with PO-06 and DC-01/02, and does not manufacture arithmetic cancellation. Appending arbitrary orthogonal labels can always erase a simulated interference signal even when the selected phase tape is a lock. The native seam must retain a calibrated map from the original two-sided source operator; erasing or tracing away the witness cannot prove cancellation.

For a source-embedded relative history with a field and geometry configuration, a proposed influence functional F[gamma,gamma']=Tr(U_gamma rho_field U_gamma'^dagger) gives phase and magnitude. On a nonzero branch write F=e^(i S_IF/hbar); Im S_IF=-hbar log|F|. Variation of a properly specified real covariant effective action can give induced force and stress; imaginary part describes decoherence in a reduced state, not a classical stress-energy by itself. The required quantum physical state, gauge-invariant factor/algebra choice, local interaction, causal seam and renormalized stress have not been constructed. PONTIS provides a classical native bridge and compatible fixed-background free HHI state, not this dictionary. BF-09 supplies a finite spectral model with explicit boundaries.

Next falsifier: compare a fixed coherent zero-seed source gate, its same-forcing lock, a simultaneously gauge-transformed gate/observable, and an artificially dephased copy under identical independently calibrated interaction. Only a source-faithful observable that distinguishes the appropriate controls may be used in BF-04/BF-07.
