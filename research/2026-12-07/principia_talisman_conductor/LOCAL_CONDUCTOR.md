# LC-01–04 — instantaneous rigidity and the chronological common conductor

Parent #746 at 3053fb9dde1c886f6a20cdf0a7bcaa0c66b13a1a. The exact original P and Q zero-seeded paths from #709 CC-03/05 have the same completed period pi/16. Retain the literal signed difference Z=2(P-Q) at each clock, not only its limiting zero period. No source substitution.

## LC-01. Exact shared instantaneous conductor, including the nine-clock

Write h=2n-1. The original two forcings, with the even factors made explicit, are
    rP = 4/(8n-7)-1/(2h)-1/(8n-3)-1/(2(4n-1)),
    rQ = 2/(4n-3)+2/(8n-5)+1/(2h)-1/(2(8n-1)).
They are 2-integral: the two half-denominator contributions in each sum have an even combined numerator over an odd denominator. Define the odd envelopes
    EP=lcm(h,4n-1,8n-7,8n-3),
    EQ=lcm(h,4n-3,8n-5,8n-1).
The reduced force denominators divide these envelopes.

**Theorem.** g_n=gcd(EP,EQ)=lcm(3,h), and
    gcd(den rP,den rQ)=g_n / 3^[n=8 mod9].             (LC-1)

Proof of the envelope claim: for an odd prime p, any congruent zero of a P linear address and a DIFFERENT Q linear address forces p to divide the cross-resultant of those two linear forms after removing common powers of 2. Direct subtraction (with multipliers 1,2,4) gives only constants +/-1, +/-2, +/-3, +/-6. In particular p>3 is common only through h, at exactly its exponent in h. For p=3 the same calculation at powers 3^k, k>=2, shows a common power >=9 must come through h on both sides; all n have a multiple of 3 on each side, as is checked from n modulo 3. Thus the common envelope is lcm(3,h). For p>3 dividing h the other three terms of each force are p-integral and the coefficient +/-1/2 is a unit, so the actual depth is retained.

For p=3 and n=0 mod3, the only divisible address on each side is respectively 8n-3 and 4n-3, with unit coefficients. Their relation 8n-3=2(4n-3)+3 gives common depth 1. For n=1 mod3 the analogous addresses are 4n-1 and 8n-5, with 8n-5=2(4n-1)-3. For n=2 mod3, h is divisible by 3; the only other divisible address in P is 4h-3 and in Q is 4h+3. If v3(h)>=2 both of these other addresses have valuation 1, so h controls both depths. If h=3u with u a 3-unit, then:
- u=1 mod3: P has the deeper 4h-3 pole, while 3 rQ mod3 is 1/(2u)-1/(2(4u+1))=1, so Q has depth 1.
- u=2 mod3: Q has the deeper 4h+3 pole, while 3 rP mod3 is 4/(4u-1)-1/(2u)=0. P is 3-integral.
The latter case is exactly n=8 mod9. This proves the reduced gcd including the loss, without any unverified all-order valuation claim.

