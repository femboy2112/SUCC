# PRINCIPIA LEXICOGRAPHIAE — trivial-cycle prefix decoder, binary-to-ternary return transport and inverse ambiguity

2026-12-12. Author cue: examine the lexicographic-looking map (3(4k+1)+1)/2^a -> 6q+1 or 6q+5, with a constructed from binary moduli of k, through the CUCC observer. Steelman: find the exact prefix grammar, compose it with the next maximal borrowing block, retain the source marks and classify the resulting forward/inverse arithmetic. The term lexicographic means least-significant-digit-first prefix order, not ordinary real numerical order.

Stacked additive draft on DEBITI #901 at 9466d1aa70f846a7516a40ed924a78825615f122; main ancestor 129234acb83f00ba3f25647b67b89bcedcc143a2. AGENTS.md previously read at that main, draft only. Inherited read-only: CONVOLUTIONIS #879 c4c3efe097f2517ab7e2dd1dd51975fd1c7eedfe CN-03/04 (variance/inverse-cycle rail V_t and ternary odometer); DEBITI DE-01/02/03 (cycle-normalized debt, loan blocks, transported future tag); FIDELITATIS #890 83b0656b FD-12 (rescue lifts); DIAGONALIS #900 current observed head 532a3fd250476630b3075ddd62abd57fcdeaa573 (metadata, not a full theorem audit). Classical binary parity/cylinder facts are inherited (Bernstein–Lagarias, DOI 10.4153/CJM-1996-060-x). No academic priority claim. No native quantum energy/causal retroaction, Collatz proof, or claim that uniform ensemble laws govern a fixed integer.

## LX-01. Exact radix-four decoder (PROVED LOCAL)

For k>=0 let x=4k+1, C(x)=(3x+1)/2^a, a=v2(3x+1)>=2. Then

    C(4k+1)=(3k+1)/2^(a-2), a=2+v2(3k+1).
    V_t=(4^t-1)/3; -1/3=sum_(t>=0)4^t in Z_2.

Strip trailing digit 1 in the base-four representation of k until a digit 0,2,3 is reached (leading zero padding allowed). There is a unique t>=0 and j>=0 with

    k=V_t+4^t j, j not=1 mod4; 3k+1=4^t(3j+1).

If j=2q (terminal digit 0 or 2), then a=2+2t and C(x)=6q+1. If j=4q+3 (terminal digit 3), then a=3+2t and C(x)=6q+5. Thus the entire branch table is

    even: k=V_t+2*4^t q, a=2+2t, y=6q+1
    odd:  k=V_t+4^t(4q+3), a=3+2t, y=6q+5

for q>=0. In particular k=V_t gives y=1 and x=V_(t+1), the inverse trivial-cycle rail of CN-03. Appending one trailing 1 to k, k->4k+1, leaves y unchanged and increments a by 2. This is an actual exact computational quotient, not monotonicity in real k.

Binary interpretation: v2(3k+1)=v2(k-(-1/3)), because 3 is a unit in Z_2. The first mismatched bit determines the valuation. It is not in general enough to look for the largest modulus with literal residue 1 or 3. For example k=5 has a=6 because 3*5+1=16.

Inverse for any positive odd y prime to 3: the admissible a>=2 have parity fixed by y=(-1)^a mod3, and x=(2^a y-1)/3 is a positive odd x=1 mod4. For fixed y each increase a->a+2 maps x->4x+1. Thus LX-01 is complete and every output has an infinite inverse rail; CUCC cannot infer t from y alone.

## LX-02. First return to the repayment section: exact mixed radix transport (PROVED LOCAL)

Take the section x=4k+1. Apply its first step with a>=2 to y; then apply its maximal consecutive a=1 run of length m=v2(y+1)-1>=0. This always terminates in the section, even without a Collatz conjecture premise: v2(y+1) decreases by one along a=1 (DE-02). Define the induced map R(k)=k' where z=C^(1+m)(4k+1)=4k'+1. It includes the fixed point k=0, a=2,m=0.

