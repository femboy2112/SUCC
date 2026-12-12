# VG-01–03 — The literal source as an arithmetic vacuum experiment

Throughout b=16 for the source. Write r_n for the genuine four-pole force, U_0=0, U_n=bU_{n-1}+r_n, s_n=b^{-n}U_n, alpha=π/16, T_n=b^n(alpha-s_n). The main proof spine gives

    r_n=4/(8n−7)−2/(8n−4)−1/(8n−3)−1/(8n−2),
    r_n=6/[a(a+3)]+4/[a(a+4)]+5/[a(a+5)], a=8n−7,
    alpha=sum_{n≥1} b^{-n}r_n, 0<T_n<(8n+1)^{-2}.

All r_n lie strictly between 0 and b−1, are strictly decreasing, and r_1=47/15 while r_n<1 for n≥2 by the positive split. Combining the two even-denominator lanes gives −(3n−1)/[(2n−1)(4n−1)], so every r_n has an odd reduced denominator d_n>1. The product of the four original denominators bounds d_n≤(8n)^4. These identities matter for the exact noise/depth statements below.

## VG-01. Exact event and digit cost (PROVED LOCAL; BBP evaluation imported)

Take a single Haar coordinate Y uniform on [0,1), with its canonical b-adic digit sequence (endpoint ambiguities null). Define the first nonzero digit position n by Y in J_n=[b^{-n},b^{-(n−1)}). Accept iff b^n Y−1<r_n. The accepted subinterval E_n=[b^{-n},(1+r_n)b^{-n}) has length b^{-n}r_n; the E_n are disjoint. Set E=union E_n. Thus P(E)=alpha, and independent trials have sample mean converging a.s. to alpha by the strong law. The event comparator uses the literal rational force, no pi digits. In L²([0,1),Lebesgue), |Ω>=1 and P_E is multiplication by the indicator of E, an orthogonal projector:

    π=16 <Ω|P_E|Ω>.

This is a positive dimensionless observable, not a physical vacuum Hamiltonian. The probability law is declared independently of the arithmetic source and the interaction is source-dependent. For any admissible force 0<r_n<b−1, the same construction realizes its sum. That is an explicit counter to the claim that Haar noise alone selects pi.

Let L be the first depth at which the b-adic prefix certifies accept/reject. At depth k exactly the zero cylinder [0,b^{-k}) and one cell per n≤k remain unresolved. Indeed the threshold (1+r_n)b^{-n} is strictly inside J_n and is non-b-adic because d_n is odd and >1. For k≥n the boundary straddles one cell strictly interior to the exit shell up to grid endpoints; its location is unique and different n have disjoint exit shells. The zero cylinder has both positive accepted and rejected future mass. Hence

    P(L>k)=(k+1)b^{-k},     E L=b²/(b−1)²=256/225.

All digits are consumed in complete radix-16 blocks, so expected bits 1024/225. A terminating oracle algorithm reads until a certificate, not indefinitely to verify the infinite all-zero word. Its arithmetic work is separate from random-bit cost. For |t|<b the stopped-digit PGF is E t^L=1+(t−1)/(1−t/b)^2 by the tail identity; it is not a generating function for the digits of π.

At depth k the number of definitely accepted cylinders is A_k=sum_{n=1}^k floor(b^{k−n}r_n). Thus A_k/b^k≤alpha≤(A_k+k+1)/b^k; the exact force-sum enclosure s_k<alpha<s_k+b^{-k}(8k+1)^−2 is tighter. The stochastic mean estimator has variance 16² alpha(1−alpha)/N and usual square-root sample cost. No fast digit algorithm claimed from sampling, and no computation consumes a completed infinity. The native programmable algebra can implement rational integer arithmetic and comparisons, but the entire sampler has not been compiled to its primitive branch words in this packet.

## VG-02. The unresolved cells are the native rails (PROVED LOCAL)

Let F_k be the partition by the first k radix digits of Y; f=1_E, M_k=E[f|F_k]=P_k f where P_k is the orthogonal conditional-expectation projection. On fully classified cells M_k=0 or 1. On the threshold cell for n≤k its value is

    p_{n,k}={b^{k−n}r_n},

since this is the fractional part of the number of accepted cells in J_n. On the zero cell it is p_{0,k}=T_k, since the future event mass is b^{-k}T_k. These values are exact conditional probabilities of the same original event. Accordingly

    b^k alpha=A_k+sum_{n=0}^k p_{n,k},
    U_k=A_k+sum_{n=1}^k p_{n,k},
    z_k={b^k alpha}={sum_{n=0}^k p_{n,k}}.

