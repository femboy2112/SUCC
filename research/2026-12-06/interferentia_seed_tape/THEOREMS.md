# ST-01–05 — BBP seed tape, two-sided straightening and counterfactual automata

Authorial direction: give the observer a rational seed variable 0.000... and interpret its path history through causal state space as an automaton using that variable as its tape. Parent #725 at ec0e599b0bb05fdee9f80a8e8b230f33b1a1e4b7; read-only donor #646 at a991aa8ada68f5fa9d18bbc6fb6aaf2da842b281, BC-0–7. Preserve original four-pole forcing, literal zero seed for the selected computation, and source chronology. Nonzero seeds below are comparison probes only.

## ST-01. Tape, program and execution are different objects

Let b=16, r(n)=4/(8n-7)-2/(8n-4)-1/(8n-3)-1/(8n-2), x=pi/16. Use a rational seed s in [0,1) with odd denominator so that it is also 2-adically integral. Define the externally clocked comparison execution
    U_0(s)=s,
    U_(n+1)(s)=b U_n(s)+r(n+1).
Then
    U_n(s)=b^n s+U_n(0).
The literal selected seed remains s=0. A rational seed has an eventually periodic base-b expansion; no arbitrary infinite independent information is attributed to it. The program r is a separate source of information. For each fixed clock n the seed derivative of this affine expression is b^n, even at s=0. This is a retained differential at a zero-valued seed, not ordinary multiplication of zero producing a nonzero scalar.

The inherited real forward tail T_n=sum_(j>=1)b^-j r(n+j) satisfies
    U_n(0)+T_n=b^n x,
    T_(n+1)=b T_n-r(n+1).
The inherited #646 backward 2-adic interpolation
    F(t)=sum_(j>=0)b^j r(t-j), t in Z_2
is an isometric bijection, obeys F(t+1)=b F(t)+r(t+1), and has the source-specific anchor F(0)=0. Thus F(n)=U_n(0) in Q_2 for every nonnegative integer n. These inherited statements are not reproved by the finite calibration.

## ST-02. Exact two-sided straightening of the actual affine map

Use #725's same-sign diagonal solenoid Sigma=(R x Q_2)/diag Z[1/2] and the actual affine map A_n([a,z])=[b a+r(n+1),b z+r(n+1)]. Its selected state with comparison seed s is S_n(s)=[U_n(s),U_n(s)].

Define a time-dependent reference
    P_n=[-T_n,F(n)].
It obeys P_(n+1)=A_n(P_n), by the two recurrences above. Consequently the translated coordinates W_n(s)=S_n(s)-P_n satisfy the EXACT autonomous equation
    W_(n+1)(s)=b W_n(s),
    W_n(s)=[b^n(s+x),b^n s].                            (ST-1)
This is a conjugacy by time-dependent translations, not a claim that the original source is unnecessary. Its reference contains the real future tail and the source-attached backward interpolation. For the blank seed, W_n(0)=[b^n x,0]. The zero seed remains an exact boundary condition; the reference at clock zero is [-x,0], not the zero element.

Normalize the representative by subtracting the integer J_n=floor(b^n(s+x)) diagonally. The real coordinate becomes y_n={b^n(s+x)}, the 2-adic coordinate becomes b^n s-J_n. With sign-adjusted memory
    w_n=J_n-b^n s,
    d_(n+1)=J_(n+1)-b J_n=floor(b y_n) in {0,...,b-1},
we have
    y_(n+1)=b y_n-d_(n+1),
    w_(n+1)=b w_n+d_(n+1).                              (ST-2)
For s=0, w_0=0 and w_n=J_n is exactly the growing integer prefix of x. This is the classical two-sided radix transducer, with the exact source-derived change of coordinates (ST-1). For other rational seeds w_n is 2-integral but need not be an ordinary nonnegative integer. The source integer U_n, its raw fractional part, and the normalized tape memory w_n are different registers. The completed tape is not an a priori blank real coordinate: the source-dependent reference supplies x.

## ST-03. Pay the raw carry correction

Set u_n={U_n(s)}, M_n=floor U_n(s), C_(n+1)=floor(b u_n+r(n+1)). Then M_(n+1)=b M_n+C_(n+1).
The exact seam bit e_n=floor(u_n+T_n) is in {0,1} because the genuine T_n is positive and less than one, including T_0=x. Hence
    J_n=M_n+e_n,
    d_(n+1)=C_(n+1)+e_(n+1)-b e_n.                    (ST-3)