The local pair conductor grows only linearly: g_n<=3(2n-1). By contrast the accumulated common state envelope G_n=lcm(odd <=4n-1) has log G_n~4n (#709). These are different objects.

## LC-02. A finite local null transducer restores the actual injection

From the exact null forcing difference d_n=rP-rQ=rZ/2, let L=lcm(EP,EQ), A=EP/g_n, B=EQ/g_n. The integer s=L d_n determines the canonical CRT anchor
    gamma_n=[s B^(-1)]_A / EP, 0<=gamma_n<1/g_n,      (LC-2)
with residue zero when A=1. This is the unique representative of the compatible phase coset (CC-05). No source phase from P is used as a second input. The integer s is recovered even from an enclosure of d_n of absolute radius strictly less than 1/(2L) about an estimate (round L times the estimate); L<=(8n)^7 because only seven distinct odd linear addresses appear. Thus the local rational rounding budget is polynomial in n, requiring O(log n) precision bits, NOT an estimate of the cost of evaluating an entire prior history.

The original positive star split is
    rP=6/[a(a+3)]+4/[a(a+4)]+5/[a(a+5)], a=8n-7.
Hence 0<rP<=15/a². For n>=3, 45(2n-1)<(8n-7)^2, since the difference 64n²-202n+94 is positive and increasing there. For n=2 use rP=106/819 and g_2=3. Therefore
    0<rP(n)<1/g_n   (n>=2),
    rP(n)=gamma_n   (n>=2).                          (LC-3)
At n=1, P=47/15, Q=65/21, g=3 and gamma=2/15. The difference rP-gamma=3 is an integer. For every n, including n=1, the literal source phase recurrence is exactly reproduced by the local null transducer:
    V_0=0, V_n=16 V_(n-1)+gamma_n,
    U_n^P-V_n=3*16^(n-1)  (n>=1).
Thus the local scalar source can be restored without observing the entire common state conductor; the unwrapped integer difference is retained. This is a source-sensitive, exact computation of the old recurrence, not a theorem about the real distribution of its selected output.

## LC-03. Rigidity of null-preserving shadows with authentic local supports

Let two candidate rational histories start from zero and preserve the exact P-Q state difference at EVERY clock. Require the P and Q forcing denominators to divide the respective instantaneous EP,EQ (or their actual reduced denominators). Their shared changed forcing e_n=rP'-rP=rQ'-rQ then belongs to (1/g_n)Z: it must lie in both denominator lattices. Hence any nonzero e_n has |e_n|>=1/g_n>=1/(6n). If rP'(n)>=0, the lower bound rP<1/g_n implies e_n>=0 for every n>=2. Consequences:
1. Any common changed forcing e_n=o(1/n) vanishes eventually. In particular any candidate rP'=O(n^-2) or with the original real leading asymptotic is eventually identical. The endpoint difference is a finite rational linear combination of 16^-n, so the normality verdict cannot change (Wall's rational translation invariance; see https://nyjm.albany.edu/j/2015/21-60p.pdf, p.2).
2. If the first injection agrees unwrapped and the two candidate P endpoints equal the authentic endpoint (and the defining series converge), every e_n=0. Otherwise a first nonzero later change at t gives endpoint increase >=16^-t/g_t, since all later changes have nonnegative sign. This is a conditional reconstruction theorem, not a way of observing the endpoint to infinite precision.
3. Requiring each rP' in [0,1/g_n) for n>=2 selects it immediately from LC-2; requiring its first injection equal the actual phase is enough for the entire actual phase history. If only the limiting period of the null source is preserved, not its exact finite history, the theorem need not apply.

This strengthens the changed-source height obstruction MH-05 of #744 in a different, narrower class. Its analytic escaping rivals preserve many accumulated state envelopes and null differences, but need not preserve both instantaneous forcing envelopes. They cannot be cited as source-admissible opposite-truth rivals under LC-3. It does NOT convert a statistical defect of the original history into a rational changed forcing; that lift remains unproved. Nor does merely authenticating the source supply a signed distribution upper bound.

## LC-04. Imposing the full causal history halves the common conductor rate

Let
    H_0=1, H_n=lcm(g_1,...,g_n)=lcm(3,1,3,...,2n-1).
For n>=2 this is the odd LCM through 2n-1. If the smaller actual reduced gcd in LC-1 is used instead, the same cumulative H_n results: the prime powers >=9 are still attained when h itself is that prime power, and 3 occurs at n=1. The PNT gives log H_n=(2+o(1))n, and H_n divides G_n. For two histories with the same exact null and local supports as LC-03, their common state difference z_n obeys
    z_0=0, z_n=16 z_(n-1)+e_n, den e_n|g_n.
Thus z_n lies in (1/H_n)Z, and modulo one the attainable difference group is EXACTLY (1/H_n)Z/Z without the small-positive-forcing condition. Inductively multiplication by 16 permutes the odd H_(n-1) lattice, and summing it with the g_n lattice generates the lcm lattice. Equivalently choose arbitrary integer multiples of 1/g_t at earlier injection times, retaining their source offsets. Nonnegative representatives can generate the same phase group, but may change the completed endpoint and violate the smallness condition. No extra observations of arbitrary seeds are substituted for the actual source.

For any clock define the canonical HISTORY anchor using only the exact null injection tape:
    a_n=frac(H_n V_n)/H_n, k_n=H_n(frac V_n-a_n),
    0<=a_n<1/H_n, 0<=k_n<H_n.
The actual phase is a_n+k_n/H_n by LC-02. The exact affine carry is
    c_n=H_n(16 a_(n-1)+gamma_n-a_n) in Z,
    k_n=[16(H_n/H_(n-1)) k_(n-1)+c_n]_(H_n).          (LC-4)
This is an exact sequential reconstruction, including its selected seed and anchor. It reduces the remaining common lattice compared with CC-05 by imposing *all prior local constraints*, not by claiming H_n is the denominator of the actual full state. Its actual integer k_n is not uniform by construction. It differs from #712 RHF-07's fixed-q extra Machin chart: here only the genuine P/Q null tape and instantaneous support are used. The actual cofactor map still pays the source-dependent a_n and c_n.

For any large prime p in (4B,8B-5] born into G during [B,2B), p does not divide ANY g_t up to 2B-1. Thus no history-compatible common perturbation can change the p-primary part at those clocks. The broader accumulated-tack fiber artificially permits such perturbations. The actual first shared-history birth of p is t=(p+1)/2 when p=2t-1, not the earlier accumulated-lattice birth near p/4. The selected new k_t modulo p is exactly c_t modulo p, since H_t/H_(t-1) is divisible by p. No distribution statement follows from this deterministic reset.

Status: LC-01–04 exact paper proofs and selected finite arithmetic calibration. The new source rigidity and smaller chronological ambiguity fiber are established. The source-selected long-range signed cancellation remains open.

