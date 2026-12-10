# DI-01–03 — selected carry rails and directional innovation

Research-only child of #799, pinned 63c60e25323190799a8c66b75da906e0c4f11c8c. Inherit #783 HO-08–12 (grouped terminal CRT vertex and primary aperture), #787 HG-07–10 (expanded screen), #795 QU-01–05 (target-safe quotient and seed quantifiers), #799 OT-04–06 (oriented path composition and discrete rails). Read-only parallel #798 at 8cd6fffb72cd38e930684ecd7587bf239929484b, #796 at 2df7178a857336c7b2db37b54d50045b1ad94bcf, and #786 at 048920ba0355d5bbef4f283d35471b1eaef06540, especially the signed carry action and retained boundary sectors. The auxiliary moment-occupation carry of #786 is NOT the actual grouped CRT carry used here. Preserve original zero seed, four poles and chronology.

The author asks to transport the actual selected BBP winding through the enriched causal arrows, rather than merely transporting the forcing kernel. The following results are exact finite arithmetic/entropy statements with an analytic signed bound for that literal winding. No selected asymptotic upper bound on the new innovation cost, normality proof, physical GR or ER=EPR identification.

## DI-01. The actual selected digit vertex

Use b=16, R_0=0, R_n=b R_(n-1)+g(n), g(n)=60/(8n-7)-30/(8n-4)-15/(8n-3)-15/(8n-2). D_n=lcm of reduced forcing denominators through n. At N=2B+1 write R_N=a/q in lowest terms, q odd. Extract the actual unitary divisor Q containing the deepest 3,5 ports (or the admitted larger bank), E=q/Q, S=b^B. Set
    c=[a E^-1]_Q, u=[a Q^-1]_E, z=(a-cE-uQ)/q,
    v=[a q^-1]_S, w=[v-u E^-1]_S=[z+c Q^-1]_S.
The notation [ ] is least nonnegative residue, and the modulus-one case is interpreted as zero. On t=0,...,B use
    P_t=[c b^-t]_Q/Q,
    F_t=[w]_(b^t)/b^t,
    Z_t={P_t+F_t}={(z+c/Q)/b^t}.
For t=0 this gives F_0=0, Z_0=P_0. Each sequence X satisfies b X_t=X_(t-1) mod1. In particular the three digit sequences
    a_t=b P_t-P_(t-1), f_t=b F_t-F_(t-1), z_t=b Z_t-Z_(t-1)
are integers in [0,b). Define the actual CRT carry C_t=floor(P_t+F_t) in {0,1}. (Use C_t to distinguish it from the retained charge c.) Substituting Z=P+F-C gives exactly
    a_t+f_t+C_(t-1)=z_t+b C_t.                     (DI-VERTEX)
At a neutral output z_t=0 the summands and carry need not vanish. The input a_t is determined by f_t, C_(t-1), z_t through reduction mod b. This is a seed-sensitive retained state at an otherwise neutral readout: different complementary words, carry paths and primary phases can give the same z_t. It is a discrete adder, not a literal differentiable J*0, a curvature tensor, or a physical acceleration.

The natural low-to-high carry order is increasing t. The native source clock is n=N-t, so this is a RETROSPECTIVE terminal-readout order, not physical backward-in-time communication. Native-forward block order will be treated separately and charged its carry interface. All probabilities below are empirical samples of t from the actual deterministic terminal history unless an explicit toy comparison law is declared. No extra random seed is introduced into the actual source.

Let t range in a nonempty subset G of {L,...,B}; sample uniformly and write A^L=(a_(t-L+1),...,a_t), similarly F^L,Z^L. These low-to-high words pack to the length-L primary, complement, and observed blocks floor(b^L P_t), etc. Their initial carry is C=C_(t-L). Let Lambda be any common retained finite label (clock residue and admitted coarse extra prime readings in HG, for example); G and the label are part of the declared screen. The same letter F in a word denotes digit data, not the Oily metric function.

## DI-02. A directed KL obstruction and causal transport of uniform innovations

For now use increasing t and single digits. More generally take K blocks of width ell with L=K ell and alphabet M=b^ell; within each block keep low-to-high digit significance. Use any declared ordering of the blocks. In low-to-high block order one initial carry suffices. In another order supply the actual incoming carry at the low end of each block, a vector C of at most K bits. For each block the summed vertex is
    A_i+F_i+C_in(i)=Z_i+M C_out(i).
All blocks are bijections of their packed words with fixed F_i and incoming carry. Past output blocks are functions of the past A,F and the paid carry interface. All entropies use natural logs.

Write C together with Lambda as the side data S0. Define, for the actual joint law p,
    D_right = sum_(i=1)^K I(A_i;F_1,...,F_i | S0,A_<i).
This is the directed information of the complement into the currently inspected primary innovation, in the declared order. It includes both preview leakage I(A_i;F_<i|S0,A_<i) and instantaneous coupling I(A_i;F_i|S0,A_<i,F_<i). It need not equal total mutual information. This is an orientation-dependent informational diagnosis, not identification of a physical causal direction or mechanism.

Exact variational theorem: among all comparison laws of the form
    q=p(S0,A^K) prod_i q_i(F_i|S0,A_<i,F_<i),
