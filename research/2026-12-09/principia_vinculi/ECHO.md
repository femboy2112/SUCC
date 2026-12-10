# VI-06/07 — the literal BBP coherent echo and an entropy obstruction to persistent bias

Pin #783 HO-08 and #789 TR-07/08 at 84c5bd79bc81ef5b4c898f68fc05f92c8a1d867b, read-only sibling. We use the proved-paper matrix bound there as an explicit inherited hypothesis. No claim that mathematical coherent phase preparation occurs in nature or that quantum resources solve the selected arithmetic problem.

## VI-06. Exact echo entanglement identity (paper proof)

Let |u_B>=B^-1/2 sum_(t=1)^B |t>. For fixed h nonzero let D_h be the diagonal unitary with entries e(h b^(N-t) beta) on the actual completed orbit, beta=15pi/16, N=2B+1. A finite source-rational implementation uses e(h R_N/b^t) and/or the actual R_(N-t) with the inherited paid tail. Declare a talisman qubit prepared in |+>, coherently controlling D_h. The output pure state

    |Echo>=(|0>|u_B>+|1>D_h|u_B>)/sqrt(2)

has reduced qubit matrix (1/2)[[1,conj W],[W,1]], where W=<u_B|D_h|u_B> is the literal signed Weyl mean (with the stated errors if a rational implementation is used). Its eigenvalues are (1±|W|)/2. In bits the entanglement is exactly

    E_echo=h2((1+|W|)/2).

Hence all fixed nonzero harmonics tending to one ebit on all dyadic shells is equivalent to the existing Weyl normality gate for pi, using the inherited multiplication-by-15 transfer. This is an EXACT REFORMULATION, not an independent proof. Computing or preparing D_h on the selected history requires the arithmetic source; a hypothetical device that supplies its value as an oracle adds no proof. The reference qubit and coherent clock superposition are extra operational degrees of freedom. An actual deterministic basis history has no such automatic entanglement. Entropy close to one at finite B is a diagnostic only.

Use HO-08's exact grouped split for the actual N terminal: q=QE, Q complete 3/5 bank, c=[A E^-1]_Q, u=[A Q^-1]_E, z=(A-cE-uQ)/q, w=[z+c Q^-1]_(b^B), P(t)=[c b^-t]_Q/Q and F(t)=[w]_(b^t)/b^t. The echo overlap using e(hP)e(hF) differs from the completed W by O_h(1/B). Factor the controlled operation into successive primary and complementary phase gates, both diagonal in clock. Their joint effect can erase rather than increase talisman-clock entanglement. An exact all-zero completed word (APX-04) gives |W-1|<=2pi|h|/(B(b-1)), and low echo entanglement despite substantial hidden arithmetic complexity. Such an old-charge alias preserves primary bank and binary register but not literal initial seed. This is a calibrated falsifier of a generic "more entanglement means normality" assertion.

## VI-07. Entanglement cost of coherent cancellation of the primary field (paper proof)

Use TR-07's partition t=1+iH+j, 0<=i<m=floor(B/H), 0<=j<H, and h fixed. Set A_ij=e(hP(t)), F_ij=e(hF(t)), both unit entries. Define normalized bipartite phase vectors

    |a>=1/sqrt(mH) sum_ij conj(A_ij)|i>|j>,
    |f>=1/sqrt(mH) sum_ij F_ij|i>|j>.

The conjugation is essential for the actual signed product (not correlation with the wrong sign). Let delta_B=||A||_op^2/(mH), the largest Schmidt probability of |a>, and p=|<a|f>|^2. Then p is the squared actual selected pairing on the retained rectangle. By TR-07,
    H=floor(B^(8/9) log(2B)^(2/9)),
    delta_B <<_h B^(-1/9) log(2B)^(2/9).
The discarded clock tail costs O(H/B); grouped terminal transport costs O_h(1/B).

Let S(f) denote pure-state entanglement across the two clock coordinates, in nats. The following stronger entropy criterion is exact:

    S(f) >= p log(1/delta_B) - h(p).                          (VI-ENT)

Here h(p)=-p log p-(1-p)log(1-p). Proof: Schmidt-dephase f to the separable state sigma=sum_i s_i |u_i v_i><u_i v_i| where f=sum_i sqrt(s_i)|u_i v_i>. Directly D(|f><f| || sigma)=-sum s_i log s_i=S(f). Every normalized product vector has squared overlap with a at most delta_B by the singular-value variational characterization. Hence q0=<a|sigma|a><=delta_B. Apply quantum relative-entropy data processing to the binary projective measurement {|a><a|, I-|a><a|}. It gives

    S(f)>=p log(p/q0)+(1-p)log((1-p)/(1-q0))
        >=p log(1/delta_B)-h(p).

Boundary probabilities understood by continuity; q0=0 implies p=0 by support. The stronger binary KL bound D_Bern(p||delta_B) applies for p>=delta_B by monotonicity in q0. The same test on any mixed phase state bounds its relative entropy of entanglement from below (infimum over separable sigma), with p now the projection probability, not a signed amplitude for an arbitrary mixed state. Data processing is a standard quantum information result; see Wilde/Khatri, Principles of Quantum Communication Theory, Theorem 7.4, https://www.markwilde.com/PQCT-khatri-wilde.pdf . The new arithmetic input is the literal source and TR-07's actual primary bound, not a claim of novelty for quantum relative entropy.

Consequently for the actual phase f,
    |W_B(h)| <= sqrt((S(f)+log 2)/log(1/delta_B)) + O_h(H/B+1/B)
when delta_B<1. In particular S(f)=o(log B) on the prescribed partitions for each fixed h suffices for normality. Persistent |W_B(h)|>=eta>0 implies along witnessing shells
    S(f) >= (eta^2/9 - o(1)) log B.
This is a genuine conditional sharpening of the rank route: entropy can be small even if rank is full, and VI-ENT also covers any Schmidt-tail distribution. It is not a sufficient condition on talisman-clock echo entropy alone. In the mixed-state extension a small relative entropy of entanglement suppresses the primary projection, but a physical interpretation and preparation are needed before transporting it back to the selected amplitude.

The finite hostile experiment compares actual f with the APX-04 zero-word alias. Both have high row/column entropy, while the echo entropies differ drastically. At B=4096, h=1 and diagnostic H=m=64 (NOT the optimized TR-07 asymptotic schedule), actual |pairing| about .016856 and alias about .9999992; actual S(f) about 5.2933 bits and alias 5.2747 bits. The entropy upper-bound route is not demonstrated for the literal complement and may not be natural at this cut. High complementary entanglement is necessary for persistent bias under the vanishing-delta aperture but far from sufficient. The crucial object is the oriented overlap of primary and complementary phases. An unphased entropy law or a merely high-entanglement carrier is not enough.

## Next discriminating probe

Try a source-derived, history-sensitive restriction on the oriented overlap in VI-ENT, not a claim that the actual f has sublog entropy from high-dimensional activation alone. Preserve the literal seed and retarded source terms; compare actual and same-envelope zero-word aliases that share the primary state, birth thresholds and much of the entropy spectrum. Determine whether a causal gate family generated from the actual zero initial boundary has restricted Schmidt / relative-entropy cost or a signed echo estimate not shared by those aliases. The selected coupling remains OPEN. No physical ER=EPR, gravitational energy, quantum speedup or causal metric derived from this echo.
