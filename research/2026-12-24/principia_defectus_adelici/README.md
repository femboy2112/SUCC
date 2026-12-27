# PRINCIPIA DEFECTUS ADELICI
## Native cross-place compensation rigidity, Collatz terminal cylinders, and the cost of real-phase clustering

Research-only stack on [RECIPROCITATIS ADELICAE #1042](https://github.com/femboy2112/SUCC/pull/1042), exact parent ab94e0bcd76105c80544fe41410cbbbd99d40339. DS #1040, DG, VA, CA, ES inherited; sister [CG #1043](https://github.com/femboy2112/SUCC/pull/1043), [PA #1036](https://github.com/femboy2112/SUCC/pull/1036), DLG #1041 read-only. CG controls switch-defect cost, PA constrains complementary tracking on contact subsets. Here the same chronology is conditioned on the **actual joint RA dyadic/ternary chart**, not two independent samplers. No new probability law for the observer, no invented phase, no change to original source.

### DA-01 — finite fold, twist and unfolding (exact)
At precision k,m the same integer z has addresses (z mod 2^k,z mod 3^m). Their joint address is equivalent by CRT to z mod 2^k 3^m. A lossless report of all 3^m states needs ceil(m log2 3) binary bits. This is a *finite-resolution* statement; Z_2 and Z_3 have the same cardinality. Neither admits a nonzero continuous additive homomorphism into the other: every finite p'-primary quotient of a pro-p image has trivial image if p!=p'. Conversion of integer representatives is possible with carry; it is not an additive continuous identification of the two completed clocks. For z=2^k q+r, the ternary address requires the quotient q modulo 3^m in addition to r. No unresolved lift can be dropped.

The repository already has the affine word/cylinder and exact oriented Laurent engine in GA-35–38 (GANDALF VII), PA-05 (PISOT ADELICI), and the ternary lift/terminal-port analysis in COLLATZ_FRONTIER (archival paths in SOURCE_BLOBS). The new contribution is their explicit terminal-coordinate coupling to the signed native Gamma block and the mixed-label odd-prime sieve, not a priority claim for the classical affine formula.

Use shortcut Collatz T(x)=(3^e x+e)/2, e=x mod 2. For an actual parity word w=(e_0,...,e_(t-1)), put S=sum e_j and C_w=sum_j e_j 2^j 3^(sum_(l>j)e_l). By induction,

    2^t T^t(x)=3^S x+C_w.

The word fixes exactly one x mod 2^t, z_w=−3^(−S)C_w mod 2^t. For existence, induct on length: each extension of a cylinder x=z+2^t l selects one parity of l because terminal slope is 3^S (odd). Thus 2^t words biject with dyadic cylinders, and within a cylinder the terminal points form an exact progression of difference 3^S. Their first S ternary trits satisfy y=2^(−t) C_w mod 3^S. The next m trits lift the other rail: from y mod 3^(S+m) recover x mod 3^m by (2^t y−C_w)/3^S mod 3^m, and sew to z_w with CRT. A terminal y incompatible with the forced prefix is rejected. Added uncertainty of 2^t in x is invisible to the entire parity word but changes y by 3^S, including the next trit. This is a literal asymmetric branch-conditioned encoding and inverse, not Collatz termination. A simple source-independent count does not prove that the observed words are uniformly sampled.

**Actual Gamma intertwiner.** Let B_J=A_J+delta_J be the exact BBP upper boundary and V_J=16^J B_J, g_J the original four signed source-lane differences (eight pole denominators) Gamma force (DG). D is the positive common denominator of V_J,V_(J+r), and all g_(J+l) (odd by the native rational recurrence). Define X=D V_J, Y=D V_(J+r), K=D sum_(l=0)^(r−1)16^(r−1−l)g_(J+l). Then

    Y=16^r X−K
    Y mod 2^min(t,4r)=−K mod 2^min(t,4r).

Thus the first min(t,4r) parity bits of Y are fixed by the signed Gamma block. At t>4r, recovering Y's full dyadic cylinder requires the earlier X mod 2^(t−4r). On the ternary rail 16 is a unit, so Y mod 3^m recovers X mod 3^m given K. For the actual (potentially different) parity words w_X,w_Y with odd counts S_X,S_Y,

    2^t[T^t(Y)−16^r T^t(X)]
       =16^r(3^S_Y−3^S_X)X−3^S_Y K+C_Y−16^r C_X.

This is the switched affine defect, not a commuting diagram obtained by forcing the same word. Every signed lane, winding integer, D and boundary is retained. The cleared integers are a specified finite arithmetic model, not an assertion that BBP intrinsically obeys a Collatz orbit. Different D may produce different words. The origin of the Gamma history is the unchanged null seed; Y+2^t is a *mutation control*, not another admissible source.

### DA-02 — common birth packet on a moving chronological diagonal
Fix s>=0,k>=1,r>=1,h!=0 integer, b=16,m=b^k−1, depth d>=1. At integer shell scale H>=8, use J in [H,H+floor(H/8)). Let j(J) be the first positive chronological row whose critical cut is J (SS), i=J−s−d, j'=j(J+r), i'=i+r. Retain only mature pairs for this formula, with duplicate row labels, immature rows and lag-crossing edges accounted for separately. Define q=m(b^(s+j)−b^(s+i)), q' similarly and

    x_J=h(q' B_(J+r)−q B_J)
    a_J=h(q'−q), selected real phase=a_J A (mod 1).

The exact force Gamma sewing is B_(J+r)−B_J=−sum_(l<r) g_(J+l)/b^(J+l+1). x is a signed rational reference, not the selected irrational angle. All rows share one deeper rational enclosure A in [A_K,A_K+delta_K]; the two signed endpoint corrections for a_J A−x_J, including the sign of a_J, are explicit. Uniformly e=max absolute correction=O(1/H): VA's upper error relative to delta_J is O(1/J), q delta_J and q' delta_(J+r) are bounded by the critical staircase (q <= row degree); choose deeper K as implemented, such that |a_J|delta_K=O(1/H). For the last assertion, j=J+2 log_b J+O(1) from the critical bounds, delta_K=O(b^(-K)/K²), and K exceeds the highest cut by at least 2 log_b(max j'+1)+O(1).

Use DG's genuine common packet P=prime_packet(H,floor(H/8)−1+r); each p is a unique literal BBP pole hit up to the last upper boundary. Its p-primary coefficient rho_p in B_J is nonzero and constant throughout the shell. On a maximal consecutive persistent block with j'−j=r and j−J=lambda fixed,

    R_p(J)=rho_p C b^(J−d) mod p,
    C=h m (b^r−1)(b^(lambda+s+d)−1).

Here R_p(J)/p is exactly the p-primary part of x_J in Q/Z; proof by substitution, not a real approximation. Discard no marks: primes dividing C give zero projected component and are recorded in a separate lost packet. The surviving log mass W satisfies W=Theta(H), uniformly in mature depths. Indeed the classical PNT in reduced residue classes mod 4 gives log mass of common packet (27/8+o(1))H: split p in (9H/4+O(1),8H] and inert p in (3H+O(1),4H], with coefficients 23/8 and 1/2. Loss product divides |C|, whose log <=(9/8 log b)H+O(log H), since lambda+s+d<=j and fixed h,m,r. Thus W>=(27/8−9/8 log 16+o(1))H, strictly positive. This uses PNT-AP (as in DS); no asymptotic claim from finite checks. There are O(1) distinct offsets on the relative shell since j−J is nondecreasing and equals 2 log_b J+O(1); the lag-crossing changes occupy O(r) cut labels for fixed r. Truncated maturity intervals are explicitly charged. On a full original chronological triangle keep the inherited duplicate, short and boundary counts, not just these first-representative strands.

### DA-03 — mixed-place conditional sieve (new)
For n,m3>=1, RA gives the mature joint label a=(c,u,t) which is an exact bijective encoding of J mod Q=2^n 3^(m3+1). In particular the ternary chart label is NOT the 3-primary part of x_J. Record both. Fix a label inside one persistent block of L consecutive J. The subsequence has stride Q and each surviving prime mark traverses an orbit with period

    d'_p=ord_p(b^Q)=ord_p(b)/gcd(ord_p(b),Q).

Within one period each residue is distinct. For arbitrary <=D nominated residues per p per label, the number of hits is <= D ceil(L_a/d'_p) where L_a is the full fiber size. With positive weights w_p=log p, W=sum w_p, S_Q=sum w_p/d'_p, and M occupied labels (M<=min(Q,L)), double counting gives weighted hit fraction <=min(1,D(S_Q/W+M/L)). In particular each prime/label can nominate the most frequent residue **after** inspecting the full data. The same bound holds with floor(log2 p) weights; no independence hypothesis.

The elementary reduced-order estimate is new at the joint resolution. For each exact d', its primes divide b^(Qd')−1, so

    S_Q <= (Q log b) T+W/T    (integer T>=1).

Use floor(log2 p) then the coefficient is 4Q exactly as an upper bound. Optimize T to obtain S_Q/W=O(sqrt(Q/H)) for Q=o(H), using DA-02. Therefore the simultaneous dyadic and ternary conditioning retains an anti-concentration result on the authentic odd-prime coordinate. When Q is comparable to or larger than L the upper bound may be one; no false sub-resolution inference.

### DA-04 — cross-place compensation rigidity (new finite theorem and asymptotic conditional inverse)
Set v_p(J)={x_J−R_p(J)/p}, c_p(J)=floor(p v_p(J)). Keep v, the full residue, actual dyadic and ternary primary parts, and remaining complementary rational phase. Real-angle near-contact in an arc of width 2/H can occur only if x_J lies in its closed e-padded arc of width w=min(1,2/H+2e). A fixed complement bin allows at most N_p=min(p,ceil(pw)+2) primary numerators, because the bin itself has width 1/p. This holds also for the rowwise outer set S of all J whose possible real phase over the shared interval intersects the closed target. The true contact set is contained in S; the exact common-source sweep may improve this bound.

For every p AND mixed-place label, nominate the D most frequent complement bins among the full block, and let tau be the weighted fraction of observations lying outside the nominated lists. DA-03 gives the deterministic inequality

    F_real <= |S|/L <= min(1,tau+D max_p N_p (S_Q/W+M/L)).

Every complement can be nontrivially coupled to all other primes; none is rephased. This is a local-list conditional density certificate, **not** a claim that tau is small. On the mature shell triangle with depths d through H−s and truncated tails, there are O(H) blocks across depths and Theta(H²) rows, so the L-weighted conditional estimate and explicit lag-crossing cost give

    F_shell <= average tau + O(D sqrt(Q/H) + D Q/H + 1/H)

for Q=o(H), fixed s,k,r,h, and O(1/H) source padding. (The average is over persistent mature blocks, each with its own surviving weighted packet; the exact finite bound can be tighter.) Thus D=o(sqrt(H/Q)) and vanishing average tau would imply vanishing shrinking-angle contact fraction. Rate and signed correlations remain needed at CA/PA normality scales; this is not a proof of pi normality.

**Information inverse, with no entropy assumption.** Let S be any nonempty subset of K rows with x_J in the padded contact arc; in particular the possible contact subset above. Choose a row uniformly from S (only empirical counting measure, not a physical prior). For each p put M_a=|S intersection label a| and n_(a,u)=number with primary u therein. Its empirical conditional collision is

    C_p=(1/K) sum_(a:M_a>0) sum_u n_(a,u)^2/M_a
        <=(L/d'_p+M)/K.

Because each n_(a,u)<=ceil(L_a/d'_p). The weighted mean Cbar<=min(1,(L/K)(S_Q/W+M/L)). Jensen and Shannon >= Renyi-2 give weighted conditional entropy H(R_p|a,S)>=−log Cbar. Given the bin c_p on S, at most N_p values of R_p are possible, hence weighted mean conditional mutual information obeys

    avg_p I(R_p;c_p | a,S)
      >= max(0, −log(min(1,(L/K)(S_Q/W+M/L)))−log max_p N_p).

Natural logs, empirical information per weighted prime, not a sum of purported independent prime bits. In full-length L=Theta(H) blocks at fixed positive contact fraction f=K/L, with Q=o(H), this costs at least (1/2)log(H/Q)+log f−O(1) nats. This is the exact sense in which maintaining a real cluster after observing the dyadic/ternary rails requires increasing cross-place complementary compensation. The inequality remains true even on a contact set selected after seeing all phases. It quantifies a necessary tracking cost; does NOT yet bound the capacity of the authentic chronological Gamma memory from above. At K=0 no conditional entropy statement is made.

### DA-05 — what would actually close the gap
The protected common packet and zero seed are not enough to declare a convolution of independent prime marginals. The retained complement is a joint CRT projection, and an inverse folding operation MUST take the omitted address and branch history with it. The RA residual-index control already shows that fixing both local rails and protected residues does not fix an independently admissible real lift; genuine source screens reject the wrong residual index. Our individual-port oracle c_p from −R_p/p demonstrates that nonconstant primary marks alone cannot rule out contact; it is explicitly not one simultaneous CRT solution or a competing BBP source. A common-source finite sweep supplies the correct selected comparison.

The next verdict-changing probe is an upper bound on the conditional complementary tracking **on the chronological selected contact subset**, derived from the actual signed Gamma birth/lag kernel with its common real source, or a signed cross-depth cancellation estimate that bypasses such a bound. Compare CG's actual packet-switch compensation and PA's temporal predecessor tracking, with the RA ternary fold and the new reduced-order sieve as one conditional source system. The target must pay the actual rate demanded by CA/PA; shrinking contacts alone do not establish Weyl or Aphex cancellation. Collatz provides a rigorous noncommuting finite interface and finite memory lower bound, not a statistical axiom or a reduction of pi normality to Collatz convergence.

All unknown carry: original signed lanes, rational lifts, correction interval, both local primary parts, address labels, remaining CRT phases, lost primes, maturity and plateau boundaries, actual Collatz word and affine defect, full contact set and its common-source sweep. Compact receipts commit full replay via hashes; run probe.py --full to retrieve exact rows. No physical GR/QM claim or normality claim.