The integer prefix tape is w_n=M_n+e_n-b^n s. The seam is a discrete coboundary with a radix multiplier; it cannot be omitted in a digit-level claim. In particular the rational comparison seed s=2/37 gives U_1(s)=2219/555=4-1/555, while U_1(s)+T_1>4. Thus C_1=3 and d_1=4, since e_0=0 and e_1=1. The exact finite interval probe certifies this inequality without numerical pi.

The reference T_n involves future source terms. For a known source program, its finite lookahead partial sum through j=l has a one-sided remainder <=b^-l r(n+l+1)/(b-1), from positivity and monotonicity. These follow also from the positive source moment representation in the ancestry. Since b^n(s+x) is irrational for rational s, a sufficiently accurate interval eventually resolves its integer floor for each fixed n. This is an effective finite-prefix procedure, not a uniform bound on necessary lookahead or an assertion that a finite observer without the future source law already possesses the completed tape. At seam ambiguity retain the interval. No normality is inferred from computability.

## ST-04. Two different finite automata agree on the entire selected execution

Fix k>=1 and q=b^k. By #646 the finite register F_k(t)=F(t) mod q is a permutation of Z/q, evaluated by the last k terms of the backward source sum. Construct two machines.

External-clock machine:
    A_(n,k)(a)=b a+r(n+1) mod q.
The physical source index n is separate from the register. For arbitrary initial register a, its state after n steps differs from F_k(n) by b^n a mod q. In particular after k steps every initial register has collapsed to the same F_k(k). The number of distinct images after j<=k steps is b^(k-j).

Autonomous clock-seeded machine:
    C_k(a)=F_k(F_k^-1(a)+1).
Here the register is decoded as a source-time address, and the next forcing is obtained at THAT decoded address. This is a q-cycle permutation, so all q initial states remain distinct at every finite step. Both machines agree along the genuine zero-seeded path: A_(n,k)(F_k(n))=C_k(F_k(n))=F_k(n+1). They give incompatible counterfactual predictions when the register is varied while physical time is held fixed. They are not the same observer operation. In the full Z_2 version C=F o (+1) o F^-1 is an isometric odometer conjugacy, as already proved in BC-2. Its agreement with the external source along the selected trajectory does not authorize clock shifts by arbitrary 2-adic values as real source paths.

The selected trajectory alone cannot discriminate these two semantics of a seed variable. A counterfactual seed intervention with a fixed source clock does. For example, at k=1 the externally clocked next map sends every register to r(1) mod16, whereas the autonomous map visits all 16 states. Exact finite probes check q=16,256,4096 and the external image counts.

## ST-05. The actual limitation of a fixed-resolution tape observer

Any time-homogeneous deterministic machine on a finite state set, with output depending only on its current state, has an eventually periodic output. The particular autonomous C_k gives a periodic output of period dividing q. Consequently the exact digit emissions of x cannot be generated by a fixed-resolution autonomous binary register alone, since x is irrational. The same conclusion holds for any continuous map from Z_2 to a finite discrete output alphabet: compactness implies it factors through some finite modulus 2^j, so its output on integer clock times is periodic. This is a scope-specific readout obstruction, not a computational complexity lower bound or a normality proof. Growing memory, explicit time input, or additional arithmetic state can evade it.

The externally clocked seed perturbation z_n=b^n s also makes #725's binary rigidity assumption concrete: for s!=0 and fixed m, v_2(z_(m+2^j)-z_m)=4m+v_2(s) for every j>=0, since b^(2^j)-1 is odd. Although z_n tends to zero 2-adically as n tends to infinity, it is NOT uniformly continuous in the natural 2-adic clock. This is different from the autonomous clock isometry. Thus seed synchronization is not the missing ordinal lift. Requiring a coherent perturbation with clock continuity would exclude these perturbations; but the implication from nonnormality to such a perturbation remains unproved. The exact original zero seed and full forcing already select one orbit; uniqueness does not imply normality.

Finally rational s cannot generate opposite normality truth under fixed full source, by #725 RO-04 rational translation invariance. A blank seed is a meaningful computational anchor, but a rational tape intervention alone does not turn the hypothetical nonnormality witness into a distinct source-exact execution.

**Frontier.** Retain the integer prefix/carry correction as the emitted tape and use the actual four-pole law as a program, not a freely variable signal. Investigate whether the rank-specific full-order residual of #723 admits a source-compatible finite-state approximation with controlled growing memory and an error bound at the real observation horizon. Such an estimate must survive the externally clocked versus autonomous intervention control and pay the future-tail/seam budget. No such source-selected estimate is established here. Base-16 pi normality and RH remain open.