the minimum of D_KL(p||q) is D_right, attained by q_i=p(F_i|S0,A_<i,F_<i) (define arbitrary values off p support). These laws preserve the primary marginal and supplied boundary memory, and the complement is strictly nonanticipating relative to that ordered input. Proof: chain factorization gives
    D_KL(p||q)
     = sum_i I(F_i;A_i,...,A_K|S0,A_<i,F_<i)
       + sum_i E_p D_KL(p(F_i|S0,A_<i,F_<i)||q_i).
Expand the first term by future A index j>=i and interchange the two finite sums; the inner sum over i<=j is I(A_j;F_<=j|S0,A_<j). All identities hold on finite alphabets with standard zero-mass convention; a q with missing p support has infinite KL. Thus D_right is the exact cost of projecting the joint history onto this strictly causal model class, not a fitted score.

The actual observed entropy obeys
    H(Z^K|Lambda) >= H(A^K|Lambda)
                       -I(A^K;C|Lambda)-D_right.              (DI-ENT)
To prove: H(Z_i|Lambda,Z_<i) is at least H(Z_i|S0,A_<i,F_<=i), since the latter context determines prior Z. Given that context the block adder is a permutation in A_i, so the latter entropy is H(A_i|S0,A_<i,F_<=i). Sum, use the chain rule and the definition of D_right. The boundary cost is <=log 2 in natural carry order and <=K log 2 when every block's incoming carry is needed. Equivalently, one can compare to independent uniform A given S0 with the strictly causal complement kernels and the same modular adder: the output is uniform by fresh-input permutation. Its comparison law costs L log b-H(A^K|S0)+D_right in KL, and data processing gives DI-ENT. For another block order with all incoming carries supplied, this is only a reference law on the algebraic readout registers; it is not asserted to be a globally consistent native carrier history.

In particular, with constant initial carry and deterministic f_i=Phi_i(A_<i,F_<i,Lambda), fixing Lambda gives an invertible map A^K -> Z^K by decoding A_i=[Z_i-F_i-C_in(i)]_M sequentially, and recovering the carry for the next block in low-to-high order. Uniform input gives uniform output. A stochastic strictly causal reference law has the same property when A is independent uniform given S0. This can have extensive mutual information between A and F. The old full-MI sufficiency criterion HO-11/HG-10 is stronger than needed: D_right<=I(A^K;F^K|S0). Disclosing C adds at most its small paid information cost. Do not infer causal dynamics from an arbitrary observed joint law.

Controls in base b=16 with uniform A, fixed initial carry:
- F_i=A_(i-1) (first F=0) yields a permutation, H(Z)=L log b, I(A;F)=(L-1) log b, D_right=0.
- F_i=[-A_i-C_in(i)]_b forces Z=0. Reconstruction given the complement and initial carry is unique, so D_right=H(A|C,Lambda) when Z constant. In this example the loss comes from current-innovation access.
- F_i=[2 A_i]_b gives Z_i=[3 A_i+C_in(i)]_b. Because gcd(3,16)=1 it is still a sequential permutation with uniform output, even though D_right=L log 8. Thus positive directional information is NOT sufficient for bias.
- In native-forward two-block order, delaying F by one inspected block still pays the actual incoming carries, rather than assuming they run in the reversed direction.

These are exact finite controls, independent of the selected BBP path. The same-envelope zero-word lock in VALIDATION/CONTROL confirms the first-innovation saturation on actual authenticated terminal charge banks but uses an altered shell-dependent seed.

## DI-03. Paid memory and prediction-error theorem

Retain any extra finite memory M0, possibly correlated with the entire input and complementary path. Let D_right|M0 be the same definition with M0 adjoined to S0. Exact chain rule gives
    I(A^K;M0|S0)+D_right|M0
        =D_right+sum_i I(A_i;M0|S0,A_<i,F_<=i).              (DI-MEMORY)
Proof: expand I(A_i;M0,F_<=i|S0,A_<i) in the two orders, then sum. Thus a state refinement can reduce conditional directional coupling but cannot lower its total paid cost. Hidden future information cannot be made free by renaming it the observer's memory. This is the relevant refinement discipline for the FuckedField/transported-germ construction. It applies equally to either declared ordering. The result says nothing about global metaphysical equivalence or a cost measured in physical energy.

For any fixed family of strictly causal predictors, allowed to depend on S0,M0,A_<i,F_<i (or prior Z, since already determined), write
    E_i=[F_i-hat F_i]_M.
The family may depend on the declared experiment B but may NOT take an undisclosed exact sample clock or current primary block as a free argument. Given S0,M0,A_<i, the mapping between F_<=i and E_<=i is bijective, by sequential recovery of previous F. Consequently D_right|M0 = sum_i I(A_i;E_<=i|S0,M0,A_<i) <= I(A^K;E^K|S0,M0) <= H(E^K|S0,M0). Combining with DI-MEMORY proves
    D_right <= I(A^K;M0|S0)+H(E^K|S0,M0)
            <= H(M0|S0)+K[h2(eps)+eps log(M-1)],            (DI-PRED)
where eps is the average probability of a wrong block forecast under the actual empirical law and h2 is binary entropy in nats. For the last bound, use entropy subadditivity, the indicator E_i!=0, and concavity of binary entropy; the actual error-tape entropy can be far smaller than this crude error-rate bound. Equivalently decode A from Z, the carry interface, M0, and E; the same bound on the entropy loss follows. This gives a sufficient, quantitatively paid task for a causal transducer. It does not assert that the authentic complementary winding has such a low-cost predictor. Fitting a table keyed by the full t or by a future primary word is not a certificate with small memory cost.
