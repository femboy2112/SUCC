# AE-05–06 — shared-history geometry, the real/2-adic mirror and the actual BBP lift

The user's continuum reflection suggests two opposed readout directions in a single history. The relevant classical object was ALREADY developed in SUCC #330 at b93a787a31957eae74d2748f87f1c0db3dda9fee, research/2026-10-27/REAL_ADIC_SOLENOID_NATURAL_EXTENSION.md (SNE-0–6); #659 at e55f09fc71742495986f63a096342a8d6a634a6f (CCT-01–07) gives the actual suspension/continuum distinction. #724 at 3ac3b8274f54c73468743a5c40fd5f4e60eb6fec, RADIX_MEMORY and AXIOM_OF_INFORMATION_CONSERVATION, further separates the old digit archive from the arithmetic clock. This packet reuses those constructions; the new synthesis is the lifted joint-law escape theorem and explicit comparison of the two forced lifts. Classical reference: Simion Filip, Dynamics and Rigidity, section 9.3, https://math.uchicago.edu/~sfilip/teaching/2020_01_11_dynamics_and_rigidity.pdf ; Paul Garrett, Adele groups, p-adic groups, solenoids, https://www-users.cse.umn.edu/~garrett/m/mfms/notes_2013-14/12_1_adeles.pdf . No new topology priority or physical gluon claim.

## AE-05. The real future and the 2-adic archive share a seam

Use the existing sign convention

    S=(R x Z_2)/{(k,-k):k in Z}.

The radix b0=16 map T([u,z])=[16u,16z] is an automorphism. In a cut chart (x,z), 0<=x<1, it is

    x'={16x},  z'=16z+floor(16x).

Its inverse uses d=[z']_16:
    x=(x'+d)/16, z=(z'-d)/16.

This exact map is locally expanding by 16 in the real direction and contracting by 1/16 in the 2-adic metric away from the real chart seam. The same advance transfers one radix digit from the future real sequence to the past archive. The topological solenoid is not an orthogonal Euclidean vector space. The factors have different topologies; no continuous rotation exchanging them is asserted. On the associated two-sided digit shift, index reflection R(a)_j=a_(-j-1) gives R shift R=shift^-1; this is a symbolic time reversal, not time-reversing the physical BBP forcing. The real chart and the digit archive require the usual endpoint convention. CCT-01 proves the degree obstruction to a global continuous interpolation of the bare circle radix map; the existing mapping-torus suspension is an added history geometry.

The literal rational BBP forcing r(n) is 2-integral (odd reduced denominator). For the actual recurrence U'=16U+r, write x=frac U, C=floor(16x+r), x'={16x+r}. Two lifts with the SAME circle projection are relevant:

    j_R(U)=[(U,0)] = [(x,floor U)],
    j_D(U)=[(U,-U)] = [(x,-x)].

j_D is defined on the rational states integral at 2; x is then also 2-integral. The first lift retains the real integer winding; the second retains the simultaneous arithmetic evaluation. Their forced maps, respectively, are

    (x,z) -> (x',16z+C)
    (x,z) -> (x',16z+C-r).

The second equation uses r as a 2-integral rational, not as a real fractional digit. The difference between the two lifts is [(0,U)] and obeys the original arithmetic recurrence. At finite depth it is exactly U mod16^k, not an independent measurement of the real winding. These two natural lifts must not be interchanged. For fixed known r both forced maps are invertible. In the first, C is the unique integer congruent to z' mod16 lying in [r-x',16+r-x'); in the second use z'+r mod16. Then x=(x'+C-r)/16 and recover z by dividing z'-C (or z'+r-C) by 16. This works even if the signed affine carry lies outside 0..15. At depth k, one needs k+1 radix digits of the successor archive for the inverse. The exact probe replays both actual state and return recurrences, including signed carry, and verifies the identities in each finite quotient.

The genuine BBP future output is close to the j_R lift of the completed real value: j_R is continuous from R to S, and U_n=16^n pi/16-T_n with T_n=O(n^-2); for returns use O(n^-3) as in #723. The j_D lift instead contains the arithmetic time register, which earlier work proves isometric at 2. Neither known source time isometry nor invertibility implies Haar genericity of the selected j_R orbit. Indeed the unforced zero point is fixed, and Haar mixing is compatible with nongeneric individual points. This is precisely the difference between a lawful shared history geometry and a distribution theorem.

## AE-06. Joint genuine strands mix on the full inverse-history space

Use the compact dyadic solenoid S with the classical character group Z[1/16]. The character for a=h/16^k is

    chi_a(x,z)=e(h(x+[z]_(16^k))/16^k).
    chi_a(j_R(u))=e(a u).

Retain the unwrapped literal atoms a_(B,i)(n) of AE-01; lift them by j_R, as well as the actual full unwrapped return D_n=U_(n+d)-U_n. The lifted residual is Vhat-sum Xhat_i in S. This is the lift of the unwrapped omitted-source return, not the arbitrary lift of its representative modulo one. That distinction retains the earlier integer winding.

Fix any finite nonzero vector of solenoid characters a_i=h_i/16^k_i. Choose a fixed multiple L of four with L>=max k_i. Because the atoms satisfy the exact dilation law, their joint character at clock n equals

    prod_i chi_(a_i)(j_R(a_(B,i)(n)))
      = e(sum_i (16^L a_i) a_(B,i)(n-L)).

Each 16^L a_i is an integer, not all zero. Remove at most O(L) clocks at the lower boundary so every n-L remains in the original shell after every selected atom's birth. The shifted progression differs from the original sampled progression at only O(L) ends. LD-05 applied to the fixed integer frequency vector therefore proves cancellation. Since finite products of solenoid characters separate points and their span is dense in continuous functions, the joint marginal of ANY fixed bank of lifted atoms converges to product Haar on S^m. No arbitrary independently selected solenoid lifts were introduced. This extends the earlier circle atom result to a coherent history statement, not to the sum with the residual.

By compactness of S^N x S, extract a common joint law muhat along any subsequence, with the atom marginal Haar(S)^N. Invariance under simultaneous T^4 follows as in AE-01: exact shift of each atom, and j_R(D_n) uniformly close to j_R((16^d-1)16^n pi/16) in the compact group. If nonnormality gives a fixed integer circle witness, its solenoid character has the same nonzero mean on a suitable common subsequence.

Apply AE-02 with G=S. It holds for every fixed nontrivial solenoid character, including those inspecting arbitrarily many past digits at a fixed depth. Thus the escaping residual becomes weakly Haar-independent of the retained common history record, while the signed matched observation at the moving rank recovers the original character of the full output. In this sense the forward and reverse observations share the same exact computational history; their access directions do not force the defect to disappear. The theorem does NOT allow the observer to discard the source anchor, substitute a new past, or claim a physical reversal.

Status: AE-05 inherits the classical geometry and #330/#659/#724; the two-lift forced chart comparison and AE-06 are scoped exact deductions. Source-specific mixed strand/output Haar remains OPEN.

