# CH-01–03 — Carrier topology, causal accessibility and the actual source-dependent natural extension

Parent #739 at 77f7f11a5c38d697d1b44409bfb8c81d3dc6d272. Authorial direction: a carrier can appear partitioned to an observer without changing its intrinsic topology; distinctions beyond a causal horizon remain part of the global history and can characterize a reduced model's defect. This packet supplies a precise mathematical realization and a negative control for the proposed normality implication. Read #725 RO-01/03, #646 BC-0–4, #737 GO-04/05/09, #739 BF-01–06, parallel #740/#741 summaries and #741 primitive collision/arc/energy/ separator work (read-only). The literal original four-pole source and zero seed remain fixed.

Physical analogy only: a classical event horizon is a boundary of causal reachability to future null infinity, not a deletion of spacetime points. An infalling observer's inability to return signals to infinity does not mean the observer cannot receive ANY external signal after crossing. No claim about actual black-hole information recovery, ER=EPR, quantum dynamics, or physical topology is needed below. General background: Stanford Encyclopedia of Philosophy, Singularities and Black Holes, https://plato.stanford.edu/archives/fall2024/entries/spacetime-singularities/ . Classical natural-extension context: https://staff.fnwi.uva.nl/a.j.homburg/Files/forcedcircle.pdf , §2; the exact inverse-limit identification used here is proved directly.

## CH-01. A reversible carrier with an irreversible observation horizon

Use beta=16^4 and the same-sign solenoid of #725,
    Sigma=(R x Q_2)/diag Z[1/2].
Multiplication by beta is an automorphism A. With an integral binary representative z in Z_2 (always obtainable by subtracting a diagonal dyadic rational), define, for q=beta^r, r>=0,
    p_-r([x,z])=frac((x-[z]_q)/q).
At q=1 the residue is zero. Changing an integral-binary representative by a diagonal integer leaves the displayed fraction unchanged. These are continuous circle characters, satisfy beta p_-(r+1)=p_-r mod1, and p_-r=p_0 o A^(-r). They give an explicit homeomorphism with the inverse limit of circle multiplication by beta. Indeed, a compatible sequence y_r with beta y_(r+1)=y_r determines x=y_0 in [0,1); q y_r-x is an integer modulo q. Its negative gives compatible binary residues defining a unique z in Z_2. Conversely the displayed ports give the sequence. Compactness and continuity give the homeomorphism. The inverse-limit carrier is connected (inverse limit of connected compact circles with onto bonding maps); the observed circle is a projection, not a separate physical manifold.

Define future-real observational equivalence by equality of every p_0 A^j, j>=0. This is EXACTLY equality of p_0, since the projected future is determined by that current phase. For two points in one such fiber choose canonical representatives with the same x. Their binary difference is a nonzero z-z' in Z_2 unless the states agree. Its forward valuation grows by 16 per beta-step. Thus at every fixed binary precision it eventually becomes invisible, and the entire real future already fails to distinguish the pair. The automorphism remains one-to-one. A sufficiently deep past port separates the pair, since some residue modulo beta^r differs. This is a declared exact horizon of the observation family. Information in the full state has not been destroyed; nevertheless it need NOT reappear in the same passive real future. A distinct separating port, or an actual intervention coupling to the hidden direction, is necessary.

The hidden distinction characterizes a model of predecessor uncertainty and any joint report involving the binary memory. It does not alter the autonomous future real orbit once its present real phase is exactly fixed. This firewall prevents interpreting an inaccessible register as an automatic dynamical force.

## CH-02. Exact attachment to the literal BBP history

Let b=16, x0=pi/16, U_n=b U_(n-1)+r(n) with U_0=0, original four poles, and use any fixed positive lag d. Write
    D_n=U_(n+d)-U_n,
    R_n^lift=(b^d-1)b^n x0,
    E_n=D_n-R_n^lift=T_n-T_(n+d)>0.
Here E_n=O_d(n^-3) by the genuine positive moment tail. For n=4c, write the source clock
    K_d(c)=F(4c+d)-F(4c)
in Z_2 using the actual backward interpolation F of #646, BC-0. Then K_d(c)=D_n at every original integer clock c>=0. Define raw and corrected solenoid states
    V_n=[D_n,D_n],   L_n=V_n-[0,K_d(c)]=[D_n,0].