Here x_k={U_k} is the raw phase. At the next clock the old threshold probability is p_{n,k+1}={b p_{n,k}}, i.e. a closed rational rotation rail, and a new threshold cell enters. Its modulus is d_n, coprime to b. This gives the actual PORTARUM head rails a source-derived conditional Bernoulli interpretation, not an assertion that their phases or time periods are statistically independent. The original seed and all cell labels remain marked.

The exact conditional variance/Green-type ledger is

    ||f−P_k f||²_{L²}=b^{-k} V_k,
    V_k=sum_{n=0}^k p_{n,k}(1−p_{n,k})≤(k+1)/4.

This follows from the conditional variance identity on each unresolved cell of mass b^{-k}. By nested projections the successive martingale differences are orthogonal, and ||f−P_k f||→0 by the displayed bound. Therefore

    alpha(1−alpha)=sum_{j≥0} ||(P_{j+1}−P_j)f||².

The vacuum's unresolved L² energy (declared mathematical units) decays, yet the renormalized V_k can grow. VG-04 proves an actual-source lower bound. No physical energy law or entropy production inferred; the projections are not unitary, and the original random-coordinate record can be retained.

## VG-03. A reversible vacuum rank exchange and authentic nested seam (PROVED LOCAL)

For any b≥2 and forces 0<r_n<b−1, define s_0=0, s_n=s_(n−1)+b^{-n}r_n and I_n=[s_n,s_n+b^{-n}). These are nested, since each next interval has left shift r_n b^{-n} and width b^{-n}. The intersection of their closures is a single alpha=sum b^{-n}r_n, strictly interior to each finite I_n. Define the following map F on each nonzero Y in its unique exit shell J_n:

    F(Y)=s_(n−1)+Y−b^{-n},   Y∈E_n;
    F(Y)=s_(n−1)+Y,          Y∈J_n\E_n.

The accepted interval is translated to [s_(n−1),s_n), and the rejected interval to [s_n+b^{-n},s_(n−1)+b^{-(n−1)}). Together these form I_(n−1)\I_n with the same lengths. All exit shells partition (0,1). Their destinations partition [0,alpha) and (alpha,1). Complete with F(0)=alpha; F is a measurable measure-preserving bijection of the half-open unit interval. It is continuous at zero since F([0,b^{-n}))=I_n and diameter→0. It is piecewise translation, not a claimed global conjugacy of the radix shift. The finite F_N translates the remaining unresolved cell [0,b^{-N}) intact onto I_N, so it is a finite exact interval exchange. F_N agrees with F on exit shells through N and differs elsewhere by at most b^{-N}; its limit is F. Retaining the source/depth/fate mark gives an inverse on each branch. Pullback by the full bijection is unitary on L²(Haar), and the marked finite exchange likewise. This is a mathematical reversible chart, not a unitary collapse onto the target.

Now condition on Y<b^{-n}; Z=F(Y) is uniform on I_n. Define normalized local coordinate u_n=b^n(Z−s_n), and ambient radix coordinate v_n={b^n Z}. Both are exactly Haar on the circle under this conditional law, and

    v_n={u_n+U_n},        e_h(v_n) conjugate(e_h(u_n))=e_h(U_n)

for every integer h. If the source survives one more step then u_n lies in [r_(n+1)/b,(r_(n+1)+1)/b), and u_(n+1)=b u_n−r_(n+1). The actual raw BBP recurrence is U_(n+1)=b U_n+r_(n+1); u_(n+1)+U_(n+1)=b(u_n+U_n). This is a literal opposite-sign affine synchronization law on the declared surviving domains. It preserves the actual force, with SUCC local advance, FUCC reciprocal chart and CUCC relative displacement. The talisman holds the interval/clock/exit mark; Gandalf is the first certified decision, not an unrestricted oracle. No force or source choice is adjusted after seeing a favorable outcome.

For authentic BBP the nested seam converges to π/16. At depth n its left boundary differs from alpha by b^{-n}T_n, so conditional Haar on I_n is within TV T_n of uniform on [alpha,alpha+b^{-n}) (on the line; same on circle modulo one for sufficiently small widths). This is a source-local completion estimate, NOT normality. F(Y) is Haar and thus normal for a.e. Y, by measure preservation, while Y=0 is a null input; F(0) may be any target permitted by the forces. VG-08 pays the exact conditioning entropy and exhibits a nonnormal zero-seed boundary with all broad hypotheses intact.