Using the two LX-01 branches:

    y=6q+1 => m=v2(3q+1)
    y=6q+5 => m=v2(q+1).

Thus the first branch reuses the alternating -1/3 binary decoder; the second reads a string of trailing binary ones, the -1 rail. These are the two distinct fixed-point references already visible in DEBITI.

Write u=(y+1)/2^(m+1), a positive odd integer. Then

    y=2^(m+1)u-1,
    2k'+1=3^m u,
    k=[2^(a-2)(2^(m+1)u-1)-1]/3.

The legal u condition is exactly

    a even: u=(-1)^m mod3;
    a odd:  u=0 mod3.

Indeed y=(-1)^a mod3 is equivalent to 2^(m+1)u=1+(-1)^a mod3. Conversely any positive odd u satisfying that condition gives an integer k>=0 by the displayed formula, and literal forward iteration has a, followed by exactly m ones, and terminal k'. The positivity follows because y>=1, a>=2; integrality and section membership follow by reducing 2^a y-1 modulo 3 and 4. All cases including y=1 are legal.

For a fixed pair (a,m), u ranges over one positive odd residue class modulo 6. Choose least positive representative u_0 and put u=u_0+6j, j>=0. Then

    k=k_0+2^(a+m) j,
    k'=k'_0+3^(m+1) j.

Thus the exact CUCC branch is an affine map from a binary cylinder to a ternary cylinder, with the same free nonnegative integer j in both. The k_0 is the canonical least nonnegative representative modulo 2^(a+m) (u_0<=5 and formula gives 0<=k_0<2^(a+m)); k'_0 is canonical modulo 3^(m+1) since u_0<=5. The a,m cylinders partition the nonnegative integers, and on Z_2 they partition up to the measure-zero infinite decoder/loan paths. They have reference mass 2^(-a-m). The induced branch is affine and bijective onto Z_2 when its free index j ranges over Z_2, since 3^(m+1) is an odd unit. Consequently under the declared binary Haar reference, (a,m) are independent with P(a=A)=2^(-(A-1)) for A>=2, P(m=M)=2^(-(M+1)) for M>=0. Subsequent block labels are iid in that reference, because each full branch sends conditional Haar to Haar. This is a statement about a probability measure on binary input seeds, not the realized integer orbit.

The block slope is 3^(m+1)/2^(a+m); its exact debt is d=m+2-a by DE-01. Since the real drag is positive away from 1, d<=0 implies R(k)<k for k>0. The reference E[d]=0, E[log_2 slope]=2log_2(3)-4<0. Neither expectation forces selected debt repayment.

## LX-03. Sharp inverse borrowing ambiguity (PROVED LOCAL)

Given terminal k'=z>=0 in the section, set w=2z+1, h=v3(w), u_*=w/3^h, and delta=1 if u_*=(-1)^h mod3, else 0. Then the exact admissible set of loan lengths is

    {0,1,...,h-1} union ({h} if delta=1).

For m<h, u=w/3^m is odd and divisible by 3, so the intermediate y=2^(m+1)u-1 is 5 mod6 and the first step must have odd a>=3. For m=h, u is a ternary unit, so y is allowed precisely when u=(-1)^h mod3; then y=1 mod6 and a must be even >=2. For m>h integrality fails. For each valid m and each a of the designated parity, LX-02 produces one actual predecessor. The number of possible m values is exactly h+delta, with arbitrarily large a in each compatible branch. In particular if h=0 and delta=0 there is no predecessor under this induced map (the terminal integer 4z+1 is divisible by 3); if h=0 and delta=1 only m=0 is possible. The rule is valid for z=0 too. If the first-step parity is separately authenticated as even, then m=h exactly. Odd parity implies m<h and the surplus ternary depth may have been present in u. This is a concrete CUCC inverse ambiguity certificate; source identification still needs the actual a/word anchor. It is not an inference that all large h arose in a single block.

## LX-04. Exact ternary reference response (PROVED LOCAL, NOT selected trajectory law)