The two entries in the raw lift are evaluations of the SAME rational number, not a symbolic reversal. Let f_n=D_(n+4)-beta D_n, the actual four-step return-force difference. Explicitly it is sum_(a=1)^4 b^(4-a)(r(n+d+a)-r(n+a)). Its real magnitude is O_d(n^-3), and in Q_2 it equals K_d(c+1)-beta K_d(c). Consequently the exact finite transition is
    V_(n+4)=beta V_n+[f_n,K_d(c+1)-beta K_d(c)],
    L_(n+4)=beta L_n+[f_n,0].
Completing by the real tail gives L_n^*=[R_n^lift,0], exactly L_(n+4)^*=beta L_n^*. This is a source-relative translation, not a change of the canonical four-pole law. Both finite force and binary clock are charged. No arbitrary choice of past digits is made.

The inverse-history ports now satisfy the particularly simple exact identity
    p_-r(L_n)=frac(D_n/beta^r),
    p_-r(L_n^*)=frac(R_(n-4r)^lift),
    dist_circle(p_-r(L_n),p_-r(L_n^*))<=E_n/beta^r. (CH-1)
For a physical past cut require n>=4r; the analytic lift identity also makes sense earlier. This error is UNIFORM in r, and actually shrinks with backward depth, unlike the moving forward observation in #736. No uniform exact bin equality is claimed at seams. For the raw state, canonical representative is (v_n,v_n), v_n=frac D_n. Subtracting [0,K_d(c)] gives (v_n,-floor D_n). Hence the earlier port is exactly the fractional evaluation of the full integer carry and the fractional state divided by beta^r. Taking its bin in radix beta^r, and paying the one-bit completion seam, recovers BF-6. This is an exact unprojected source-attached inverse observer, not a Monna identification.

## CH-03. The asymptotic skew carrier is rigid topologically but not statistically

On the actual chronological shell keep (u=n/B,c,V_n). Compactness gives stationary subsequential laws for the limiting skew map
    (u,c,V) -> (u,c+1,beta V+[0,K_d(c+1)-beta K_d(c)]).
Reason: the exact finite transition differs only by the real injection [f_n,0], uniformly tending to zero; the macro coordinate advances 4/B and shell endpoints cost O(1/N). Uniform continuity of tests and continuity of K_d give the claim. The (u,c) marginal is du x Haar_2. The continuous change of coordinates V->[V-[0,K_d(c)]] conjugates this skew map to (u,c,L)->(u,c+1,beta L). All original limiting laws obey it; conversely it is a model class, NOT the assertion that all of its measures occur along the selected zero-seeded path.

The invariant measures of the corrected system correspond bijectively to invariant measures of its projected system (u,c,s)->(u,c+1,beta s). For each projected invariant measure, define finite past-coordinate laws from the earliest coordinate at clock c-r by taking the projected measure there and advancing the deterministic circle and clock maps. These laws are consistent by invariance, determine a unique measure on the inverse-limit space by the usual probability extension theorem, and are shift invariant. The pushforward is the prescribed projected law. Every open inverse-limit cylinder contains a cylinder at a single sufficiently early coordinate; thus a full-support projected law gives a full-support lift. This remains true with a static macro coordinate and full-support independent adic clock.

In particular take a biased iid digit law with all digit probabilities positive, independent of the macro and binary clock. It has full circle support, is beta-invariant, and is singular relative to Haar: almost every digit history has the biased frequencies by the strong law, whereas Haar gives the uniform frequencies. Its unique lifted invariant law has FULL SUPPORT on the identical corrected solenoid, is singular relative to lifted Haar, and obeys the same exact limiting skew transport after undoing the source clock translation. It can additionally be joined independently with the product Haar fixed-prime atom banks. The coherent full-support Markov control of #739 gives another such example. The finite exact four-pole rational states are NOT those countermodels.

Thus the difference between a Haar and a non-Haar observation law need not be any change of the intrinsic topology; even support can remain identical. The branch runaway of BF-2/4 is a measure-relative divergence on this fixed carrier. The classical probability models show that the limiting geometry, clock, source-tail vanishing, and exact reversible topology alone cannot force normality. The original finite rational/source selection must supply further arithmetic constraints. This is a negative result for that class of arguments, not a claim that the actual pi law is singular.

Claim status: CH-01/02 exact algebra/topology and inherited BBP identities; CH-03 elementary natural-extension/compactness deductions and standard iid countermodel. No physical horizon derivation or selected Weyl bound. The finite clock and port receipts calibrate the formulas, not the limiting laws.