Define a reference experiment by choosing k uniformly in 0,...,X-1 and taking X->infinity. For every finite ternary modulus the induced output distribution has a limit: within each fixed (a,m) binary residue progression, the index j is asymptotically uniform modulo any fixed integer, so k' is Haar-uniform on its ternary output cylinder. Finite collections of branches have exact limiting input masses 2^(-a-m); the remaining mass can be made arbitrarily small by summing the geometric series. This justifies the limit and countable mixture. It is not a map from an arbitrary 2-adic number into Z_3 without a declared source ensemble.

For fixed m sum over even a and odd a separately:

    weight_even(m)=(1/3)2^-m,
    weight_odd(m) =(1/6)2^-m.

The two output cylinders have modulus 3^(m+1) and Haar measures 3^(-m-1). If z is a ternary output, let h,delta as in LX-03 (extend to Z_3 except the Haar-null point 2z+1=0). A given output z receives odd-branch density (1/2)(3/2)^m for each m<h, and an even-branch density (3/2)^h if delta=1. Therefore the total Radon–Nikodym density relative to ternary Haar is exactly

    f(z)=(1+delta)(3/2)^h-1.                         (LX4)

It is nonnegative; zero on the excluded residue. It is integrable and normalized since it is the probability mixture of normalized cylinder laws. Alternatively under ternary Haar each of the two signs at depth h has mass 3^(-h-1); summing gives

    P(h=r)=2^-r-2/3^(r+1), r>=0,
    P(h>=r)=2^(1-r)-3^-r, r>=0.

In particular E[h]=3/2 (sum tails), versus E[m]=1. The excess half ternary digit is a reference mean, not a conserved physical quantity.

This also gives an exact probabilistic ambiguity law: the conditional weights for the valid m given z are the density contributions above divided by f(z), wherever f(z)>0. For s>=1 and h>=s,

    P(h-m>=s | z)=[(3/2)^(h-s+1)-1]/f(z)
                 <=(2/3)^(s-1).

For h<s it is zero. Hence the excess h-m has uniformly geometric conditional tails in this DECLARED reference mixture. It is not a deterministic bound: for any h one may select a legal m=0 or another small m and find actual predecessors by LX-03. These are hostile controls to using ternary depth alone as proof of loan history or substituting the reference posterior for a selected integer.

## LX-05. Candidate research direction: selected return pressure (OPEN)

The block model makes the binary code-length cost a+m and ternary output depth m+1 explicit; branch increments d=m+2-a are exactly the DE-01 ledger increments. For a fixed positive nonterminating minimal source, its return sequence would have to avoid descent and accumulate debt at the positive drag rate per original accelerated step. A useful probe is the actual joint law of (a,m,h,delta,real height), not the iid binary reference or the ternary marginal LX4. The complete branch code permits exact finite counting and conditioned transfer matrices; a source-conditioned anti-concentration or selected debt upper bound still has to be derived. A long prefix, complete inverse grammar, and full-branch Haar mixing alone do not rule out exceptional 2-adic starting points or prove that every positive integer descends. The identity a>=m+2 certifies an individual block descent, but no universal occurrence established. Compare arbitrary long legal prefixes and terminating lifts in FD-12/DG. Preserve the actual integer and no changed-seed repair.

Claim ledger: LX-01–04 PROVED LOCAL under stated domains; LX-R1 "ternary depth uniquely determines previous loan length" REFUTED by LX-03 (take z=4, w=9,h=2: m=0 and 1 both valid); LX-R2 "iid reference drift proves Collatz" UNVERIFIED implication / no source selection bound; LX-C1 selected return debt estimate OPEN. No physical-energy or retrocausal statement.

Validation: standalone exact BigInt probe, actual output in VALIDATION.md; infinite assertions proved above, not inferred from finite replay. No changes to inherited files, main, core, canonical ledger, archives or CI workflows. Draft only; full required repository suite/provenance/Lean/hosted CI not certified.
